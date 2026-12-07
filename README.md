# High-IQ Low-PUFA / Low-Seed-Oil Guide

A practical, probabilistic guide to eating low-PUFA and low-seed-oil in any city—without paying the $24 "health-food" restaurant tax, without giving up carbs, and without making awkward kitchen requests.

## What's Inside

| File / Link | What it is |
| :--- | :--- |
| **[Web Launcher](https://protonleak.github.io/high-iq-low-pufa-finder/)** | **Fastest way to use it** — Enter any neighborhood or airport, tap **Copy Search Prompt**, and paste into ChatGPT, Gemini, Claude, Perplexity, or Grok. |
| **[`matrix.md`](matrix.md)** | **The Full Guide** — Core principles, the cooking method hierarchy, 12 cuisine breakdowns ordered by confidence, Google Maps search terms, travel/airport staples, and a PUFA dose cheat sheet. |
| **[`finder-prompt.md`](finder-prompt.md)** | **AI Restaurant Finder Prompt** — The standalone System Prompt block to copy-paste into any web-enabled AI chat. |
| **[`skills/low-pufa-finder/`](skills/low-pufa-finder/)** | **Agent Skill & Plugin Package** — Standard `SKILL.md` + full `references/matrix.md` bundle (with [`plugin.json`](plugin.json)) for ChatGPT Plugins/Skills, Gemini Skills, Claude Skills, and Codex. |

## Quick Start

1. **Finding spots near you right now (fastest):** Open the **[Web Launcher](https://protonleak.github.io/high-iq-low-pufa-finder/)**, enter your location, copy the generated prompt, and paste it into any web-enabled AI chat (enable Web Search if there's a toggle).
2. **Browsing yourself:** Open [`matrix.md`](matrix.md) and jump to the cuisine you're craving (or the [Travel & Airport Mode](matrix.md#travel--airport-mode) section).
3. **Installing as a reusable Skill:** Import [`skills/low-pufa-finder/`](skills/low-pufa-finder/) into Claude Skills, Gemini Skills, or ChatGPT Skills/Plugins. *(Maintainers: run `python3 scripts/sync.py --zip` after editing `finder-prompt.md` or `matrix.md` to refresh `index.html`, the skill folder, and `dist/low-pufa-finder-plugin.zip`.)*

## Contributing & Feedback

This is meant to be a living guide. If you spot an inaccuracy, an outdated chain ingredient list, a regional quirk, or a dish/cuisine worth adding, feel free to **open an Issue or submit a Pull Request**.

If you're suggesting a new dish or cuisine, including these details helps keep things consistent:
- **Dish / Cuisine & Region**
- **Why it's low-PUFA** (cooking method, fat source, or published ingredient source)
- **Google Maps search terms**
- **Hidden traps & low-effort tweaks**
