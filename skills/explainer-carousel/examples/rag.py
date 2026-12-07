"""Classic ("corporate") RAG vs. agentic RAG, for a layman (AI CONCEPTS). 2-slide post Dana asked for
(2026-12-07): a teaser hook, then one infographic. Dana wants posts funny and about the viewer's own life.

Look: "office-memo" - an internal memo on a desk. Two AI assistants get the same everyday work question,
"Can I bring my dog to work on Fridays?" One stamps NO, the other stamps YES. Slide 2 shows why:
classic RAG searches once and trusts the top hit (an old 2019 handbook); agentic RAG plans, searches
several places, finds the newer memo, double-checks, then answers. Cream paper on a teal desk mat,
a manila folder behind it, a paper clip, Special Elite typewriter heads, Anton headlines, Inter body,
red and green rubber stamps. With BG set, Dana's photo replaces the desk mat.

The dog policy story is made up (the slide says so). The mechanics are from the sources.

"Corporate RAG" is not a separate technical term: it's the standard RAG pipeline most companies use for
internal chatbots (one search of the company's documents, then one answer). The slide calls it classic RAG.

Sources:
  - IBM, "What is agentic RAG?": standard RAG connects an LLM to a single dataset, retrieves once,
    and "has no way of knowing whether it is finding the right data". Agentic RAG adds agents that plan
    (break questions into sub-queries), route to several sources and tools, iterate, and check results;
    it costs more (more tokens) and can add latency. https://www.ibm.com/think/topics/agentic-rag
  - Lewis et al. 2020, "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (the term RAG).
  - Deep research modes (ChatGPT deep research, Gemini Deep Research, Claude Research) search the web
    in several rounds, read, and search again before writing an answer (product announcements).
Render (2 slides):
  MIN_SLIDES=2 python3 ../explainer_carousel.py rag.py --out out/rag
"""
import os, random
from PIL import ImageFilter
from explainer_carousel import *

FD = os.environ.get('FONT_DIR', os.path.expanduser('~/dd-fonts'))
def AN(s): return ImageFont.truetype(f'{FD}/fontsource-anton/files/anton-latin-400-normal.woff', s)
def TY(s): return ImageFont.truetype(f'{FD}/fontsource-special-elite/files/special-elite-latin-400-normal.woff', s)
def CP(s, w=700): return ImageFont.truetype(f'{FD}/fontsource-courier-prime/files/courier-prime-latin-{w}-normal.woff', s)

PAPER, INKC, GREY, RULE = (251, 247, 236), (32, 30, 38), (112, 104, 96), (226, 216, 196)
RED, GREEN, BLUE, MANILA, TEAL = (200, 38, 44), (22, 128, 72), (36, 72, 170), (232, 204, 146), (40, 96, 100)
SOFTR, SOFTG = (252, 232, 228), (226, 244, 232)
L, R = 70, 1010
BOX = (30, 200, 1050, 1700)


