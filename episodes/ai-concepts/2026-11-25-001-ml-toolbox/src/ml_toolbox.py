#!/usr/bin/env python3
"""AI Vocab still: Machine learning vs. neural networks (families of ML). 1080x1920 PNG."""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FD = os.path.expanduser('~/dd-fonts')
BG = sys.argv[1]; OUT = sys.argv[2]
DY = int(os.environ.get('DY', 0))
PX0, PY0, PX1, PY1 = 40, 250 + DY, 984, 1530 + DY
X0, X1 = 84, 940
INK = (18, 26, 44); DIM = (92, 102, 122); ACC = (79, 70, 229); ACC2 = (236, 120, 40)
GOOD = (16, 150, 105); RED = (214, 60, 60); LINE = (196, 202, 214); WHITE = (255, 255, 255)
CA = int(os.environ.get('CARD_A', 255))

def D(s): return ImageFont.truetype(f'{FD}/fontsource-anton/files/anton-latin-400-normal.woff', s)
def M(s, w=700): return ImageFont.truetype(f'{FD}/fontsource-jetbrains-mono/files/jetbrains-mono-latin-{w}-normal.woff', s)
def S(s, w=700): return ImageFont.truetype(f'{FD}/fontsource-inter/files/inter-latin-{w}-normal.woff', s)
def wrap(text, f, maxw):
    out, cur = [], ''
    for w in text.split(' '):
        tt = (cur + ' ' + w).strip()
        if f.getlength(tt) <= maxw: cur = tt
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out

# ---- background: photo + top shade + frosted panel (house look) ----
im = Image.open(BG).convert('RGB')
if os.environ.get('BG_KEEP'): im = im.crop((0, 0, im.width, int(im.height * float(os.environ['BG_KEEP']))))
s = max(W / im.width, H / im.height)
im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1)); l = (im.width - W) // 2; tp = (im.height - H) // 2
bg = im.crop((l, tp, l + W, tp + H))
shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
for y in range(0, 300): sd.line((0, y, W, y), fill=(0, 0, 0, int(120 * (1 - y / 300))))
base = Image.alpha_composite(bg.convert('RGBA'), shade)
region = bg.crop((PX0, PY0, PX1, PY1)).filter(ImageFilter.GaussianBlur(int(os.environ.get('BLUR', 28))))
frost = Image.alpha_composite(region.convert('RGBA'), Image.new('RGBA', region.size, (250, 250, 253, int(os.environ.get('WASH', 222)))))
mask = Image.new('L', region.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, region.width - 1, region.height - 1), 44, fill=255)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((PX0, PY0 + 14, PX1, PY1 + 14), 44, fill=(0, 0, 0, 70))
base = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(20)))
base.paste(frost, (PX0, PY0), mask)
d = ImageDraw.Draw(base)
d.rounded_rectangle((PX0, PY0, PX1, PY1), 44, outline=WHITE, width=3)


OV = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(OV)
# ---- chrome above panel ----
d.text((X0 - 20, 200), 'AI VOCAB', font=M(30, 800), fill=WHITE, anchor='lm')
d.text((X1 + 20, 200), 'ML VS. NEURAL NETS', font=M(26, 700), fill=(225, 228, 240), anchor='rm')

# ---- takeaway headline ----
d.text((X0, 272), 'MACHINE LEARNING', font=D(96), fill=INK)
d.text((X0, 378), 'IS A TOOLBOX.', font=D(76), fill=ACC)
d.text((X0, 478), 'Every tool below is machine learning. Neural nets are just one.', font=S(26, 700), fill=INK)

def ic_line(c, x, y):   # scatter + best-fit line
    for dx, dy in [(-24, 14), (-10, 4), (4, -2), (16, -14), (-18, -6), (10, 10)]:
        d.ellipse((x + dx - 5, y + dy - 5, x + dx + 5, y + dy + 5), fill=DIM)
    d.line((x - 34, y + 22, x + 32, y - 24), fill=c, width=5)
def ic_tree(c, x, y):
    d.line((x, y - 20, x - 22, y + 4), fill=c, width=4); d.line((x, y - 20, x + 22, y + 4), fill=c, width=4)
    d.line((x - 22, y + 4, x - 32, y + 24), fill=c, width=4); d.line((x - 22, y + 4, x - 12, y + 24), fill=c, width=4)
    for px, py in [(x, y - 20), (x - 22, y + 4), (x + 22, y + 4), (x - 32, y + 24), (x - 12, y + 24)]:
        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=c)
def ic_knn(c, x, y):
    d.ellipse((x - 26, y - 26, x + 26, y + 26), outline=c, width=4)
    d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=ACC2)
    for dx, dy in [(-14, -10), (14, -8), (2, 16), (-38, 18), (36, 20)]:
        d.ellipse((x + dx - 5, y + dy - 5, x + dx + 5, y + dy + 5), fill=DIM)
def ic_svm(c, x, y):
    for dx, dy in [(-30, -16), (-20, 4), (-34, 14)]: d.ellipse((x + dx - 6, y + dy - 6, x + dx + 6, y + dy + 6), fill=ACC)
    for dx, dy in [(26, -14), (34, 6), (20, 18)]: d.ellipse((x + dx - 6, y + dy - 6, x + dx + 6, y + dy + 6), fill=ACC2)
    d.line((x, y - 28, x, y + 28), fill=c, width=5)
    for xx in (x - 10, x + 10):
        for yy in range(y - 28, y + 28, 10): d.line((xx, yy, xx, yy + 5), fill=LINE, width=3)
