"""Generate the futuristic developer profile HUD SVG."""

from pathlib import Path


PROFILE_HUD_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="SOUL-2013 Developer Identity HUD">
  <defs>
    <linearGradient id="hudBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#040918"/>
      <stop offset="100%" stop-color="#091533"/>
    </linearGradient>
    <linearGradient id="panelBg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0B193A" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#060F24" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="barCyan" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1E6BFF"/>
      <stop offset="100%" stop-color="#00F0FF"/>
    </linearGradient>
    <pattern id="hudGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1E3A8A" stroke-width="0.5" stroke-opacity="0.28"/>
    </pattern>
  </defs>

  <rect x="6" y="6" width="1188" height="328" rx="16" fill="url(#hudBg)" stroke="#1D4ED8" stroke-width="1.5"/>
  <rect x="6" y="6" width="1188" height="328" rx="16" fill="url(#hudGrid)"/>

  <!-- Header Bar -->
  <rect x="24" y="22" width="1152" height="36" rx="8" fill="#08142E" stroke="#1E40AF" stroke-width="1"/>
  <circle cx="44" cy="40" r="5" fill="#00F0FF">
    <animate attributeName="opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="58" y="44.5" fill="#E0F2FE" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" letter-spacing="1">
    IDENTITY_MATRIX // SOUMADIP_BISWAS.PROFILE
  </text>
  <text x="1158" y="44.5" text-anchor="end" fill="#38BDF8" font-family="'JetBrains Mono', monospace" font-size="12">
    HANDLE: @SOUL-2013
  </text>

  <!-- Left Panel: Core Identity -->
  <rect x="24" y="74" width="560" height="240" rx="12" fill="url(#panelBg)" stroke="#1E40AF" stroke-width="1.2"/>
  <text x="46" y="104" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" letter-spacing="1.2">
    [01] DEVELOPER TELEMETRY
  </text>
  <line x1="46" y1="116" x2="562" y2="116" stroke="#1E3A8A" stroke-width="1"/>

  <text x="46" y="146" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="13">NAME</text>
  <text x="180" y="146" fill="#F8FAFC" font-family="'Segoe UI', sans-serif" font-size="15" font-weight="600">Soumadip Biswas</text>

  <text x="46" y="180" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="13">ROLE</text>
  <text x="180" y="180" fill="#38BDF8" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600">Young Developer • Web Creator • Future Tech Innovator</text>

  <text x="46" y="214" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="13">ECOSYSTEM</text>
  <text x="180" y="214" fill="#E2E8F0" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="600">SOUL (Soumadip Orbit Universal Labs)</text>

  <text x="46" y="248" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="13">TAGLINE</text>
  <text x="180" y="248" fill="#7DD3FC" font-family="'JetBrains Mono', monospace" font-size="13" font-style="italic">"Where ideas meet advanced ecosystem."</text>

  <text x="46" y="282" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="13">CHANNEL</text>
  <text x="180" y="282" fill="#E2E8F0" font-family="'Segoe UI', sans-serif" font-size="14">YouTube: soumadip biswas</text>

  <!-- Right Panel: Focus Domains -->
  <rect x="604" y="74" width="572" height="240" rx="12" fill="url(#panelBg)" stroke="#1E40AF" stroke-width="1.2"/>
  <text x="626" y="104" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" letter-spacing="1.2">
    [02] ACTIVE FOCUS DOMAINS
  </text>
  <line x1="626" y1="116" x2="1154" y2="116" stroke="#1E3A8A" stroke-width="1"/>

  <!-- Domain Rows -->
  <g transform="translate(626, 134)">
    <text x="0" y="14" fill="#E2E8F0" font-family="'Segoe UI', sans-serif" font-size="13.5" font-weight="600">Web Development</text>
    <text x="528" y="14" text-anchor="end" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="12">BUILDING</text>
    <rect x="0" y="22" width="528" height="6" rx="3" fill="#0F234A"/>
    <rect x="0" y="22" width="440" height="6" rx="3" fill="url(#barCyan)">
      <animate attributeName="width" values="0;440" dur="1.4s" fill="freeze"/>
    </rect>
  </g>

  <g transform="translate(626, 170)">
    <text x="0" y="14" fill="#E2E8F0" font-family="'Segoe UI', sans-serif" font-size="13.5" font-weight="600">Artificial Intelligence</text>
    <text x="528" y="14" text-anchor="end" fill="#38BDF8" font-family="'JetBrains Mono', monospace" font-size="12">EXPLORING</text>
    <rect x="0" y="22" width="528" height="6" rx="3" fill="#0F234A"/>
    <rect x="0" y="22" width="380" height="6" rx="3" fill="url(#barCyan)">
      <animate attributeName="width" values="0;380" dur="1.6s" fill="freeze"/>
    </rect>
  </g>

  <g transform="translate(626, 206)">
    <text x="0" y="14" fill="#E2E8F0" font-family="'Segoe UI', sans-serif" font-size="13.5" font-weight="600">Programming &amp; Software Dev</text>
    <text x="528" y="14" text-anchor="end" fill="#00F0FF" font-family="'JetBrains Mono', monospace" font-size="12">GROWING</text>
    <rect x="0" y="22" width="528" height="6" rx="3" fill="#0F234A"/>
    <rect x="0" y="22" width="420" height="6" rx="3" fill="url(#barCyan)">
      <animate attributeName="width" values="0;420" dur="1.8s" fill="freeze"/>
    </rect>
  </g>

  <g transform="translate(626, 242)">
    <text x="0" y="14" fill="#E2E8F0" font-family="'Segoe UI', sans-serif" font-size="13.5" font-weight="600">Game Development</text>
    <text x="528" y="14" text-anchor="end" fill="#60A5FA" font-family="'JetBrains Mono', monospace" font-size="12">PROTOTYPING</text>
    <rect x="0" y="22" width="528" height="6" rx="3" fill="#0F234A"/>
    <rect x="0" y="22" width="340" height="6" rx="3" fill="url(#barCyan)">
      <animate attributeName="width" values="0;340" dur="2.0s" fill="freeze"/>
    </rect>
  </g>

  <text x="626" y="298" fill="#64748B" font-family="'JetBrains Mono', monospace" font-size="11.5">
    NOTE: Bars represent active learning &amp; creative focus, not mastery claims.
  </text>
</svg>
"""


def generate_profile_hud(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(PROFILE_HUD_SVG.strip() + "\n", encoding="utf-8")
    return output_path


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "profile-hud.svg"
    generate_profile_hud(out)
    print(f"Generated {out}")
