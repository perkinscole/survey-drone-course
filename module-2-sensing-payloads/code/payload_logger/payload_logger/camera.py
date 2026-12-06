"""Camera interface, a fake camera for the laptop, and the real Pi camera."""

from __future__ import annotations

import base64
import time
from dataclasses import dataclass


@dataclass(frozen=True)
class CaptureInfo:
    """What the camera reports it used for one photo."""

    exposure_us: int | None
    analogue_gain: float | None
    lens_position: float | None


class Camera:
    """Anything that can save one photo to a path."""

    def capture(self, path: str) -> CaptureInfo:
        raise NotImplementedError

    def close(self) -> None:
        pass


# A valid 1 x 1 pixel JPEG, so fake photos open in an image viewer.
_TINY_JPEG = base64.b64decode(
    "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcGBQgHBwcJCQgKDBQNDAsLDBkSEw8UHRofHh0aHBwgJC4nICIsIxwcKDcpLDAx"
    "NDQ0Hyc5PTgyPC4zNDL/wAALCAABAAEBAREA/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUF"
    "BAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVW"
    "V1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi"
    "4+Tl5ufo6erx8vP09fb3+Pn6/9oACAEBAAA/ACv/2Q=="
)


class FakeCamera(Camera):
    """Writes a tiny JPEG. Lets the whole logger run with no camera attached."""

    def __init__(self, exposure_us: int | None = 2000, analogue_gain: float | None = 1.0,
                 lens_position: float | None = 0.0, fail_after: int | None = None):
        self.info = CaptureInfo(exposure_us, analogue_gain, lens_position)
        self.paths: list[str] = []
        self._fail_after = fail_after

    def capture(self, path: str) -> CaptureInfo:
        if self._fail_after is not None and len(self.paths) >= self._fail_after:
            raise RuntimeError("fake camera: capture failed (simulated loose ribbon cable)")
        with open(path, "wb") as f:
            f.write(_TINY_JPEG)
        self.paths.append(path)
        return self.info


class PiCamera(Camera):
    """Camera Module 3 through picamera2, with focus and exposure locked.

    Autofocus and auto exposure are both off. Every photo in a survey uses
    the same lens position, exposure time and gain, so photos can be compared
    and stitched, and so the motion blur limit from Lesson 2 always holds.

    picamera2 is only installed on the Pi (sudo apt install python3-picamera2),
    so it is imported here and not at the top of the file.
    """

    def __init__(self, exposure_us: int, analogue_gain: float, lens_position: float,
                 size: tuple[int, int] = (4608, 2592), settle_s: float = 2.0):
        from picamera2 import Picamera2  # noqa: PLC0415

        try:
            from libcamera import controls  # noqa: PLC0415
            af_manual = controls.AfModeEnum.Manual
        except ImportError:
            af_manual = 0  # AfMode Manual in libcamera's control list

        self._cam = Picamera2()
        self._cam.configure(self._cam.create_still_configuration(main={"size": size}))
        self._cam.set_controls(
            {
                "AfMode": af_manual,
                "LensPosition": float(lens_position),
                "AeEnable": False,
                "ExposureTime": int(exposure_us),
                "AnalogueGain": float(analogue_gain),
            }
        )
        self._cam.start()
        time.sleep(settle_s)  # let the lens move and the first frames pass

    def capture(self, path: str) -> CaptureInfo:
        request = self._cam.capture_request()
        try:
            request.save("main", path)
            md = request.get_metadata()
        finally:
            request.release()
        return CaptureInfo(md.get("ExposureTime"), md.get("AnalogueGain"), md.get("LensPosition"))

    def close(self) -> None:
        self._cam.stop()
        self._cam.close()
