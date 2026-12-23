import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gyro_render import *

REF = os.path.join(os.path.dirname(__file__), '..', 'carousels', 'gyrostat-covenant_23nov')
OUT = os.path.join(os.path.dirname(__file__), '..', 'carousels', 'gyrostat-resilience_23dec')
os.makedirs(OUT, exist_ok=True)
A = load_assets(REF)
T = 7
slides = []

# 1 Cover
s = Slide(A, 1, T); d = s.d
s.im.paste(A['logo_big'], (90, 72))
f = F(21, 600); t = 'DECEMBER 2026'
x = W - M
kw = sum(d.textlength(c, font=f) + 21*0.16 for c in t)
kicker(d, (W - M - kw, 116), t, fill=GREY, size=21)
y = kicker(d, (M, 268), 'RETIREMENT PORTFOLIO RESILIENCE')
y = text(d, (M, y + 26), 'The price of risk changes.', F(80, 620), INK, W - 2*M, 88)
y = text(d, (M, y + 18), 'The need for resilience remains.', F(46, 400), BLUE, W - 2*M, 58)
s.im.paste(A['band'], (0, 903))
text(d, (M, 1212), 'Insight from Gyrostat Capital Management,\npublished on GFM Review', F(23, 400), GREY, 700, 34)
f = F(24, 600); d.text((858, 1230), 'Swipe', font=f, fill=INK)
d.line([(948, 1245), (975, 1245)], fill=INK, width=3)
d.line([(963, 1233), (976, 1245), (963, 1257)], fill=INK, width=3)
slides.append(s)

# 2 Retirement is different
s = Slide(A, 2, T); d = s.d
y = s.head('WHY RETIREMENT IS DIFFERENT', 'In retirement, the order of returns matters.')
y = text(d, (M, y + 34), 'Withdrawals continue whatever markets are doing, so the sequence of returns shapes outcomes. Gyrostat sets out four distinct portfolio functions:', F(27, 400), INK, W - 2*M, 41)
y += 30
for i, (h, b) in enumerate([('Growth', ''), ('Defensive', ''), ('Retirement income', ''), ('Resilience', 'Retirement Portfolio Resilience')]):
    card(d, (M, y, W - M, y + 112))
    d.ellipse((M + 32, y + 24, M + 96, y + 88), fill=BLUE)
    n = str(i + 1); fn = F(30, 600)
    d.text((M + 64 - d.textlength(n, font=fn)/2, y + 34), n, font=fn, fill=WHITE)
    d.text((M + 126, y + 36), h, font=F(31, 600), fill=INK)
    y += 130
navy(d, (M, y + 8, W - M, y + 150))
text(d, (M + 40, y + 38), 'Each function plays a separate role. Resilience is the one built for sequencing and behavioural risk.', F(27, 400), WHITE, W - 2*M - 80, 41)
s.footer(); slides.append(s)

# 3 Recognition to implementation
s = Slide(A, 3, T); d = s.d
y = s.head('FROM RECOGNITION TO IMPLEMENTATION', 'Many trustees are still measuring the wrong things.')
y = text(d, (M, y + 34), 'A 2025 APRA and ASIC pulse check on the Retirement Income Covenant found:', F(27, 400), INK, W - 2*M, 41)
y += 26
cw = (W - 2*M - 2*24) // 3
for i, (num, lab) in enumerate([('21%', 'of RSE licensees had no measures or targets'), ('15%', 'used retirement adequacy thresholds'), ('13%', 'measured retirement confidence')]):
    x0 = M + i*(cw + 24)
    card(d, (x0, y, x0 + cw, y + 300))
    d.text((x0 + 28, y + 30), num, font=F(64, 650), fill=BLUE)
    text(d, (x0 + 28, y + 130), lab, F(23, 400), GREY, cw - 56, 34)
y += 330
navy(d, (M, y, W - M, y + 210))
kicker(d, (M + 40, y + 34), 'THE NEXT STEP', fill=LIGHTK, size=20)
text(d, (M + 40, y + 76), 'APRA released final Retirement Reporting Framework standards on 19 November 2026, reinforcing the move from recognition to implementation.', F(27, 400), WHITE, W - 2*M - 80, 41)
s.footer(); slides.append(s)

# 4 Pricing protection
s = Slide(A, 4, T); d = s.d
y = s.head('THE PRICE OF PROTECTION', 'A lower premium does not always mean better value.', size=60)
y = text(d, (M, y + 34), 'The ASX 200 closed at 8,879 on 11 December, about 1.1% below 8,974 on 6 November. Option premiums moved in different directions:', F(26, 400), INK, W - 2*M, 39)
y += 26
bw = (W - 2*M - 22) // 2; bh = 380
dashed_box(d, (M, y, M + bw, y + bh))
kicker(d, (M + 34, y + 34), 'MARCH 2027', fill=GREY, size=20)
d.text((M + 34, y + 76), '1.49% to 1.34%', font=F(44, 650), fill=INK)
text(d, (M + 34, y + 150), '5% excess premium, as remaining duration fell from 132 to 97 days.', F(24, 400), GREY, bw - 68, 36)
text(d, (M + 34, y + 274), 'Cheaper, because time erodes option value.', F(24, 600), INK, bw - 68, 36)
x1 = M + bw + 22
navy(d, (x1, y, W - M, y + bh))
kicker(d, (x1 + 34, y + 34), 'DECEMBER 2027', fill=LIGHTK, size=20)
d.text((x1 + 34, y + 76), '3.51% to 3.81%', font=F(44, 650), fill=WHITE)
text(d, (x1 + 34, y + 150), '5% excess premium, which rose despite fewer days remaining.', F(24, 400), LIGHTK, bw - 68, 36)
text(d, (x1 + 34, y + 274), 'Dearer, as the price of risk rose.', F(24, 600), WHITE, bw - 68, 36)
y += bh + 34
text(d, (M, y), 'Resilience allocations need to adapt as the price of risk changes.', F(32, 600), BLUE, W - 2*M, 42)
s.footer(); slides.append(s)

