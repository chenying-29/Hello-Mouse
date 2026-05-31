import os
import math

OUT = r'C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\img'
os.makedirs(OUT, exist_ok=True)

# High-quality Hello Kitty product SVG generator
# Each SVG is 400x400px, suitable for e-commerce display

def make_svg(filename, draw_func):
    path = os.path.join(OUT, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(draw_func())
    print(f'  ✓ {filename}')

# ── 1. Classic plush toy ──────────────────────────────────────────────
def svg_classic():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="g1" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#ffeef4"/>
      <stop offset="100%" stop-color="#ffd6e5"/>
    </radialGradient>
  </defs>
  <rect fill="url(#g1)" width="400" height="400" rx="24"/>
  <!-- Stand -->
  <ellipse cx="200" cy="365" rx="80" ry="12" fill="#e8d5f5" opacity="0.5"/>
  <!-- Body -->
  <ellipse cx="200" cy="280" rx="95" ry="75" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <!-- Dress bow -->
  <path d="M175 240 Q200 220 225 240" stroke="#ff6b9d" stroke-width="5" fill="none" stroke-linecap="round"/>
  <circle cx="200" cy="232" r="9" fill="#ff3d7f"/>
  <!-- Left arm -->
  <path d="M112 260 Q80 235 88 210" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
  <!-- Right arm -->
  <path d="M288 260 Q320 235 312 210" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
  <!-- Left leg -->
  <ellipse cx="165" cy="348" rx="32" ry="22" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <!-- Right leg -->
  <ellipse cx="235" cy="348" rx="32" ry="22" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <!-- Head -->
  <ellipse cx="200" cy="175" rx="105" ry="95" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <!-- Left ear -->
  <ellipse cx="115" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="115" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <!-- Right ear -->
  <ellipse cx="285" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="285" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <!-- Left eye -->
  <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="173" cy="162" rx="5" ry="6" fill="white"/>
  <!-- Right eye -->
  <ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="237" cy="162" rx="5" ry="6" fill="white"/>
  <!-- Nose -->
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
  <!-- Mouth -->
  <path d="M186 200 Q200 215 214 200" stroke="#ff6b9d" stroke-width="3" fill="none" stroke-linecap="round"/>
  <!-- Whiskers left -->
  <line x1="55" y1="183" x2="165" y2="188" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
  <line x1="55" y1="198" x2="165" y2="198" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
  <!-- Whiskers right -->
  <line x1="235" y1="188" x2="345" y2="183" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
  <line x1="235" y1="198" x2="345" y2="198" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
  <!-- Big red bow on head -->
  <path d="M230 118 L275 82 L265 118 L275 154 L230 128 Z" fill="#ff3d7f"/>
  <path d="M230 118 L185 82 L195 118 L185 154 L230 128 Z" fill="#ff1744"/>
  <circle cx="230" cy="118" r="14" fill="#ff3d7f" stroke="#ff1744" stroke-width="2"/>
  <!-- Brand text -->
  <text x="200" y="395" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#ccaab8">Hello Kitty Classic Plush 30cm</text>
</svg>'''

# ── 2. Pajama Kitty ──────────────────────────────────────────────────
def svg_pajama():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="g2" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#fff0f7"/>
      <stop offset="100%" stop-color="#ffb3d1"/>
    </radialGradient>
  </defs>
  <rect fill="url(#g2)" width="400" height="400" rx="24"/>
  <ellipse cx="200" cy="370" rx="80" ry="12" fill="#e8d5f5" opacity="0.5"/>
  <!-- Pajama body -->
  <ellipse cx="200" cy="290" rx="100" ry="80" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
  <!-- Stars on pajama -->
  <text x="165" y="285" font-size="28" fill="#ff3d7f" font-family="Arial">★</text>
  <text x="210" y="300" font-size="22" fill="#ff1744">★</text>
  <text x="185" y="270" font-size="18" fill="#ff3d7f">★</text>
  <text x="220" y="275" font-size="15" fill="#ffd700">★</text>
  <!-- Sleep cap -->
  <path d="M125 145 Q200 30 280 135" fill="#ffb3d1" stroke="#ff6b9d" stroke-width="4"/>
  <circle cx="280" cy="135" r="16" fill="white" stroke="#ff6b9d" stroke-width="2"/>
  <text x="60" y="100" font-size="36" fill="#ff6b9d" font-family="Arial" font-weight="bold" opacity="0.6">z</text>
  <text x="90" y="70" font-size="26" fill="#ffb3d1" font-family="Arial" font-weight="bold" opacity="0.5">z</text>
  <!-- Head -->
  <ellipse cx="200" cy="175" rx="105" ry="95" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <!-- Ears -->
  <ellipse cx="115" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="115" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <ellipse cx="285" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="285" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <!-- Sleepy eyes -->
  <path d="M148 165 Q168 148 188 165" stroke="#1a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M212 165 Q232 148 252 165" stroke="#1a1a1a" stroke-width="7" fill="none" stroke-linecap="round"/>
  <!-- Nose -->
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
  <!-- Small bow -->
  <path d="M220 128 L245 110 L238 130 L245 150 L220 138 Z" fill="#ff3d7f"/>
  <path d="M220 128 L195 110 L202 130 L195 150 L220 138 Z" fill="#ff1744"/>
  <circle cx="220" cy="128" r="9" fill="#ff3d7f"/>
  <!-- Arms -->
  <path d="M112 270 Q78 248 84 225" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
  <path d="M288 270 Q322 248 316 225" stroke="#ffb3d1" stroke-width="10" fill="none" stroke-linecap="round"/>
  <text x="200" y="395" text-anchor="middle" font-family="Arial" font-size="14" fill="#ccaab8">Hello Kitty Pajama 45cm</text>
</svg>'''

# ── 3. Christmas Kitty ────────────────────────────────────────────────
def svg_xmas():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="g3" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#ffebee"/>
      <stop offset="100%" stop-color="#ffcdd2"/>
    </radialGradient>
  </defs>
  <rect fill="url(#g3)" width="400" height="400" rx="24"/>
  <!-- Snowflakes -->
  <text x="50" y="50" font-size="20" fill="#bbb" opacity="0.6">❄</text>
  <text x="330" y="80" font-size="16" fill="#bbb" opacity="0.6">❄</text>
  <text x="80" y="340" font-size="18" fill="#bbb" opacity="0.6">❄</text>
  <ellipse cx="200" cy="370" rx="80" ry="12" fill="#c8e6c9" opacity="0.5"/>
  <!-- Santa body -->
  <ellipse cx="200" cy="298" rx="100" ry="78" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
  <!-- White fur trim -->
  <rect x="108" y="290" width="184" height="22" rx="11" fill="white" stroke="#eee" stroke-width="1"/>
  <!-- Belt -->
  <rect x="162" y="305" width="76" height="14" rx="4" fill="#1a1a1a"/>
  <rect x="186" y="302" width="28" height="20" rx="3" fill="#ffd700"/>
  <!-- Santa hat -->
  <path d="M105 155 L200 25 L295 155 Z" fill="#e53935" stroke="#b71c1c" stroke-width="4"/>
  <rect x="100" y="148" width="200" height="22" rx="11" fill="white"/>
  <circle cx="200" cy="38" r="18" fill="white"/>
  <!-- Head -->
  <ellipse cx="200" cy="175" rx="105" ry="95" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <!-- Ears -->
  <ellipse cx="115" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="115" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <ellipse cx="285" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="285" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
  <!-- Eyes -->
  <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="173" cy="162" rx="5" ry="6" fill="white"/>
  <ellipse cx="237" cy="162" rx="5" ry="6" fill="white"/>
  <!-- Nose -->
  <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
  <!-- Gift box -->
  <rect x="145" y="268" width="50" height="40" rx="4" fill="#ffd700" stroke="#ffa000" stroke-width="2"/>
  <rect x="164" y="268" width="12" height="40" fill="#ff3d7f"/>
  <line x1="145" y1="288" x2="195" y2="288" stroke="#ff3d7f" stroke-width="4"/>
  <path d="M170 260 L158 272 L170 264 L182 272 Z" fill="#ff3d7f"/>
  <text x="200" y="395" text-anchor="middle" font-family="Arial" font-size="14" fill="#b71c1c">Hello Kitty Christmas 25cm</text>
</svg>'''

# ── 4. Rainbow Kitty (5-piece set) ────────────────────────────────
def svg_rainbow():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="g4" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#fce4ec"/>
      <stop offset="100%" stop-color="#fff9c4"/>
    </radialGradient>
  </defs>
  <rect fill="url(#g4)" width="400" height="400" rx="24"/>
  <!-- Rainbow arcs -->
  <path d="M20 300 Q120 -40 380 300" stroke="#ff0000" stroke-width="14" fill="none" opacity="0.7"/>
  <path d="M30 300 Q120 -20 370 300" stroke="#ff8800" stroke-width="14" fill="none" opacity="0.7"/>
  <path d="M40 300 Q120 0 360 300" stroke="#ffff00" stroke-width="14" fill="none" opacity="0.7"/>
  <path d="M50 300 Q120 20 350 300" stroke="#00c853" stroke-width="14" fill="none" opacity="0.7"/>
  <path d="M60 300 Q120 40 340 300" stroke="#2979ff" stroke-width="14" fill="none" opacity="0.7"/>
  <path d="M70 300 Q120 60 330 300" stroke="#aa00ff" stroke-width="14" fill="none" opacity="0.7"/>
  <!-- Clouds -->
  <ellipse cx="60" cy="300" rx="36" ry="20" fill="white" opacity="0.9"/>
  <ellipse cx="340" cy="300" rx="36" ry="20" fill="white" opacity="0.9"/>
  <!-- 5 Small Kitties representing the set -->
  <!-- Pink Kitty -->
  <g transform="translate(65,215) scale(0.45)">
    <ellipse cx="200" cy="175" rx="105" ry="95" fill="white" stroke="#ffb3d1" stroke-width="6"/>
    <ellipse cx="115" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="5"/>
    <ellipse cx="115" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
    <ellipse cx="285" cy="88" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="5"/>
    <ellipse cx="285" cy="88" rx="16" ry="20" fill="#ffb3d1"/>
    <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
    <ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
    <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ff6b9d"/>
  </g>
  <!-- Blue Kitty -->
  <g transform="translate(160,215) scale(0.45)">
    <ellipse cx="200" cy="175" rx="105" ry="95" fill="#e3f2fd" stroke="#90caf9" stroke-width="6"/>
    <ellipse cx="115" cy="88" rx="32" ry="38" fill="#e3f2fd" stroke="#90caf9" stroke-width="5"/>
    <ellipse cx="115" cy="88" rx="16" ry="20" fill="#90caf9"/>
    <ellipse cx="285" cy="88" rx="32" ry="38" fill="#e3f2fd" stroke="#90caf9" stroke-width="5"/>
    <ellipse cx="285" cy="88" rx="16" ry="20" fill="#90caf9"/>
    <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
    <ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
    <ellipse cx="200" cy="192" rx="11" ry="8" fill="#64b5f6"/>
  </g>
  <!-- Yellow Kitty -->
  <g transform="translate(255,215) scale(0.45)">
    <ellipse cx="200" cy="175" rx="105" ry="95" fill="#fffde7" stroke="#fff176" stroke-width="6"/>
    <ellipse cx="115" cy="88" rx="32" ry="38" fill="#fffde7" stroke="#fff176" stroke-width="5"/>
    <ellipse cx="115" cy="88" rx="16" ry="20" fill="#fff176"/>
    <ellipse cx="285" cy="88" rx="32" ry="38" fill="#fffde7" stroke="#fff176" stroke-width="5"/>
    <ellipse cx="285" cy="88" rx="16" ry="20" fill="#fff176"/>
    <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
    <ellipse cx="232" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
    <ellipse cx="200" cy="192" rx="11" ry="8" fill="#fdd835"/>
  </g>
  <!-- Purple Kitty -->
  <g transform="translate(110,290) scale(0.35)">
    <ellipse cx="200" cy="175" rx="105" ry="95" fill="#f3e5f5" stroke="#ce93d8" stroke-width="6"/>
    <ellipse cx="285" cy="88" rx="16" ry="20" fill="#ce93d8"/>
    <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
    <ellipse cx="200" cy="192" rx="11" ry="8" fill="#ce93d8"/>
  </g>
  <!-- Green Kitty -->
  <g transform="translate(230,290) scale(0.35)">
    <ellipse cx="200" cy="175" rx="105" ry="95" fill="#e8f5e9" stroke="#81c784" stroke-width="6"/>
    <ellipse cx="285" cy="88" rx="16" ry="20" fill="#81c784"/>
    <ellipse cx="168" cy="168" rx="14" ry="16" fill="#1a1a1a"/>
    <ellipse cx="200" cy="192" rx="11" ry="8" fill="#81c784"/>
  </g>
  <text x="200" y="395" text-anchor="middle" font-family="Arial" font-size="14" fill="#7b0035">Hello Kitty Rainbow 5-Piece Set</text>
</svg>'''

# ── 5. Bow accessory ─────────────────────────────────────────────────
def svg_bow():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="g5" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#fff0f7"/>
      <stop offset="100%" stop-color="#fce4ec"/>
    </radialGradient>
  </defs>
  <rect fill="url(#g5)" width="400" height="400" rx="24"/>
  <!-- Decorative circles -->
  <circle cx="60" cy="60" r="30" fill="#ffb3d1" opacity="0.15"/>
  <circle cx="340" cy="80" r="25" fill="#ff6b9d" opacity="0.12"/>
  <circle cx="320" cy="340" r="35" fill="#ffb3d1" opacity="0.12"/>
  <!-- Headband -->
  <path d="M80 175 Q200 70 320 175" stroke="#ff3d7f" stroke-width="16" fill="none" stroke-linecap="round"/>
  <!-- BIG bow on headband -->
  <path d="M188 155 L120 95 L138 155 L120 215 L188 185 Z" fill="#ff3d7f"/>
  <path d="M188 155 L256 95 L238 155 L256 215 L188 185 Z" fill="#ff1744"/>
  <circle cx="188" cy="155" r="22" fill="#ff3d7f" stroke="#ff1744" stroke-width="3"/>
  <!-- Head -->
  <ellipse cx="200" cy="235" rx="110" ry="100" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <!-- Ears -->
  <ellipse cx="115" cy="148" rx="34" ry="42" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="115" cy="148" rx="17" ry="22" fill="#ffb3d1"/>
  <ellipse cx="285" cy="148" rx="34" ry="42" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="285" cy="148" rx="17" ry="22" fill="#ffb3d1"/>
  <!-- Eyes -->
  <ellipse cx="162" cy="225" rx="15" ry="18" fill="#1a1a1a"/>
  <ellipse cx="238" cy="225" rx="15" ry="18" fill="#1a1a1a"/>
  <ellipse cx="167" cy="218" rx="5.5" ry="7" fill="white"/>
  <ellipse cx="243" cy="218" rx="5.5" ry="7" fill="white"/>
  <!-- Nose -->
  <ellipse cx="200" cy="250" rx="12" ry="9" fill="#ff6b9d"/>
  <!-- Blush cheeks -->
  <ellipse cx="138" cy="248" rx="24" ry="16" fill="#ffb3d1" opacity="0.45"/>
  <ellipse cx="262" cy="248" rx="24" ry="16" fill="#ffb3d1" opacity="0.45"/>
  <!-- Whiskers -->
  <line x1="58" y1="238" x2="148" y2="243" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
  <line x1="58" y1="255" x2="148" y2="255" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
  <line x1="252" y1="243" x2="342" y2="238" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
  <line x1="252" y1="255" x2="342" y2="255" stroke="#e8b8c8" stroke-width="3" stroke-linecap="round"/>
  <!-- Sparkles -->
  <text x="30" y="130" font-size="32" fill="#ffd700" opacity="0.7">✦</text>
  <text x="350" y="125" font-size="26" fill="#ff6b9d" opacity="0.6">✦</text>
  <text x="355" y="320" font-size="22" fill="#ffd700" opacity="0.5">✦</text>
  <text x="40" y="350" font-size="20" fill="#ff6b9d" opacity="0.5">✦</text>
  <text x="200" y="395" text-anchor="middle" font-family="Arial" font-size="14" fill="#7b0035">Hello Kitty Bow Headband</text>
</svg>'''

# ── 6. Necklace ──────────────────────────────────────────────────────
def svg_necklace():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="g6" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#f3e5f5"/>
      <stop offset="100%" stop-color="#e8d5f5"/>
    </radialGradient>
  </defs>
  <rect fill="url(#g6)" width="400" height="400" rx="24"/>
  <!-- Pearl necklace strand -->
  <path d="M120 298 Q200 268 280 298" stroke="#e8d5f5" stroke-width="3" fill="none"/>
  <!-- Pearls -->
  <circle cx="128" cy="296" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
  <circle cx="152" cy="286" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
  <circle cx="176" cy="280" r="11" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
  <!-- Center Kitty pendant -->
  <circle cx="200" cy="278" r="18" fill="#ff6b9d" stroke="#ff3d7f" stroke-width="2"/>
  <ellipse cx="194" cy="275" rx="3" ry="3.5" fill="white"/>
  <ellipse cx="206" cy="275" rx="3" ry="3.5" fill="white"/>
  <ellipse cx="200" cy="280" rx="3" ry="2" fill="white"/>
  <circle cx="152" cy="286" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
  <circle cx="176" cy="280" r="11" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
  <circle cx="224" cy="280" r="11" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
  <circle cx="248" cy="286" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
  <circle cx="272" cy="296" r="10" fill="white" stroke="#e8d5f5" stroke-width="1.5"/>
  <!-- Head -->
  <ellipse cx="200" cy="195" rx="105" ry="95" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <!-- Ears -->
  <ellipse cx="115" cy="108" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="115" cy="108" rx="16" ry="20" fill="#ffb3d1"/>
  <ellipse cx="285" cy="108" rx="32" ry="38" fill="white" stroke="#ffb3d1" stroke-width="4"/>
  <ellipse cx="285" cy="108" rx="16" ry="20" fill="#ffb3d1"/>
  <!-- Eyes -->
  <ellipse cx="168" cy="188" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="232" cy="188" rx="14" ry="16" fill="#1a1a1a"/>
  <ellipse cx="173" cy="182" rx="5" ry="6" fill="white"/>
  <ellipse cx="237" cy="182" rx="5" ry="6" fill="white"/>
  <!-- Nose -->
  <ellipse cx="200" cy="210" rx="11" ry="8" fill="#ff6b9d"/>
  <!-- Cheeks -->
  <ellipse cx="138" cy="208" rx="24" ry="16" fill="#ffb3d1" opacity="0.4"/>
  <ellipse cx="262" cy="208" rx="24" ry="16" fill="#ffb3d1" opacity="0.4"/>
  <!-- Lavender bow -->
  <path d="M220 128 L262 100 L252 130 L262 160 L220 142 Z" fill="#e8d5f5" stroke="#ce93d8" stroke-width="2"/>
  <path d="M220 128 L178 100 L188 130 L178 160 L220 142 Z" fill="#c8a8e0" stroke="#ce93d8" stroke-width="2"/>
  <circle cx="220" cy="128" r="12" fill="#e8d5f5" stroke="#ce93d8" stroke-width="2"/>
  <!-- Chain connecting to pendant -->
  <line x1="200" y1="278" x2="200" y2="260" stroke="#d4a8d8" stroke-width="2"/>
  <text x="200" y="395" text-anchor="middle" font-family="Arial" font-size="14" fill="#7b0035">Hello Kitty Pearl Necklace</text>
</svg>'''

# ── 7. Bracelet set ─────────────────────────────────────────────────
def svg_bracelet():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="g7" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#e8d5f5"/>
      <stop offset="100%" stop-color="#fce4ec"/>
    </radialGradient>
  </defs>
  <rect fill="url(#g7)" width="400" height="400" rx="24"/>
  <!-- 3 Bracelets -->
  <!-- Bracelet 1 - Pink -->
  <circle cx="200" cy="155" r="68" fill="none" stroke="#ffb3d1" stroke-width="18" stroke-linecap="round"/>
  <circle cx="200" cy="155" r="68" fill="none" stroke="#ff6b9d" stroke-width="6" stroke-dasharray="8 18" opacity="0.5"/>
  <!-- Kitty charm 1 -->
  <circle cx="268" cy="155" r="16" fill="#ff6b9d"/>
  <ellipse cx="263" cy="152" rx="2.5" ry="3" fill="white"/>
  <ellipse cx="272" cy="152" rx="2.5" ry="3" fill="white"/>
  <ellipse cx="268" cy="156" rx="2.5" ry="1.8" fill="white"/>
  <!-- Bracelet 2 - Purple -->
  <circle cx="200" cy="270" r="68" fill="none" stroke="#e8d5f5" stroke-width="18" stroke-linecap="round"/>
  <circle cx="200" cy="270" r="68" fill="none" stroke="#ce93d8" stroke-width="6" stroke-dasharray="8 18" opacity="0.5"/>
  <!-- Kitty charm 2 -->
  <circle cx="268" cy="270" r="16" fill="#ce93d8"/>
  <ellipse cx="263" cy="267" rx="2.5" ry="3" fill="white"/>
  <ellipse cx="272" cy="267" rx="2.5" ry="3" fill="white"/>
  <!-- Bracelet 3 - Blue -->
  <circle cx="200" cy="385" r="68" fill="none" stroke="#b8e8ff" stroke-width="18" stroke-linecap="round"/>
  <circle cx="200" cy="20" r="68" fill="none" stroke="#64b5f6" stroke-width="6" stroke-dasharray="8 18" opacity="0.5" transform="rotate(180 200 20)"/>
  <!-- Kitty charm 3 (top) -->
  <circle cx="268" cy="20" r="16" fill="#64b5f6"/>
  <ellipse cx="263" cy="17" rx="2.5" ry="3" fill="white"/>
  <ellipse cx="272" cy="17" rx="2.5" ry="3" fill="white"/>
  <!-- Sparkles -->
  <text x="40" y="60" font-size="22" fill="#ffd700" opacity="0.6">✦</text>
  <text x="340" y="60" font-size="18" fill="#ff6b9d" opacity="0.5">✦</text>
  <text x="200" y="395" text-anchor="middle" font-family="Arial" font-size="14" fill="#7b0035">Hello Kitty Bracelet 3-Pack</text>
</svg>'''

print('Generating product SVG images...')
make_svg('classic.jpg.svg', svg_classic)
make_svg('pajama.jpg.svg', svg_pajama)
make_svg('xmas.jpg.svg', svg_xmas)
make_svg('rainbow.jpg.svg', svg_rainbow)
make_svg('bow.jpg.svg', svg_bow)
make_svg('necklace.jpg.svg', svg_necklace)
make_svg('bracelet.jpg.svg', svg_bracelet)
print(f'\nDone! Images saved to: {OUT}')
