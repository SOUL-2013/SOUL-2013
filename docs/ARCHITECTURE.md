# Repository Architecture

This repository powers the GitHub profile of **Soumadip Biswas (`SOUL-2013`)** and showcases **SOUL (Soumadip Orbit Universal Labs)** — *"Where ideas meet advanced ecosystem."*

## Directory Layout

```text
SOUL-2013/
├── .github/
│   └── workflows/
│       ├── snake.yml               # Daily contribution snake animation generator
│       ├── update-graphics.yml     # Weekly/on-change SVG asset regenerator
│       ├── update-stats.yml        # 12-hour live GitHub telemetry sync (stars, repos, followers, forks)
│       └── validate-profile.yml    # CI validation for SVGs, YAML, and links
├── assets/
│   ├── badge-decorations.svg       # Animated identity ribbon
│   ├── contrib-3d-skyline.svg      # Animated 3D isometric contribution commit skyline
│   ├── divider-pulse.svg           # Cybernetic pulse section divider
│   ├── divider-wave.svg            # Dual-sine animated wave divider
│   ├── footer-wave.svg             # Animated closing wave banner
│   ├── hero-banner.svg             # Futuristic SOUL Orbit hero banner
│   ├── neural-core.svg             # Floating SOUL neural dataflow architecture
│   ├── philosophy-orbit.svg        # 4-pillar engineering philosophy diagram
│   ├── profile-hud.svg             # Developer telemetry & focus domain HUD
│   ├── project-matrix.svg          # Animated 10-concept project matrix
│   ├── soul-ecosystem.svg          # Hub-and-spoke SOUL ecosystem architecture
│   ├── soul-terminal.svg           # Animated SOUL.OS terminal boot interface
│   └── telemetry-hud.svg           # Live GitHub star/repo/follower/fork HUD
├── dist/
│   └── github-contribution-grid-snake-dark.svg  # Snake SVG (preview -> live via Actions)
├── docs/
│   ├── ARCHITECTURE.md             # Repository structure and design system
│   ├── CUSTOMIZATION.md            # Guide for themes, projects, and variants
│   └── SETUP_GUIDE.md              # Detailed GitHub Actions & widget setup
├── scripts/
│   ├── generate_3d_contrib.py      # Generates animated 3D isometric commit skyline
│   ├── generate_all.py             # Master orchestrator for all SVG assets
│   ├── generate_decorations.py     # Generates badge ribbon and snake preview
│   ├── generate_dividers.py        # Generates pulse and wave dividers
│   ├── generate_ecosystem.py       # Generates SOUL ecosystem & philosophy SVGs
│   ├── generate_hero.py            # Generates the main hero banner
│   ├── generate_neural_pulse.py    # Generates floating neural dataflow SVG
│   ├── generate_profile_hud.py     # Generates the developer HUD card
│   ├── generate_project_matrix.py  # Generates the 10-project matrix SVG
│   ├── generate_telemetry.py       # Generates live GitHub telemetry HUD SVG
│   ├── generate_terminal.py        # Generates the animated terminal SVG
│   ├── generate_waves.py           # Generates the animated footer wave
│   └── validate_repo.py            # Validates XML, YAML, and relative links
├── CONTRIBUTING.md
├── LICENSE
├── README.md                       # Primary futuristic GitHub profile
├── README_ALT.md                   # Terminal & Architecture edition
├── README_MINIMAL.md               # Minimalist fast-loading edition
└── SETUP.md                        # Quickstart setup guide
```

## Design System

| Token | Hex | Usage |
| :--- | :--- | :--- |
| Deep Space Navy | `#020611` | Primary canvas background |
| Midnight Navy | `#071026` | Card and panel surfaces |
| Electric Blue | `#1E6BFF` | Borders, orbital tracks, accents |
| Cyber Cyan | `#00F0FF` | Active telemetry, highlights, pulses |
| Sky Cyan | `#38BDF8` | Secondary labels and subtitles |
| Ice White | `#F8FAFC` | Primary headings and titles |
