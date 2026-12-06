#!/usr/bin/env python3
"""Write each photo's logged position into the photo, and write a geo.txt.

Two outputs, both made from the payload logger CSV:

    1. GPS tags in each JPEG's EXIF block (the metadata stored inside a photo).
       OpenDroneMap, QGIS and most photo tools read them.
    2. geo.txt, OpenDroneMap's image geolocation file. If it sits in the
       project folder OpenDroneMap uses it instead of EXIF. First line is the
       coordinate system, then one line per photo: name, longitude, latitude,
       height. Format: https://docs.opendronemap.org/geo/

Photos are never changed in place. Tagged copies go to the output folder and
the originals stay as flown.

Usage:
    python3 geotag.py flight.csv photos/ tagged/
    python3 geotag.py flight.csv photos/ tagged/ --ground-elev-m 85 --geo-only

alt_m in the CSV is height above the takeoff point. EXIF GPSAltitude and
geo.txt want height above sea level. If the CSV has the Module 2 logger's
alt_msl_m column, that is used. If not, give --ground-elev-m (the takeoff
point's elevation from a topographic map). With neither, the height above
takeoff is written and the report says so.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from datetime import datetime, timezone
from fractions import Fraction

import surveylib as sl


def to_dms_rationals(value_deg: float) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int]]:
    """Decimal degrees to EXIF degrees, minutes, seconds as (numerator, denominator) pairs.

    Seconds keep four decimals, about 3 mm on the ground.
    """
    value = abs(value_deg)
    degrees = int(value)
    minutes_full = (value - degrees) * 60
    minutes = int(minutes_full)
    seconds = round((minutes_full - minutes) * 60 * 10000)
    if seconds >= 60 * 10000:
        seconds -= 60 * 10000
        minutes += 1
    if minutes >= 60:
        minutes -= 60
        degrees += 1
    return (degrees, 1), (minutes, 1), (seconds, 10000)


def from_dms_rationals(dms, ref: str) -> float:
    """EXIF degrees, minutes, seconds back to signed decimal degrees."""
    def num(x) -> float:
        if isinstance(x, tuple):
            return x[0] / x[1]
        return float(x)
    value = num(dms[0]) + num(dms[1]) / 60 + num(dms[2]) / 3600
    if isinstance(ref, bytes):
        ref = ref.decode()
    return -value if ref in ("S", "W") else value


def build_gps_ifd(lat: float, lon: float, alt_m: float, when: datetime) -> dict:
    """The GPS tag dictionary, keyed by EXIF GPS tag number."""
    when = when.astimezone(timezone.utc)
    alt = Fraction(abs(alt_m)).limit_denominator(100)
    return {
        0: (2, 3, 0, 0),                                   # GPSVersionID
        1: "N" if lat >= 0 else "S",                       # GPSLatitudeRef
        2: to_dms_rationals(lat),                          # GPSLatitude
        3: "E" if lon >= 0 else "W",                       # GPSLongitudeRef
        4: to_dms_rationals(lon),                          # GPSLongitude
        5: 0 if alt_m >= 0 else 1,                         # GPSAltitudeRef (0 = above sea level)
        6: (alt.numerator, alt.denominator),               # GPSAltitude
        7: ((when.hour, 1), (when.minute, 1), (when.second, 1)),   # GPSTimeStamp, UTC
        18: "WGS-84",                                      # GPSMapDatum
        29: when.strftime("%Y:%m:%d"),                     # GPSDateStamp, UTC
    }


def exif_backend() -> str:
    """Which library will write the tags: 'piexif', 'pillow' or 'none'."""
    try:
        import piexif  # noqa: F401
        return "piexif"
    except ImportError:
        pass
    try:
        import PIL  # noqa: F401
        return "pillow"
    except ImportError:
        return "none"


def write_gps_exif(src: str, dst: str, lat: float, lon: float, alt_m: float,
                   when: datetime, backend: str | None = None) -> str:
    """Copy src to dst with GPS tags added. Returns the backend used.

    This is the only function that touches a photo library.
    piexif inserts the tags without re-compressing the image. Pillow has to
    re-save the JPEG (quality 95), so prefer piexif for survey photos.
    """
    backend = backend or exif_backend()
    gps = build_gps_ifd(lat, lon, alt_m, when)
    if backend == "piexif":
        import piexif
        shutil.copyfile(src, dst)
        exif = piexif.load(dst)
        exif["GPS"] = {k: (v.encode() if isinstance(v, str) else v) for k, v in gps.items()}
        exif.pop("thumbnail", None)
        piexif.insert(piexif.dump(exif), dst)
    elif backend == "pillow":
        from PIL import Image
        from PIL.TiffImagePlugin import IFDRational
        with Image.open(src) as img:
            exif = img.getexif()
            ifd = exif.get_ifd(0x8825)
            for key, value in gps.items():
                if key in (2, 4, 7):
                    value = tuple(IFDRational(n, d) for n, d in value)
                elif key == 6:
                    value = IFDRational(*value)
                elif key == 0:
                    value = bytes(value)
                elif key == 5:
                    value = bytes([value])
                ifd[key] = value
            img.save(dst, "JPEG", quality=95, exif=exif)
    else:
        raise RuntimeError("Install piexif or Pillow to write EXIF: pip install piexif")
    return backend


def read_gps_exif(path: str) -> dict | None:
    """Read back lat, lon and alt from a photo. Returns None if there are no GPS tags."""
    try:
        from PIL import Image
    except ImportError:
        return None
    with Image.open(path) as img:
        ifd = dict(img.getexif().get_ifd(0x8825))
    if 2 not in ifd or 4 not in ifd:
        return None
    alt = float(ifd[6]) if 6 in ifd else None
    if alt is not None and ifd.get(5) in (1, b"\x01"):
        alt = -alt
    return {
        "lat": from_dms_rationals(ifd[2], ifd[1]),
        "lon": from_dms_rationals(ifd[4], ifd[3]),
        "alt_m": alt,
    }


def height_for_tag(photo: sl.Photo, ground_elev_m: float = 0.0) -> float:
    """Height above sea level for EXIF and geo.txt.

    Uses the logger's alt_msl_m column when the row has one. Otherwise adds
    ground_elev_m to alt_m (height above the takeoff point).
    """
    try:
        return float(photo.raw.get("alt_msl_m", ""))
    except (TypeError, ValueError):
        return photo.alt_m + ground_elev_m


def geo_txt_lines(photos: list[sl.Photo], ground_elev_m: float = 0.0) -> list[str]:
    """Lines of an OpenDroneMap geo.txt in EPSG:4326 (plain latitude and longitude).

    The order on each line is name, x, y, z. In EPSG:4326 x is LONGITUDE and
    y is latitude. Getting that backwards puts the map on the wrong continent.
    """
    lines = ["EPSG:4326"]
    for p in photos:
        if " " in p.filename:
            raise ValueError(f"row {p.row}: file name has a space, geo.txt cannot hold it")
        lines.append(f"{p.filename} {p.lon:.7f} {p.lat:.7f} {height_for_tag(p, ground_elev_m):.2f}")
    return lines


def geotag_folder(csv_path: str, photo_dir: str, out_dir: str, ground_elev_m: float = 0.0,
                  geo_only: bool = False, backend: str | None = None) -> dict:
    photos, problems = sl.read_logger_csv(csv_path)
    os.makedirs(out_dir, exist_ok=True)
    if os.path.abspath(out_dir) == os.path.abspath(photo_dir):
        raise ValueError("Output folder must differ from the photo folder. Originals stay untouched.")
    result = {"rows": len(photos), "unparsed": problems, "tagged": 0, "missing": [], "backend": None}
    with open(os.path.join(out_dir, "geo.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(geo_txt_lines(photos, ground_elev_m)) + "\n")
    if geo_only:
        return result
    for p in photos:
        src = os.path.join(photo_dir, p.filename)
        if not os.path.exists(src):
            result["missing"].append(p.filename)
            continue
        result["backend"] = write_gps_exif(
            src, os.path.join(out_dir, p.filename),
            p.lat, p.lon, height_for_tag(p, ground_elev_m), p.time, backend)
        result["tagged"] += 1
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Write logged positions into photo EXIF and a geo.txt.")
    parser.add_argument("csv")
    parser.add_argument("photo_dir")
    parser.add_argument("out_dir")
    parser.add_argument("--ground-elev-m", type=float, default=None,
                        help="elevation of the takeoff point above sea level")
    parser.add_argument("--geo-only", action="store_true", help="write geo.txt only, copy no photos")
    args = parser.parse_args()
    result = geotag_folder(args.csv, args.photo_dir, args.out_dir,
                           args.ground_elev_m or 0.0, args.geo_only)
    print(f"{result['rows']} rows read, {result['tagged']} photos tagged "
          f"(backend: {result['backend']}), geo.txt written to {args.out_dir}")
    if args.ground_elev_m is None and "alt_msl_m" not in sl.read_fieldnames(args.csv):
        print("NOTE: no alt_msl_m column and no --ground-elev-m. "
              "Heights written are above the takeoff point, not sea level.")
    if result["unparsed"]:
        print(f"WARNING: {len(result['unparsed'])} unparsed row(s). Run check_coverage.py first.")
    if result["missing"]:
        print(f"WARNING: {len(result['missing'])} photo(s) named in the CSV are missing, "
              f"first {result['missing'][:3]}")
    return 1 if result["missing"] or result["unparsed"] else 0


if __name__ == "__main__":
    sys.exit(main())
