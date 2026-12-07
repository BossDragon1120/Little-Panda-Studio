#!/usr/bin/env python3
"""AI Vocab still: Machine learning vs. neural networks (families of ML). 1080x1920 PNG."""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FD = os.path.expanduser('~/dd-fonts')
BG = sys.argv[1]; OUT = sys.argv[2]
PX0, PY0, PX1, PY1 = 40, 250, 984, 1510
X0, X1 = 84, 940
INK = (18, 26, 44); DIM = (92, 102, 122); ACC = (79, 70, 229); ACC2 = (236, 120, 40)
GOOD = (16, 150, 105); RED = (214, 60, 60); LINE = (196, 202, 214); WHITE = (255, 255, 255)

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
im = Image.open(BG).convert('RGB'); s = max(W / im.width, H / im.height)
im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1)); l = (im.width - W) // 2; tp = (im.height - H) // 2
bg = im.crop((l, tp, l + W, tp + H))
shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
for y in range(0, 300): sd.line((0, y, W, y), fill=(0, 0, 0, int(120 * (1 - y / 300))))
base = Image.alpha_composite(bg.convert('RGBA'), shade)
region = bg.crop((PX0, PY0, PX1, PY1)).filter(ImageFilter.GaussianBlur(28))
frost = Image.alpha_composite(region.convert('RGBA'), Image.new('RGBA', region.size, (250, 250, 253, 222)))
mask = Image.new('L', region.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, region.width - 1, region.height - 1), 44, fill=255)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((PX0, PY0 + 14, PX1, PY1 + 14), 44, fill=(0, 0, 0, 70))
base = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(20)))
base.paste(frost, (PX0, PY0), mask)
d = ImageDraw.Draw(base)
d.rounded_rectangle((PX0, PY0, PX1, PY1), 44, outline=WHITE, width=3)

# ---- chrome above panel ----
d.text((X0 - 20, 200), 'AI VOCAB', font=M(30, 800), fill=WHITE, anchor='lm')
d.text((X1 + 20, 200), 'ML VS. NEURAL NETS', font=M(26, 700), fill=(225, 228, 240), anchor='rm')

# ---- headline ----
d.text((X0, 272), 'NEURAL NETS ARE', font=D(96), fill=INK)
d.text((X0, 378), 'JUST ONE FAMILY.', font=D(96), fill=ACC)

# ---- outer "Machine learning" container ----
BX0, BY0, BX1, BY1 = X0 - 14, 512, X1 + 14, 1488
d.rounded_rectangle((BX0, BY0, BX1, BY1), 30, fill=(255, 255, 255, 120), outline=INK, width=4)
d.text((BX0 + 26, BY0 + 22), 'MACHINE LEARNING', font=D(52), fill=INK)
d.text((BX0 + 26, BY0 + 92), 'Computers learn from examples, not hand-written rules.', font=S(28, 600), fill=DIM)

# ---- featured: neural networks with deep learning nested ----
NX0, NY0, NX1, NY1 = BX0 + 22, BY0 + 140, BX1 - 22, BY0 + 376
d.rounded_rectangle((NX0, NY0, NX1, NY1), 22, fill=(238, 237, 253), outline=ACC, width=4)
d.text((NX0 + 24, NY0 + 18), 'NEURAL NETWORKS', font=D(48), fill=ACC)
for i, ln in enumerate(wrap('Layers of tiny "neurons" that tune themselves, loosely like a brain.', S(28, 600), 470)):
    d.text((NX0 + 24, NY0 + 78 + i * 36), ln, font=S(28, 600), fill=INK)
# mini network drawing
cols = [(NX1 - 250, 3), (NX1 - 160, 4), (NX1 - 70, 2)]
pts = []
for cx, n in cols:
    top = NY0 + 18; span = 132
    pts.append([(cx, top + span * (k + 0.5) / n) for k in range(n)])
