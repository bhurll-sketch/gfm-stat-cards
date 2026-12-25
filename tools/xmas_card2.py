import math, random
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1350
A = 'tools/assets/'; FD = '/home/claude/fonts/'
GF = '/usr/share/fonts/truetype/google-fonts/'
random.seed(11)

# --- base: deep navy with warm centre glow
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
t = y / H
base = np.zeros((H, W, 3), np.float32)
top, bot = np.array([8, 16, 32]), np.array([14, 30, 54])
base[:] = (top * (1 - t[..., None]) + bot * t[..., None])
glow = np.exp(-(((x - 760) / 520) ** 2 + ((y - 380) / 420) ** 2))
base += glow[..., None] * np.array([60, 44, 14])
vig = 1 - 0.55 * (((x - W/2) / (W*0.75)) ** 2 + ((y - H*0.45) / (H*0.7)) ** 2)
base *= np.clip(vig, 0.35, 1)[..., None]
img = np.clip(base, 0, 255).astype(np.uint8)

# --- bokeh: three depth layers, blurred at reduced size
def bokeh(n, rmin, rmax, blur, alpha, region):
    sc = 4
    lay = np.zeros((H//sc, W//sc, 3), np.float32)
    for _ in range(n):
        bx, by = region()
        r = random.uniform(rmin, rmax) / sc
        col = random.choice([(255, 205, 110), (255, 225, 160), (240, 180, 70), (255, 240, 210), (180, 200, 255)])
        a = random.uniform(0.35, 1.0) * alpha
        ov = np.zeros_like(lay)
        cv2.circle(ov, (int(bx/sc), int(by/sc)), max(1, int(r)), col, -1, cv2.LINE_AA)
        cv2.circle(ov, (int(bx/sc), int(by/sc)), max(1, int(r)), tuple(min(255, c*1.15) for c in col), max(1, int(r*0.12)), cv2.LINE_AA)
        lay += ov * a
    if blur: lay = cv2.GaussianBlur(lay, (0, 0), blur)
    return cv2.resize(lay, (W, H), interpolation=cv2.INTER_LINEAR)

upper = lambda: (random.gauss(700, 300), random.gauss(380, 230))
L = bokeh(26, 60, 120, 6, 0.18, upper) + bokeh(55, 22, 55, 2.2, 0.35, upper) + bokeh(90, 4, 14, 0.8, 0.6, lambda: (random.uniform(0, W), random.uniform(0, 820)))
img = np.clip(img.astype(np.float32) + L, 0, 255).astype(np.uint8)

# --- baubles with cairo (shading, highlights, shadow)
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
def bauble(x, y, r, hue, string_top=0):
    c.set_source_rgba(0.85, 0.66, 0.2, 0.85); c.set_line_width(2.2)
    c.move_to(x, string_top); c.curve_to(x + 6, (string_top + y) / 2, x - 4, (string_top + y) / 2, x, y - r - 16); c.stroke()
    # cap
    cg = cairo.LinearGradient(x - 14, 0, x + 14, 0)
    for o, v in [(0, 0.45), (0.4, 1), (0.6, 0.85), (1, 0.35)]: cg.add_color_stop_rgb(o, 0.95*v, 0.78*v, 0.35*v)
    c.set_source(cg); c.rectangle(x - 13, y - r - 18, 26, 20); c.fill()
    c.set_source_rgba(0.9, 0.75, 0.3, 1); c.set_line_width(2.5); c.arc(x, y - r - 22, 6, 0, 2*math.pi); c.stroke()
    # body
    dark, mid, light = hue
    g = cairo.RadialGradient(x - r*0.38, y - r*0.42, r*0.05, x, y, r*1.02)
    g.add_color_stop_rgb(0, *light); g.add_color_stop_rgb(0.45, *mid); g.add_color_stop_rgb(1, *dark)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()
    # rim light
    rg = cairo.RadialGradient(x + r*0.3, y + r*0.35, r*0.6, x, y, r)
    rg.add_color_stop_rgba(0, 1, 0.85, 0.5, 0); rg.add_color_stop_rgba(1, 1, 0.82, 0.45, 0.35)
    c.set_source(rg); c.arc(x, y, r, 0, 2*math.pi); c.fill()
    # specular
    sg = cairo.RadialGradient(x - r*0.4, y - r*0.45, 0, x - r*0.4, y - r*0.45, r*0.32)
    sg.add_color_stop_rgba(0, 1, 1, 1, 0.95); sg.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(sg); c.arc(x - r*0.4, y - r*0.45, r*0.32, 0, 2*math.pi); c.fill()
    # window reflection
    c.save(); c.translate(x + r*0.42, y - r*0.1); c.rotate(0.5); c.scale(r*0.08, r*0.22)
    c.set_source_rgba(1, 1, 1, 0.35); c.arc(0, 0, 1, 0, 2*math.pi); c.fill(); c.restore()
    # glitter band
    for i in range(140):
        a = random.uniform(0, 2*math.pi); band = random.gauss(0, 0.06)
        px = x + math.cos(a) * r * 0.97 * math.sqrt(max(0, 1 - band**2)); py = y + band * r + math.sin(a) * r * 0.18
        if math.sin(a) < 0: continue
        c.set_source_rgba(1, 0.92, 0.7, random.uniform(0.4, 1)); c.arc(px, py, random.uniform(0.8, 2.2), 0, 2*math.pi); c.fill()

GOLD = ((0.40, 0.27, 0.04), (0.83, 0.62, 0.17), (1.0, 0.93, 0.66))
NAVY = ((0.03, 0.07, 0.16), (0.12, 0.25, 0.48), (0.62, 0.75, 0.95))
RED = ((0.28, 0.02, 0.05), (0.62, 0.08, 0.12), (1.0, 0.62, 0.6))
bauble(868, 300, 118, GOLD)
bauble(680, 470, 82, RED)
bauble(985, 560, 62, NAVY)
bauble(560, 230, 44, GOLD)
surf.write_to_png('/tmp/baub.png')
b = Image.open('/tmp/baub.png').convert('RGBA')
# shadow
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(b.getchannel('A').point(lambda v: int(v*0.55)))
sh = sh.filter(ImageFilter.GaussianBlur(18))
im = Image.fromarray(img).convert('RGBA')
im.alpha_composite(sh, (14, 22)); im.alpha_composite(b)

# --- foreground sparkle stars
d = ImageDraw.Draw(im)
spark = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(spark)
for _ in range(7):
    sx, sy, s = random.uniform(60, W-60), random.uniform(60, 760), random.uniform(5, 10)
    sd.line([(sx - s, sy), (sx + s, sy)], fill=(255, 236, 190, 230), width=2)
    sd.line([(sx, sy - s*1.4), (sx, sy + s*1.4)], fill=(255, 236, 190, 230), width=2)
spark = Image.alpha_composite(spark.filter(ImageFilter.GaussianBlur(3)), spark)
im.alpha_composite(spark)

# --- thin gold frame
d = ImageDraw.Draw(im)
d.rectangle((36, 36, W - 37, H - 37), outline=(212, 167, 44, 160), width=2)
d.rectangle((46, 46, W - 47, H - 47), outline=(212, 167, 44, 70), width=1)

# --- typography
def tracked(y, t, f, fill, track):
    w = sum(d.textlength(ch, font=f) + track for ch in t) - track; x0 = (W - w) / 2
    for ch in t: d.text((x0, y), ch, font=f, fill=fill); x0 += d.textlength(ch, font=f) + track
def ctext(y, t, f, fill):
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=fill)
logo = Image.open(A + 'logo_light.png').convert('RGBA'); logo = logo.resize((250, int(250*logo.height/logo.width)))
im.alpha_composite(logo, (96, 92))
tracked(800, "SEASON\u2019S GREETINGS FROM GFM REVIEW", ImageFont.truetype(GF + 'Poppins-Medium.ttf', 22), (212, 167, 44), 6)
ctext(842, 'Happy', ImageFont.truetype(FD + 'playfair-display-latin-400-italic.ttf', 120), (232, 196, 102))
ctext(968, 'Christmas', ImageFont.truetype(FD + 'playfair-display-latin-600-normal.ttf', 132), (246, 244, 238))
d.line([(470, 1136), (610, 1136)], fill=(212, 167, 44), width=2)
ctext(1152, 'Wishing you a peaceful Christmas and a prosperous New Year.', ImageFont.truetype(FD + 'cormorant-garamond-latin-500-italic.ttf', 34), (196, 206, 220))
# footer
fp = ImageFont.truetype(GF + 'Poppins-Medium.ttf', 21); fs = ImageFont.truetype(GF + 'Poppins-Regular.ttf', 19)
p = Image.open(A + 'portrait.png').convert('RGBA').resize((70, 70))
m = Image.new('L', (70, 70), 0); ImageDraw.Draw(m).ellipse((0, 0, 69, 69), fill=255); p.putalpha(m)
d.text((96, 1250), 'gfmreview.com', font=fp, fill=(212, 167, 44))
d.ellipse((W - 96 - 78, 1225, W - 96, 1303), outline=(212, 167, 44), width=3)
im.alpha_composite(p, (W - 96 - 74, 1229))
for i, (tx, ff, col) in enumerate([('Brett Hurll', fp, (243, 244, 246)), ('Editor, GFM Review', fs, (170, 182, 198))]):
    d.text((W - 96 - 96 - d.textlength(tx, font=ff), 1236 + i*30), tx, font=ff, fill=col)
im.convert('RGB').save('cards/fri_25dec_christmas.png')
