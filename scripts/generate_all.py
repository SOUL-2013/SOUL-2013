"""Master script to generate all custom SVG assets for the SOUL-2013 profile."""

import os
from pathlib import Path
import xml.etree.ElementTree as ET

from generate_hero import generate_hero
from generate_profile_hud import generate_profile_hud
from generate_dividers import generate_dividers
from generate_waves import generate_footer_wave
from generate_ecosystem import generate_ecosystem_assets
from generate_decorations import generate_decorations
from generate_terminal import generate_terminal
from generate_project_matrix import generate_project_matrix
from generate_telemetry import generate_telemetry
from generate_3d_contrib import generate_3d_contrib
from generate_neural_pulse import generate_neural_core


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"
    fetch_live = os.environ.get("FETCH_LIVE_STATS", "0") == "1"

    generated: list[Path] = []
    generated.append(generate_hero(assets_dir / "hero-banner.svg"))
    generated.append(generate_profile_hud(assets_dir / "profile-hud.svg"))
    generated.extend(generate_dividers(assets_dir))
    generated.append(generate_footer_wave(assets_dir / "footer-wave.svg"))
    generated.extend(generate_ecosystem_assets(assets_dir))
    generated.extend(generate_decorations(repo_root))
    generated.append(generate_terminal(assets_dir / "soul-terminal.svg"))
    generated.append(generate_project_matrix(assets_dir / "project-matrix.svg"))
    generated.append(generate_telemetry(assets_dir / "telemetry-hud.svg", fetch_live=fetch_live))
    generated.append(generate_3d_contrib(assets_dir / "contrib-3d-skyline.svg"))
    generated.append(generate_neural_core(assets_dir / "neural-core.svg"))

    for svg_path in generated:
        ET.parse(svg_path)
        print(f"[OK] Validated XML: {svg_path.relative_to(repo_root)}")

    print(f"Successfully generated and validated {len(generated)} SVG assets.")


if __name__ == "__main__":
    main()