for a_, b_ in zip(pts, pts[1:]):
    for p in a_:
        for q in b_: d.line((p, q), fill=(167, 160, 240), width=3)
for layer in pts:
    for (cx, cy) in layer: d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill=WHITE, outline=ACC, width=4)
# nested deep learning
DX0, DY0, DX1, DY1 = NX0 + 22, NY0 + 166, NX1 - 22, NY1 - 16
d.rounded_rectangle((DX0, DY0, DX1, DY1), 16, fill=ACC)
d.text((DX0 + 20, (DY0 + DY1) / 2), 'DEEP LEARNING', font=D(38), fill=WHITE, anchor='lm')
d.text((DX0 + 236, (DY0 + DY1) / 2), '= MANY layers. Powers ChatGPT.', font=S(27, 700), fill=WHITE, anchor='lm')

# ---- other families: 2 x 3 grid ----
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

FAM = [
    ('STRAIGHT LINES', 'Linear regression', 'Find the straight line that fits the dots.', ic_line, ACC2),
    ('DECISION TREES', 'Random forest, XGBoost', 'Like 20 questions: yes or no?', ic_tree, GOOD),
    ('NEAREST NEIGHBORS', 'k-NN', 'Copy what your closest look-alikes did.', ic_knn, ACC),
    ('BOUNDARY DRAWERS', 'Support vector machines', 'Draw the widest gap between two groups.', ic_svm, INK),
    ('ODDS CALCULATORS', 'Naive Bayes', 'Weighs the odds, like a spam filter does.', ic_prob, ACC),
    ('GROUP FINDERS', 'Clustering (k-means)', 'Sorts a messy pile into groups, no labels.', ic_clu, ACC2),
]
GX0, GX1 = NX0, NX1; GY0 = NY1 + 16; gap = 14
cw = (GX1 - GX0 - gap) / 2; ch = 150
for i, (name, tech, line, icon, col) in enumerate(FAM):
    r, c = divmod(i, 2)
    x0 = GX0 + c * (cw + gap); y0 = GY0 + r * (ch + gap)
    d.rounded_rectangle((x0, y0, x0 + cw, y0 + ch), 18, fill=WHITE, outline=LINE, width=3)
    icon(col, int(x0 + cw - 50), int(y0 + 42))
    d.text((x0 + 18, y0 + 12), name, font=D(34), fill=INK)
    d.text((x0 + 18, y0 + 60), tech.upper(), font=M(17, 700), fill=DIM)
    for k, ln in enumerate(wrap(line, S(25, 600), cw - 36)[:2]):
        d.text((x0 + 18, y0 + 86 + k * 30), ln, font=S(25, 600), fill=INK)
RY0 = GY0 + 3 * ch + 2 * gap + 14; RY1 = RY0 + 80
d.rounded_rectangle((GX0, RY0, GX1, RY1), 18, fill=WHITE, outline=LINE, width=3)
d.text((GX0 + 18, (RY0 + RY1) / 2), 'TRIAL & ERROR', font=D(34), fill=INK, anchor='lm')
d.text((GX0 + 222, RY0 + 14), 'REINFORCEMENT LEARNING', font=M(17, 700), fill=DIM)
d.text((GX0 + 222, RY0 + 38), 'Learns from rewards, like training a dog.', font=S(25, 600), fill=INK)
# trophy-ish reward star
cx, cy = GX1 - 46, (RY0 + RY1) / 2
d.polygon([(cx + 24 * math.cos(math.radians(-90 + 36 * k)) * (1 if k % 2 == 0 else 0.45), cy + 24 * math.sin(math.radians(-90 + 36 * k)) * (1 if k % 2 == 0 else 0.45)) for k in range(10)], fill=ACC2)
print('rl bottom', RY1, 'grid bottom', GY0 + 3 * ch + 2 * gap, 'box bottom', BY1)
base.convert('RGB').save(OUT)