# 5 Blend
s = Slide(A, 5, T); d = s.d
y = s.head('THE BLEND OF STRATEGIES', 'Three components work together.')
y += 50
items = [('Bought puts', 'The base of the downside protection.'),
         ('Varying duration', 'Protection held across different expiries, so cover does not lapse at one point in time.'),
         ('Selective covered calls', 'Sold to help offset the cost of protection.')]
for i, (h, b) in enumerate(items):
    lines = wrap(d, b, F(25, 400), W - 2*M - 140)
    ch = 92 + 36*len(lines)
    card(d, (M, y, W - M, y + ch))
    d.text((M + 36, y + 22), str(i + 1), font=F(64, 500), fill=BLUE)
    d.text((M + 104, y + 30), h, font=F(30, 600), fill=INK)
    text(d, (M + 104, y + 76), b, F(25, 400), GREY, W - 2*M - 140, 36)
    y += ch + 20
y += 12
bw = (W - 2*M - 22) // 2
dashed_box(d, (M, y, M + bw, y + 170))
kicker(d, (M + 34, y + 30), 'THE BENEFIT', fill=GREY, size=20)
text(d, (M + 34, y + 72), 'Lower net cost of protection', F(27, 600), GREY, bw - 68, 38)
navy(d, (M + bw + 22, y, W - M, y + 170))
kicker(d, (M + bw + 56, y + 30), 'THE TRADE-OFF', fill=LIGHTK, size=20)
text(d, (M + bw + 56, y + 72), 'Upside is capped when calls are sold', F(27, 600), WHITE, bw - 68, 38)
s.footer(); slides.append(s)

# 6 Evidence
s = Slide(A, 6, T); d = s.d
y = s.head('THE EVIDENCE', 'How has the RPR Unit held up in market falls?', size=60)
y = text(d, (M, y + 34), 'One RPR Unit is a 5% portfolio allocation. Across four historical Australian equity declines of at least 7%, average loss mitigation was:', F(26, 400), INK, W - 2*M, 39)
y += 26
bw = (W - 2*M - 22) // 2
for i, (num, lab) in enumerate([('~36%', 'Class A'), ('~39%', 'Class B')]):
    x0 = M + i*(bw + 22)
    card(d, (x0, y, x0 + bw, y + 230))
    d.text((x0 + 34, y + 34), num, font=F(84, 650), fill=BLUE)
    kicker(d, (x0 + 36, y + 160), lab.upper(), fill=GREY, size=21)
y += 254
text(d, (M, y), 'Past performance is not a reliable indicator of future performance.', F(21, 400), GREY, W - 2*M, 30)
y += 64
navy(d, (M, y, W - M, y + 200))
kicker(d, (M + 40, y + 34), 'STEWARDSHIP', fill=LIGHTK, size=20)
text(d, (M + 40, y + 76), 'Good stewardship of retirement savings should not depend on predicting the next major market fall.', F(28, 600), WHITE, W - 2*M - 80, 42)
s.footer(); slides.append(s)

# 7 Final
s = Slide(A, 7, T); d = s.d
s.im.paste(A['logo_big'], (90, 72))
y = text(d, (M, 262), 'Read the full article on\nGFM Review.', F(64, 620), INK, W - 2*M, 72)
y = text(d, (M, y + 34), "Including Gyrostat's five-pillar framework, the option pricing data and the full RPR Unit results.", F(27, 400), INK, W - 2*M, 42)
y += 46
navy(d, (M, y, W - M, y + 360))
kicker(d, (M + 48, y + 52), 'READ THE ARTICLE', fill=LIGHTK, size=21)
url = 'www.gfmreview.com/featured/\ndecember-retirement-portfolio-\nresilience-assessment-the-price-\nof-risk-changes-the-need-for-\nresilience-remains'
text(d, (M + 48, y + 96), url, F(31, 600), WHITE, W - 2*M - 96, 46)
y += 400
text(d, (M, y), 'Follow GFM Review for monthly coverage of Retirement Portfolio Resilience and global financial markets.', F(27, 400), INK, W - 2*M, 42)
d.line([(M, 1168), (W - M, 1168)], fill=RULE, width=2)
text(d, (M, 1198), 'Source: Gyrostat Capital Management, December Retirement Portfolio Resilience Assessment, published on GFM Review on 18 December 2026. Prepared for Australian wholesale clients. General information only, not financial advice. 7 / 7', F(18, 400), GREY, W - 2*M, 27)
slides.append(s)

paths = []
for i, s in enumerate(slides, 1):
    p = os.path.join(OUT, f'gyrostat-resilience_23dec_slide{i}.png'); s.im.save(p); paths.append(p)
for j, i in enumerate([1, 3, 4, 6], 1):
    slides[i-1].im.save(os.path.join(OUT, f'gyrostat-resilience_23dec_x4_slide{j}.png'))
slides[0].im.save(os.path.join(OUT, 'gyrostat-resilience_23dec.pdf'), save_all=True, append_images=[s.im for s in slides[1:]], resolution=150)
print('ok', OUT)
