"""Check an accepted F-35C Beast Mode archive without extracting it."""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

def verify(path, release):
    records = {item["name"]: item for item in release["archives"]}
    item = records[path.name]
    if path.stat().st_size != item["size"]:
        raise ValueError(f"{path.name}: size mismatch")
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != item["sha256"]:
        raise ValueError(f"{path.name}: SHA-256 mismatch")
    folder = item["folder"]
    expected = sorted(f"{folder}/{folder}.{ext}" for ext in ("pak", "utoc", "ucas"))
    with zipfile.ZipFile(path) as archive:
        if sorted(archive.namelist()) != expected or archive.testzip() is not None:
            raise ValueError(f"{path.name}: unexpected archive layout or CRC failure")
    print(f"PASS {path.name} {digest}")

if __name__ == "__main__":
    manifest = Path(__file__).resolve().parents[1] / "release-manifest.json"
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python tools/verify_release.py ZIP [ZIP ...]")
    data = json.loads(manifest.read_text(encoding="utf-8"))
    for filename in sys.argv[1:]:
        verify(Path(filename), data)
