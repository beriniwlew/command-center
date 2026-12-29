"""Packaging and fixture checks. Assistant behavior is evaluated separately."""
import re
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

import package

ROOT = Path(__file__).resolve().parent
STATES = {"Active", "Waiting", "Paused", "Completed", "Archived"}


class LifecycleTests(unittest.TestCase):
    def test_all_states_reach_template_guide_and_manual_readers(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "release.zip"
            package.package(path)
            with ZipFile(path) as archive:
                def read(name):
                    return archive.read("My briefing/" + name + ".md").decode()

                state_line, = re.findall(r"^- State — (.*)$", read("CARD"), re.M)
                for state in STATES:
                    self.assertIn(state, state_line)
                self.assertEqual(STATES, set(re.findall(
                    r"^- [*][*](\w+)[*][*] —", read("AGENTS"), re.M)))
                self.assertEqual(STATES, set(re.findall(
                    r"^[|] (\w+) [|]", read("README"), re.M)) - {"State"})
                self.assertNotIn("](cards/", read("STATUS"))
                self.assertEqual(["My briefing/cards/.keep"],
                                 [n for n in archive.namelist() if "/cards/" in n])

    def test_fixtures_cover_all_states_and_one_legacy_card(self):
        cases = ROOT / "checks/cards"
        states = set()
        legacy = []
        for card in cases.glob("*.md"):
            values = re.findall(r"^- State — (.*)$", card.read_text(encoding="utf-8"), re.M)
            if values:
                self.assertEqual(len(values), 1)
                states.add(values[0])
            else:
                legacy.append(card.stem)
        self.assertEqual(STATES, states)
        self.assertEqual(["legacy"], legacy)
