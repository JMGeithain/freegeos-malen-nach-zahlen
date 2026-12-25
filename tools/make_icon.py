#!/usr/bin/env python3
"""Programmsymbol von Malen nach Zahlen: halb ausgemaltes Blatt mit Pinsel,
in den 16 GEOS-Farben. Erzeugt
MalenNachZahlen/mzicon.goh (gross 64x40, normal 48x30, klein 32x20, Werkzeug
15x15), icon/malnz-64x40.pcx zum Nachbearbeiten im Icon-Editor und
icon/vorschau.png.   Aufruf: python3 tools/make_icon.py"""
import os
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = 16                                      # durchsichtig
BLACK, BLUE, GREEN, RED, BROWN, LGRAY, LBLUE, LGREEN, LCYAN, YELLOW, WHITE = \
    0, 1, 2, 4, 6, 7, 9, 10, 11, 14, 15

# Ziffern 1 bis 3 als 3 x 5 Punkte
DIGIT = {1: ('.X.', 'XX.', '.X.', '.X.', 'XXX'), 2: ('XX.', '..X', '.X.', 'X..', 'XXX'),
         3: ('XX.', '..X', '.X.', '..X', 'XX.')}


def sheet(W, H, digits=True):
    """Blatt mit Haus und Sonne: links schon ausgemalt, rechts nur Umrisse
    mit Zahlen, davor ein Pinsel. Entwurf in 64x40, umgerechnet auf W x H"""
    im = Image.new('P', (W, H), T)
    d = ImageDraw.Draw(im)
    s = min(W / 64, H / 40)
    Q = lambda pts: [(int(round(x * s)), int(round(y * s))) for x, y in pts]
    P = lambda pts, f: d.polygon(Q(pts), fill=f, outline=BLACK)
    P([(4, 1), (52, 1), (52, 38), (4, 38)], WHITE)                  # Blatt
    P([(4, 1), (28, 1), (28, 27), (4, 27)], LCYAN)                  # Himmel
    P([(4, 27), (28, 27), (28, 38), (4, 38)], LGREEN)               # Wiese
    d.line(Q([(28, 27), (52, 27)]), fill=BLACK)
    P([(16, 17), (28, 17), (28, 32), (16, 32)], YELLOW)             # Haus links
    P([(28, 17), (40, 17), (40, 32), (28, 32)], WHITE)              # Haus rechts
    P([(12, 17), (28, 6), (28, 17)], RED)                           # Dach
    P([(28, 6), (44, 17), (28, 17)], WHITE)
    if digits:
        for n, x, y in ((1, 45, 5), (2, 33, 22)):
            for j, r in enumerate(DIGIT[n]):
                for i, c in enumerate(r):
                    if c == 'X':
                        im.putpixel((x + i, y + j), BLACK)
    P([(61, 2), (63, 4), (51, 23), (48, 21)], BROWN)                # Pinselstiel
    P([(48, 21), (51, 23), (49, 26), (46, 24)], LGRAY)              # Zwinge
    P([(46, 24), (49, 26), (44, 32), (43, 31)], BLUE)               # Haare
    return im


def small():
    """15x15 fuer Werkzeugleisten"""
    im = Image.new('P', (15, 15), T)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 13, 14), fill=WHITE, outline=BLACK)
    d.rectangle((1, 1, 6, 9), fill=LCYAN)
    d.rectangle((1, 10, 6, 13), fill=LGREEN)
    d.line((7, 1, 7, 13), fill=BLACK)
    d.line((1, 9, 12, 9), fill=BLACK)
    for j, r in enumerate(DIGIT[1]):
        for i, c in enumerate(r):
            if c == 'X':
                im.putpixel((9 + i, 3 + j), BLACK)
    return im


def data(im):
    """je Zeile: Maske (1 Bit), dann Farben (4 Bit)"""
    W, H = im.size
    out = []
    for y in range(H):
        row = [im.getpixel((x, y)) for x in range(W)]
        for x in range(0, W, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < W and row[x + k] != T))
        row = [0 if v == T else v for v in row] + [0]
        out += [(row[x] << 4) | row[x + 1] for x in range(0, W, 2)]
    return out


SIZES = [('MLargeIconMoniker', 'large', 'icon', sheet(64, 40)),
         ('MSmallIconMoniker', 'standard', 'icon', sheet(48, 30, False)),
         ('MTinyIconMoniker', 'tiny', 'icon', sheet(32, 20, False)),
         ('MMiniIconMoniker', 'tiny', 'tool', small())]
txt = '/* Erzeugt von tools/make_icon.py - halb ausgemaltes Blatt mit Pinsel */\n\n'
for name, size, style, im in SIZES:
    dat, (W, H) = data(im), im.size
    txt += ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            % (name, size, style, W, H, len(dat) + 6, W, H))
    txt += ',\n'.join('\t' + ', '.join('0x%02x' % v for v in dat[i:i + 16]) for i in range(0, len(dat), 16))
    txt += ',\n\tGSEndString()\n    }\n}\n\n'
open(os.path.join(here, '..', 'MalenNachZahlen', 'mzicon.goh'), 'w').write(txt)


def rgb(im, bg, z):
    o = Image.new('RGB', im.size, bg)
    for y in range(im.height):
        for x in range(im.width):
            if im.getpixel((x, y)) != T:
                o.putpixel((x, y), GEOS[im.getpixel((x, y))])
    return o.resize((im.width * z, im.height * z), Image.NEAREST)


big = SIZES[0][3]
pcx = Image.new('P', big.size)
pcx.putpalette(sum(map(list, GEOS), []) + [0] * 720)
pcx.putdata([15 if v == T else v for v in big.get_flattened_data()])
pcx.save(os.path.join(here, '..', 'icon', 'malnz-64x40.pcx'))
prev = Image.new('RGB', (680, 180), (170, 170, 170))
x = 10
for _, _, _, im in SIZES:
    prev.paste(rgb(im, (170, 170, 170), 4), (x, 10)); x += im.width * 4 + 15
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))
