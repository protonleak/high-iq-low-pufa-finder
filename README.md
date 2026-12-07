# High-IQ Low-PUFA / Low-Seed-Oil Guide

A practical probabilistic guide to eating low-PUFA and low-seed-oil in any city without paying the "health-food" tax, without giving up carbs, taking into account calorie-ROI, and without awkward or unfeasible kitchen requests.

## What's Inside

| File / Link | What it is |
| :--- | :--- |
| **[Web Launcher](https://protonleak.github.io/high-iq-low-pufa-finder/)** | **Fastest way to use it** — Enter any neighborhood or airport, tap **Copy prompt**, and paste into ChatGPT, Gemini, Claude, Perplexity, or Grok. |
| **[`matrix.md`](matrix.md)** | **The Full Guide** — Core principles, the cooking method hierarchy, 12 cuisine breakdowns ordered by confidence, Google Maps search terms, travel/airport staples, and a PUFA dose cheat sheet. |
| **[`finder-prompt.md`](finder-prompt.md)** | **AI Restaurant Finder Prompt** — The standalone System Prompt block to copy-paste into any web-enabled AI chat. |
| **[`downloads/low-pufa-finder-skill.zip`](downloads/low-pufa-finder-skill.zip)** | **Agent Skill (download)** — One-file install for Claude, ChatGPT, Gemini, or Codex skills. Source lives in [`skills/low-pufa-finder/`](skills/low-pufa-finder/) (`SKILL.md` + full `references/matrix.md`), with a [`plugin.json`](plugin.json) manifest. |

## Quick Start

1. **Finding spots near you right now (fastest):** Open the **[Web Launcher](https://protonleak.github.io/high-iq-low-pufa-finder/)**, enter your location, copy the generated prompt, and paste it into any web-enabled AI chat (enable Web Search if there's a toggle).
2. **Browsing yourself:** Open [`matrix.md`](matrix.md) and jump to the cuisine you're craving (or the [Travel & Airport Mode](matrix.md#travel--airport-mode) section).
3. **Installing as a reusable Skill:** Download [`low-pufa-finder-skill.zip`](downloads/low-pufa-finder-skill.zip) (also linked from the launcher) and upload it in your agent's skills settings (e.g., Claude → Settings → Capabilities → Skills), or unpack `low-pufa-finder/` into your agent's skills folder (e.g., `~/.claude/skills/` or `~/.codex/skills/`). Then just message a location, like *"SoHo, New York, craving soup under $20"*.

*Maintainers: after editing `finder-prompt.md` or `matrix.md`, run `python3 scripts/sync.py` to refresh `index.html`, `skills/low-pufa-finder/`, and the downloadable zip.*

## Contributing & Feedback

This is meant to be a living guide. If you spot an inaccuracy, an outdated chain ingredient list, a regional quirk, or a dish/cuisine worth adding, feel free to **open an Issue or submit a Pull Request**.

If you're suggesting a new dish or cuisine, including these details helps keep things consistent:
- **Dish / Cuisine & Region**
- **Why it's low-PUFA** (cooking method, fat source, or published ingredient source)
- **Google Maps search terms**
- **Hidden traps & low-effort tweaks**
