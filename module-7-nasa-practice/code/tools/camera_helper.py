#!/usr/bin/env python3
"""Camera helper: takes one photo each time the F Prime CameraManager asks.

The Pi camera's supported interface in this course is picamera2, which is
Python. So the F Prime deployment does not drive the camera directly. Its
CameraManager component sends one UDP datagram per photo to this helper on
the same Pi, and waits for the reply.

Protocol, one text datagram each way:
    request:  PHOTO <sequence>
    reply:    OK <sequence> <filename>
              ERR <sequence> <reason>

Usage on the laptop (no camera, writes empty files):
    python3 camera_helper.py --out /tmp/photos

Usage on the Pi, with the Module 2 camera class:
    TODO(learner): pass your Module 2 PiCamera to serve() in main(), with the
    exposure, gain and lens position your Module 2 logger uses. Done looks
    like: a PHOTO request on the Pi writes a real JPEG and the reply names it.
"""

from __future__ import annotations

import argparse
import os
import socket
import sys
from typing import Callable

DEFAULT_PORT = 50123

Capture = Callable[[str], None]  # takes a file path, writes the photo there


def fake_capture(path: str) -> None:
    """Stands in for the camera on the laptop: writes an empty file."""
    with open(path, "wb"):
        pass


def handle(request: bytes, out_dir: str, capture: Capture) -> bytes:
    """Turn one request datagram into one reply datagram."""
    parts = request.decode("ascii", errors="replace").split()
    if len(parts) != 2 or parts[0] != "PHOTO" or not parts[1].isdigit():
        return b"ERR 0 bad-request"
    seq = int(parts[1])
    filename = f"{seq:05d}.jpg"
    try:
        capture(os.path.join(out_dir, filename))
    except Exception as exc:  # the reply must go out whatever the camera did
        return f"ERR {seq} {type(exc).__name__}".encode("ascii")
    return f"OK {seq} {filename}".encode("ascii")


def serve(sock: socket.socket, out_dir: str, capture: Capture, max_requests: int | None = None) -> None:
    served = 0
    while max_requests is None or served < max_requests:
        request, sender = sock.recvfrom(256)
        sock.sendto(handle(request, out_dir, capture), sender)
        served += 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", required=True, help="folder for photos")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args(argv)
    os.makedirs(args.out, exist_ok=True)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind(("127.0.0.1", args.port))
        print(f"camera helper on 127.0.0.1:{args.port}, photos to {args.out} (fake camera)")
        serve(sock, args.out, fake_capture)
    return 0


if __name__ == "__main__":
    sys.exit(main())
