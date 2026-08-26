#!/usr/bin/env python3
"""Check the public NOID repository shape and local links."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "README.md",
    "LICENSE",
    "NOTICE.md",
    "SECURITY.md",
    "schemas/noid-work.schema.json",
    "spec/core.md",
    "teams/README.md",
    "teams/harbour-bicycle-refund/work.noid.json",
    "shared/README.md",
    "shared/workers/README.md",
    "shared/skills/policy-comparison.md",
    "shared/tools/fictional-record-reader.md",
    "shared/workflows/README.md",
    "shared/governance/README.md",
    ".github/workflows/validate.yml",
    "docs/assets/noid-right-to-act.svg",
    "docs/assets/noid-three-lifecycles.svg",
    "docs/assets/noid-outcome-closure.svg",
    "docs/assets/noid-trust-address.svg",
    "docs/assets/noid-framework.svg",
    "docs/assets/noid-governed-learning.svg",
    "docs/assets/noid-repository-map.svg",
    "docs/assets/noid-smallest-workforce.svg",
    "docs/assets/noid-sustainable-operating-model.svg",
}
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
HTML_SOURCE = re.compile(r"(?:src|href)=[\"']([^\"']+)[\"']")


def repository_files() -> set[str]:
    return {
        str(path.relative_to(ROOT))
        for path in ROOT.rglob("*")
        if path.is_file() and ".git" not in path.parts and "__pycache__" not in path.parts
    }


def is_generated_artifact(path: Path) -> bool:
    return "__pycache__" in path.parts or path.suffix == ".pyc"


def generated_artifacts() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file() and is_generated_artifact(path)
    )


def report_failures(failures: list[str]) -> int:
    print(f"FAIL: {len(failures)} repository-integrity issue(s)")
    for failure in failures:
        print(f"- {failure}")
    return 1


def check_links() -> list[str]:
    failures: list[str] = []
    root = ROOT.resolve()
    for document in sorted(ROOT.rglob("*.md")):
        text = document.read_text(encoding="utf-8")
        for target in MARKDOWN_LINK.findall(text) + HTML_SOURCE.findall(text):
            target = target.strip().split()[0].strip("<>")
            if target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            local = unquote(target.split("#", 1)[0])
            if not local:
                continue
            resolved = (document.parent / local).resolve()
            if root not in (resolved, *resolved.parents):
                failures.append(f"{document.relative_to(ROOT)} escapes repository: {target}")
            elif not resolved.exists():
                failures.append(f"{document.relative_to(ROOT)} missing target: {target}")
    return failures


def check_svg_assets() -> list[str]:
    failures: list[str] = []
    namespace = "{http://www.w3.org/2000/svg}"
    for asset in sorted((ROOT / "docs/assets").glob("*.svg")):
        relative = asset.relative_to(ROOT)
        try:
            root = ET.parse(asset).getroot()
        except ET.ParseError as error:
            failures.append(f"invalid SVG XML: {relative}: {error}")
            continue
        title = root.find(f"{namespace}title")
        description = root.find(f"{namespace}desc")
        if root.get("role") != "img":
            failures.append(f"SVG lacks role=img: {relative}")
        if title is None or not (title.text or "").strip():
            failures.append(f"SVG lacks a title: {relative}")
        if description is None or not (description.text or "").strip():
            failures.append(f"SVG lacks a description: {relative}")
    return failures


def main() -> int:
    failures: list[str] = []
    files = repository_files()
    failures.extend(f"missing required file: {path}" for path in sorted(REQUIRED - files))

    schemas = sorted(ROOT.glob("schemas/*.json"))
    if [path.name for path in schemas] != ["noid-work.schema.json"]:
        failures.append("NOID 0.1 must contain exactly one normative JSON schema")

    definitions = sorted(ROOT.glob("teams/**/*.noid.json"))
    if len(definitions) != 1:
        failures.append("NOID 0.1 must contain exactly one synthetic work definition")

    templates = sorted(ROOT.glob("templates/*.template.md"))
    if len(templates) != 6:
        failures.append("NOID 0.1 must contain six non-normative templates")

    symlinks = [path for path in ROOT.rglob("*") if path.is_symlink()]
    failures.extend(f"symlink is not allowed: {path.relative_to(ROOT)}" for path in symlinks)
    failures.extend(
        f"generated Python artifact is not allowed: {path.relative_to(ROOT)}"
        for path in generated_artifacts()
    )

    # Reject unsafe or generated inputs before any Markdown or SVG is opened.
    if failures:
        return report_failures(failures)

    failures.extend(check_links())
    failures.extend(check_svg_assets())

    if failures:
        return report_failures(failures)

    print("PASS: public repository shape and local links are internally consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
