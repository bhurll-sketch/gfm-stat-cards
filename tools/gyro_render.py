"""Gyrostat carousel renderer (matches the signed-off Nov 2026 Gyrostat sets)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/truetype/google-fonts/ofl/opensans/OpenSans[wdth,wght].ttf'
W, H, M = 1080, 1350, 96
BG = (246, 247, 249); INK = (28, 38, 52); BLUE = (31, 95, 153); NAVY = (49, 62, 79)
GREY = (75, 85, 99); DASH = (174, 184, 198); RULE = (220, 225, 232); WHITE = (255, 255, 255)
LIGHTK = (190, 202, 216); CARDLINE = (226, 230, 236)

_cache = {}
def F(size, wght=400):
    k = (size, wght)
    if k not in _cache:
        f = ImageFont.truetype(FONT, size)
        f.set_variation_by_axes([wght, 100])
        _cache[k] = f
    return _cache[k]

def wrap(d, text, font, width):
    out = []
    for para in text.split('\n'):
        line = ''
        for w in para.split(' '):
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=font) <= width: line = t
            else:
                out.append(line); line = w
        out.append(line)
    return out

def text(d, xy, s, font, fill, width, lh, spacing=0):
    x, y = xy
    for ln in wrap(d, s, font, width):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def kicker(d, xy, s, fill=BLUE, size=22):
    x, y = xy
    f = F(size, 650)
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + size * 0.16
    return y + size + 10

def dashed_box(d, box, r=16):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, r, fill=BG)
    seg, gap = 8, 6
    for x in range(x0 + r, x1 - r, seg + gap):
        d.line([(x, y0), (min(x + seg, x1 - r), y0)], fill=DASH, width=2)
        d.line([(x, y1), (min(x + seg, x1 - r), y1)], fill=DASH, width=2)
    for y in range(y0 + r, y1 - r, seg + gap):
        d.line([(x0, y), (x0, min(y + seg, y1 - r))], fill=DASH, width=2)
        d.line([(x1, y), (x1, min(y + seg, y1 - r))], fill=DASH, width=2)
    for cx, cy, a in [(x0, y0, 180), (x1 - 2*r, y0, 270), (x1 - 2*r, y1 - 2*r, 0), (x0, y1 - 2*r, 90)]:
        d.arc([cx, cy, cx + 2*r, cy + 2*r], a, a + 90, fill=DASH, width=2)

def card(d, box, r=16):
    d.rounded_rectangle(box, r, fill=WHITE, outline=CARDLINE, width=2)

def navy(d, box, r=16):
    d.rounded_rectangle(box, r, fill=NAVY)

class Slide:
    def __init__(self, assets, n, total):
        self.im = Image.new('RGB', (W, H), BG)
        self.d = ImageDraw.Draw(self.im)
        self.a, self.n, self.total = assets, n, total
    def footer(self):
        d = self.d
        d.line([(M, 1201), (W - M, 1201)], fill=RULE, width=2)
        self.im.paste(self.a['logo_small'], (M - 2, 1226), self.a['logo_small'])
        s = f'gfmreview.com \u00b7 {self.n} / {self.total}'
        f = F(20, 400)
        d.text((W - M - d.textlength(s, font=f), 1243), s, font=f, fill=GREY)
    def head(self, k, h, y=92, size=64):
        y = kicker(self.d, (M, y), k)
        y = text(self.d, (M, y + 22), h, F(size, 620), INK, W - 2*M, int(size * 1.12))
        return y

def load_assets(ref_dir):
    s1 = Image.open(os.path.join(ref_dir, 'gyrostat-covenant_23nov_slide1.png')).convert('RGB')
    s4 = Image.open(os.path.join(ref_dir, 'gyrostat-covenant_23nov_slide4.png')).convert('RGB')
    logo_big = s1.crop((90, 72, 320, 184))
    band = s1.crop((0, 903, 1080, 1170))
    small = s4.crop((90, 1222, 210, 1284))
    # make small logo bg-transparent-ish by mask (it sits on same BG, so plain paste is fine)
    mask = Image.new('L', small.size, 255)
    small.putalpha(mask)
    return {'logo_big': logo_big, 'band': band, 'logo_small': small}
