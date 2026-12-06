import os
import socket
import tempfile
import threading
import unittest

from camera_helper import fake_capture, handle, serve


class CameraHelperTest(unittest.TestCase):
    def test_good_request_writes_file_and_names_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(handle(b"PHOTO 7", tmp, fake_capture), b"OK 7 00007.jpg")
            self.assertTrue(os.path.exists(os.path.join(tmp, "00007.jpg")))

    def test_bad_requests(self):
        for request in (b"", b"PHOTO", b"PHOTO x", b"SNAP 1", b"PHOTO 1 2"):
            self.assertEqual(handle(request, "/nonexistent", fake_capture), b"ERR 0 bad-request")

    def test_camera_error_is_reported_not_raised(self):
        def broken(path):
            raise RuntimeError("no camera")

        self.assertEqual(handle(b"PHOTO 3", "/tmp", broken), b"ERR 3 RuntimeError")

    def test_over_a_real_socket(self):
        with tempfile.TemporaryDirectory() as tmp:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
                server.bind(("127.0.0.1", 0))
                port = server.getsockname()[1]
                thread = threading.Thread(target=serve, args=(server, tmp, fake_capture, 1))
                thread.start()
                with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
                    client.settimeout(2.0)
                    client.sendto(b"PHOTO 1", ("127.0.0.1", port))
                    reply, _ = client.recvfrom(256)
                thread.join(2.0)
            self.assertEqual(reply, b"OK 1 00001.jpg")


if __name__ == "__main__":
    unittest.main()
