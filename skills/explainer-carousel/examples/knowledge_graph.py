"""Knowledge graph terms, for a layman (AI CONCEPTS). 2-slide post Dana asked for (2026-12-06): a teaser hook,
then one infographic that names the key terms: node (entity), edge (relationship), property, triple.
Dana wanted it funny enough that people like and save it, and the word "edges" on the slide.

Look: "conspiracy-board" - a detective's corkboard. Things are pinned index cards, relationships are the
red string between them, properties are yellow sticky notes. The example is a whodunit: who's after the
mango smoothie on the cafe table? (It's the cat. It's always the cat.) Dana's photo (bg-cat-smoothie.jpg): a white
cat beside a mango smoothie at a mountain cafe; with BG set it is the full-bleed background and the suspect's polaroids.
Fonts: Anton heads, Permanent Marker for the handwritten string labels, Special Elite (typewriter) for case
file labels, Inter body.

Sources (every fact on screen):
  - Google, "Introducing the Knowledge Graph: things, not strings" (Amit Singhal, May 16 2012): the Knowledge
    Graph powers the info box beside search results. https://blog.google/products/search/introducing-knowledge-graph-things-not/
  - Node / edge / property / triple are the standard terms (property graphs; RDF's subject-predicate-object
    triple, W3C RDF 1.1 Concepts). https://www.w3.org/TR/rdf11-concepts/
Render (2 slides):
  MIN_SLIDES=2 python3 ../explainer_carousel.py knowledge_graph.py --out out/kg
  PALETTE=... BG=/path/photo.jpg  (a photo replaces the cork; the case-file paper stays)
"""
import os, random
from PIL import ImageFilter
from explainer_carousel import *

FD = os.environ.get('FONT_DIR', os.path.expanduser('~/dd-fonts'))
def PM(s): return ImageFont.truetype(f'{FD}/fontsource-permanent-marker/files/permanent-marker-latin-400-normal.woff', s)
def TY(s): return ImageFont.truetype(f'{FD}/fontsource-special-elite/files/special-elite-latin-400-normal.woff', s)

# cork, case-file paper, ink, string red, sticky yellow, faded pencil, index-card white
CORK, CORK2, PAPER, INK, RED, STICKY, FADE, CARD = (170, 124, 78), (128, 88, 52), (247, 240, 222), (38, 32, 30), (196, 30, 42), (255, 226, 92), (128, 116, 100), (255, 253, 246)
L, R = 70, 1010
BOX = (30, 200, 1050, 1700)


def base():
    """Corkboard full bleed (or Dana's photo), with a pinned case-file sheet where the text layer lands."""
    p = os.environ.get('BG')
    if p and os.path.exists(p):
        im = ImageOps.exif_transpose(Image.open(p)).convert('RGB'); s = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
        cx, cy = float(os.environ.get('CROP_X', 0.5)), float(os.environ.get('CROP_Y', 0.5))
        l = int((im.width - W) * cx); t = int((im.height - H) * cy); bg = im.crop((l, t, l + W, t + H)).convert('RGBA')
    else:
        rnd = random.Random(7)
        bg = Image.new('RGB', (W, H), CORK); d = ImageDraw.Draw(bg)
        for _ in range(26000):   # cork grain: dark and light flecks
            x, y = rnd.randrange(W), rnd.randrange(H); r = rnd.choice((1, 1, 2, 2, 3))
            col = CORK2 if rnd.random() < 0.55 else (206, 162, 110)
            d.ellipse((x - r, y - r, x + r, y + r), fill=col)
        bg = bg.filter(ImageFilter.GaussianBlur(0.8)).convert('RGBA')
        # vignette
        v = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(v)
        for k in range(40): dv.rectangle((k * 9, k * 12, W - k * 9, H - k * 12), fill=int(150 - k * 3.7))
        bg = Image.composite(Image.new('RGBA', (W, H), (40, 24, 12, 255)), bg, v.filter(ImageFilter.GaussianBlur(40)).point(lambda a: a // 2))
        # stray clues around the edges: a torn note and loose string
        d = ImageDraw.Draw(bg)
        d.line((0, 120, 260, 60, 520, 150), fill=RED, width=5)
        d.line((W, 1780, 760, 1860, 560, 1920), fill=RED, width=5)
        for x, y in ((260, 60), (760, 1860)): pin(d, x, y)
    x0, y0, x1, y1 = fit_safe(BOX); x0 -= 24; x1 += 24; y0 -= 28; y1 += 22
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x0 + 6, y0 + 16, x1 + 6, y1 + 16), fill=(0, 0, 0, 130))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(bg); d.rectangle((x0, y0, x1, y1), fill=PAPER)
    for x, y in ((x0 + 34, y0 + 30), (x1 - 34, y0 + 30)): pin(d, x, y, r=15)
    return bg


