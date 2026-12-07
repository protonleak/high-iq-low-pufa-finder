#!/usr/bin/env python3
"""Sync finder-prompt.md and matrix.md into index.html and skills/low-pufa-finder/.

Usage:
  python3 scripts/sync.py

Updates index.html and skills/low-pufa-finder/ (the web launcher builds the
downloadable .zip client-side so no binary archive is committed to the repo).
"""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FINDER_PROMPT = ROOT / "finder-prompt.md"
MATRIX = ROOT / "matrix.md"
INDEX_HTML = ROOT / "index.html"
SKILL_DIRS = [
    ROOT / "skills" / "low-pufa-finder",
    ROOT / "plugins" / "low-pufa-finder" / "skills" / "low-pufa-finder",
]
REPO_BLOB_URL = "https://github.com/protonleak/high-iq-low-pufa-finder/blob/main"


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
        'argument-hint: "[location] [craving] [budget]"\n'
        "---\n\n"
        "# Low-PUFA / Low-Seed-Oil Restaurant Finder\n\n"
        "Read `references/matrix.md` before recommending dishes or venues.\n\n"
        f"{job_section}\n"
    )

    # The skill folder is standalone, so repo-relative links must point at the repo on GitHub.
    matrix_content = MATRIX.read_text(encoding="utf-8").replace(
        "](finder-prompt.md)", f"]({REPO_BLOB_URL}/finder-prompt.md)"
    )

    for skill_dir in SKILL_DIRS:
        skill_md = skill_dir / "SKILL.md"
        skill_matrix = skill_dir / "references" / "matrix.md"
        skill_matrix.parent.mkdir(parents=True, exist_ok=True)
        skill_md.write_text(skill_content, encoding="utf-8")
        skill_matrix.write_text(matrix_content, encoding="utf-8")


def main() -> None:
    system_prompt = extract_system_prompt(FINDER_PROMPT.read_text(encoding="utf-8"))
    sync_index_html(system_prompt)
    sync_skill(system_prompt)
    targets = ", ".join(f"{d.relative_to(ROOT)}/" for d in SKILL_DIRS)
    print(f"Synced index.html ({len(system_prompt)} chars) and {targets}")


if __name__ == "__main__":
    main()
