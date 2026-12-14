"""Rebuild the Windows x64 training kit from verified upstream binary distributions."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import urlopen
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
VERSION = "1.0.0"
NAME = f"xm-yolo-{VERSION}-win-x64.zip"
PART_SIZE = 80 * 1024 * 1024
PYTHON = ("https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip",
          "009d6bf7e3b2ddca3d784fa09f90fe54336d5b60f0e0f305c37f400bf83cfd3b")
WEIGHTS = (
    ("https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11n.pt",
     "0ebbc80d4a7680d14987a577cd21342b65ecfd94632bd9a8da63ae6417644ee1"),
    ("https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26n.pt",
     "9b09cc8bf347f0fc8a5f7657480587f25db09b34bf33b0652110fb03a8ad4fef"),
)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def source(directory, url, checksum, filename=None):
    directory.mkdir(exist_ok=True, parents=True)
    dest = directory / (filename or url.rsplit("/", 1)[-1])
    if not dest.exists():
        partial = dest.with_suffix(".partial")
        with urlopen(url, timeout=90) as remote, partial.open("wb") as f:
            shutil.copyfileobj(remote, f)
        if digest(partial) != checksum:
            raise ValueError(f"Download failed SHA-256 check: {dest.name}")
        partial.replace(dest)
    elif digest(dest) != checksum:
        raise ValueError(f"Bad cached file: {dest.name}")
    return dest


def build(base):
    output = base / "delivery"
    output.mkdir(exist_ok=True, parents=True)
    parts = []
    seen = set()
    total = 0
    archive = output / NAME
    with ZipFile(archive, "w") as bundle:
        def add(name, stream):
            nonlocal total
            if name.lower() in seen or ".." in name.split("/") or name.startswith("/") or ":" in name:
                raise ValueError(name)
            seen.add(name.lower())
            entry = ZipInfo(name)
            entry.compress_type = ZIP_DEFLATED
            entry.create_system = 0
            with bundle.open(entry, "w") as out:
                shutil.copyfileobj(stream, out, 1 << 20)
            total += entry.file_size

        def unpack(path, prefix):
            with ZipFile(path) as z:
                for item in sorted(z.infolist(), key=lambda i: i.filename):
                    if item.is_dir() or item.filename == "python311._pth":
                        continue
                    with z.open(item) as f:
                        add(prefix + item.filename, f)

        def add_file(name, path):
            with path.open("rb") as src:
                add(name, src)

        from io import BytesIO
        unpack(source(base / "downloads", *PYTHON), "")
        add("python311._pth", BytesIO(b"python311.zip\n.\nLib/site-packages\ncpu\n"))
        for url, sha in WEIGHTS:
            path = source(base / "downloads", url, sha)
            add_file("weights/" + path.name, path)
        lock = ROOT / "wheels.lock.json"
        for pin in json.loads(lock.read_text(encoding="utf-8")):
            path = source(base / "wheels", pin["url"], pin["sha256"], pin["filename"])
            prefix = "cpu/" if pin["package"] in {"torch", "torchvision"} else "Lib/site-packages/"
            unpack(path, prefix)
        add_file("wheels.lock.json", lock)
        add_file("THIRD_PARTY.md", ROOT / "THIRD_PARTY.md")
        add("xm-yolo-kit.json", BytesIO((json.dumps({"version": VERSION, "backend": "cpu"}) + "\n").encode()))
    with ZipFile(archive) as z:
        failure = z.testzip()
        if failure:
            raise ValueError(f"CRC check failed: {failure}")
    with archive.open("rb") as src:
        while block := src.read(PART_SIZE):
            path = output / f"{NAME}.{len(parts)+1:03d}"
            path.write_bytes(block)
            parts.append(dict(name=path.name, size=len(block), sha256=hashlib.sha256(block).hexdigest()))
    manifest = dict(version=VERSION, name=NAME, size=archive.stat().st_size, sha256=digest(archive),
                    unpacked=total, entries=len(seen), parts=parts)
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("build_dir", type=Path)
    build(parser.parse_args().build_dir.resolve())
