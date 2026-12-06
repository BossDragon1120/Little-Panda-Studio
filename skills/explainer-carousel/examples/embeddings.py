"""Embeddings + cosine similarity, for a layman (AI CONCEPTS). 2-slide post Dana asked for (2026-12-06):
a teaser hook, then one infographic. Dana wants posts funny enough to earn likes and saves.

Look: "dating-app" - AI runs a dating app for words. The embedding model writes every word's profile
(a list of numbers = an arrow), and cosine similarity is the matchmaker (how closely two arrows point
the same way). Pizza + tacos = it's a match; pizza + pineapple = it's complicated; pizza + taxes = swiped left.
Hot pink to peach gradient with faint hearts, a white app card, Fredoka (rounded app type) heads, Inter body.
With BG set, Dana's photo replaces the gradient and the white app card sits on it.

The arrows are drawn in 2D and every score on the slide is the real cosine of the drawn angle
(pizza 50 deg, tacos 75, pineapple 110, taxes -40). Real embeddings have hundreds to thousands of numbers;
the slide says the drawing is a 2D illustration.

Sources:
  - OpenAI, "Vector embeddings" guide: an embedding is a list of numbers; the distance between two vectors
    measures relatedness; used for search, recommendations, clustering; cosine similarity recommended.
    https://developers.openai.com/api/docs/guides/embeddings
  - Google Machine Learning Crash Course, "Embeddings": similar items sit close together in embedding space;
    cosine as a similarity measure. https://developers.google.com/machine-learning/crash-course/embeddings
Render (2 slides):
  MIN_SLIDES=2 python3 ../explainer_carousel.py embeddings.py --out out/emb
"""
import os, math, random
from PIL import ImageFilter
from explainer_carousel import *

FD = os.environ.get('FONT_DIR', os.path.expanduser('~/dd-fonts'))
def F(s, w=600): return ImageFont.truetype(f'{FD}/fontsource-fredoka/files/fredoka-latin-{w}-normal.woff', s)
def LOGO(s): return ImageFont.truetype(f'{FD}/fontsource-pacifico/files/pacifico-latin-400-normal.woff', s)

PINK, CORAL, PEACH = (236, 46, 108), (255, 98, 120), (255, 170, 110)
INKC, GREY, SOFT, CARDW = (40, 22, 48), (120, 104, 128), (252, 236, 242), (255, 255, 255)
PURPLE, GREEN, AMBER = (110, 70, 230), (22, 150, 96), (214, 128, 0)
L, R = 70, 1010
BOX = (30, 200, 1050, 1700)


def heart(d, cx, cy, s, col):
    """A filled heart, s = half width."""
    r = s * 0.52
    d.ellipse((cx - s, cy - s * 0.62, cx - s + 2 * r, cy - s * 0.62 + 2 * r), fill=col)
    d.ellipse((cx + s - 2 * r, cy - s * 0.62, cx + s, cy - s * 0.62 + 2 * r), fill=col)
    d.polygon(((cx - s * 0.97, cy - s * 0.05), (cx + s * 0.97, cy - s * 0.05), (cx, cy + s * 0.95)), fill=col)


def xmark(d, cx, cy, s, col, w=8):
    d.line((cx - s, cy - s, cx + s, cy + s), fill=col, width=w); d.line((cx - s, cy + s, cx + s, cy - s), fill=col, width=w)


def base():
    p = os.environ.get('BG')
    if p and os.path.exists(p):
        im = ImageOps.exif_transpose(Image.open(p)).convert('RGB'); s = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
        cx, cy = float(os.environ.get('CROP_X', 0.5)), float(os.environ.get('CROP_Y', 0.5))
        l = int((im.width - W) * cx); t = int((im.height - H) * cy); bg = im.crop((l, t, l + W, t + H)).convert('RGBA')
    else:
        bg = Image.new('RGB', (W, H)); px = bg.load()
        for y in range(H):
            k = y / (H - 1)
            a, b, u = (PINK, CORAL, k * 2) if k < 0.5 else (CORAL, PEACH, k * 2 - 1)
            col = tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))
            for x in range(W): px[x, y] = col
        bg = bg.convert('RGBA'); hl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dh = ImageDraw.Draw(hl)
        rnd = random.Random(11)
        for _ in range(60):
            heart(dh, rnd.randrange(W), rnd.randrange(H), rnd.choice((14, 20, 28, 40)), (255, 255, 255, rnd.choice((40, 60, 80))))
        bg = Image.alpha_composite(bg, hl)
    x0, y0, x1, y1 = fit_safe(BOX); x0 -= 22; x1 += 22; y0 -= 22; y1 += 22
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 14), 46, fill=(90, 0, 40, 110))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(18)))
    ImageDraw.Draw(bg).rounded_rectangle((x0, y0, x1, y1), 46, fill=CARDW)
    return bg


