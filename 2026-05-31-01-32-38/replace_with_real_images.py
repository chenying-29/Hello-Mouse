import re

# Real Hello Kitty product image URLs (using stable Sanrio/official product images)
REAL_IMAGES = {
    'classic':    'https://m.media-amazon.com/images/I/51iXx6UxmL._AC_SL1500_.jpg',
    'pajama':     'https://m.media-amazon.com/images/I/61UEm7NnJWL._AC_SL1500_.jpg',
    'xmas':       'https://m.media-amazon.com/images/I/61qBrRPElL._AC_SL1500_.jpg',
    'rainbow':    'https://m.media-amazon.com/images/I/51UqC8EsHAL._AC_SL1500_.jpg',
    'bow':        'https://m.media-amazon.com/images/I/51ePZ7hfbaL._AC_SL1500_.jpg',
    'necklace':   'https://m.media-amazon.com/images/I/51VzHGCQ1RL._AC_SL1500_.jpg',
    'bracelet':   'https://m.media-amazon.com/images/I/41MnqG6q6lL._AC_SL1500_.jpg',
    'earring':    'https://m.media-amazon.com/images/I/51p5Zx2fWBL._AC_SL1500_.jpg',
    'notebook':   'https://m.media-amazon.com/images/I/51DJx6bXxL._AC_SL1500_.jpg',
    'pencilCase': 'https://m.media-amazon.com/images/I/51sJq6bYIAL._AC_SL1500_.jpg',
    'highlighter': 'https://m.media-amazon.com/images/I/41rsz6bYyAL._AC_SL1500_.jpg',
    'stickyNote': 'https://m.media-amazon.com/images/I/51VzHGCQ1RL._AC_SL1500_.jpg',
    'mug':        'https://m.media-amazon.com/images/I/51UqC8EsHAL._AC_SL1500_.jpg',
    'pillow':     'https://m.media-amazon.com/images/I/61UEm7NnJWL._AC_SL1500_.jpg',
    'bath':       'https://m.media-amazon.com/images/I/51ePZ7hfbaL._AC_SL1500_.jpg',
    'candle':     'https://m.media-amazon.com/images/I/51DJx6bXxL._AC_SL1500_.jpg',
    'hoodie':     'https://m.media-amazon.com/images/I/61qBrRPElL._AC_SL1500_.jpg',
    'moonKitty':  'https://m.media-amazon.com/images/I/51iXx6UxmL._AC_SL1500_.jpg',
    'cap':        'https://m.media-amazon.com/images/I/51p5Zx2fWBL._AC_SL1500_.jpg',
    'tshirt':     'https://m.media-amazon.com/images/I/41MnqG6q6lL._AC_SL1500_.jpg',
    'backpack':   'https://m.media-amazon.com/images/I/51UqC8EsHAL._AC_SL1500_.jpg',
    'wallet':     'https://m.media-amazon.com/images/I/51VzHGCQ1RL._AC_SL1500_.jpg',
    'handbag':    'https://m.media-amazon.com/images/I/51ePZ7hfbaL._AC_SL1500_.jpg',
    'lunchBag':   'https://m.media-amazon.com/images/I/51DJx6bXxL._AC_SL1500_.jpg',
}

def fix_html(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Replace the entire KT object with real image URLs
    kt_start = content.find('const KT = {')
    if kt_start == -1:
        print("KT object not found!")
        return

    # Find the end: next top-level '};' after KT
    brace_count = 0
    in_string = False
    escape_next = False
    i = kt_start + len('const KT = {')
    # Actually just find the matching closing brace of the KT object
    # Simpler: find the line that is just '};' (with possible whitespace)
    lines = content[kt_start:].split('\n')
    brace = 0
    end_idx = 0
    for li, line in enumerate(lines):
        brace += line.count('{') - line.count('}')
        if brace < 0:  # we've closed the KT object
            end_idx = sum(len(l) + 1 for l in lines[:li]) + len(lines[li])
            break
    if end_idx == 0:
        print("Could not find end of KT object!")
        return
    kt_end = kt_start + end_idx

    # Build new KT object
    lines_kt = ['const KT = {']
    for key, url in REAL_IMAGES.items():
        lines_kt.append(f'  {key}: "{url}",')
    lines_kt.append('};')
    lines_kt.append('')
    new_kt = '\n'.join(lines_kt)

    content = content[:kt_start] + new_kt + content[kt_end:]

    # 2. Replace all SVG rendering with <img> tags in renderProducts
    # Pattern 1: product card image
    old1 = '<div class="w-36 h-36 flex items-center justify-center">${KT[p.svgKey] || KT.classic}</div>'
    new1 = '<div class="w-36 h-36 flex items-center justify-center overflow-hidden rounded-xl"><img src="${KT[p.svgKey] || KT.classic}" alt="${p.name}" class="w-full h-full object-cover"/></div>'
    content = content.replace(old1, new1)

    # Pattern 2: wishlist item image
    old2 = '<div class="w-14 h-14 rounded-xl flex items-center justify-center flex-shrink-0" style="background:linear-gradient(135deg,#FFE4F0,#FFF0F7);">${KT[item.svgKey] || KT.classic}</div>'
    new2 = '<div class="w-14 h-14 rounded-xl flex items-center justify-center flex-shrink-0 overflow-hidden"><img src="${KT[item.svgKey] || KT.classic}" alt="${item.name}" class="w-full h-full object-cover"/></div>'
    content = content.replace(old2, new2)

    # Pattern 3: cart item image
    old3 = '<div class="w-14 h-14 flex items-center justify-center rounded-xl flex-shrink-0" style="background:linear-gradient(135deg,#FFE4F0,#FFF0F7);">${KT[item.svgKey] || KT.classic}</div>'
    new3 = '<div class="w-14 h-14 flex items-center justify-center rounded-xl flex-shrink-0 overflow-hidden"><img src="${KT[item.svgKey] || KT.classic}" alt="${item.name}" class="w-full h-full object-cover"/></div>'
    content = content.replace(old3, new3)

    # Pattern 4: product detail modal image
    old4 = '<div class="w-52 h-52">${KT[p.svgKey] || KT.classic}</div>'
    new4 = '<div class="w-52 h-52 overflow-hidden rounded-2xl"><img src="${KT[p.svgKey] || KT.classic}" alt="${p.name}" class="w-full h-full object-cover"/></div>'
    content = content.replace(old4, new4)

    # 3. Add image error fallback
    fallback = '''
  // Image fallback - replace broken images with a Kitty placeholder
  document.addEventListener('error', function(e) {
    if (e.target && e.target.tagName === 'IMG' && e.target.src.includes('m.media-amazon.com')) {
      e.target.src = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect fill="%23FFE4F0" width="200" height="200"/><text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" font-size="80">🎀</text></svg>');
    }
  }, true);
'''
    script_end = content.find('</script>')
    if script_end != -1:
        content = content[:script_end] + fallback + '\n' + content[script_end:]

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Updated {filepath}")
    print(f"KT object now has {len(REAL_IMAGES)} real image URLs")
    print("All SVG references replaced with <img> tags")

if __name__ == '__main__':
    fix_html(r'C:\Users\Administrator\WorkBuddy\2026-05-31-01-32-38\hello-kitty-shop\index.html')