def ic_prob(c, x, y):
    for i, h in enumerate([18, 40, 28, 12]):
        d.rounded_rectangle((x - 32 + i * 17, y + 24 - h, x - 20 + i * 17, y + 24), 3, fill=c)
    d.text((x + 34, y - 16), '%', font=D(30), fill=DIM, anchor='mm')
def ic_clu(c, x, y):
    for cx, cy, col in [(x - 18, y - 10, ACC), (x + 20, y - 8, ACC2), (x, y + 18, GOOD)]:
        for dx, dy in [(-6, -4), (5, -6), (0, 6), (-8, 6), (8, 3)]:
            d.ellipse((cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4), fill=col)


def ic_nn(c, x, y):
    cols = [(x - 34, 3), (x, 4), (x + 34, 2)]; pts = []
    for cx, n in cols: pts.append([(cx, y - 36 + 72 * (k + 0.5) / n) for k in range(n)])
    for a_, b_ in zip(pts, pts[1:]):
        for p in a_:
            for q in b_: d.line((p, q), fill=(167, 160, 240), width=2)
    for layer in pts:
        for (cx, cy) in layer: d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=WHITE, outline=c, width=3)
def ic_rl(c, x, y):
    d.polygon([(x + 26 * math.cos(math.radians(-90 + 36 * k)) * (1 if k % 2 == 0 else 0.45), y + 26 * math.sin(math.radians(-90 + 36 * k)) * (1 if k % 2 == 0 else 0.45)) for k in range(10)], fill=c)

def row(y0, h, name, tech, good, seen, icon, col, featured=False):
    x0, x1 = X0 + 4, X1 - 4
    if featured: d.rounded_rectangle((x0, y0, x1, y0 + h), 22, fill=(238, 237, 253, CA), outline=ACC, width=4)
    else: d.rounded_rectangle((x0, y0, x1, y0 + h), 20, fill=WHITE + (CA,), outline=LINE, width=3)
    d.ellipse((x0 + 18, y0 + 18, x0 + 108, y0 + 108), fill=(255, 255, 255, 235) if featured else (243, 244, 248, 235))
    icon(col, x0 + 63, y0 + 63)
    tx = x0 + 128
    d.text((tx, y0 + 10), name, font=D(40), fill=ACC if featured else INK)
    nw = D(40).getlength(name)
    d.text((tx + nw + 16, y0 + 26), tech, font=M(18, 700), fill=DIM)
    d.text((tx, y0 + 56), good, font=S(26, 600), fill=INK)
    d.text((tx, y0 + 90), 'SEEN IN', font=M(20, 800), fill=col if col != INK else ACC)
    d.text((tx + 100, y0 + 87), seen, font=S(26, 700), fill=INK)

FX0, FY0, FX1, FY1 = X0 - 18, 540, X1 + 18, 1460
d.rounded_rectangle((FX0, FY0, FX1, FY1), 28, fill=(255, 255, 255, 0), outline=INK, width=5)
tab = 'ALL OF THESE = MACHINE LEARNING'; tf = M(24, 800); twd = tf.getlength(tab) + 36
d.rounded_rectangle((FX0 + 24, FY0 - 22, FX0 + 24 + twd, FY0 + 22), 22, fill=INK)
d.text((FX0 + 24 + twd / 2, FY0), tab, font=tf, fill=WHITE, anchor='mm')
y = 576
row(y, 200, 'NEURAL NETWORKS', '', 'Messy stuff: photos, voices, language.', 'ChatGPT, Face ID, Siri', ic_nn, ACC, True)
DX0, DY0, DX1, DY1 = X0 + 22, y + 136, X1 - 22, y + 186
d.rounded_rectangle((DX0, DY0, DX1, DY1), 14, fill=ACC)
d.text((DX0 + 18, (DY0 + DY1) / 2), 'DEEP LEARNING', font=D(34), fill=WHITE, anchor='lm')
d.text((DX0 + 214, (DY0 + DY1) / 2), '= neural nets with MANY layers', font=S(26, 700), fill=WHITE, anchor='lm')

FAM = [
    ('DECISION TREES', 'RANDOM FOREST', 'Yes/no calls from a spreadsheet.', 'Loan approvals, fraud alerts', ic_tree, GOOD),
    ('STRAIGHT LINES', 'LINEAR REGRESSION', 'Predicting a number from a trend.', 'Home price estimates', ic_line, ACC2),
    ('LOOK-ALIKES', 'NEAREST NEIGHBORS', 'Finding things similar to this one.', '"You might also like..."', ic_knn, ACC),
    ('GROUP FINDERS', 'CLUSTERING', 'Sorting things with no labels.', 'Customer groups for ads', ic_clu, ACC2),
    ('TRIAL & ERROR', 'REINFORCEMENT', 'Learning from rewards, like a dog.', 'Game-playing AI', ic_rl, GOOD),
]
y = 576 + 200 + 12; h = 124; gap = 8
for f in FAM:
    row(y, h, *f); y += h + gap
print('rows end', y - gap)
d.text((X0, FY1 + 12), 'THE HYPE IS ONE TOOL. THE BOX IS BIGGER.', font=D(40), fill=INK)
print('end', y + 6 + 56)
base.alpha_composite(OV, (0, DY)) if DY >= 0 else None
base.convert('RGB').save(OUT)
