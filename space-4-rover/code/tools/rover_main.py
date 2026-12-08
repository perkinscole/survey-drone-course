"""Runs on the rover. Waits for an uplink, runs it, sends one downlink.

    python3 tools/rover_main.py --link tcp                 (on the Pi)
    python3 tools/rover_main.py --link mesh --port /dev/ttyACM0
    python3 tools/rover_main.py --link tcp --sim           (on the laptop, no hardware)

There is no delay here. Distance is added at the ground end, so this file is
the same whether Mars is 4 minutes away or 24. Stop it with Ctrl-C.
"""

import argparse
import os
import time

import _common as c
from roverlab import link, station


def take_photo(n):
    """Optional camera. Returns a file name, or '' if there is no camera."""
    try:
        from picamera2 import Picamera2
    except ImportError:
        return ""
    name = time.strftime(f"photo_%Y%m%d_%H%M%S_{n}.jpg")
    cam = Picamera2()
    try:
        cam.start_and_capture_file(name, show_preview=False)
    finally:
        cam.close()
    return name


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--link", choices=["tcp", "mesh"], default="tcp")
    ap.add_argument("--tcp-port", type=int, default=5005)
    ap.add_argument("--port", help="serial port of the rover's Meshtastic node")
    ap.add_argument("--sim", action="store_true", help="use the simulated rover")
    ap.add_argument("--world")
    ap.add_argument("--config")
    ap.add_argument("--budget", type=int, default=200, help="downlink byte budget per sol")
    ap.add_argument("--state", default=os.path.join(c.CODE, "rover_state.json"))
    a = ap.parse_args(argv)
    cfg = c.load_config(a.config)
    hw = c.make_rover(cfg, not a.sim, a.world)
    try:
        while True:
            if a.link == "tcp":
                print(f"listening on TCP port {a.tcp_port}")
                channel = link.TcpChannel.listen(a.tcp_port)
            else:
                channel = link.MeshtasticChannel(a.port)
            node = station.RoverNode(hw, cfg, channel, state_path=a.state, downlink_budget=a.budget,
                                     camera=None if a.sim else take_photo)
            # A TCP ground station hangs up when its cycle is over. Then listen again.
            while not getattr(channel, "closed", False):
                for r in node.service():
                    c.print_result(r)
                time.sleep(0.2)
            channel.close()
    except KeyboardInterrupt:
        pass
    finally:
        hw.set_motors(0, 0)
        if hasattr(hw, "close"):
            hw.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