def snap(d, box, x, y, w, h):
    """Paste a crop of Dana's photo (box in photo pixels) into the slide at (x, y), size w x h."""
    p = os.environ.get('BG')
    if not (p and os.path.exists(p)): return False
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGBA').crop(box)
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    d._image.paste(im.crop((l, t, l + w, t + h)), (int(x), int(y)))
    return True


CAT_FACE, SMOOTHIE = (180, 470, 490, 780), (505, 425, 755, 680)   # crops in Dana's cat + mango smoothie photo


def pin(d, x, y, col=RED, r=13):
    d.ellipse((x - r + 3, y - r + 5, x + r + 3, y + r + 5), fill=(0, 0, 0, 90))
    d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.ellipse((x - r * 0.5, y - r * 0.6, x - r * 0.05, y - r * 0.15), fill=(255, 255, 255, 170))


def cat(d, cx, cy, s=1.0, col=INK):
    """A line-drawn cat face (the suspect)."""
    w = 4 * s
    d.polygon(((cx - 46 * s, cy - 18 * s), (cx - 40 * s, cy - 66 * s), (cx - 12 * s, cy - 38 * s)), fill=col)
    d.polygon(((cx + 46 * s, cy - 18 * s), (cx + 40 * s, cy - 66 * s), (cx + 12 * s, cy - 38 * s)), fill=col)
    d.ellipse((cx - 52 * s, cy - 46 * s, cx + 52 * s, cy + 44 * s), fill=col)
    for ex in (-20, 20):   # narrowed, unbothered eyes
        d.ellipse((cx + (ex - 10) * s, cy - 12 * s, cx + (ex + 10) * s, cy + 2 * s), fill=STICKY)
        d.line((cx + (ex - 11) * s, cy - 10 * s, cx + (ex + 11) * s, cy - 10 * s), fill=col, width=int(7 * s))
        d.ellipse((cx + (ex - 3) * s, cy - 8 * s, cx + (ex + 3) * s, cy + 2 * s), fill=col)
    d.polygon(((cx - 6 * s, cy + 10 * s), (cx + 6 * s, cy + 10 * s), (cx, cy + 17 * s)), fill=(240, 150, 160))
    for k in (-1, 1):
        for dy in (14, 24):
            d.line((cx + k * 24 * s, cy + dy * s, cx + k * 74 * s, cy + (dy - 8 + (dy - 14)) * s), fill=col, width=int(w * 0.7))


def glass(d, cx, cy, s=1.0, col=INK):
    """A wine glass, snapped."""
    w = int(5 * s)
    d.polygon(((cx - 30 * s, cy - 50 * s), (cx + 30 * s, cy - 50 * s), (cx + 22 * s, cy - 8 * s), (cx, cy + 4 * s), (cx - 22 * s, cy - 8 * s)), outline=col, width=w)
    d.line((cx, cy + 4 * s, cx, cy + 34 * s), fill=col, width=w)
    d.line((cx - 22 * s, cy + 36 * s, cx + 22 * s, cy + 36 * s), fill=col, width=w)
    d.line((cx - 30 * s, cy - 36 * s, cx - 8 * s, cy - 24 * s, cx - 18 * s, cy - 10 * s), fill=RED, width=int(4 * s))   # crack