def base():
    p = os.environ.get('BG')
    if p and os.path.exists(p):
        im = ImageOps.exif_transpose(Image.open(p)).convert('RGB'); s = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
        cx, cy = float(os.environ.get('CROP_X', 0.5)), float(os.environ.get('CROP_Y', 0.5))
        l = int((im.width - W) * cx); t = int((im.height - H) * cy); bg = im.crop((l, t, l + W, t + H)).convert('RGBA')
    else:
        # teal desk mat with a soft vignette and a little grain
        bg = Image.new('RGB', (W, H)); px = bg.load(); rnd = random.Random(5)
        for y in range(H):
            for x in range(W):
                dx, dy = (x - W / 2) / W, (y - H / 2) / H; k = 1 - 0.9 * (dx * dx + dy * dy); n = rnd.randint(-5, 5)
                px[x, y] = tuple(max(0, min(255, int(c * k) + n)) for c in TEAL)
        bg = bg.convert('RGBA')
    x0, y0, x1, y1 = fit_safe(BOX); x0 -= 22; x1 += 22; y0 -= 22; y1 += 22
    # manila folder peeking out behind the memo, slightly turned
    fol = Image.new('RGBA', (W, H), (0, 0, 0, 0)); df = ImageDraw.Draw(fol)
    df.rounded_rectangle((x0 - 30, y0 - 10, x1 + 10, y1 + 30), 18, fill=MANILA + (255,))
    df.rounded_rectangle((x0 + 40, y0 - 60, x0 + 300, y0 + 10), 16, fill=MANILA + (255,))
    fol = fol.rotate(-2.2, center=((x0 + x1) / 2, (y0 + y1) / 2), resample=Image.BICUBIC)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 16, x1, y1 + 16), 10, fill=(0, 0, 0, 120))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(20)))
    bg = Image.alpha_composite(bg, fol)
    sh2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh2).rectangle((x0, y0 + 8, x1, y1 + 8), fill=(60, 40, 0, 90))
    bg = Image.alpha_composite(bg, sh2.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(bg); d.rectangle((x0, y0, x1, y1), fill=PAPER)
    # paper clip on the top edge
    cx = x0 + 352
    for r_, w_ in ((0, 7),):
        d.rounded_rectangle((cx, y0 - 40, cx + 44, y0 + 90), 22, outline=(150, 156, 166), width=w_)
        d.rounded_rectangle((cx + 10, y0 - 26, cx + 34, y0 + 66), 12, outline=(150, 156, 166), width=w_)
    return bg


def chrome(d, i, n):
    T(d, (L, 228), 'INTERNAL MEMO', TY(52), INKC, 1, 'lm')
    T(d, (R, 230), f'AI CONCEPTS  ·  {i + 1} / {n}', CP(30, 700), GREY, 1, 'rm')
    d.line((L, 272, R, 272), fill=INKC, width=4); d.line((L, 282, R, 282), fill=INKC, width=1)


META = {'series': 'AI CONCEPTS', 'output': 'out/rag', 'base': base, 'chrome': chrome, 'box': BOX}


def stamp(d, cx, cy, text, col, size=74, ang=-8, pad=26):
    """A rubber stamp: bordered word, rotated, slightly see-through, pasted onto the slide layer."""
    f = AN(size); w = int(tw(text, f)) + 2 * pad; h = int(size * 1.35) + pad
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); ds = ImageDraw.Draw(im)
    ds.rounded_rectangle((10, 10, w + 10, h + 10), 14, outline=col + (225,), width=8)
    ds.text(((w + 20) / 2, (h + 20) / 2 + 2), text, font=f, fill=col + (225,), anchor='mm')
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    d._image.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def dog(d, cx, cy, s=1.0):
    """A cartoon dog face: floppy ears, eyes, nose, tongue."""
    brown, dark, cream = (196, 136, 76), (110, 70, 40), (246, 224, 190)
    d.ellipse((cx - 150 * s, cy - 70 * s, cx - 70 * s, cy + 110 * s), fill=dark)       # ears
    d.ellipse((cx + 70 * s, cy - 70 * s, cx + 150 * s, cy + 110 * s), fill=dark)
    d.ellipse((cx - 110 * s, cy - 110 * s, cx + 110 * s, cy + 110 * s), fill=brown)    # head
    d.ellipse((cx - 62 * s, cy + 6 * s, cx + 62 * s, cy + 104 * s), fill=cream)        # muzzle
    for ex in (-44, 44):
        d.ellipse((cx + ex * s - 15 * s, cy - 36 * s, cx + ex * s + 15 * s, cy - 6 * s), fill=INKC)
        d.ellipse((cx + ex * s - 5 * s, cy - 31 * s, cx + ex * s + 3 * s, cy - 23 * s), fill=(255, 255, 255))
    d.ellipse((cx - 22 * s, cy + 14 * s, cx + 22 * s, cy + 44 * s), fill=INKC)         # nose
    d.rounded_rectangle((cx - 18 * s, cy + 58 * s, cx + 18 * s, cy + 118 * s), 18 * s, fill=(236, 96, 110))  # tongue
    d.line((cx, cy + 62 * s, cx, cy + 100 * s), fill=(200, 60, 80), width=max(2, int(4 * s)))


def s_hook(d, t):
    y = 320
    for k, (lab, val) in enumerate((('TO:', 'You'), ('FROM:', 'Two AI assistants'), ('RE:', 'Your dog'))):
        T(d, (L, y + k * 50), lab, CP(36, 700), GREY, 1); T(d, (L + 140, y + k * 50), val, CP(36, 400), INKC, 1)
    y += 170; d.line((L, y, R, y), fill=RULE, width=3)
    T(d, (L, y + 30), 'SAME QUESTION.', AN(118), INKC, 1)
    T(d, (L, y + 170), 'OPPOSITE ANSWERS.', AN(118), RED, 1)
    # the question, with the dog asking
    qy = y + 340
    d.rounded_rectangle((L, qy, R, qy + 300), 30, fill=(255, 252, 244), outline=RULE, width=4)
    dog(d, L + 160, qy + 150, 0.95)
    yq = para(d, DONE, 0, L + 330, qy + 50, '"Can I bring my dog to work on Fridays?"', TY(54), INKC, R - L - 370, 66)
    T(d, (L + 330, yq + 18), '(asking for a friend)', CP(34, 400), GREY, 1)
    # two answers, stamped
    ay = qy + 340
    for k, (who, word, col, soft) in enumerate((('AI #1', 'NO.', RED, SOFTR), ('AI #2', 'YES!', GREEN, SOFTG))):
        x0 = L + k * 480; x1 = x0 + 460
        d.rounded_rectangle((x0, ay, x1, ay + 230), 24, fill=soft)
        T(d, (x0 + 30, ay + 30), who, CP(40, 700), INKC, 1)
        stamp(d, (x0 + x1) / 2, ay + 140, word, col, 84, -8 if k == 0 else 6)
    yb = ay + 280
    T(d, (L, yb), 'One is right. Which AI would you trust?', S(44, 700), INKC, 1)
    yb += 84; assert yb + 96 < BOX[3] - 20, yb
    d.rounded_rectangle((L, yb, L + 640, yb + 96), 14, fill=INKC)
    T(d, (L + 40, yb + 50), 'SWIPE FOR THE VERDICT', CP(40, 700), PAPER, 1, 'lm')
    arrow(d, L + 548, yb + 48, L + 606, yb + 48, PAPER, 1, w=7, head=20)


