from __future__ import annotations

import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "skills" / "please-just-say-what-you-mean"


class PackageTests(unittest.TestCase):
    def test_skill_frontmatter_and_name(self) -> None:
        content = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        frontmatter = content.split("---", 2)[1]
        self.assertIn("name: please-just-say-what-you-mean", frontmatter)
        self.assertIn("description:", frontmatter)
        self.assertNotIn("TODO", content)
        self.assertEqual(SKILL_ROOT.name, "please-just-say-what-you-mean")

    def test_skill_references_resolve(self) -> None:
        content = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        links = re.findall(r"\[[^]]+\]\((references/[^)]+)\)", content)
        self.assertGreaterEqual(len(links), 5)
        for link in links:
            self.assertTrue((SKILL_ROOT / link).is_file(), link)

    def test_openai_metadata_mentions_skill(self) -> None:
        content = (SKILL_ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn('display_name: "Please! Just Say What You Mean"', content)
        self.assertIn("$please-just-say-what-you-mean", content)

    def test_evaluation_cases_have_hidden_grading_contracts(self) -> None:
        payload = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["version"], "0.2.0")
        self.assertGreaterEqual(len(payload["cases"]), 7)
        for case in payload["cases"]:
            for key in (
                "id",
                "mode",
                "source_language",
                "target_language",
                "reader",
                "instruction",
                "source",
                "must_preserve",
                "reader_questions",
                "must_not_add",
            ):
                self.assertIn(key, case)

    def test_skill_and_evals_versions_match(self) -> None:
        skill = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        skill_version = re.search(r'^\s*version:\s*"([^"]+)"\s*$', skill, re.MULTILINE)
        self.assertIsNotNone(skill_version)
        payload = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        self.assertEqual(skill_version.group(1), payload["version"])

    def test_public_files_do_not_contain_private_project_markers(self) -> None:
        forbidden = (
            "PHD" + " Records",
            "ICRA_2027" + "_CFC_Draft",
            "Wi" + "LoR",
            "N" + "LF",
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for marker in forbidden:
                self.assertNotIn(marker, content, f"{marker!r} found in {path}")


if __name__ == "__main__":
    unittest.main()
