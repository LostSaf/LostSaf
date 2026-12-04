"""Draws the pixel art SVGs for the profile README.

Run:  python tools/build_svgs.py   (writes into assets/)
Everything is plain SVG + CSS animation, so GitHub renders it as an <img>.
House rule, same as the portfolio: no em dashes anywhere.
"""
import math
import os
import random

OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')
os.makedirs(OUT, exist_ok=True)

# palette lifted from lostsaf.github.io
INK = '#1b1a22'
CREAM = '#f8efe6'
GOLD = '#ffcf3f'
GOLD2 = '#f0cc6c'
PINK = '#ff4fa3'
ORANGE = '#ff6a3d'
PALE = '#fff3b0'
BRASS = '#c9a65a'
WOOD = '#b98256'
STEEL = '#5d6470'
SLATE = '#434954'
MIST = '#aab3c0'
HOODIE, HOODIE_D, HOODIE_L = '#2b44e0', '#1b2c9e', '#6a7cff'
SKIN, HAIR, PANTS, SHOE = '#b97a52', '#221b1e', '#2b2833', '#fbfaf6'

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

# ----------------------------------------------------------------- 5x7 font
FONT = {
    'A': '01110 10001 10001 11111 10001 10001 10001',
    'B': '11110 10001 10001 11110 10001 10001 11110',
    'C': '01110 10001 10000 10000 10000 10001 01110',
    'D': '11110 10001 10001 10001 10001 10001 11110',
    'E': '11111 10000 10000 11110 10000 10000 11111',
    'F': '11111 10000 10000 11110 10000 10000 10000',
    'G': '01110 10001 10000 10111 10001 10001 01111',
    'H': '10001 10001 10001 11111 10001 10001 10001',
    'I': '01110 00100 00100 00100 00100 00100 01110',
    'J': '00111 00010 00010 00010 00010 10010 01100',
    'K': '10001 10010 10100 11000 10100 10010 10001',
    'L': '10000 10000 10000 10000 10000 10000 11111',
    'M': '10001 11011 10101 10101 10001 10001 10001',
    'N': '10001 10001 11001 10101 10011 10001 10001',
    'O': '01110 10001 10001 10001 10001 10001 01110',
    'P': '11110 10001 10001 11110 10000 10000 10000',
    'Q': '01110 10001 10001 10001 10101 10010 01101',
    'R': '11110 10001 10001 11110 10100 10010 10001',
    'S': '01111 10000 10000 01110 00001 00001 11110',
    'T': '11111 00100 00100 00100 00100 00100 00100',
    'U': '10001 10001 10001 10001 10001 10001 01110',
    'V': '10001 10001 10001 10001 10001 01010 00100',
    'W': '10001 10001 10001 10101 10101 10101 01010',
    'X': '10001 10001 01010 00100 01010 10001 10001',
    'Y': '10001 10001 01010 00100 00100 00100 00100',
    'Z': '11111 00001 00010 00100 01000 10000 11111',
    '0': '01110 10001 10011 10101 11001 10001 01110',
    '1': '00100 01100 00100 00100 00100 00100 01110',
    '2': '01110 10001 00001 00010 00100 01000 11111',
    '3': '11110 00001 00001 01110 00001 00001 11110',
    '4': '00010 00110 01010 10010 11111 00010 00010',
    '5': '11111 10000 11110 00001 00001 10001 01110',
    '6': '00110 01000 10000 11110 10001 10001 01110',
    '7': '11111 00001 00010 00100 01000 01000 01000',
    '8': '01110 10001 10001 01110 10001 10001 01110',
    '9': '01110 10001 10001 01111 00001 00010 01100',
    ' ': '00000 00000 00000 00000 00000 00000 00000',
    '.': '00000 00000 00000 00000 00000 01100 01100',
    ',': '00000 00000 00000 00000 01100 00100 01000',
    ':': '00000 01100 01100 00000 01100 01100 00000',
    '!': '00100 00100 00100 00100 00100 00000 00100',
    '?': '01110 10001 00001 00010 00100 00000 00100',
    '-': '00000 00000 00000 11111 00000 00000 00000',
    '+': '00000 00100 00100 11111 00100 00100 00000',
    '/': '00001 00010 00010 00100 01000 01000 10000',
    '&': '01100 10010 10100 01000 10101 10010 01101',
    "'": '00100 00100 01000 00000 00000 00000 00000',
    '>': '01000 00100 00010 00001 00010 00100 01000',
    '<': '00010 00100 01000 10000 01000 00100 00010',
    '*': '00000 10101 01110 11111 01110 10101 00000',
}


