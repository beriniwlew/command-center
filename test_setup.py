import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile
import setup
import package


def contents(path):
    return {p.relative_to(path).as_posix(): p.read_bytes()
            for p in path.rglob("*") if p.is_file()}


class SetupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.dest = self.base / "My briefing"

    def test_copy_zip_and_helper_agree(self):
        before = contents(setup.ROOT)
        manual = self.base / "manual"
        shutil.copytree(setup.ROOT / "blank", manual)
        target = self.base / "preview.zip"
        package.package(target)
        with ZipFile(target) as archive:
            archive.extractall(self.base / "unpacked")
        setup.create(self.dest)
        self.assertEqual(contents(manual), contents(self.dest))
        self.assertEqual(contents(self.base / "unpacked" / "My briefing"), contents(self.dest))
        self.assertEqual(set(contents(self.dest)), set(setup.FILES))
        self.assertNotIn(b"Studio", (self.dest / "STATUS.md").read_bytes())
        self.assertEqual(contents(setup.ROOT), before)

    def test_excludes_unlisted_working_files(self):
        sample = self.base / "sample"
        shutil.copytree(setup.ROOT / "blank", sample / "blank")
        for name in ("LICENSE", "NOTICE"):
            shutil.copyfile(setup.ROOT / name, sample / name)
        (sample / "blank/cards/extra.md").write_text("fictional")
        target = self.base / "test.zip"
        with patch.object(setup, "ROOT", sample):
            setup.create(self.dest)
            package.package(target)
        self.assertFalse((self.dest / "cards/extra.md").exists())
        with ZipFile(target) as archive:
            self.assertEqual(set(archive.namelist()), {"My briefing/" + n for n in setup.FILES})

    def test_existing_and_second_run(self):
        self.dest.mkdir()
        with self.assertRaises(ValueError):
            setup.create(self.dest)
        other = self.base / "other"
        setup.create(other)
        (other / "cards" / "test.md").write_text("Fictional example")
        before = contents(other)
        with self.assertRaises(ValueError):
            setup.create(other)
        self.assertEqual(contents(other), before)

    def test_git_and_starter(self):
        for name in ("checkout", "worktree"):
            folder = self.base / name
            folder.mkdir()
            marker = folder / ".git"
            marker.mkdir() if name == "checkout" else marker.touch()
            with self.assertRaises(ValueError):
                setup.create(folder / "copy")
        with self.assertRaises(ValueError):
            setup.create(setup.ROOT / "copy")

    def test_link(self):
        link = self.base / "linked"
        try:
            link.symlink_to(self.base, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        with self.assertRaises(ValueError):
            setup.create(link / "copy")
        self.assertFalse((self.base / "copy").exists())

    def test_partial_failure(self):
        with patch.object(setup, "copyfile", side_effect=OSError("simulated")):
            with self.assertRaisesRegex(OSError, "Incomplete copy"):
                setup.create(self.dest)
        self.assertTrue((self.dest / "cards").is_dir())
        with self.assertRaises(ValueError):
            setup.create(self.dest)

    def test_refusal(self):
        subprocess.run([sys.executable, setup.__file__, self.dest],
                       input="no\n", text=True, check=True)
        self.assertFalse(self.dest.exists())


if __name__ == "__main__":
    unittest.main()
