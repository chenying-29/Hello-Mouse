#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate high-quality Hello Kitty product SVG images
Avoids Unicode print statements for Windows compatibility
"""

import os
import sys

OUTPUT_DIR = r"C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\img"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def make_svg(filename, svg_content):
    """Save SVG content to file"""
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(svg_content)
    print("Saved: " + filename)
    return filepath

# Product 1: Plush Toy
svg1 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg1" cx="50%" cy="40%" r="60%">
      <stop offset="0%" style="stop-color:#FFE4F0"/>
      <stop offset="100%" style="stop-color:#FFB3D1"/>
    </radialGradient>
    <linearGradient id="bow1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#FF1744"/>
      <stop offset="100%" style="stop-color:#C41450"/>
    </linearGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg1)" rx="20"/>
  <circle cx="200" cy="180" r="100" fill="white" stroke="#333" stroke-width="2"/>
  <circle cx="170" cy="160" r="30" fill="white" stroke="#333" stroke-width="2"/>
  <circle cx="230" cy="160" r="30" fill="white" stroke="#333" stroke-width="2"/>
  <circle cx="170" cy="160" r="18" fill="#333"/>
  <circle cx="230" cy="160" r="18" fill="#333"/>
  <ellipse cx="200" cy="200" rx="12" ry="8" fill="#FFB3B3"/>
  <path d="M 155 175 Q 200 210 245 175" stroke="#333" stroke-width="3" fill="none"/>
  <ellipse cx="155" cy="215" rx="35" ry="25" fill="white" stroke="#333" stroke-width="2"/>
  <ellipse cx="245" cy="215" rx="35" ry="25" fill="white" stroke="#333" stroke-width="2"/>
  <path d="M 185 280 L 200 245 L 215 280" fill="url(#bow1)"/>
  <circle cx="200" cy="275" r="10" fill="url(#bow1)"/>
  <text x="200" y="360" text-anchor="middle" font-family="Nunito,sans-serif" font-size="24" font-weight="800" fill="#FF1744">Hello Kitty Plush Toy</text>
  <text x="200" y="385" text-anchor="middle" font-family="Nunito,sans-serif" font-size="16" fill="#666">Premium Soft Material</text>
</svg>'''

make_svg("prod-1.svg", svg1)

# Product 2: Pajama Set
svg2 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg2" cx="50%" cy="40%" r="60%">
      <stop offset="0%" style="stop-color:#E8F5E9"/>
      <stop offset="100%" style="stop-color:#C8E6C9"/>
    </radialGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg2)" rx="20"/>
  <rect x="100" y="80" width="200" height="240" fill="#FFE4F0" stroke="#FF6B9D" stroke-width="3" rx="10"/>
  <circle cx="200" cy="140" r="50" fill="white" stroke="#333" stroke-width="2"/>
  <circle cx="185" cy="130" r="15" fill="#333"/>
  <circle cx="215" cy="130" r="15" fill="#333"/>
  <path d="M 185 150 L 200 145 L 215 150" stroke="#333" stroke-width="2" fill="none"/>
  <path d="M 190 165 Q 200 175 210 165" stroke="#333" stroke-width="2" fill="none"/>
  <path d="M 175 90 L 185 75 L 200 85 L 215 75 L 225 90" fill="#FF1744"/>
  <circle cx="200" cy="70" r="8" fill="#FF1744"/>
  <rect x="120" y="200" width="160" height="100" fill="white" stroke="#FF6B9D" stroke-width="2" rx="5"/>
  <line x1="140" y1="220" x2="260" y2="220" stroke="#FFB3D1" stroke-width="2"/>
  <line x1="140" y1="240" x2="260" y2="240" stroke="#FFB3D1" stroke-width="2"/>
  <line x1="140" y1="260" x2="220" y2="260" stroke="#FFB3D1" stroke-width="2"/>
  <text x="200" y="360" text-anchor="middle" font-family="Nunito,sans-serif" font-size="24" font-weight="800" fill="#FF1744">Kitty Pajama Set</text>
  <text x="200" y="385" text-anchor="middle" font-family="Nunito,sans-serif" font-size="16" fill="#666">Cotton & Comfortable</text>
</svg>'''

make_svg("prod-2.svg", svg2)

# Product 3: Christmas Special
svg3 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg3" cx="50%" cy="40%" r="60%">
      <stop offset="0%" style="stop-color:#E8F5E9"/>
      <stop offset="100%" style="stop-color:#C8E6C9"/>
    </radialGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg3)" rx="20"/>
  <path d="M 200 60 L 260 180 L 140 180 Z" fill="#4CAF50"/>
  <path d="M 200 100 L 245 190 L 155 190 Z" fill="#66BB6A"/>
  <path d="M 200 140 L 235 200 L 165 200 Z" fill="#81C784"/>
  <rect x="190" y="200" width="20" height="30" fill="#8D6E63"/>
  <circle cx="200" cy="90" r="20" fill="#F44336"/>
  <circle cx="200" cy="130" r="20" fill="#FFEB3B"/>
  <circle cx="200" cy="170" r="20" fill="#2196F3"/>
  <circle cx="150" cy="160" r="12" fill="#FF1744"/>
  <circle cx="250" cy="160" r="12" fill="#FFD700"/>
  <circle cx="175" cy="120" r="10" fill="#4CAF50"/>
  <circle cx="225" cy="120" r="10" fill="#FF9800"/>
  <circle cx="200" cy="60" r="8" fill="#FFD700"/>
  <text x="200" y="290" text-anchor="middle" font-family="Nunito,sans-serif" font-size="22" font-weight="800" fill="#D32F2F">Christmas Kitty</text>
  <text x="200" y="320" text-anchor="middle" font-family="Nunito,sans-serif" font-size="16" fill="#333">Limited Edition</text>
  <text x="200" y="350" text-anchor="middle" font-family="Nunito,sans-serif" font-size="14" fill="#666">Holiday Collection 2026</text>
</svg>'''

make_svg("prod-3.svg", svg3)

# Product 4: Rainbow Collection
svg4 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg4" cx="50%" cy="40%" r="60%">
      <stop offset="0%" style="stop-color:#FFF8E1"/>
      <stop offset="100%" style="stop-color:#FFECB3"/>
    </radialGradient>
    <linearGradient id="rainbow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#FF1744"/>
      <stop offset="16%" style="stop-color:#FF9800"/>
      <stop offset="33%" style="stop-color:#FFD700"/>
      <stop offset="50%" style="stop-color:#4CAF50"/>
      <stop offset="66%" style="stop-color:#2196F3"/>
      <stop offset="83%" style="stop-color:#9C27B0"/>
      <stop offset="100%" style="stop-color:#FF1744"/>
    </linearGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg4)" rx="20"/>
  <circle cx="200" cy="180" r="90" fill="white" stroke="#333" stroke-width="3"/>
  <circle cx="175" cy="160" r="25" fill="white" stroke="#333" stroke-width="2"/>
  <circle cx="225" cy="160" r="25" fill="white" stroke="#333" stroke-width="2"/>
  <circle cx="175" cy="160" r="15" fill="#333"/>
  <circle cx="225" cy="160" r="15" fill="#333"/>
  <path d="M 175 180 L 200 175 L 225 180" stroke="#333" stroke-width="2" fill="none"/>
  <ellipse cx="200" cy="195" rx="10" ry="6" fill="#FFB3B3"/>
  <path d="M 185 260 L 200 240 L 215 260" fill="url(#rainbow)"/>
  <circle cx="200" cy="255" r="12" fill="url(#rainbow)"/>
  <rect x="80" y="300" width="240" height="20" fill="url(#rainbow)" rx="10"/>
  <text x="200" y="350" text-anchor="middle" font-family="Nunito,sans-serif" font-size="22" font-weight="800" fill="#FF6B9D">Rainbow Collection</text>
  <text x="200" y="375" text-anchor="middle" font-family="Nunito,sans-serif" font-size="14" fill="#666">6 Colors Available</text>
</svg>'''

make_svg("prod-4.svg", svg4)

# Product 5: Hair Bow
svg5 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg5" cx="50%" cy="40%" r="60%">
      <stop offset="0%" style="stop-color:#FCE4EC"/>
      <stop offset="100%" style="stop-color:#F8BBD0"/>
    </radialGradient>
    <linearGradient id="bow5" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#FF1744"/>
      <stop offset="100%" style="stop-color:#C41450"/>
    </linearGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg5)" rx="20"/>
  <ellipse cx="160" cy="200" rx="60" ry="80" fill="url(#bow5)" transform="rotate(-30 160 200)"/>
  <ellipse cx="240" cy="200" rx="60" ry="80" fill="url(#bow5)" transform="rotate(30 240 200)"/>
  <circle cx="200" cy="200" r="35" fill="url(#bow5)"/>
  <circle cx="200" cy="200" r="20" fill="#FFD700"/>
  <circle cx="200" cy="200" r="12" fill="#FFF9C4"/>
  <ellipse cx="170" cy="140" rx="25" ry="35" fill="url(#bow5)" transform="rotate(-20 170 140)" opacity="0.6"/>
  <ellipse cx="230" cy="140" rx="25" ry="35" fill="url(#bow5)" transform="rotate(20 230 140)" opacity="0.6"/>
  <path d="M 200 235 L 200 320" stroke="#8D6E63" stroke-width="4"/>
  <circle cx="200" cy="330" r="15" fill="#FFD700"/>
  <text x="200" y="370" text-anchor="middle" font-family="Nunito,sans-serif" font-size="24" font-weight="800" fill="#FF1744">Silk Hair Bow</text>
  <text x="200" y="395" text-anchor="middle" font-family="Nunito,sans-serif" font-size="14" fill="#666">Handmade Premium Quality</text>
</svg>'''

make_svg("prod-5.svg", svg5)

# Product 6: Necklace
svg6 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg6" cx="50%" cy="40%" r="60%">
      <stop offset="0%" style="stop-color:#FFF8E1"/>
      <stop offset="100%" style="stop-color:#FFECB3"/>
    </radialGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg6)" rx="20"/>
  <path d="M 100 250 Q 200 150 300 250" stroke="#FFD700" stroke-width="8" fill="none" stroke-linecap="round"/>
  <circle cx="200" cy="180" r="50" fill="white" stroke="#FFD700" stroke-width="4"/>
  <circle cx="185" cy="170" r="12" fill="#333"/>
  <circle cx="215" cy="170" r="12" fill="#333"/>
  <path d="M 190 185 L 200 182 L 210 185" stroke="#333" stroke-width="2" fill="none"/>
  <ellipse cx="200" cy="195" rx="8" ry="5" fill="#FFB3B3"/>
  <path d="M 185 210 Q 200 220 215 210" stroke="#333" stroke-width="2" fill="none"/>
  <circle cx="200" cy="130" r="8" fill="#FFD700"/>
  <circle cx="200" cy="130" r="4" fill="#FFF9C4"/>
  <text x="200" y="310" text-anchor="middle" font-family="Nunito,sans-serif" font-size="24" font-weight="800" fill="#FF6B9D">Gold Necklace</text>
  <text x="200" y="340" text-anchor="middle" font-family="Nunito,sans-serif" font-size="16" fill="#666">18K Gold Plated</text>
  <text x="200" y="365" text-anchor="middle" font-family="Nunito,sans-serif" font-size="14" fill="#999">Adjustable Chain 40-50cm</text>
</svg>'''

make_svg("prod-6.svg", svg6)

print("")
print("Generated Products 1-6")
print("")