def text_width(s, px):
    return len(s) * 6 * px - px


def pixel_text(s, x, y, px, fill, cls=''):
    """Bitmap text as merged horizontal runs."""
    out = []
    for i, ch in enumerate(s.upper()):
        rows = FONT.get(ch, FONT['?']).split()
        ox = x + i * 6 * px
        for r, row in enumerate(rows):
            c = 0
            while c < 5:
                if row[c] == '1':
                    start = c
                    while c < 5 and row[c] == '1':
                        c += 1
                    out.append(f'<rect x="{ox + start * px}" y="{y + r * px}" width="{(c - start) * px}" height="{px}"/>')
                else:
                    c += 1
    c = f' class="{cls}"' if cls else ''
    return f'<g fill="{fill}"{c}>' + ''.join(out) + '</g>'


def bitmap(rows, x, y, px, fill):
    out = []
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            if row[c] == '1':
                s = c
                while c < len(row) and row[c] == '1':
                    c += 1
                out.append(f'<rect x="{x + s * px}" y="{y + r * px}" width="{(c - s) * px}" height="{px}"/>')
            else:
                c += 1
    return f'<g fill="{fill}">' + ''.join(out) + '</g>'


def write(name, body):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as f:
        f.write(body)
    print('wrote', name, len(body) // 1024, 'KB')


# ---------------------------------------------------------- little Me sprite
# 12 wide x 18 tall. letters map to colours.
ME_TOP = [
    '....hhhh....',
    '...hhhhhh...',
    '..hhhhhhhh..',
    '..hhsssshh..',
    '..hsskssks..',
    '...ssssss...',
    '....ssss....',
    '..bbbbbbbb..',
    '.bbBbbbbBbb.',
    '.bBbbbbbbBb.',
    '.sbbbbbbbbs.',
    '..bbbbbbbb..',
    '..dddddddd..',
]
ME_LEGS_A = [
    '..pp....pp..',
    '..pp....pp..',
    '..pp....pp..',
    '.ww......ww.',
    '.ww......ww.',
]
ME_LEGS_B = [
    '...pp..pp...',
    '...pp..pp...',
    '...pp..pp...',
    '...ww..ww...',
    '...ww..ww...',
]
ME_COLORS = {'h': HAIR, 's': SKIN, 'k': INK, 'b': HOODIE, 'B': HOODIE_L, 'd': HOODIE_D, 'p': PANTS, 'w': SHOE}


def sprite(rows, x, y, px, colors):
    out = []
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            ch = row[c]
            if ch in colors:
                s = c
                while c < len(row) and row[c] == ch:
                    c += 1
                out.append(f'<rect x="{x + s * px}" y="{y + r * px}" width="{(c - s) * px}" height="{px}" fill="{colors[ch]}"/>')
            else:
                c += 1
    return ''.join(out)


def little_me(x, y, px):
    top = sprite(ME_TOP, x, y, px, ME_COLORS)
    ly = y + len(ME_TOP) * px
    a = sprite(ME_LEGS_A, x, ly, px, ME_COLORS)
    b = sprite(ME_LEGS_B, x, ly, px, ME_COLORS)
    return f'{top}<g class="legA">{a}</g><g class="legB">{b}</g>'


# ------------------------------------------------------------------ header
def header():
    W, H = 1200, 470
    rnd = random.Random(7)
    STREET = 410
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
             f'role="img" aria-label="Safowan Mostaque. A pixel building at night with a marquee sign, a dragon and a saucer.">')
    s.append('''<style>
.tw{animation:tw 3.2s ease-in-out infinite}
@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}
.bulb{animation:bulb 1.2s steps(1) infinite}
.bulb.o{animation-delay:.6s}
@keyframes bulb{0%{opacity:1}50%{opacity:.25}}
.lit{animation:lit 9s steps(1) infinite}
@keyframes lit{0%{opacity:0}12%{opacity:1}78%{opacity:1}90%{opacity:0}}
.role{opacity:0;animation:role 18s steps(1) infinite}
@keyframes role{0%{opacity:1}16.66%{opacity:0}}
.caret{animation:bulb 1s steps(1) infinite}
.dragon{animation:fly 26s linear infinite}
@keyframes fly{0%{transform:translate(-420px,0)}100%{transform:translate(1500px,0)}}
.seg{animation:bob 1.6s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(-9px)}50%{transform:translateY(9px)}}
.ufo{animation:hover 4s ease-in-out infinite}
@keyframes hover{0%,100%{transform:translateY(-6px)}50%{transform:translateY(6px)}}
.beam{animation:beam 4s ease-in-out infinite}
@keyframes beam{0%,40%,100%{opacity:0}55%,85%{opacity:.55}}
.cow{animation:abduct 4s ease-in-out infinite}
@keyframes abduct{0%,45%{transform:translateY(0);opacity:1}85%{transform:translateY(-62px);opacity:.9}86%,100%{opacity:0}}
.walk{animation:walk 22s linear infinite}
@keyframes walk{0%{transform:translateX(-60px)}100%{transform:translateX(1260px)}}
.legA{animation:legA .5s steps(1) infinite}
.legB{animation:legB .5s steps(1) infinite}
@keyframes legA{0%{opacity:1}50%{opacity:0}}
@keyframes legB{0%{opacity:0}50%{opacity:1}}
.bat{animation:bat 14s linear infinite}
@keyframes bat{0%{transform:translate(1250px,0)}100%{transform:translate(-120px,40px)}}
.flap{animation:flap .35s steps(1) infinite}
.flap2{animation:flap2 .35s steps(1) infinite}
@keyframes flap{0%{opacity:1}50%{opacity:0}}
@keyframes flap2{0%{opacity:0}50%{opacity:1}}
.glow{animation:glow 3s ease-in-out infinite}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:.8}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.role:first-of-type{opacity:1}}
</style>''')
    s.append(f'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#0c0b17"/><stop offset=".55" stop-color="#211c40"/><stop offset="1" stop-color="#4a2a55"/>
</linearGradient>
<pattern id="brick" width="24" height="12" patternUnits="userSpaceOnUse">
<rect width="24" height="12" fill="#7a3a2c"/>
<rect width="24" height="2" y="10" fill="#5b2a20"/><rect width="2" height="5" x="11" y="0" fill="#5b2a20"/>
<rect width="24" height="2" y="4" fill="#5b2a20"/><rect width="2" height="4" x="22" y="6" fill="#5b2a20"/>
<rect width="6" height="2" x="2" y="0" fill="#8f4634"/><rect width="5" height="2" x="15" y="6" fill="#8f4634"/>
</pattern>
<radialGradient id="halo"><stop offset="0" stop-color="{PALE}" stop-opacity=".45"/><stop offset="1" stop-color="{PALE}" stop-opacity="0"/></radialGradient>
</defs>''')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')

    # stars
    stars = []
    for _ in range(90):
        x, y = rnd.randint(4, W - 8), rnd.randint(4, 300)
        if 360 < x < 840 and y < 150:
            continue  # keep the sign clean
        sz = rnd.choice([2, 2, 2, 3, 4])
        d = round(rnd.uniform(0, 3.2), 2)
        dur = round(rnd.uniform(2.2, 4.5), 2)
        col = rnd.choice([CREAM, CREAM, PALE, '#cfd8ff'])
        stars.append(f'<rect class="tw" x="{x}" y="{y}" width="{sz}" height="{sz}" fill="{col}" style="animation-delay:{d}s;animation-duration:{dur}s"/>')
    s.append(''.join(stars))

    # moon: pixel crescent
    mx, my, R, P = 1092, 74, 30, 4
    s.append(f'<circle cx="{mx}" cy="{my}" r="70" fill="url(#halo)" class="glow"/>')
    moon = []
    for gy in range(-R, R, P):
        for gx in range(-R, R, P):
            cx, cy = gx + P / 2, gy + P / 2
            if cx * cx + cy * cy <= R * R and (cx - 13) ** 2 + (cy + 8) ** 2 > (R - 4) ** 2:
                moon.append(f'<rect x="{mx + gx}" y="{my + gy}" width="{P}" height="{P}"/>')
    s.append(f'<g fill="{PALE}">' + ''.join(moon) + '</g>')

    # mountains, stepped
    def range_poly(base, lo, hi, step, seed, col):
        r = random.Random(seed)
        pts = [(0, STREET)]
        h = r.randint(lo, hi)
        for x in range(0, W + step, step):
            h = max(lo, min(hi, h + r.choice([-2, -1, -1, 0, 1, 1, 2]) * 8))
            pts += [(x, base - h), (x + step, base - h)]
        pts.append((W, STREET))
        return f'<polygon fill="{col}" points="' + ' '.join(f'{a},{b}' for a, b in pts) + '"/>'

    s.append(range_poly(STREET, 70, 190, 16, 3, '#2c2650'))
    s.append(range_poly(STREET, 30, 110, 16, 11, '#1f1b38'))

    # bats
    for i, (by, delay) in enumerate([(120, 0), (160, 5), (95, 9.5)]):
        up = bitmap(['1000001', '1100011', '0111110', '0011100'], 0, by, 3, '#0c0b17')
        dn = bitmap(['0011100', '0111110', '1100011', '1000001'], 0, by, 3, '#0c0b17')
        s.append(f'<g class="bat" style="animation-delay:-{delay}s"><g class="flap">{up}</g><g class="flap2">{dn}</g></g>')

    # dragon, behind the building
    seg = []
    n = 16
    for i in range(n):
        x = 300 - i * 17
        w = 20 if i < 3 else max(8, 18 - i // 2)
        h = 14 if i < 3 else max(6, 13 - i // 3)
        body = f'<rect x="{x}" y="{-h // 2}" width="{w}" height="{h}" fill="{ORANGE}"/>'
        belly = f'<rect x="{x}" y="{h // 2 - 4}" width="{w}" height="4" fill="{GOLD}"/>'
        spike = f'<rect x="{x + w // 2 - 3}" y="{-h // 2 - 6}" width="6" height="6" fill="{PINK}"/>' if i % 2 == 0 else ''
        tail = f'<rect x="{x - 12}" y="-10" width="12" height="20" fill="{PINK}"/>' if i == n - 1 else ''
        seg.append(f'<g class="seg" style="animation-delay:-{i * 0.11:.2f}s">{body}{belly}{spike}{tail}</g>')
    head = (f'<g class="seg" style="animation-delay:.11s">'
            f'<rect x="318" y="-12" width="30" height="22" fill="{ORANGE}"/>'
            f'<rect x="348" y="-4" width="12" height="12" fill="{ORANGE}"/>'
            f'<rect x="318" y="6" width="42" height="5" fill="{GOLD}"/>'
            f'<rect x="334" y="-6" width="6" height="6" fill="{INK}"/><rect x="336" y="-6" width="2" height="2" fill="{CREAM}"/>'
            f'<rect x="320" y="-22" width="5" height="10" fill="{PALE}"/><rect x="330" y="-20" width="5" height="8" fill="{PALE}"/>'
            f'<rect x="360" y="-2" width="10" height="3" fill="{GOLD}" class="caret"/><rect x="368" y="2" width="8" height="3" fill="{ORANGE}" class="caret"/>'
            f'</g>')
    s.append(f'<g transform="translate(0,215)"><g class="dragon">{"".join(seg)}{head}</g></g>')

    # building
    BX, BW, TOP = 430, 340, 160
    s.append(f'<rect x="{BX - 8}" y="{TOP - 10}" width="{BW + 16}" height="12" fill="{STEEL}"/>')
    s.append(f'<rect x="{BX}" y="{TOP}" width="{BW}" height="{STREET - TOP}" fill="url(#brick)"/>')
    floors = ['7', '6', '5', '4', '3', '2', '1']
    fh = (STREET - 60 - TOP) / len(floors)
    wins = []
    wr = random.Random(21)
    for fi, label in enumerate(floors):
        fy = TOP + 8 + fi * fh
        s.append(f'<rect x="{BX}" y="{fy + fh - 6:.0f}" width="{BW}" height="3" fill="#5b2a20"/>')
        s.append(pixel_text(label, BX - 26, int(fy + fh / 2 - 7), 2, BRASS))
        for c in range(5):
            wx = BX + 24 + c * 62
            wy = fy + 4
            wh = fh - 16
            wins.append(f'<rect x="{wx}" y="{wy:.0f}" width="44" height="{wh:.0f}" fill="#141320"/>')
            col = wr.choice([GOLD, GOLD2, PALE, GOLD])
            d = round(wr.uniform(0, 9), 2)
            wins.append(f'<rect class="lit" x="{wx}" y="{wy:.0f}" width="44" height="{wh:.0f}" fill="{col}" style="animation-delay:-{d}s"/>')
            wins.append(f'<rect x="{wx + 21}" y="{wy:.0f}" width="2" height="{wh:.0f}" fill="#2b2833"/>')
    s.append(''.join(wins))
    s.append(pixel_text('G', BX - 26, STREET - 38, 2, BRASS))
    # lobby
    s.append(f'<rect x="{BX}" y="{STREET - 60}" width="{BW}" height="60" fill="#3a2a2a"/>')
    s.append(f'<rect x="{BX + 140}" y="{STREET - 54}" width="60" height="54" fill="{INK}"/>')
    s.append(f'<rect class="lit" x="{BX + 144}" y="{STREET - 50}" width="24" height="50" fill="{GOLD2}" style="animation-duration:5s"/>')
    s.append(f'<rect x="{BX + 172}" y="{STREET - 50}" width="24" height="50" fill="#2b2833"/>')
    s.append(f'<rect x="{BX + 130}" y="{STREET - 64}" width="80" height="8" fill="{PINK}"/>')
    s.append(f'<rect x="{BX + 20}" y="{STREET - 48}" width="96" height="36" fill="#141320"/>')
    s.append(f'<rect x="{BX + 224}" y="{STREET - 48}" width="96" height="36" fill="#141320"/>')
    s.append(pixel_text('LOBBY', BX + 37, STREET - 36, 2, GOLD2))
    s.append(pixel_text('OPEN', BX + 248, STREET - 36, 2, PINK, 'caret'))

    # water tank on the roof
    tx = BX + BW - 70
    s.append(f'<rect x="{tx}" y="{TOP - 40}" width="4" height="32" fill="{STEEL}"/><rect x="{tx + 40}" y="{TOP - 40}" width="4" height="32" fill="{STEEL}"/>')
    s.append(f'<rect x="{tx - 4}" y="{TOP - 76}" width="52" height="40" fill="{WOOD}"/>')
    for k in range(4):
        s.append(f'<rect x="{tx - 4}" y="{TOP - 70 + k * 10}" width="52" height="2" fill="#8a5f3e"/>')
    s.append(f'<polygon points="{tx - 8},{TOP - 76} {tx + 22},{TOP - 94} {tx + 52},{TOP - 76}" fill="#8a5f3e"/>')

    # marquee sign
    SX, SY, SW, SH = 360, 22, 480, 108
    s.append(f'<rect x="{SX + 60}" y="{SY + SH}" width="6" height="{TOP - 10 - SY - SH}" fill="{STEEL}"/>')
    s.append(f'<rect x="{SX + SW - 66}" y="{SY + SH}" width="6" height="{TOP - 10 - SY - SH}" fill="{STEEL}"/>')
    s.append(f'<rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="6" fill="{INK}" stroke="{BRASS}" stroke-width="3"/>')
    bulbs = []
    k = 0
    for bx in range(SX + 12, SX + SW - 6, 16):
        for by in (SY + 9, SY + SH - 9):
            bulbs.append(f'<circle class="bulb{" o" if k % 2 else ""}" cx="{bx}" cy="{by}" r="3.2" fill="{PALE}"/>')
            k += 1
    for by in range(SY + 25, SY + SH - 16, 16):
        for bx in (SX + 9, SX + SW - 9):
            bulbs.append(f'<circle class="bulb{" o" if k % 2 else ""}" cx="{bx}" cy="{by}" r="3.2" fill="{PALE}"/>')
            k += 1
    s.append(''.join(bulbs))
    name = 'SAFOWAN MOSTAQUE'
    nw = text_width(name, 4)
    s.append(pixel_text(name, SX + (SW - nw) // 2 + 2, SY + 28, 4, '#7a2a10'))  # drop shadow
    s.append(pixel_text(name, SX + (SW - nw) // 2, SY + 26, 4, GOLD))
    label = 'NOW SHOWING:'
    roles = ['DEVELOPER', 'STYLIST', 'CREATIVE DIRECTOR', 'GAME MAKER', 'EDITORIAL MODEL', 'DRAGON WRANGLER']
    total = text_width(label, 2) + 12 + text_width('CREATIVE DIRECTOR', 2)
    lx = SX + (SW - total) // 2
    s.append(pixel_text(label, lx, SY + 72, 2, CREAM))
    rx = lx + text_width(label, 2) + 12
    for i, r in enumerate(roles):
        s.append(f'<g class="role" style="animation-delay:{i * 3}s">{pixel_text(r, rx, SY + 72, 2, PINK)}</g>')

    # left: the pitch, in pixels
    s.append(pixel_text('I BUILD THE WORLD,', 40, 262, 3, CREAM))
    s.append(pixel_text('THEN I DRESS IT.', 40, 292, 3, GOLD))
    s.append(f'<rect x="40" y="326" width="{text_width("THEN I DRESS IT.", 3)}" height="3" fill="{PINK}"/>')

    # right: saucer + street sign
    ux, uy = 980, 190
    s.append(f'<g class="ufo">'
             f'<polygon class="beam" points="{ux + 14},{uy + 18} {ux + 66},{uy + 18} {ux + 96},{uy + 120} {ux - 16},{uy + 120}" fill="{PALE}"/>'
             f'<rect x="{ux + 22}" y="{uy - 14}" width="36" height="16" rx="8" fill="#9fd8ff" opacity=".85"/>'
             f'<rect x="{ux + 34}" y="{uy - 8}" width="10" height="10" fill="#7ee06a"/><rect x="{ux + 36}" y="{uy - 6}" width="2" height="2" fill="{INK}"/><rect x="{ux + 40}" y="{uy - 6}" width="2" height="2" fill="{INK}"/>'
             f'<rect x="{ux}" y="{uy}" width="80" height="14" rx="7" fill="{MIST}"/>'
             f'<rect x="{ux + 8}" y="{uy + 12}" width="64" height="8" rx="4" fill="{STEEL}"/>'
             f'<circle class="bulb" cx="{ux + 16}" cy="{uy + 7}" r="3" fill="{PINK}"/><circle class="bulb o" cx="{ux + 40}" cy="{uy + 7}" r="3" fill="{GOLD}"/><circle class="bulb" cx="{ux + 64}" cy="{uy + 7}" r="3" fill="{PINK}"/>'
             f'</g>')
    cow = sprite(['.wwwww.', 'wwkwwkw', 'wwwwwww', '.w...w.'], ux + 30, uy + 112, 3, {'w': CREAM, 'k': INK})
    s.append(f'<g class="cow">{cow}</g>')
    px0 = 1040
    s.append(f'<rect x="{px0}" y="{STREET - 120}" width="6" height="120" fill="{STEEL}"/>')
    sw_ = text_width('TORONTO', 2) + 20
    s.append(f'<rect x="{px0 - sw_ + 3}" y="{STREET - 120}" width="{sw_}" height="24" fill="#2e6b4f" stroke="{CREAM}" stroke-width="2"/>')
    s.append(pixel_text('TORONTO', px0 - sw_ + 13, STREET - 115, 2, CREAM))
    sw2 = text_width('KINGSTON', 2) + 20
    s.append(f'<rect x="{px0 + 3}" y="{STREET - 92}" width="{sw2}" height="24" fill="#2e6b4f" stroke="{CREAM}" stroke-width="2"/>')
    s.append(pixel_text('KINGSTON', px0 + 13, STREET - 87, 2, CREAM))

    # street
    s.append(f'<rect x="0" y="{STREET}" width="{W}" height="14" fill="{SLATE}"/>')
    s.append(f'<rect x="0" y="{STREET + 14}" width="{W}" height="{H - STREET - 14}" fill="#26242e"/>')
    s.append(''.join(f'<rect x="{x}" y="{STREET + 34}" width="28" height="4" fill="{GOLD2}"/>' for x in range(10, W, 64)))
    # lamp posts
    for lx_ in (150, 860):
        s.append(f'<rect x="{lx_}" y="{STREET - 90}" width="5" height="90" fill="{STEEL}"/><rect x="{lx_ - 8}" y="{STREET - 96}" width="21" height="8" fill="{STEEL}"/>'
                 f'<rect x="{lx_ - 4}" y="{STREET - 88}" width="13" height="6" fill="{PALE}"/>'
                 f'<polygon class="glow" points="{lx_ - 4},{STREET - 82} {lx_ + 9},{STREET - 82} {lx_ + 40},{STREET} {lx_ - 35},{STREET}" fill="{PALE}" opacity=".25"/>')
    # little Me walks the street
    s.append(f'<g transform="translate(0,{STREET - 18 * 3 + 6})"><g class="walk">{little_me(0, 0, 3)}</g></g>')
    s.append('</svg>')
    write('header.svg', ''.join(s))


# ----------------------------------------------------------- floor banners
ICONS = {
    'star':   ['00011000', '00011000', '11111111', '01111110', '00111100', '01111110', '01100110', '11000011'],
    'flask':  ['00111100', '00011000', '00011000', '00100100', '01000010', '10111101', '11111111', '01111110'],
    'stick':  ['00011000', '00111100', '00011000', '00011000', '00011000', '11111111', '10100101', '11111111'],
    'cat':    ['10000001', '11000011', '11111111', '11011011', '11111111', '11100111', '01111110', '00000000'],
    'heart':  ['01100110', '11111111', '11111111', '11111111', '01111110', '00111100', '00011000', '00000000'],
    'hanger': ['00011000', '00100100', '00000100', '00011000', '00111100', '01000010', '10000001', '11111111'],
    'hammer': ['01111110', '11111110', '01111110', '00011000', '00011000', '00011000', '00011000', '00011000'],
    'mail':   ['11111111', '11000011', '10100101', '10011001', '10000001', '10000001', '11111111', '00000000'],
}

FLOORS = [
    ('7', 'STUDIO', 'Websites, and the machinery behind them.', GOLD, 'star'),
    ('6', 'LAB', 'Browser extensions and AI tools.', HOODIE_L, 'flask'),
    ('5', 'ARCADE', 'Games: Roblox in Luau, Unity in C#, and puzzles for the browser.', PINK, 'stick'),
    ('4', 'STUDY', 'Study tools. Boba and Aloe sleep on the desk.', GOLD2, 'cat'),
    ('3', 'GIFTS', 'Websites I made for my girlfriend.', '#ff5a7a', 'heart'),
    ('2', 'ATELIER', 'Fashion: creative direction and styling.', PALE, 'hanger'),
    ('1', 'WORKSHOP', 'The tools, and where I used them.', MIST, 'hammer'),
    ('G', 'MAILROOM', 'Say hello.', ORANGE, 'mail'),
]


def floor_banner(no, name, blurb, accent, icon):
    W, H = 900, 96
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Floor {no}: {name.title()}. {blurb}">',
         '''<style>
.ring{animation:ring 2.4s ease-in-out infinite}
@keyframes ring{0%,100%{opacity:.25}50%{opacity:.9}}
.arrow{animation:arrow 1.2s steps(1) infinite}
@keyframes arrow{0%{opacity:1}50%{opacity:.15}}
.door{animation:door 6s ease-in-out infinite}
@keyframes door{0%,15%{transform:scaleX(1)}30%,80%{transform:scaleX(.08)}95%,100%{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>''',
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{INK}" stroke="{SLATE}" stroke-width="2"/>',
         f'<rect x="1" y="{H - 8}" width="{W - 2}" height="7" rx="3" fill="{accent}" opacity=".85"/>',
         f'<circle class="ring" cx="56" cy="46" r="34" fill="{accent}" opacity=".4"/>',
         f'<circle cx="56" cy="46" r="27" fill="{accent}" stroke="{BRASS}" stroke-width="4"/>',
         pixel_text(no, 56 - 10, 46 - 14, 4, INK),
         pixel_text(name, 112, 18, 5, CREAM),
         f'<text x="112" y="76" font-family="{SANS}" font-size="17" fill="{MIST}">{blurb}</text>',
         ]
    # elevator doors on the right with the floor icon behind them
    dx = W - 118
    s.append(f'<rect x="{dx - 6}" y="12" width="96" height="68" rx="4" fill="#2b2833" stroke="{BRASS}" stroke-width="2"/>')
    s.append(bitmap(ICONS[icon], dx + 18, 22, 6, accent))
    s.append(f'<g class="door" style="transform-origin:{dx - 4}px 46px"><rect x="{dx - 4}" y="14" width="42" height="64" fill="{STEEL}"/></g>')
    s.append(f'<g class="door" style="transform-origin:{dx + 88}px 46px"><rect x="{dx + 46}" y="14" width="42" height="64" fill="{STEEL}"/></g>')
    # down arrow next to the name
    arrow = bitmap(['1111111', '0111110', '0011100', '0001000'], 112 + text_width(name, 5) + 22, 24, 4, accent)
    if no != 'G':
        s.append(f'<g class="arrow">{arrow}</g>')
    s.append('</svg>')
    write(f'floor-{no.lower()}.svg', ''.join(s))


# ---------------------------------------------------------------- workshop
SKILLS = [
    ('WEB', GOLD, ['JavaScript', 'WebGL + GLSL', 'three.js', 'Canvas', 'HTML + CSS', 'Web Audio', 'Chrome extensions (MV3)']),
    ('BACK END', HOODIE_L, ['Node + Express', 'Stripe', 'Webhooks + REST', 'Security', 'Docker', 'Render', 'Fly.io']),
    ('GAMES', PINK, ['Luau', 'Roblox Studio', 'Rojo / Selene / StyLua', 'Server authority', 'Procedural animation', 'Unity + C#', 'Game design']),
    ('EVERYTHING ELSE', GOLD2, ['Python', 'Qt', 'Claude API', 'MediaPipe', 'OpenCV', 'Blender', 'ffmpeg', 'On device ML', 'R']),
]


def workshop():
    W = 900
    CH, FS, CW = 34, 15, 9.0  # chip height, font size, approx char width (monospace)
    y = 20
    s_body = []
    k = 0
    for label, accent, items in SKILLS:
        s_body.append(pixel_text(label, 24, y, 3, accent))
        y += 21 + 12
        x = 24
        for it in items:
            w = int(len(it) * CW + 44)
            if x + w > W - 24:
                x = 24
                y += CH + 10
            s_body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{CH}" rx="7" fill="#24232d" stroke="{accent}" stroke-opacity=".55" stroke-width="1.5"/>')
            s_body.append(f'<circle class="led" style="animation-delay:{k * 0.18:.2f}s" cx="{x + 16}" cy="{y + CH / 2}" r="4.5" fill="{accent}"/>')
            s_body.append(f'<text x="{x + 30}" y="{y + CH / 2 + 5}" font-family="{MONO}" font-size="{FS}" fill="{CREAM}">{it}</text>')
            x += w + 10
            k += 1
        y += CH + 26
    H = y
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Skills: ' +
         '; '.join(f'{l.title()}: ' + ', '.join(i) for l, _, i in SKILLS) + '">',
         '''<style>
.led{animation:led 3.6s ease-in-out infinite}
@keyframes led{0%,100%{opacity:.25}20%{opacity:1}40%{opacity:.25}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>''',
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{INK}" stroke="{SLATE}" stroke-width="2"/>']
    # pegboard holes
    s.append('<defs><pattern id="peg" x="14" y="10" width="22" height="22" patternUnits="userSpaceOnUse">'
             '<rect width="3" height="3" fill="#24232d"/></pattern></defs>'
             f'<rect x="8" y="8" width="{W - 16}" height="{H - 16}" rx="8" fill="url(#peg)"/>')
    s += s_body
    s.append('</svg>')
    write('workshop.svg', ''.join(s))


# ------------------------------------------------------------------ footer
def footer():
    W, H = 1200, 210
    rnd = random.Random(5)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Under the street: soil, a worm, and a note that there are ten secrets in the building.">',
         '''<style>
.wseg{animation:wig 1.4s ease-in-out infinite}
@keyframes wig{0%,100%{transform:translateY(-4px)}50%{transform:translateY(4px)}}
.worm{animation:crawl 40s linear infinite}
@keyframes crawl{0%{transform:translateX(1260px)}100%{transform:translateX(-200px)}}
.gem{animation:gem 2.6s steps(1) infinite}
@keyframes gem{0%{opacity:1}10%{opacity:.2}20%{opacity:1}}
.blink{animation:gem 1.4s steps(1) infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>''',
         f'<rect width="{W}" height="14" fill="{SLATE}"/>',
         f'<rect y="14" width="{W}" height="40" fill="#5a3a28"/>',
         f'<rect y="54" width="{W}" height="70" fill="#47301f"/>',
         f'<rect y="124" width="{W}" height="{H - 124}" fill="#33231a"/>']
    pebbles = []
    for _ in range(140):
        x, y = rnd.randint(0, W), rnd.randint(18, H - 6)
        sz = rnd.choice([3, 3, 4, 6])
        pebbles.append(f'<rect x="{x}" y="{y}" width="{sz}" height="{sz}" fill="{rnd.choice(["#6b4a33", "#2a1c14", "#7a5a40"])}"/>')
    s.append(''.join(pebbles))
    # buried things: a bone, a gem, a key
    s.append(bitmap(['11000011', '11111111', '11111111', '11000011'], 140, 150, 4, '#e8dcc6'))
    s.append(f'<g class="gem">{bitmap(["0111110", "1111111", "0111110", "0011100", "0001000"], 1040, 70, 4, "#7ee0ff")}</g>')
    s.append(bitmap(['01110000', '10001111', '10001010', '01110000'], 980, 168, 4, BRASS))
    # worm
    segs = []
    for i in range(9):
        segs.append(f'<g class="wseg" style="animation-delay:-{i * 0.15:.2f}s"><rect x="{i * 12}" y="0" width="12" height="10" fill="{"#e58a9a" if i else "#f2a2b0"}"/></g>')
    segs.insert(0, f'<g class="wseg"><rect x="-4" y="2" width="3" height="3" fill="{INK}"/></g>')
    s.append(f'<g transform="translate(0,96)"><g class="worm">{"".join(segs)}</g></g>')
    t1 = 'THANKS FOR RIDING THE ELEVATOR'
    s.append(pixel_text(t1, (W - text_width(t1, 3)) // 2, 40, 3, CREAM))
    t2 = 'TEN SECRETS ARE HIDDEN IN THE BUILDING. GO FIND THEM.'
    s.append(pixel_text(t2, (W - text_width(t2, 2)) // 2, 132, 2, GOLD2))
    s.append(f'<rect class="blink" x="{(W + text_width(t2, 2)) // 2 + 6}" y="132" width="10" height="14" fill="{GOLD}"/>')
    s.append('</svg>')
    write('footer.svg', ''.join(s))


if __name__ == '__main__':
    header()
    for f in FLOORS:
        floor_banner(*f)
    workshop()
    footer()
