"""Turn the downloaded study-guide HTML into a PWA-ready index.html and create the PNG icons.

Usage:  python3 make_pwa.py citadel_prep_v4.html
Needs only the Python standard library.
"""
import math
import pathlib
import re
import struct
import sys
import zlib

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'citadel_prep_v4.html')
html = src.read_text(encoding='utf-8')

# 1) clean the name
html = html.replace(' \u00b7 Prep v4', '')
html = re.sub(r'<title>.*?</title>', '<title>Citadel Sector Data Analyst</title>', html, count=1, flags=re.S)

# 2) PWA hooks
head = ('<link rel="manifest" href="manifest.webmanifest">'
        '<meta name="theme-color" content="#0f1218">'
        '<meta name="mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-title" content="Citadel">'
        '<link rel="apple-touch-icon" href="icon-192.png">'
        '<link rel="icon" href="icon.svg" type="image/svg+xml">')
if 'rel="manifest"' not in html:
    html = html.replace('</head>', head + '</head>', 1)
if 'pwa.js' not in html:
    html = html.replace('</body>', '<script src="pwa.js"></script></body>', 1)
pathlib.Path('index.html').write_text(html, encoding='utf-8')


# 3) PNG icons (amber "C" on a dark background), no external libraries
def make_png(size, path):
    bg, fg = (15, 18, 24), (245, 185, 66)
    c = size / 2
    outer, inner = size * 0.32, size * 0.22
    rows = bytearray()
    for y in range(size):
        rows.append(0)
        for x in range(size):
            dx, dy = x + 0.5 - c, y + 0.5 - c
            d = math.hypot(dx, dy)
            angle = abs(math.degrees(math.atan2(dy, dx)))
            rows.extend(fg if (inner <= d <= outer and angle > 40) else bg)

    def chunk(tag, data):
        body = tag + data
        return struct.pack('>I', len(data)) + body + struct.pack('>I', zlib.crc32(body) & 0xFFFFFFFF)

    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(bytes(rows), 9))
           + chunk(b'IEND', b''))
    pathlib.Path(path).write_bytes(png)


make_png(192, 'icon-192.png')
make_png(512, 'icon-512.png')
print('Done: index.html, icon-192.png, icon-512.png')