def chrome(d, i, n):
    T(d, (L, 250), 'wordmatch', LOGO(50), PINK, 1, 'lm')
    heart(d, L + tw('wordmatch', LOGO(50)) + 34, 252, 18, PINK)
    T(d, (R, 250), f'AI CONCEPTS  ·  {i + 1} / {n}', F(30, 600), GREY, 1, 'rm')
    d.line((L, 300, R, 300), fill=(240, 220, 230), width=3)


META = {'series': 'AI CONCEPTS', 'output': 'out/emb', 'base': base, 'chrome': chrome, 'box': BOX}


def pill(d, x, y, text, f, fg, bg, padx=26, h=None):
    h = h or int(f.size * 1.6); w = tw(text, f) + 2 * padx
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=bg); T(d, (x + padx, y + h / 2), text, f, fg, 1, 'lm')
    return x + w


def s_hook(d, t):
    y = 360
    for ln, col in (('AI RUNS A', INKC), ('DATING APP', PINK), ('FOR WORDS.', PINK)):
        T(d, (L, y), ln, F(136, 700), col, 1); y += 150
    # profile card: PIZZA, looking for love
    cx0, cy0, cx1, cy1 = L, y + 50, R, y + 520
    d.rounded_rectangle((cx0 + 6, cy0 + 12, cx1 + 6, cy1 + 12), 40, fill=(240, 210, 222))
    d.rounded_rectangle((cx0, cy0, cx1, cy1), 40, fill=SOFT, outline=(246, 196, 214), width=4)
    # a cartoon pizza slice as the profile picture
    px, py = cx0 + 60, cy0 + 60
    d.polygon(((px, py + 20), (px + 260, py + 20), (px + 130, py + 300)), fill=(255, 196, 84))
    d.rounded_rectangle((px - 10, py, px + 270, py + 48), 24, fill=(214, 140, 60))
    for ox, oy in ((70, 90), (170, 100), (125, 170), (110, 240)):
        d.ellipse((px + ox - 22, py + oy - 22, px + ox + 22, py + oy + 22), fill=(214, 60, 48))
    tx = cx0 + 380
    T(d, (tx, cy0 + 70), 'Pizza, 7', F(76, 700), INKC, 1)
    T(d, (tx, cy0 + 160), '1 mile away · cheesy', S(38, 500), GREY, 1)
    para(d, DONE, 0, tx, cy0 + 220, 'Into: parties, Friday nights, being shared. Looking for my perfect match.', S(38, 600), INKC, cx1 - tx - 40, 50)
    # swipe buttons
    by = cy1 - 6
    for bx, kind in ((cx0 + 330, 'x'), (cx1 - 330, 'h')):
        d.ellipse((bx - 62, by - 62, bx + 62, by + 62), fill=CARDW, outline=(240, 200, 214), width=4)
        if kind == 'x': xmark(d, bx, by, 24, GREY, 10)
        else: heart(d, bx, by + 2, 32, PINK)
    yb = cy1 + 96
    T(d, (L, yb), 'Who will Pizza match with?', F(60, 600), INKC, 1)
    yb += 96; assert yb + 96 < BOX[3] - 20, yb
    d.rounded_rectangle((L, yb, L + 700, yb + 96), 48, fill=PINK)
    T(d, (L + 44, yb + 48), 'SWIPE TO SEE THE MATCHES', F(40, 700), CARDW, 1, 'lm')
    arrow(d, L + 600, yb + 48, L + 664, yb + 48, CARDW, 1, w=7, head=20)


WORDS = (('PIZZA', 50, PINK), ('TACOS', 75, GREEN), ('PINEAPPLE', 110, AMBER), ('TAXES', -40, GREY))


def score(a, b): return math.cos(math.radians(a - b))


def step(d, y, n, head, rest):
    """Numbered step heading on one line: pink lead words, ink rest."""
    pill(d, L, y + 4, n, F(36, 700), CARDW, PINK, 20)
    f = F(46, 700); x = L + 72
    T(d, (x, y), head, f, PINK, 1); T(d, (x + tw(head + ' ', f), y), rest, f, INKC, 1)


