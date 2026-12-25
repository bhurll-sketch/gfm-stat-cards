import math, random, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1350
A = 'tools/assets/'
GOLD = (212/255, 167/255, 44/255)
random.seed(7)

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 10/255, 22/255, 41/255); g.add_color_stop_rgb(1, 16/255, 36/255, 62/255)
c.set_source(g); c.paint()

# soft glow behind the star
rg = cairo.RadialGradient(540, 430, 0, 540, 430, 420)
rg.add_color_stop_rgba(0, *GOLD, 0.22); rg.add_color_stop_rgba(1, *GOLD, 0)
c.set_source(rg); c.paint()

# snow
for _ in range(170):
    x, y, r = random.uniform(0, W), random.uniform(0, H), random.choice([1, 1.4, 2, 2.6, 3.4])
    c.set_source_rgba(1, 1, 1, random.uniform(0.12, 0.45)); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def star(cx, cy, R, r, pts=5):
    c.new_path()
    for i in range(pts*2):
        a = -math.pi/2 + i*math.pi/pts; rad = R if i % 2 == 0 else r
        c.line_to(cx + rad*math.cos(a), cy + rad*math.sin(a))
    c.close_path()

# hanging baubles from top
baubles = [(170, 210, 46), (330, 300, 34), (750, 280, 38), (910, 190, 50), (540, 150, 0)]
for x, y, r in baubles:
    if r == 0: continue
    c.set_source_rgba(*GOLD, 0.7); c.set_line_width(2); c.move_to(x, 0); c.line_to(x, y - r - 10); c.stroke()
    c.set_source_rgb(*GOLD); c.rectangle(x - 9, y - r - 12, 18, 14); c.fill()
    bg = cairo.RadialGradient(x - r*0.35, y - r*0.35, r*0.1, x, y, r)
    bg.add_color_stop_rgb(0, 0.98, 0.86, 0.5); bg.add_color_stop_rgb(0.55, *GOLD); bg.add_color_stop_rgb(1, 0.55, 0.40, 0.08)
    c.set_source(bg); c.arc(x, y, r, 0, 2*math.pi); c.fill()

# Christmas tree made of gold lines and dots
cx, top, base = 540, 330, 760
star(cx, top - 6, 46, 19); c.set_source_rgb(*GOLD); c.fill()
c.set_line_width(3)
for i in range(7):
    t0 = top + 40 + i*58; t1 = t0 + 58
    w0, w1 = 24 + i*30, 70 + i*34
    c.set_source_rgba(*GOLD, 0.9)
    c.move_to(cx - w0, t0); c.line_to(cx - w1, t1); c.line_to(cx + w1, t1); c.line_to(cx + w0, t0); c.stroke()
for i in range(55):
    t = random.uniform(0, 1); y = top + 50 + t*(base - top - 30); half = 20 + t*250
    x = cx + random.uniform(-half, half)*0.85
    c.set_source_rgba(1, 0.95, 0.8, random.uniform(0.5, 1)); c.arc(x, y, random.choice([2.5, 3.5, 4.5]), 0, 2*math.pi); c.fill()
c.set_source_rgba(*GOLD, 0.9); c.rectangle(cx - 22, base + 10, 44, 34); c.fill()
s.write_to_png('/tmp/xbg.png')

im = Image.open('/tmp/xbg.png').convert('RGB'); d = ImageDraw.Draw(im)
PB, PM, PR = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf', '/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf'
def ctext(y, t, f, fill):
    w = d.textlength(t, font=f); d.text(((W - w)/2, y), t, font=f, fill=fill)
ctext(838, 'SEASON\u2019S GREETINGS', ImageFont.truetype(PM, 26), (120, 150, 190))
ctext(880, 'Happy Christmas', ImageFont.truetype(PB, 96), (243, 244, 246))
f = ImageFont.truetype(PR, 30)
ctext(1010, 'Wishing you and your families a peaceful Christmas', f, (170, 182, 198))
ctext(1052, 'and a healthy, prosperous New Year.', f, (170, 182, 198))
d.line([(90, 1170), (990, 1170)], fill=(34, 52, 79), width=2)
logo = Image.open(A + 'logo_light.png').convert('RGBA'); logo = logo.resize((260, int(260*logo.height/logo.width)))
im.paste(logo, (90, 1206), logo)
fp = ImageFont.truetype(PM, 24); fs = ImageFont.truetype(PR, 22)
p = Image.open(A + 'portrait.png').convert('RGBA').resize((92, 92))
m = Image.new('L', (92, 92), 0); ImageDraw.Draw(m).ellipse((0, 0, 91, 91), fill=255)
d.ellipse((W - 90 - 100, 1196, W - 90 - 0, 1296), outline=(212, 167, 44), width=4)
im.paste(p, (W - 90 - 96, 1200), m)
for i, (t, ff, col) in enumerate([('Brett Hurll', fp, (243, 244, 246)), ('Editor, GFM Review', fs, (170, 182, 198))]):
    tw = d.textlength(t, font=ff); d.text((W - 90 - 120 - tw, 1216 + i*34), t, font=ff, fill=col)
ctext(1312, 'gfmreview.com', ImageFont.truetype(PM, 20), (212, 167, 44))
im.save('cards/fri_25dec_christmas.png')
