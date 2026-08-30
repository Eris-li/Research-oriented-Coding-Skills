#!/usr/bin/env python3
"""Audit structural invariants of a scholarly-paper Markdown transcription."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


DISPLAY_MATH_RE = re.compile(r"^\$\$\s*\n(.*?)\n\$\$\s*$", re.MULTILINE | re.DOTALL)
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
TAG_RE = re.compile(r"\\tag\{([^}]+)\}")
REFERENCE_HEADING_RE = re.compile(r"^#{1,6}\s+References\s*$", re.MULTILINE | re.IGNORECASE)
NEXT_HEADING_RE = re.compile(r"^#{1,6}\s+", re.MULTILINE)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown", type=Path)
    parser.add_argument("--expected-equations", type=int)
    parser.add_argument("--expected-figures", type=int)
    parser.add_argument("--expected-references", type=int)
    parser.add_argument("--require-equation-tags", action="store_true")
    parser.add_argument("--require-local-images", action="store_true")
    parser.add_argument("--json", action="store_true", dest="as_json")
    return parser.parse_args()


def reference_count(text: str) -> int | None:
    heading = REFERENCE_HEADING_RE.search(text)
    if heading is None:
        return None
    next_heading = NEXT_HEADING_RE.search(text, heading.end())
    section = text[heading.end() : next_heading.start() if next_heading else len(text)]
    numbered = re.findall(r"^\s*(\d+)[.)]\s+", section, re.MULTILINE)
    return len(numbered)


def local_image_path(markdown: Path, raw_target: str) -> Path | None:
    target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
    parsed = urlparse(target)
    if parsed.scheme or target.startswith(("#", "/")):
        return None
    clean = unquote(target.split("#", 1)[0].split("?", 1)[0])
    return (markdown.parent / clean).resolve() if clean else None


def main() -> int:
    args = parse_args()
    if not args.markdown.is_file():
        print(f"Markdown file not found: {args.markdown}", file=sys.stderr)
        return 2

    text = args.markdown.read_text(encoding="utf-8")
    displays = DISPLAY_MATH_RE.findall(text)
    tags = [match for block in displays for match in TAG_RE.findall(block)]
    image_targets = IMAGE_RE.findall(text)
    references = reference_count(text)

    errors: list[str] = []
    warnings: list[str] = []

    if "PROTECTEDMARKDOWN" in text or "[TODO" in text:
        errors.append("Unresolved conversion placeholder found")

    without_displays = DISPLAY_MATH_RE.sub("", text)
    unescaped_dollars = re.findall(r"(?<!\\)\$", without_displays)
    if len(unescaped_dollars) % 2:
        errors.append("Inline math delimiters contain an unmatched dollar sign")

    if args.require_equation_tags and len(tags) != len(displays):
        errors.append(
            f"Expected one equation tag per display block; found {len(tags)} tags "
            f"for {len(displays)} blocks"
        )

    numeric_tags = [int(tag) for tag in tags if tag.isdigit()]
    if tags and len(numeric_tags) == len(tags):
        expected_sequence = list(range(numeric_tags[0], numeric_tags[0] + len(numeric_tags)))
        if numeric_tags != expected_sequence:
            warnings.append("Numeric equation tags are not a continuous increasing sequence")

    missing_images: list[str] = []
    remote_images: list[str] = []
    for target in image_targets:
        local = local_image_path(args.markdown, target)
        if local is None:
            if urlparse(target).scheme:
                remote_images.append(target)
            continue
        if not local.is_file():
            missing_images.append(target)
    if missing_images:
        errors.append(f"Missing local image files: {', '.join(missing_images)}")
    if args.require_local_images and remote_images:
        errors.append(f"Remote image links are not allowed: {', '.join(remote_images)}")

    observed = {
        "display_equations": len(displays),
        "equation_tags": len(tags),
        "figures": len(image_targets),
        "references": references,
        "missing_local_images": missing_images,
        "remote_images": remote_images,
    }
    expectations = {
        "display_equations": args.expected_equations,
        "figures": args.expected_figures,
        "references": args.expected_references,
    }
    for key, expected in expectations.items():
        if expected is not None and observed[key] != expected:
            errors.append(f"Expected {expected} {key}; found {observed[key]}")

    report = {
        "file": str(args.markdown),
        "observed": observed,
        "errors": errors,
        "warnings": warnings,
    }
    if args.as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"Audited: {args.markdown}")
        for key, value in observed.items():
            print(f"  {key}: {value}")
        for warning in warnings:
            print(f"WARNING: {warning}")
        for error in errors:
            print(f"ERROR: {error}")
        print("Result: PASS" if not errors else "Result: FAIL")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