def card(d, cx, cy, w, h, title, sub=None, icon=None, photo=None):
    """An index card (or a polaroid, when photo is a crop box of Dana's photo) pinned to the board."""
    x0, y0 = cx - w / 2, cy - h / 2
    d.rectangle((x0 + 5, y0 + 8, x0 + w + 5, y0 + h + 8), fill=(0, 0, 0, 60))
    d.rectangle((x0, y0, x0 + w, y0 + h), fill=CARD, outline=(214, 204, 184), width=2)
    foot = 76 if sub else 52
    if photo and snap(d, photo, x0 + 12, y0 + 12, w - 24, h - 24 - foot): icon = None
    if icon: icon(d, cx, cy - 16, 0.62)
    T(d, (cx, y0 + h - (52 if sub else 30)), title, fit(D, title, w - 20, 34), INK, 1, 'mm')
    if sub: T(d, (cx, y0 + h - 20), sub, TY(22), FADE, 1, 'mm')
    pin(d, cx, y0 + 2)


def string(d, a, b, label, lpos=0.5, dy=-26, dx=0):
    """Red string from a to b with a handwritten label riding on it."""
    d.line((a, b), fill=RED, width=6)
    x = a[0] + (b[0] - a[0]) * lpos + dx; y = a[1] + (b[1] - a[1]) * lpos
    f = PM(34); wd = tw(label, f)
    d.rectangle((x - wd / 2 - 10, y + dy - 24, x + wd / 2 + 10, y + dy + 24), fill=PAPER)
    T(d, (x, y + dy), label, f, RED, 1, 'mm')


def sticky(d, x, y, lines, w=210):
    h = 30 + len(lines) * 40
    d.rectangle((x + 4, y + 6, x + w + 4, y + h + 6), fill=(0, 0, 0, 60))
    d.rectangle((x, y, x + w, y + h), fill=STICKY)
    for k, ln in enumerate(lines): T(d, (x + 16, y + 34 + k * 40), ln, PM(28), INK, 1, 'lm')


def chrome(d, i, n):
    T(d, (L, 250), 'AI CONCEPTS', TY(34), INK, 1, 'lm')
    T(d, (R, 250), f'EXHIBIT {i + 1} / {n}', TY(28), RED, 1, 'rm')
    d.line((L, 290, R, 290), fill=INK, width=3); d.line((L, 298, R, 298), fill=INK, width=1)


META = {'series': 'AI CONCEPTS', 'output': 'out/kg', 'base': base, 'chrome': chrome, 'box': BOX}


def s_hook(d, t):
    T(d, (L, 350), 'CASE FILE: HOW AI CONNECTS THE DOTS', TY(32), FADE, 1, 'lm')
    # "knowledge graph" is the point of the post, so it is the biggest thing on the slide
    y = 396; big = min((fit(D, ln, R - L, 230) for ln in ('KNOWLEDGE', 'GRAPHS')), key=lambda f: f.size)
    for ln in ('KNOWLEDGE', 'GRAPHS'):
        T(d, (L, y), ln, big, RED, 1); y += big.size + 34
    sm = min((fit(D, ln, R - L, 110) for ln in ("ARE AI'S CONSPIRACY", 'BOARD.')), key=lambda f: f.size)
    for ln in ("ARE AI'S CONSPIRACY", 'BOARD.'):
        T(d, (L, y), ln, sm, INK, 1); y += sm.size + 8
    # the suspect's mugshot, pinned beside the punchline
    card(d, 840, y + 200, 320, 380, 'SUSPECT #1', 'alibi: none', lambda d_, x, y_, s: cat(d_, x, y_ - 16, 1.45), CAT_FACE)
    T(d, (L, y + 70), 'Pins.', S(60, 700), INK, 1)
    T(d, (L, y + 144), 'Red string.', S(60, 700), INK, 1)
    T(d, (L, y + 218), 'One very', S(60, 800), RED, 1)
    T(d, (L, y + 292), 'guilty cat.', S(60, 800), RED, 1)
    yb = y + 430; assert yb + 84 < BOX[3] - 20, yb
    d.rectangle((L, yb, L + 640, yb + 84), fill=INK)
    T(d, (L + 32, yb + 42), 'SWIPE TO CRACK THE CASE', M(34, 800), PAPER, 1, 'lm')
    arrow(d, L + 540, yb + 42, L + 612, yb + 42, STICKY, 1, w=6, head=18)


