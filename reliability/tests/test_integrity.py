import tempfile
import unittest
from pathlib import Path

from reliability.integrity import (
    calculate_sha256,
    verify_sha256,
)


class TestIntegrity(unittest.TestCase):

    def test_known_hash(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.txt"
            path.write_bytes(b"abc")

            expected = (
                "ba7816bf8f01cfea414140de5dae2223"
                "b00361a396177a9cb410ff61f20015ad"
            )

            self.assertEqual(
                calculate_sha256(path), expected
            )

    def test_modified_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.txt"
            path.write_bytes(b"original")

            expected = calculate_sha256(path)
            self.assertTrue(verify_sha256(path, expected))

            path.write_bytes(b"modified")
            self.assertFalse(verify_sha256(path, expected))


if __name__ == "__main__":
    unittest.main()
