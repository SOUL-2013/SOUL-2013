# Contributing to SOUL-2013

Welcome to the **SOUL (Soumadip Orbit Universal Labs)** profile repository!

## How You Can Contribute

1. **Suggestions & Ideas** — Open an issue to suggest improvements to the SVG visuals, accessibility, or project showcase layout.
2. **Bug Fixes** — If you spot a broken badge, layout glitch, or script issue, feel free to submit a Pull Request.
3. **Automation & Scripts** — Improvements to `scripts/` should use standard-library Python where possible and pass `python scripts/validate_repo.py`.

## Pull Request Checklist

- Ensure all SVG assets parse cleanly as valid XML with no `<script>` or `<foreignObject>` tags.
- Run `python scripts/generate_all.py` if you modify any generator script in `scripts/`.
- Run `python scripts/validate_repo.py` before committing.
- Keep relative paths (`./assets/...` and `./dist/...`) intact across `README.md`, `README_ALT.md`, and `README_MINIMAL.md`.