def s_info(d, t):
    fk = fit(D, 'KNOWLEDGE GRAPHS', R - L, 150)
    T(d, (L, 318), 'KNOWLEDGE GRAPHS', fk, RED, 1)
    ft = fit(D, "THE CASE: WHO'S AFTER THE SMOOTHIE?", R - L, 60)
    T(d, (L, 318 + fk.size + 14), "THE CASE: WHO'S AFTER THE SMOOTHIE?", ft, INK, 1)
    # the board: four things (nodes), three strings (edges), one sticky note (property)
    yA, yB = 660, 850
    cw, ch = 220, 190
    cA, cK, cG, cY = (190, yA), (540, yB), (890, yA), (190, yB + 30)
    string(d, cA, cK, 'sits on', 0.5, 0)
    string(d, cG, cK, 'sits on', 0.5, 0)
    string(d, cA, cY, 'ignores', 0.55, 0)
    card(d, *cA, cw, ch, 'MR. WHISKERS', None, lambda d_, x, y_, s: cat(d_, x, y_ - 4, 0.9), CAT_FACE)
    card(d, *cG, cw, ch, 'MANGO SMOOTHIE', None, lambda d_, x, y_, s: glass(d_, x, y_ - 6, 1.0), SMOOTHIE)
    card(d, *cK, cw, 120, 'CAFE TABLE', 'scene of the crime')
    card(d, *cY, cw, 110, 'YOU', 'on your phone')
    sticky(d, 314, 556, ('fur: white', 'alibi: none'), 210)
    # glossary
    f, fb = S(42, 500), S(42, 800)
    rows = (('NODE', '(entity)', 'A thing on the board: the cat, the smoothie, you.'),
            ('EDGE', '(relationship)', 'The red string between two things: "sits on", "ignores".'),
            ('PROPERTY', '', 'A sticky note on one thing: fur white, alibi none.'),
            ('TRIPLE', '', 'One fact = thing + edge + thing: cat, sits on, table.'))
    y = 960
    for term, alt, body in rows:
        T(d, (L, y), term, D(52), RED, 1)
        if alt: T(d, (L, y + 66), alt, TY(28), FADE, 1)
        y = max(para(d, DONE, 0, L + 240, y + 6, body, f, INK, R - L - 240, 52), y + 104) + 8
    # verdict
    vb = "AI follows the edges to answer questions. Google Search has used one since 2012."
    fv = S(38, 600); vl = wrap(vb, fv, R - L - 56); y0 = y + 12; h = 98 + len(vl) * 46 + 10
    d.rectangle((L, y0, R, y0 + h), outline=RED, width=5)
    T(d, (L + 28, y0 + 48), 'VERDICT: IT WILL BE THE CAT.', D(56), RED, 1, 'lm')
    for k, ln in enumerate(vl): T(d, (L + 28, y0 + 92 + k * 46), ln, fv, INK, 1)
    T(d, (L, y0 + h + 30), 'SOURCES: GOOGLE 2012 · W3C RDF', M(22, 700), FADE, 1, 'lm')
    assert y0 + h + 46 < BOX[3], y0 + h + 46


SLIDES = [s_hook, s_info]
