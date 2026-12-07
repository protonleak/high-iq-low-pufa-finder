#!/usr/bin/env python3
"""Sync finder-prompt.md and matrix.md into index.html and skills/low-pufa-finder/.

Usage:
  python3 scripts/sync.py          # sync index.html and skills/low-pufa-finder/
  python3 scripts/sync.py --zip    # also build dist/low-pufa-finder-plugin.zip
"""

from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FINDER_PROMPT = ROOT / "finder-prompt.md"
MATRIX = ROOT / "matrix.md"
INDEX_HTML = ROOT / "index.html"
PLUGIN_JSON = ROOT / "plugin.json"
SKILL_DIR = ROOT / "skills" / "low-pufa-finder"
SKILL_MD = SKILL_DIR / "SKILL.md"
SKILL_MATRIX = SKILL_DIR / "references" / "matrix.md"
DIST_ZIP = ROOT / "dist" / "low-pufa-finder-plugin.zip"


def extract_system_prompt(text: str) -> str:
    match = re.search(r"```text\n(.*?)\n```", text, flags=re.DOTALL)
    if not match:
        raise ValueError("Could not find ```text ... ``` block in finder-prompt.md")
    return match.group(1).strip()


def sync_index_html(system_prompt: str) -> None:
    if "</script>" in system_prompt.lower():
        raise ValueError("System prompt contains </script>, which would break HTML embedding.")

    html = INDEX_HTML.read_text(encoding="utf-8")
    pattern = re.compile(
        r"(<!-- PROMPT_START -->\s*<script id=\"prompt-template\" type=\"text/plain\">).*?(</script>\s*<!-- PROMPT_END -->)",
        flags=re.DOTALL,
    )
    if not pattern.search(html):
        raise ValueError("Could not find PROMPT_START / PROMPT_END markers in index.html")

    updated = pattern.sub(lambda m: f"{m.group(1)}\n{system_prompt}\n{m.group(2)}", html, count=1)
    INDEX_HTML.write_text(updated, encoding="utf-8")


def sync_skill(system_prompt: str) -> None:
    # Split off the condensed framework since the skill bundles the full matrix in references/matrix.md
    job_section = system_prompt.split("\n---\n", 1)[0].strip()
    job_section = job_section.replace(
        "Use the Low-PUFA Matrix below as your strict decision framework.",
        "Use the full Low-PUFA Matrix in `references/matrix.md` as your strict decision framework.",
    )

    skill_content = (
        "---\n"
        "name: low-pufa-finder\n"
        "description: Use when the user asks to find low-PUFA, low-seed-oil, or seed-oil-free restaurants, "
        "takeout, bakeries, or airport food near any address, intersection, neighborhood, or airport. "
        "Searches live menus and hours and outputs a scannable table with confidence tiers and menu traps.\n"
        "---\n\n"
        "# Low-PUFA / Low-Seed-Oil Restaurant Finder\n\n"
        "Read `references/matrix.md` before recommending dishes or venues.\n\n"
        f"{job_section}\n"
    )

    SKILL_MATRIX.parent.mkdir(parents=True, exist_ok=True)
    SKILL_MD.write_text(skill_content, encoding="utf-8")
    shutil.copyfile(MATRIX, SKILL_MATRIX)


def build_plugin_zip() -> None:
    DIST_ZIP.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(DIST_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(PLUGIN_JSON, arcname="plugin.json")
        for path in sorted(SKILL_DIR.rglob("*")):
            if path.is_file():
                zf.write(path, arcname=str(path.relative_to(ROOT)))


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync launcher and skill/plugin files.")
    parser.add_argument("--zip", action="store_true", help="Also build dist/low-pufa-finder-plugin.zip")
    args = parser.parse_args()

    system_prompt = extract_system_prompt(FINDER_PROMPT.read_text(encoding="utf-8"))
    sync_index_html(system_prompt)
    sync_skill(system_prompt)
    print(f"Synced index.html ({len(system_prompt)} chars) and {SKILL_DIR.relative_to(ROOT)}/")

    if args.zip:
        build_plugin_zip()
        print(f"Built {DIST_ZIP.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
