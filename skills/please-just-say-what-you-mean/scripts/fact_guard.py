#!/usr/bin/env python3
"""Flag protected facts that may have drifted between a source and a rewrite.

The checker is deliberately conservative. It compares visible text and reports
numbers, URLs, and code spans that appear on only one side. It also reports
changes in negation and uncertainty signals. These are review prompts, not a
proof that two documents have the same meaning.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from typing import Iterable
import xml.etree.ElementTree as ET
import zipfile


SUPPORTED_SUFFIXES = {".txt", ".md", ".markdown", ".html", ".htm", ".docx"}

URL_RE = re.compile(r"https?://[^\s<>()\]\[\"']+")
INLINE_CODE_RE = re.compile(r"(?<!`)`([^`\n]+)`(?!`)")
NUMBER_RE = re.compile(
    r"(?<![\w.])"
    r"[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)"
    r"(?:\.\d+)?(?:[eE][-+]?\d+)?"
    r"(?:\s*(?:%|‰|°|[A-Za-zµμ]+(?:/[A-Za-z0-9µμ²³]+)?))?"
)
ORDERED_LIST_RE = re.compile(r"(?m)^\s*\d+[.)]\s+")

EN_NEGATION_RE = re.compile(
    r"\b(?:no|not|never|without|cannot|can't|failed?|invalid|unsupported|unverified)\b",
    re.IGNORECASE,
)
EN_UNCERTAINTY_RE = re.compile(
    r"\b(?:may|might|could|suggests?|likely|unlikely|assumed?|inferred?|estimated?|approximately|about|uncertain)\b",
    re.IGNORECASE,
)
ZH_NEGATION_RE = re.compile(r"尚未|不能|无法|没有|并非|未能|未|不|无")
ZH_UNCERTAINTY_RE = re.compile(r"尚不确定|可能|推测|假设|估计|大约|约|不确定")


class VisibleHTMLParser(HTMLParser):
    """Collect visible HTML text and text inside code elements."""

    SKIP_TAGS = {"script", "style", "noscript", "template"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._code_depth = 0
        self.text: list[str] = []
        self.code: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in self.SKIP_TAGS:
            self._skip_depth += 1
        elif self._skip_depth == 0 and tag in {"code", "kbd", "samp"}:
            self._code_depth += 1

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in self.SKIP_TAGS and self._skip_depth:
            self._skip_depth -= 1
        elif self._skip_depth == 0 and tag in {"code", "kbd", "samp"} and self._code_depth:
            self._code_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._skip_depth:
            return
        self.text.append(data)
        if self._code_depth:
            self.code.append(data)


@dataclass(frozen=True)
class ExtractedFacts:
    numbers: tuple[str, ...]
    code: tuple[str, ...]
    urls: tuple[str, ...]
    negation_signals: int
    uncertainty_signals: int


@dataclass(frozen=True)
class Comparison:
    missing_numbers: tuple[str, ...]
    new_numbers: tuple[str, ...]
    missing_code: tuple[str, ...]
    new_code: tuple[str, ...]
    missing_urls: tuple[str, ...]
    new_urls: tuple[str, ...]
    source_negation_signals: int
    rewrite_negation_signals: int
    source_uncertainty_signals: int
    rewrite_uncertainty_signals: int

    @property
    def has_protected_token_drift(self) -> bool:
        return any(
            (
                self.missing_numbers,
                self.new_numbers,
                self.missing_code,
                self.new_code,
                self.missing_urls,
                self.new_urls,
            )
        )


def _normalize_space(value: str) -> str:
    return " ".join(value.split())


def _normalize_number(value: str) -> str:
    compact = value.strip().replace(",", "").replace("μ", "µ")
    match = re.fullmatch(
        r"([-+]?(?:\d+(?:\.\d+)?)(?:[eE][-+]?\d+)?)\s*(.*)", compact
    )
    if not match:
        return compact.lower()

    number_text, unit = match.groups()
    try:
        number = Decimal(number_text)
        normalized = format(number.normalize(), "f")
        if "." in normalized:
            normalized = normalized.rstrip("0").rstrip(".")
        if normalized == "-0":
            normalized = "0"
    except InvalidOperation:
        normalized = number_text.lower()
    return normalized + re.sub(r"\s+", "", unit).lower()


def _read_docx(path: Path) -> tuple[str, list[str]]:
    try:
        with zipfile.ZipFile(path) as archive:
            xml_bytes = archive.read("word/document.xml")
    except (KeyError, zipfile.BadZipFile) as exc:
        raise ValueError(f"Cannot read DOCX content from {path}: {exc}") from exc

    root = ET.fromstring(xml_bytes)
    text_nodes = [node.text or "" for node in root.iter() if node.tag.endswith("}t")]
    return " ".join(text_nodes), []


def read_visible_text(path: Path) -> tuple[str, list[str]]:
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED_SUFFIXES:
        supported = ", ".join(sorted(SUPPORTED_SUFFIXES))
        raise ValueError(f"Unsupported file type {suffix!r}. Supported: {supported}")

    if suffix == ".docx":
        return _read_docx(path)

    raw = path.read_text(encoding="utf-8-sig")
    if suffix in {".html", ".htm"}:
        parser = VisibleHTMLParser()
        parser.feed(raw)
        return " ".join(parser.text), [_normalize_space(item) for item in parser.code]

    code = [_normalize_space(item) for item in INLINE_CODE_RE.findall(raw)]
    return raw, code


def _clean_urls(values: Iterable[str]) -> tuple[str, ...]:
    cleaned = {value.rstrip(".,;:!?") for value in values}
    return tuple(sorted(cleaned))


def extract_facts(path: Path) -> ExtractedFacts:
    text, code_values = read_visible_text(path)
    text_without_list_numbers = ORDERED_LIST_RE.sub("", text)
    numbers = {_normalize_number(item) for item in NUMBER_RE.findall(text_without_list_numbers)}
    code = {_normalize_space(item) for item in code_values if _normalize_space(item)}
    urls = _clean_urls(URL_RE.findall(text))
    negation = len(EN_NEGATION_RE.findall(text)) + len(ZH_NEGATION_RE.findall(text))
    uncertainty = len(EN_UNCERTAINTY_RE.findall(text)) + len(ZH_UNCERTAINTY_RE.findall(text))
    return ExtractedFacts(
        numbers=tuple(sorted(numbers)),
        code=tuple(sorted(code)),
        urls=urls,
        negation_signals=negation,
        uncertainty_signals=uncertainty,
    )


def compare(source: ExtractedFacts, rewrite: ExtractedFacts) -> Comparison:
    source_numbers, rewrite_numbers = set(source.numbers), set(rewrite.numbers)
    source_code, rewrite_code = set(source.code), set(rewrite.code)
    source_urls, rewrite_urls = set(source.urls), set(rewrite.urls)
    return Comparison(
        missing_numbers=tuple(sorted(source_numbers - rewrite_numbers)),
        new_numbers=tuple(sorted(rewrite_numbers - source_numbers)),
        missing_code=tuple(sorted(source_code - rewrite_code)),
        new_code=tuple(sorted(rewrite_code - source_code)),
        missing_urls=tuple(sorted(source_urls - rewrite_urls)),
        new_urls=tuple(sorted(rewrite_urls - source_urls)),
        source_negation_signals=source.negation_signals,
        rewrite_negation_signals=rewrite.negation_signals,
        source_uncertainty_signals=source.uncertainty_signals,
        rewrite_uncertainty_signals=rewrite.uncertainty_signals,
    )


def _print_items(label: str, values: tuple[str, ...]) -> None:
    print(f"{label}: {len(values)}")
    for value in values:
        print(f"  - {value}")


def render_text(result: Comparison) -> None:
    print("Fact Guard review prompts")
    print("This check is mechanical; inspect every flag in context.\n")
    _print_items("Source-only numbers/units", result.missing_numbers)
    _print_items("Rewrite-only numbers/units", result.new_numbers)
    _print_items("Source-only code spans", result.missing_code)
    _print_items("Rewrite-only code spans", result.new_code)
    _print_items("Source-only URLs", result.missing_urls)
    _print_items("Rewrite-only URLs", result.new_urls)
    print(
        "Negation signals: "
        f"source={result.source_negation_signals}, rewrite={result.rewrite_negation_signals}"
    )
    print(
        "Uncertainty signals: "
        f"source={result.source_uncertainty_signals}, rewrite={result.rewrite_uncertainty_signals}"
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compare protected factual tokens in a source and rewrite."
    )
    parser.add_argument("source", type=Path, help="Source .txt, .md, .html, or .docx file")
    parser.add_argument("rewrite", type=Path, help="Rewritten .txt, .md, .html, or .docx file")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of text")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if a number, URL, or code span appears on only one side",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        source = extract_facts(args.source)
        rewrite = extract_facts(args.rewrite)
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"fact_guard: {exc}", file=sys.stderr)
        return 2

    result = compare(source, rewrite)
    if args.json:
        print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
    else:
        render_text(result)
    return 1 if args.strict and result.has_protected_token_drift else 0


if __name__ == "__main__":
    raise SystemExit(main())
