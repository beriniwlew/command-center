"""Optional local copy helper for the blank starter. No third-party packages."""
import argparse
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parent
FILES = ("AGENTS.md", "CLAUDE.md", "CARD.md", "STATUS.md",
         "PREFERENCES.md", "README.md", "LICENSE", "NOTICE", "cards/.keep")


def check(path):
    if not path.is_absolute() or ".." in path.parts or not path.name:
        raise ValueError("Choose a new absolute folder path without '..'.")
    for part in (path, *path.parents):
        if part.is_symlink() or getattr(part, "is_junction", lambda: False)():
            raise ValueError("Use a direct path without links.")
        if (part / ".git").exists() or (part / ".git").is_symlink():
            raise ValueError("Choose a location outside Git.")
    if path.exists() or not path.parent.is_dir() or path.resolve().is_relative_to(ROOT):
        raise ValueError("Choose an unused folder outside the starter in an existing location.")
    for name in FILES:
        src = ROOT / "blank" / name
        if not src.is_file() or src.resolve() != src:
            raise ValueError("Missing or linked template. Use a clean starter.")


def create(path):
    check(path)
    path.mkdir(mode=0o700)
    try:
        (path / "cards").mkdir()
        for name in FILES:
            copyfile(ROOT / "blank" / name, path / name)
    except OSError as error:
        raise OSError(f"Incomplete copy at {path}. Nothing removed. Inspect it before retrying. {error}") from error


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    dest = parser.parse_args().destination
    try:
        check(dest)
        print("Create a blank briefing at", dest)
        if input("Type yes to create it outside shared or synced storage: ").strip() == "yes":
            create(dest)
            print("Open the new copy in a fresh session.")
        else:
            print("No files created.")
    except (OSError, ValueError, EOFError) as error:
        parser.exit(1, str(error) + "\n")
