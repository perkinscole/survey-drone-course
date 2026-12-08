"""The link between ground and rover, behind one small interface.

A Channel moves frames of bytes: send(frame) and poll() -> list of frames.
Four channels are here:

  LoopbackChannel    two ends in one process. Used by tests and the simulator.
  DelayedChannel     wraps any channel and adds a one-way light time delay and
                     a bit rate limit. This is what makes the link a "Mars link".
  TcpChannel         plain Wi-Fi or Ethernet between the laptop and the rover.
  MeshtasticChannel  two Meshtastic nodes from Space 3, one on USB at each end.

Messages longer than one frame are split and put back together here, and
every frame carries a checksum.
"""

import collections
import socket
import struct
import time

from .sequence import crc16

MAX_FRAME = 180  # bytes per frame, kept under the payload of one LoRa text packet
HEADER = struct.Struct(">BBB")  # message id, frame index, frame count


def split_message(msg_id, payload, max_frame=MAX_FRAME):
    """One message to a list of frames. Each frame: header, piece, CRC."""
    room = max_frame - HEADER.size - 2
    pieces = [payload[i:i + room] for i in range(0, len(payload), room)] or [b""]
    if len(pieces) > 255:
        raise ValueError("message too long for this link")
    frames = []
    for i, piece in enumerate(pieces):
        body = HEADER.pack(msg_id % 256, i, len(pieces)) + piece
        frames.append(body + struct.pack(">H", crc16(body)))
    return frames


class Reassembler:
    """Feed it frames in any order. It returns a whole message when the last
    piece arrives, and counts frames it had to throw away."""

    def __init__(self):
        self.parts = {}
        self.rejected = 0

    def add(self, frame):
        if len(frame) < HEADER.size + 2 or struct.unpack(">H", frame[-2:])[0] != crc16(frame[:-2]):
            self.rejected += 1
            return None
        msg_id, index, count = HEADER.unpack(frame[:HEADER.size])
        got = self.parts.setdefault(msg_id, {})
        got[index] = frame[HEADER.size:-2]
        if len(got) == count:
            del self.parts[msg_id]
            return b"".join(got[i] for i in range(count))
        return None


class LoopbackChannel:
    """Make a connected pair with LoopbackChannel.pair()."""

    def __init__(self):
        self.inbox = collections.deque()
        self.peer = None

    @classmethod
    def pair(cls):
        a, b = cls(), cls()
        a.peer, b.peer = b, a
        return a, b

    def send(self, frame):
        self.peer.inbox.append(bytes(frame))

    def poll(self):
        out = list(self.inbox)
        self.inbox.clear()
        return out


class DelayedChannel:
    """Adds what distance adds. Wrap the GROUND end of a link with this.

    Frames going out queue behind each other at bits_per_second, then wait
    one_way_delay_s before they are handed to the real channel. Frames coming
    in queue at the same bit rate and are then held one_way_delay_s. The
    rover end needs no change, so the same rover code runs with any delay.

    `clock` returns seconds. Tests pass a fake clock so they do not wait.
    """

    def __init__(self, inner, one_way_delay_s, bits_per_second, clock=time.monotonic):
        self.inner = inner
        self.delay = one_way_delay_s
        self.bps = bits_per_second
        self.clock = clock
        self.outgoing = collections.deque()  # (release time, frame)
        self.incoming = collections.deque()
        self.tx_free_at = 0.0
        self.rx_free_at = 0.0
        self.bytes_up = 0
        self.bytes_down = 0

    def send(self, frame):
        start = max(self.clock(), self.tx_free_at)
        self.tx_free_at = start + len(frame) * 8.0 / self.bps
        self.outgoing.append((self.tx_free_at + self.delay, bytes(frame)))
        self.bytes_up += len(frame)
        return self.tx_free_at + self.delay  # when the far end will have it

    def poll(self):
        now = self.clock()
        while self.outgoing and self.outgoing[0][0] <= now:
            self.inner.send(self.outgoing.popleft()[1])
        for frame in self.inner.poll():
            self.rx_free_at = max(now, self.rx_free_at) + len(frame) * 8.0 / self.bps
            self.incoming.append((self.rx_free_at + self.delay, frame))
            self.bytes_down += len(frame)
        out = []
        while self.incoming and self.incoming[0][0] <= now:
            out.append(self.incoming.popleft()[1])
        return out

    def pending(self):
        return len(self.outgoing) + len(self.incoming)

    def next_release(self):
        """Time of the next frame this channel will let through, or None."""
        times = [q[0][0] for q in (self.outgoing, self.incoming) if q]
        return min(times) if times else None


class TcpChannel:
    """Frames over a TCP socket, each with a two byte length in front.
    The rover listens, the ground connects."""

    def __init__(self, sock):
        self.sock = sock
        self.sock.setblocking(False)
        self.buffer = b""
        self.closed = False  # set when the far end hangs up

    @classmethod
    def listen(cls, port, host="0.0.0.0"):
        server = socket.create_server((host, port))
        conn, _ = server.accept()
        server.close()
        return cls(conn)

    @classmethod
    def connect(cls, host, port, timeout=10.0):
        return cls(socket.create_connection((host, port), timeout=timeout))

    def send(self, frame):
        self.sock.setblocking(True)
        self.sock.sendall(struct.pack(">H", len(frame)) + frame)
        self.sock.setblocking(False)

    def poll(self):
        try:
            while True:
                chunk = self.sock.recv(4096)
                if not chunk:
                    self.closed = True
                    break
                self.buffer += chunk
        except BlockingIOError:
            pass
        except OSError:
            self.closed = True
        out = []
        while len(self.buffer) >= 2:
            n = struct.unpack(">H", self.buffer[:2])[0]
            if len(self.buffer) < 2 + n:
                break
            out.append(self.buffer[2:2 + n])
            self.buffer = self.buffer[2 + n:]
        return out

    def close(self):
        self.sock.close()


class MeshtasticChannel:
    """Frames as private-app packets between two Meshtastic nodes.

    NOT TESTED WITH A RADIO. It was written from the meshtastic Python
    library's source (version 2.7.11) and has never been run against a node.
    Lesson 3 has a check step before you rely on it. Needs:
        pip install "meshtastic[cli]"
    """

    def __init__(self, port=None, dest="^all"):
        import meshtastic.serial_interface
        from meshtastic import portnums_pb2
        from pubsub import pub

        self.portnum = portnums_pb2.PortNum.PRIVATE_APP
        self.dest = dest
        self.inbox = collections.deque()
        pub.subscribe(self._on_receive, "meshtastic.receive")
        self.interface = meshtastic.serial_interface.SerialInterface(devPath=port)

    def _on_receive(self, packet, interface=None):
        decoded = packet.get("decoded", {})
        if decoded.get("portnum") == "PRIVATE_APP" and "payload" in decoded:
            self.inbox.append(bytes(decoded["payload"]))

    def send(self, frame):
        self.interface.sendData(bytes(frame), destinationId=self.dest, portNum=self.portnum, wantAck=False)

    def poll(self):
        out = list(self.inbox)
        self.inbox.clear()
        return out

    def close(self):
        self.interface.close()
