# Customization Guide

## Switching README Editions

Three complete README editions are included:
- `README.md` — Full futuristic profile with all 15 sections, custom SVGs, project universe cards, and GitHub widgets.
- `README_ALT.md` — Terminal & Architecture edition focused on system design and CLI aesthetics.
- `README_MINIMAL.md` — Clean, compact edition with fast loading and minimal visual clutter.

To switch editions, rename your preferred file to `README.md` (keeping a backup of the original if desired).

## Modifying Colors & Typography

1. Open any script in `scripts/` (for example `scripts/generate_hero.py` or `scripts/generate_ecosystem.py`).
2. Update the hex color constants (`#030712`, `#1E6BFF`, `#00F0FF`, `#38BDF8`).
3. Run:
   ```bash
   python scripts/generate_all.py
   python scripts/validate_repo.py
   ```
4. Commit and push — GitHub will immediately display the updated SVGs.

## Updating the Project Universe

As projects inside **SOUL (Soumadip Orbit Universal Labs)** evolve from **Concept** to **Prototype** or **Active Build**:
1. Update the project status badge and description in `README.md` (and `README_ALT.md` if used).
2. Update the `PROJECTS` list in `scripts/generate_ecosystem.py` and re-run `python scripts/generate_all.py` to refresh `assets/soul-ecosystem.svg`.
