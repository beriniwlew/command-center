"""Create a blank briefing ZIP from a fixed list of reviewed starter files."""
import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZipInfo

import setup


def package(dest):
    source = setup.ROOT / "blank"
    for name in setup.FILES:
        path = source / name
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing or linked template: {name}")
    for name in ("LICENSE", "NOTICE"):
        if (source / name).read_bytes() != (setup.ROOT / name).read_bytes():
            raise ValueError(f"Check {name} before packaging")
    with ZipFile(dest, "x") as archive:
        for name in setup.FILES:
            archive.writestr(ZipInfo("My briefing/" + name), (source / name).read_bytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    dest = parser.parse_args().archive
    package(dest)
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    with Path(str(dest) + ".sha256").open("x", encoding="utf-8", newline="\n") as f:
        f.write(f"{digest}  {dest.name}\n")
