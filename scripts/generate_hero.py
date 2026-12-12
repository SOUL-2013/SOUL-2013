"""Generate the max-level animated futuristic SOUL hero banner SVG."""

from pathlib import Path


HERO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 380" width="1200" height="380" role="img" aria-label="Soumadip Biswas - SOUL-2013 Hero Banner">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020611"/>
      <stop offset="50%" stop-color="#061028"/>
      <stop offset="100%" stop-color="#0B1B40"/>
    </linearGradient>
    <radialGradient id="coreGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#00F0FF" stop-opacity="0.5"/>
      <stop offset="45%" stop-color="#1E6BFF" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#020611" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cyanBlue" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00F0FF"/>
      <stop offset="50%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#1E6BFF"/>
    </linearGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00F0FF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00F0FF" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#00F0FF" stop-opacity="0"/>
    </linearGradient>
    <pattern id="techGrid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#1E3A8A" stroke-width="0.6" stroke-opacity="0.35"/>
      <circle cx="36" cy="36" r="1" fill="#00F0FF" fill-opacity="0.35"/>
    </pattern>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="frameClip">
      <rect x="8" y="8" width="1184" height="364" rx="18"/>
    </clipPath>
  </defs>

  <!-- Base Frame -->
  <rect x="8" y="8" width="1184" height="364" rx="18" fill="url(#bgGrad)" stroke="#1D4ED8" stroke-width="1.6"/>

  <g clip-path="url(#frameClip)">
    <!-- Background Grid & Glows -->
    <rect x="8" y="8" width="1184" height="364" fill="url(#techGrid)"/>
    <circle cx="960" cy="190" r="260" fill="url(#coreGlow)"/>
    <circle cx="200" cy="190" r="200" fill="url(#coreGlow)" opacity="0.45"/>

    <!-- Floating Cyber Particles -->
    <g fill="#00F0FF">
      <circle cx="140" cy="320" r="1.8" opacity="0.6">
        <animate attributeName="cy" values="350;30;350" dur="14s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.2;0.85;0.2" dur="5s" repeatCount="indefinite"/>
      </circle>
      <circle cx="380" cy="80" r="1.5" opacity="0.5">
        <animate attributeName="cy" values="40;350;40" dur="17s" repeatCount="indefinite"/>
      </circle>
      <circle cx="620" cy="280" r="2" opacity="0.7">
        <animate attributeName="cy" values="360;20;360" dur="12s" repeatCount="indefinite"/>
      </circle>
      <circle cx="760" cy="120" r="1.6" opacity="0.5">
        <animate attributeName="cy" values="20;360;20" dur="15s" repeatCount="indefinite"/>
      </circle>
      <circle cx="1110" cy="240" r="2" opacity="0.6">
        <animate attributeName="cy" values="350;40;350" dur="11s" repeatCount="indefinite"/>
      </circle>
    </g>

    <!-- Animated Scanning Laser Beams -->
    <rect x="-260" y="16" width="260" height="2.5" fill="url(#scanGrad)">
      <animate attributeName="x" values="-260;1240" dur="4.5s" repeatCount="indefinite"/>
    </rect>
    <rect x="1240" y="361" width="260" height="2.5" fill="url(#scanGrad)">
      <animate attributeName="x" values="1240;-260" dur="5.2s" repeatCount="indefinite"/>
    </rect>

    <!-- HUD Corner Brackets -->
    <path d="M 28 54 L 28 28 L 54 28" fill="none" stroke="#00F0FF" stroke-width="2.2"/>
    <path d="M 1146 28 L 1172 28 L 1172 54" fill="none" stroke="#00F0FF" stroke-width="2.2"/>
    <path d="M 28 326 L 28 352 L 54 352" fill="none" stroke="#00F0FF" stroke-width="2.2"/>
    <path d="M 1146 352 L 1172 352 L 1172 326" fill="none" stroke="#00F0FF" stroke-width="2.2"/>

    <!-- Right-side Animated SOUL Orbital Core -->
    <g transform="translate(960, 190)">
      <!-- Outer Dashed Orbit -->
      <circle r="132" fill="none" stroke="#1E6BFF" stroke-width="1.3" stroke-dasharray="10 6" opacity="0.75">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="26s" repeatCount="indefinite"/>
      </circle>
      <!-- Radar Sweep Arc -->
      <path d="M 0 -116 A 116 116 0 0 1 100 -58" fill="none" stroke="#00F0FF" stroke-width="2.5" stroke-linecap="round" opacity="0.85" filter="url(#glow)">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/>
      </path>
      <!-- Middle Counter-Rotating Orbit -->
      <circle r="94" fill="none" stroke="#00F0FF" stroke-width="1.5" stroke-dasharray="28 12 6 12" opacity="0.85">
        <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="16s" repeatCount="indefinite"/>
      </circle>
      <!-- Inner Ring -->
      <circle r="62" fill="none" stroke="#38BDF8" stroke-width="1.2" stroke-dasharray="4 4" opacity="0.65">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="12s" repeatCount="indefinite"/>
      </circle>

      <!-- Orbiting Satellites -->
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="10s" repeatCount="indefinite"/>
        <circle cx="132" cy="0" r="5" fill="#00F0FF" filter="url(#glow)"/>
        <circle cx="-132" cy="0" r="3.5" fill="#38BDF8"/>
      </g>
      <g>
        <animateTransform attributeName="transform" type="rotate" from="90" to="-270" dur="7.5s" repeatCount="indefinite"/>
        <circle cx="94" cy="0" r="4.5" fill="#60A5FA" filter="url(#glow)"/>
      </g>

      <!-- Core Emblem -->
      <polygon points="0,-38 33,-19 33,19 0,38 -33,19 -33,-19" fill="#06132C" stroke="#00F0FF" stroke-width="2.2" filter="url(#glow)"/>
      <circle r="15" fill="#00F0FF" opacity="0.22">
        <animate attributeName="r" values="12;24;12" dur="2.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.4;0.08;0.4" dur="2.8s" repeatCount="indefinite"/>
      </circle>
      <text x="0" y="5" text-anchor="middle" fill="#E0F2FE" font-family="'JetBrains Mono', 'Fira Code', monospace" font-size="14" font-weight="800" letter-spacing="2.2">SOUL</text>
    </g>

    <!-- Status Pill -->
    <g transform="translate(64, 56)">
      <rect x="0" y="0" width="286" height="30" rx="15" fill="#0B1938" stroke="#00F0FF" stroke-opacity="0.6" stroke-width="1.1"/>
      <circle cx="18" cy="15" r="4.5" fill="#00F0FF" filter="url(#glow)">
        <animate attributeName="opacity" values="1;0.25;1" dur="1.5s" repeatCount="indefinite"/>
      </circle>
      <text x="32" y="19.5" fill="#7DD3FC" font-family="'JetBrains Mono', 'Fira Code', monospace" font-size="11.5" font-weight="600" letter-spacing="1.2">ORBIT_LINK ACTIVE // SOUL-2013</text>
    </g>

    <!-- Main Identity Title -->
    <text x="64" y="150" fill="#F8FAFC" font-family="'Segoe UI', 'Inter', system-ui, sans-serif" font-size="50" font-weight="800" letter-spacing="1">
      Soumadip Biswas
    </text>

    <!-- Gradient Accent Line with Moving Pulse -->
    <rect x="64" y="168" width="410" height="3.5" rx="1.75" fill="url(#cyanBlue)"/>
    <rect x="64" y="168" width="70" height="3.5" rx="1.75" fill="#FFFFFF" opacity="0.7">
      <animate attributeName="x" values="64;404;64" dur="3.8s" repeatCount="indefinite"/>
    </rect>

    <!-- Role Subtitle -->
    <text x="64" y="206" fill="#38BDF8" font-family="'JetBrains Mono', 'Fira Code', monospace" font-size="17" font-weight="600" letter-spacing="0.8">
      Young Developer  |  Web Creator  |  Future Tech Innovator
    </text>

    <!-- Ecosystem Identity -->
    <text x="64" y="252" fill="#CBD5E1" font-family="'Segoe UI', 'Inter', system-ui, sans-serif" font-size="17.5" font-weight="500">
      <tspan fill="#00F0FF" font-weight="700">SOUL</tspan> — Soumadip Orbit Universal Labs
    </text>
    <text x="64" y="280" fill="#94A3B8" font-family="'JetBrains Mono', 'Fira Code', monospace" font-size="14" font-style="italic">
      "Where ideas meet advanced ecosystem."
    </text>

    <!-- Bottom Telemetry Chips -->
    <g transform="translate(64, 314)">
      <rect x="0" y="0" width="122" height="26" rx="6" fill="#0D1F45" stroke="#1E6BFF" stroke-width="1"/>
      <text x="61" y="17" text-anchor="middle" fill="#93C5FD" font-family="'JetBrains Mono', monospace" font-size="11">WEB DEV</text>

      <rect x="132" y="0" width="110" height="26" rx="6" fill="#0D1F45" stroke="#1E6BFF" stroke-width="1"/>
      <text x="187" y="17" text-anchor="middle" fill="#93C5FD" font-family="'JetBrains Mono', monospace" font-size="11">AI &amp; ML</text>

      <rect x="252" y="0" width="136" height="26" rx="6" fill="#0D1F45" stroke="#1E6BFF" stroke-width="1"/>
      <text x="320" y="17" text-anchor="middle" fill="#93C5FD" font-family="'JetBrains Mono', monospace" font-size="11">SOFTWARE DEV</text>

      <rect x="398" y="0" width="124" height="26" rx="6" fill="#0D1F45" stroke="#1E6BFF" stroke-width="1"/>
      <text x="460" y="17" text-anchor="middle" fill="#93C5FD" font-family="'JetBrains Mono', monospace" font-size="11">GAME DEV</text>
    </g>
  </g>
</svg>
"""


def generate_hero(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(HERO_SVG.strip() + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "hero-banner.svg"
    generate_hero(out)
    print(f"Generated {out}")
