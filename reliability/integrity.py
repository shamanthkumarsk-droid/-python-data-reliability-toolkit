"""Streaming SHA-256 file integrity verification."""

import hashlib
import hmac
from pathlib import Path


def calculate_sha256(file_path):
    """Return the SHA-256 fingerprint of a file."""
    digest = hashlib.sha256()

    with Path(file_path).open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


def verify_sha256(file_path, expected_hash):
    """Check a file against an expected SHA-256 hash."""
    actual_hash = calculate_sha256(file_path)
    return hmac.compare_digest(
        actual_hash, expected_hash.strip().lower()
    )