def bullet(d, y, n, text, col, f, maxw=None):
    """Numbered step: a circled number, then the text. Returns the next y."""
    d.ellipse((L, y + 2, L + 46, y + 48), outline=col, width=4)
    T(d, (L + 23, y + 25), n, CP(30, 700), col, 1, 'mm')
    return para(d, DONE, 0, L + 66, y, text, f, INKC, (maxw or R - L - 66), 46)


def s_info(d, t):
    T(d, (L, 312), 'THE VERDICT', TY(40), GREY, 1)
    T(d, (L, 352), 'WHY THE TWO AIs DISAGREED', fit(AN, 'WHY THE TWO AIs DISAGREED', R - L, 96), INKC, 1)
    y = 480
    para(d, DONE, 0, L, y, 'Both use RAG (retrieval-augmented generation): the AI looks things up in your company\'s files before it answers.', S(34, 500), GREY, R - L, 44)
    f = S(36, 500)
    # AI #1: classic RAG
    y = 580
    d.rounded_rectangle((L - 20, y, R + 20, y + 385), 24, fill=SOFTR)
    T(d, (L, y + 22), 'AI #1: CLASSIC RAG', AN(56), RED, 1)
    T(d, (L, y + 100), 'the usual company chatbot · one search, one answer', CP(28, 700), GREY, 1)
    yy = bullet(d, y + 150, '1', 'Searches the files once and grabs the top hit: the 2019 handbook. "No pets."', RED, f, 560)
    yy = bullet(d, yy + 10, '2', 'Answers "No." Never checks if it found the right page.', RED, f, 560)
    stamp(d, R - 110, y + 250, 'OUTDATED', RED, 50, -10, 18)
    # AI #2: agentic RAG
    y = 985
    d.rounded_rectangle((L - 20, y, R + 20, y + 470), 24, fill=SOFTG)
    T(d, (L, y + 22), 'AI #2: AGENTIC RAG', AN(56), GREEN, 1)
    T(d, (L, y + 100), 'an AI "agent" that plans, digs and double-checks', CP(30, 700), GREY, 1)
    yy = bullet(d, y + 150, '1', 'Plans: "Check the handbook, HR news and the calendar."', GREEN, f, 600)
    yy = bullet(d, yy + 10, '2', 'Searches all three. Finds a 2026 memo: "Dog Fridays are ON!"', GREEN, f, 600)
    yy = bullet(d, yy + 10, '3', 'Double-checks: the new memo beats the old rule. Answers "Yes!"', GREEN, f, 600)
    stamp(d, R - 100, y + 300, 'CORRECT', GREEN, 50, 8, 18)
    assert yy < y + 470, yy
    # trade-off + where you've seen it
    y = 1478
    T(d, (L, y), 'Catch: agentic is slower and costs more to run.', S(34, 700), INKC, 1)
    y += 52; tip = 'You\'ve met it: the "deep research" modes in ChatGPT, Gemini and Claude search, read, then search again.'
    fs = S(32, 600); h = 30 + len(wrap(tip, fs, R - L - 50)) * 42
    d.rounded_rectangle((L - 20, y, R + 20, y + h), 18, fill=INKC)
    para(d, DONE, 0, L + 5, y + 16, tip, fs, PAPER, R - L - 50, 42)
    y += h + 12
    T(d, (L, y), 'Dog story made up. SOURCES: IBM "WHAT IS AGENTIC RAG?" · LEWIS ET AL. 2020', CP(22, 700), GREY, 1)
    assert y + 30 < BOX[3], y + 30


SLIDES = [s_hook, s_info]