def s_info(d, t):
    T(d, (L, 336), 'EMBEDDINGS + COSINE SIMILARITY, EXPLAINED', F(30, 600), GREY, 1, 'lm')
    T(d, (L, 372), 'HOW AI PLAYS MATCHMAKER', fit(lambda s: F(s, 700), 'HOW AI PLAYS MATCHMAKER', R - L, 92), INKC, 1)
    # step 1: the embedding model writes the profile
    step(d, 500, '1', 'The embedding model', 'writes the profiles.')
    y = para(d, DONE, 0, L, 580, 'It turns each word into a list of numbers that captures its meaning. Picture that list as an arrow. Similar meanings point the same way.', S(37, 500), INKC, 500, 48)
    T(d, (L, y + 18), 'PIZZA = [0.64, 0.77, …]', M(30, 700), PURPLE, 1)
    # the map: arrows from one origin (a 2D drawing of the idea)
    bx0, by0, bx1, by1 = 600, 576, R, 900
    d.rounded_rectangle((bx0, by0, bx1, by1), 30, fill=SOFT)
    ox, oy, rr = 805, 790, 150
    d.line((bx0 + 20, oy, bx1 - 20, oy), fill=(236, 210, 222), width=2); d.line((ox, by0 + 20, ox, by1 - 20), fill=(236, 210, 222), width=2)
    lab = {'PIZZA': ((14, 0), 'lm'), 'TACOS': ((12, -4), 'lm'), 'PINEAPPLE': ((0, -12), 'mb'), 'TAXES': ((-6, 6), 'rt')}
    ln = {'PIZZA': 0.8, 'TACOS': 1.0, 'PINEAPPLE': 1.0, 'TAXES': 0.62}   # arrow lengths: only the direction matters
    for w_, ang, col in WORDS:
        a = math.radians(ang); ex, ey = ox + ln[w_] * rr * math.cos(a), oy - ln[w_] * rr * math.sin(a)
        arrow(d, ox, oy, ex, ey, col, 1, w=7, head=22)
        (dx, dy), anc = lab[w_]
        T(d, (ex + dx, ey + dy), w_, F(30, 700), col, 1, anc)
    d.ellipse((ox - 8, oy - 8, ox + 8, oy + 8), fill=INKC)
    # step 2: cosine similarity is the matchmaker
    step(d, 918, '2', 'Cosine similarity', 'is the matchmaker.')
    y = para(d, DONE, 0, L, 994, 'It checks the angle between two arrows. Same direction scores 1, a perfect match. A right angle scores 0: nothing in common.', S(37, 500), INKC, R - L, 48) + 16
    rows = (('TACOS', GREEN, "IT'S A MATCH!", 'h'), ('PINEAPPLE', AMBER, "IT'S COMPLICATED", 'q'), ('TAXES', GREY, 'SWIPED LEFT', 'x'))
    ang = {w_: a for w_, a, _ in WORDS}
    for w_, col, verdict, kind in rows:
        d.rounded_rectangle((L, y, R, y + 74), 37, fill=SOFT)
        T(d, (L + 28, y + 37), f'PIZZA + {w_}', F(34, 700), INKC, 1, 'lm')
        T(d, (L + 400, y + 37), f'{score(50, ang[w_]):.2f}', M(36, 800), col, 1, 'lm')
        T(d, (R - 84, y + 37), verdict, F(34, 700), col, 1, 'rm')
        if kind == 'h': heart(d, R - 46, y + 39, 21, PINK)
        elif kind == 'x': xmark(d, R - 46, y + 39, 14, GREY, 7)
        else: T(d, (R - 46, y + 37), '?', F(46, 700), AMBER, 1, 'mm')
        y += 86
    # where you've already met it
    y += 10; f = S(34, 600)
    tip = 'Same trick behind "you might also like" picks, search that gets what you mean, and chatbots finding the right page to answer you.'
    h = 40 + len(wrap(tip, f, R - L - 60)) * 44
    d.rounded_rectangle((L, y, R, y + h), 30, fill=INKC)
    para(d, DONE, 0, L + 30, y + 22, tip, f, CARDW, R - L - 60, 44)
    y += h + 24
    T(d, (L, y), 'Drawn in 2D for fun. Real profiles have hundreds to thousands of numbers.', S(26, 500), GREY, 1)
    T(d, (L, y + 38), 'SOURCES: OPENAI EMBEDDINGS GUIDE · GOOGLE ML CRASH COURSE', M(22, 700), GREY, 1)
    assert y + 66 < BOX[3], y + 66


SLIDES = [s_hook, s_info]
