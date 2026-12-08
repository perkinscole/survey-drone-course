#!/usr/bin/env python3
"""Log every packet a Meshtastic node hears, with RSSI and SNR, to a CSV file.
Optionally send numbered probes to one node and record which were acknowledged.

Needs the meshtastic library:  pip install "meshtastic[cli]"

Examples:
  python3 tools/mesh_logger.py --port /dev/ttyACM0 --out heard.csv --seconds 300
  python3 tools/mesh_logger.py --port /dev/ttyACM0 --out heard.csv \
      --probe '!a1b2c3d4' --label 200 --count 6 --interval 20 --probes-out probes.csv

Stop early with Ctrl+C. Both files are appended to, never overwritten.
"""
import argparse
import sys
import time

import _path  # noqa: F401
from commslab.packets import CsvSink, to_row
from commslab.probe import PROBE_COLUMNS, Prober

MIN_INTERVAL_S = 10.0  # course rule: never probe faster than this


def parse_node(text: str) -> int:
    """'!a1b2c3d4' or '0xa1b2c3d4' or a decimal number to a node number."""
    t = text.strip()
    if t.startswith("!"):
        return int(t[1:], 16)
    return int(t, 0)


class Session:
    """Holds the sinks and the prober. The radio is passed in, so tests can fake it."""

    def __init__(self, heard: CsvSink, probes: CsvSink | None, prober: Prober | None, clock=time.time, out=sys.stdout):
        self.heard, self.probes, self.prober, self.clock, self.out = heard, probes, prober, clock, out

    def on_receive(self, packet, interface=None):  # the pubsub callback
        now = self.clock()
        row = to_row(packet, now)
        self.heard.write(row)
        print(f"heard {row['portnum']:<18} from {row['from_id']:<10} rssi {row['rx_rssi_dbm']} snr {row['rx_snr_db']} "
              f"hops {row['hops']} {row['text']}", file=self.out)
        if self.prober:
            self._settle(self.prober.on_packet(packet, now))

    def _settle(self, rec):
        if rec is None:
            return
        self.probes.write(self.prober.row(rec))
        print(f"probe {rec.seq} {rec.result} after {rec.seconds} s, rssi {rec.ack_rssi_dbm} snr {rec.ack_snr_db} "
              f"hops {rec.ack_hops}", file=self.out)

    def send_probe(self, interface, label: str, hop_limit):
        def send(text):
            packet = interface.sendText(text, destinationId=self.prober.dest_num, wantAck=True, hopLimit=hop_limit)
            return packet.id
        rec = self.prober.send(send, label, self.clock())
        print(f"probe {rec.seq} sent", file=self.out)

    def expire(self):
        for rec in self.prober.expire(self.clock()):
            self.probes.write(self.prober.row(rec))
            print(f"probe {rec.seq} closed as {rec.result}", file=self.out)


def run(session: Session, interface, args, sleep=time.sleep) -> None:
    start = session.clock()
    sent = 0
    next_send = start
    while True:
        now = session.clock()
        if session.prober:
            if sent < args.count and now >= next_send:
                session.send_probe(interface, args.label, args.hop_limit)
                sent += 1
                next_send = now + args.interval
            session.expire()
            done = sent >= args.count and all(r.closed for r in session.prober.records.values())
            if done:
                return
        elif args.seconds and now - start >= args.seconds:
            return
        sleep(0.2)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", help="serial port of the node, for example /dev/ttyACM0 or COM5. Default: let the library find it")
    ap.add_argument("--out", default="heard.csv", help="CSV of every packet heard")
    ap.add_argument("--seconds", type=float, default=0, help="stop after this long when not probing. 0 means until Ctrl+C")
    ap.add_argument("--probe", help="node to probe, as !hex id")
    ap.add_argument("--label", default="", help="label written with each probe, for example the distance in meters")
    ap.add_argument("--count", type=int, default=6, help="number of probes (default 6)")
    ap.add_argument("--interval", type=float, default=20.0, help="seconds between probes (default 20, minimum 10)")
    ap.add_argument("--timeout", type=float, default=60.0, help="seconds to wait for an ACK (default 60)")
    ap.add_argument("--hop-limit", type=int, default=None, help="hop limit for the probes. Default: the node's own setting")
    ap.add_argument("--probes-out", default="probes.csv", help="CSV of probe results")
    args = ap.parse_args(argv)
    if args.probe and args.interval < MIN_INTERVAL_S:
        ap.error(f"--interval must be {MIN_INTERVAL_S:.0f} s or more. Airtime is shared with every other user of the band")
    if args.hop_limit is not None and not 0 <= args.hop_limit <= 7:
        ap.error("--hop-limit must be 0 to 7")

    try:
        import meshtastic.serial_interface
        from pubsub import pub
    except ImportError:
        print('The meshtastic library is not installed. Run: pip install "meshtastic[cli]"', file=sys.stderr)
        return 2

    heard = CsvSink(args.out)
    probes = CsvSink(args.probes_out, PROBE_COLUMNS) if args.probe else None
    prober = Prober(parse_node(args.probe), timeout_s=args.timeout) if args.probe else None
    session = Session(heard, probes, prober)
    # pubsub keeps only a weak reference to the callback, so the session must stay alive: it does, in this frame.
    pub.subscribe(session.on_receive, "meshtastic.receive")
    interface = meshtastic.serial_interface.SerialInterface(devPath=args.port)
    try:
        run(session, interface, args)
    except KeyboardInterrupt:
        print("stopped")
    finally:
        interface.close()
        heard.close()
        if probes:
            probes.close()
    print(f"{heard.count} packets written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
