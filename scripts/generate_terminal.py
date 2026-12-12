"""Generate the animated SOUL.OS Terminal Interface SVG."""

from pathlib import Path


TERMINAL_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" width="1200" height="280" role="img" aria-label="SOUL.OS Animated Terminal Interface">
  <defs>
    <linearGradient id="termBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#030712"/>
      <stop offset="100%" stop-color="#07122B"/>
    </linearGradient>
    <linearGradient id="headerBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0B1938"/>
      <stop offset="100%" stop-color="#102552"/>
    </linearGradient>
  </defs>

  <rect x="6" y="6" width="1188" height="268" rx="14" fill="url(#termBg)" stroke="#1E40AF" stroke-width="1.5"/>

  <!-- Terminal Window Header -->
  <path d="M 6 20 Q 6 6 20 6 L 1180 6 Q 1194 6 1194 20 L 1194 44 L 6 44 Z" fill="url(#headerBar)"/>
  <line x1="6" y1="44" x2="1194" y2="44" stroke="#1E40AF" stroke-width="1"/>

  <circle cx="30" cy="25" r="5.5" fill="#EF4444"/>
  <circle cx="50" cy="25" r="5.5" fill="#F59E0B"/>
  <circle cx="70" cy="25" r="5.5" fill="#10B981"/>
  <text x="600" y="29" text-anchor="middle" fill="#93C5FD" font-family="'JetBrains Mono', monospace" font-size="12.5" font-weight="600">
    soul-os@SOUL-2013:~ /ecosystem/init
  </text>

  <!-- Terminal Lines -->
  <text x="30" y="78" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="14" font-weight="700">
    $ ./soul-cli --boot --profile SOUL-2013
  </text>

  <text x="30" y="108" fill="#38BDF8" font-family="'JetBrains Mono', monospace" font-size="13.5">
    [OK] Identity Loaded     : Soumadip Biswas (Young Developer | Web Creator | Future Tech Innovator)
    <animate attributeName="opacity" values="0.35;1;0.35" dur="4s" repeatCount="indefinite"/>
  </text>

  <text x="30" y="136" fill="#60A5FA" font-family="'JetBrains Mono', monospace" font-size="13.5">
    [OK] Ecosystem Mounted   : SOUL — Soumadip Orbit Universal Labs ("Where ideas meet advanced ecosystem.")
    <animate attributeName="opacity" values="0.45;1;0.45" dur="4.5s" repeatCount="indefinite"/>
  </text>

  <text x="30" y="164" fill="#CBD5E1" font-family="'JetBrains Mono', monospace" font-size="13.5">
    [OK] Active Domains      : Web Dev  •  Artificial Intelligence  •  Programming  •  Software  •  Game Dev
  </text>

  <text x="30" y="192" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="13.5">
    [OK] Concept Modules     : 10 SOUL Orbit initiatives queued (AI, Search, ID, Learn, Music, Verse, Guard, XERQON, Openworld, FARM)
  </text>

  <text x="30" y="228" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="14" font-weight="700">
    $ status --ready
  </text>

  <!-- Blinking Cursor -->
  <rect x="172" y="214" width="10" height="17" fill="#00F0FF">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>

  <!-- Right-side Animated Signal Bars -->
  <g transform="translate(1070, 210)">
    <rect x="0" y="12" width="6" height="12" rx="2" fill="#1E6BFF">
      <animate attributeName="height" values="8;20;8" dur="1.2s" repeatCount="indefinite"/>
      <animate attributeName="y" values="16;4;16" dur="1.2s" repeatCount="indefinite"/>
    </rect>
    <rect x="12" y="6" width="6" height="18" rx="2" fill="#38BDF8">
      <animate attributeName="height" values="18;8;18" dur="1.5s" repeatCount="indefinite"/>
      <animate attributeName="y" values="6;16;6" dur="1.5s" repeatCount="indefinite"/>
    </rect>
    <rect x="24" y="2" width="6" height="22" rx="2" fill="#00F0FF">
      <animate attributeName="height" values="10;24;10" dur="1.1s" repeatCount="indefinite"/>
      <animate attributeName="y" values="14;0;14" dur="1.1s" repeatCount="indefinite"/>
    </rect>
    <rect x="36" y="8" width="6" height="16" rx="2" fill="#38BDF8">
      <animate attributeName="height" values="16;6;16" dur="1.4s" repeatCount="indefinite"/>
      <animate attributeName="y" values="8;18;8" dur="1.4s" repeatCount="indefinite"/>
    </rect>
    <text x="52" y="20" fill="#7DD3FC" font-family="'JetBrains Mono', monospace" font-size="11">LIVE</text>
  </g>
</svg>
"""


def generate_terminal(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TERMINAL_SVG.strip() + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "soul-terminal.svg"
    generate_terminal(out)
    print(f"Generated {out}")
