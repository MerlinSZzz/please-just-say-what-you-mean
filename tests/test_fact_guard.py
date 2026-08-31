from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (
    ROOT
    / "skills"
    / "please-just-say-what-you-mean"
    / "scripts"
    / "fact_guard.py"
)
SPEC = importlib.util.spec_from_file_location("fact_guard", SCRIPT)
assert SPEC and SPEC.loader
fact_guard = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = fact_guard
SPEC.loader.exec_module(fact_guard)


class FactGuardTests(unittest.TestCase):
    def write(self, directory: Path, name: str, text: str) -> Path:
        path = directory / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_equivalent_number_formats_match(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            source = self.write(
                directory,
                "source.md",
                "Threshold `deadband_x` is 20.0 mm; rate is 98.0%. See https://example.test/a.",
            )
            rewrite = self.write(
                directory,
                "rewrite.md",
                "At https://example.test/a, `deadband_x` uses a 20 mm threshold and the rate is 98%.",
            )
            result = fact_guard.compare(
                fact_guard.extract_facts(source), fact_guard.extract_facts(rewrite)
            )
            self.assertFalse(result.has_protected_token_drift)

    def test_missing_and_invented_values_are_flagged(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            source = self.write(directory, "source.txt", "The threshold is 20 mm.")
            rewrite = self.write(directory, "rewrite.txt", "The threshold is 30 mm.")
            result = fact_guard.compare(
                fact_guard.extract_facts(source), fact_guard.extract_facts(rewrite)
            )
            self.assertEqual(result.missing_numbers, ("20mm",))
            self.assertEqual(result.new_numbers, ("30mm",))

    def test_html_ignores_style_and_script_numbers(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            source = self.write(
                directory,
                "source.html",
                "<style>.x{width:900px}</style><script>const n=77;</script>"
                "<p>Measured <code>gain_x</code> at 5 Hz.</p>",
            )
            rewrite = self.write(
                directory,
                "rewrite.html",
                "<p>At 5 Hz, the system measured <code>gain_x</code>.</p>",
            )
            result = fact_guard.compare(
                fact_guard.extract_facts(source), fact_guard.extract_facts(rewrite)
            )
            self.assertFalse(result.has_protected_token_drift)
            self.assertNotIn("900px", fact_guard.extract_facts(source).numbers)
            self.assertNotIn("77", fact_guard.extract_facts(source).numbers)

    def test_docx_visible_text_is_read_without_dependencies(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            source = directory / "source.docx"
            xml = (
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                '<w:body><w:p><w:r><w:t>Measured 12.5 mm.</w:t></w:r></w:p></w:body>'
                '</w:document>'
            )
            with zipfile.ZipFile(source, "w") as archive:
                archive.writestr("word/document.xml", xml)
            rewrite = self.write(directory, "rewrite.txt", "The measurement was 12.50 mm.")
            result = fact_guard.compare(
                fact_guard.extract_facts(source), fact_guard.extract_facts(rewrite)
            )
            self.assertFalse(result.has_protected_token_drift)

    def test_signal_counts_are_advisory(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            source = self.write(directory, "source.txt", "This may work, but it has not been tested.")
            rewrite = self.write(directory, "rewrite.txt", "This works.")
            result = fact_guard.compare(
                fact_guard.extract_facts(source), fact_guard.extract_facts(rewrite)
            )
            self.assertGreater(result.source_negation_signals, result.rewrite_negation_signals)
            self.assertGreater(
                result.source_uncertainty_signals, result.rewrite_uncertainty_signals
            )


if __name__ == "__main__":
    unittest.main()
