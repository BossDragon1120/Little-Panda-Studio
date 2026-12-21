"""AI Concepts training video: parsing vs. extracting vs. chunking vs. embedding vs. indexing vs. retrieval (draft v1, 2026-12-20).

Dana's ask: "would it be worth doing a video that's the difference between parsing, indexing, extracting, embedding, any other
terms that are related?" -> "Yes, please make this training."
House rules (2026-12-16): no opening quiz, teach through one running story, explain every word on screen, big text (nothing
under ~22 design px), bigger panel (ce.SAFE below), topic name big, number list items on every scene.

Story: we follow ONE document, Leo's bike shop manual (Leo is the made-up shop owner from the RAG video), through the pipeline.
  1 hook: "6 AI words everyone mixes up." (v4; v1-v3 said "Your chatbot didn't read your PDF.") The manual hops through 6 stations.
  2-7 one step per scene (STEP n OF 6), each with its plain meaning + the related words people hear next to it:
     parse (+OCR), extract, chunk (+metadata, overlap), embed (+embedding model, vector), index (+vector vs keyword index,
     vector database), retrieve (+reranking, generation)
  8 the 3 mix-ups (parsing vs extracting, embedding vs indexing, retrieval vs generation)
  9 cheat sheet + comment ask

Look: house frosted panel over Dana's ginkgo leaves photo (assets/photos/ginkgo-leaves-sneakers.jpg), v3 2026-12-20: Dana asked to
remove the shoes, so only the top 70% of the photo (leaves only) is used, scaled up to fill the frame:
  python3 -c "from PIL import Image; im=Image.open('assets/photos/ginkgo-leaves-sneakers.jpg'); h=int(im.height*0.70); w=int(h*1080/1920); l=(im.width-w)//2; im.crop((l,0,l+w,h)).resize((1080,1920),Image.LANCZOS).save('/tmp/bg.jpg')"
v2 showed the sneakers under the panel (full height, bottom-anchored).
v1 used mushrooms.jpg zoomed 1.12x:
  python3 -c "from PIL import Image; im=Image.open('assets/photos/mushrooms.jpg'); s=1920/im.height*1.12; r=im.resize((int(im.width*s),int(im.height*s))); l=int(r.width*.45-540); t=min(int(r.height*.5-960), r.height-1920); r.crop((l,t,l+1080,t+1920)).save('/tmp/bg.jpg')"
Render:
  BG=/tmp/bg.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

INDI, ORNG, TEAL, PURP = (79, 70, 229), (222, 106, 24), (13, 128, 128), (147, 51, 180)
REDC, GRN, PINK = (206, 52, 52), (16, 140, 96), (196, 38, 110)
INKC, GREY = (20, 28, 46), (96, 104, 120)
DARK = (22, 26, 36)
SOFT = {INDI: (230, 230, 252), ORNG: (253, 236, 220), TEAL: (220, 242, 240), PURP: (243, 228, 250),
        REDC: (252, 226, 226), INKC: (234, 236, 242), GRN: (222, 244, 234), PINK: (252, 228, 240)}
L, R = X0, X1
MID = (L + R) / 2
ce.SAFE = (40, 320, 1040, 1540)   # bigger panel, like the databases and RAG videos
META = {'series': 'AI CONCEPTS', 'course_tag': 'PDF TO ANSWER', 'output': 'pipeline-terms-silent.mp4',
        'start_in': 0.3, 'speed': 0.72}

STEPS = (('PARSE', INDI), ('EXTRACT', PURP), ('CHUNK', ORNG), ('EMBED', TEAL), ('INDEX', GRN), ('RETRIEVE', PINK))


def SB(s): return S(s, 800)
def SR(s): return S(s, 600)
def MB(s): return M(s, 800)


# ---------- pieces ----------
def badge(d, x, y, text, col, size=70, a=1):
    if a <= 0: return
    d.ellipse((x, y, x + size, y + size), fill=C(col, a))
    T(d, (x + size / 2, y + size / 2 + 2), text, D(int(size * 0.62)), WHITE, a, 'mm')


def pill(d, x, y, text, col, a=1, f=None, anchor='l', h=50):
    if a <= 0: return 0
    f = f or MB(26)
    w = tw(text, f) + 36
    x0 = x if anchor == 'l' else (x - w if anchor == 'r' else x - w / 2)
    d.rounded_rectangle((x0, y, x0 + w, y + h), h // 2, fill=C(col, a))
    T(d, (x0 + w / 2, y + h / 2 + 1), text, f, WHITE, a, 'mm')
    return w


def card(d, y0, y1, col, a, x0=None, x1=None):
    if a > 0: d.rounded_rectangle((L - 14 if x0 is None else x0, y0, R + 14 if x1 is None else x1, y1), 24, fill=C(SOFT[col], a * 0.96))


def txt(d, xy, s, font, size, col, a=1, maxw=None, anchor='la'):
    T(d, xy, s, fit(font, s, maxw or (R - L), size), col, a, anchor)


def typed(text, t, s, cps=22):
    return text[:int(clamp((t - s) * cps, 0, len(text)))]


def bubble(d, x0, y0, x1, y1, col, a, me=False):
    if a <= 0: return
    if me:
        d.rounded_rectangle((x0, y0, x1, y1), 26, fill=C(col, a))
        d.polygon([(x1 - 40, y1 - 2), (x1 + 4, y1 + 18), (x1 - 12, y1 - 22)], fill=C(col, a))
    else:
        d.rounded_rectangle((x0, y0, x1, y1), 26, fill=C(WHITE, a), outline=C(col, a), width=3)


def bot_icon(d, cx, cy, r, col, a):
    if a <= 0: return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C(col, a))
    T(d, (cx, cy + 1), 'AI', D(int(r * 0.9)), WHITE, a, 'mm')


def cyl(d, cx, cy, w, h, col, a=1):
    if a <= 0: return
    e = h * 0.22
    d.rectangle((cx - w / 2, cy - h / 2 + e / 2, cx + w / 2, cy + h / 2 - e / 2), fill=C(col, a))
    d.ellipse((cx - w / 2, cy + h / 2 - e, cx + w / 2, cy + h / 2), fill=C(col, a))
    for k in (0.36, 0.64):
        yy = cy - h / 2 + h * k
        d.arc((cx - w / 2, yy - e / 2, cx + w / 2, yy + e / 2), 0, 180, fill=C(WHITE, a * 0.7), width=3)
    d.ellipse((cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + e), fill=C(tuple(min(255, c + 60) for c in col), a))


def doc(d, x, y, w, h, col, a, title=None, lines=5):
    """A paper page with a folded corner and gray text lines."""
    if a <= 0: return
    f = max(14, int(w * 0.22))
    d.polygon([(x, y), (x + w - f, y), (x + w, y + f), (x + w, y + h), (x, y + h)], fill=C(WHITE, a))
    d.line((x, y, x + w - f, y, x + w, y + f, x + w, y + h, x, y + h, x, y), fill=C(col, a), width=3)
    d.polygon([(x + w - f, y), (x + w - f, y + f), (x + w, y + f)], fill=C(SOFT[col], a))
    yy = y + 18
    if title:
        T(d, (x + 12, yy + 10), title, fit(MB, title, w - 24, 22), col, a, 'lm'); yy += 34
    for k in range(lines):
        if yy + 8 > y + h - 10: break
        ww = (w - 26) * (0.9 if k % 3 else 0.65)
        d.rounded_rectangle((x + 13, yy, x + 13 + ww, yy + 7), 3, fill=C((200, 205, 216), a)); yy += 18


def stamp(d, cx, cy, text, col, a, size=64, ang=-8):
    if a <= 0: return
    f = D(int(size * (1 + 0.5 * (1 - a))))
    w, h = tw(text, f) + 50, size * 1.45
    im = Image.new('RGBA', (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.rounded_rectangle((10, 10, w + 10, h + 10), 12, outline=C(col, a), width=7)
    g.text(((w + 20) / 2, (h + 20) / 2 + 2), text, font=f, fill=C(col, a), anchor='mm')
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    d._image.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def strip(d, cur):
    """The 6-step progress strip at the top of every step scene: done = pale, current = solid, next = outlined."""
    gap = 8; w = (R - L + 28 - gap * 5) / 6; y = 322
    for i, (nm, col) in enumerate(STEPS):
        x = L - 14 + i * (w + gap)
        if i == cur:
            d.rounded_rectangle((x, y, x + w, y + 46), 23, fill=C(col, 1))
            fc = WHITE
        elif i < cur:
            d.rounded_rectangle((x, y, x + w, y + 46), 23, fill=C(SOFT[col], 1))
            fc = col
        else:
            d.rounded_rectangle((x, y, x + w, y + 46), 23, outline=C((190, 196, 210), 1), width=2)
            fc = (150, 158, 172)
        T(d, (x + w / 2, y + 24), nm, fit(MB, nm, w - 18, 22), fc, 1, 'mm')


def step_head(d, i, word, point):
    """STEP n OF 6 / big step word / the plain point right under it."""
    nm, col = STEPS[i]
    strip(d, i)
    T(d, (L, 392), f'STEP {i + 1} OF 6', MB(28), col, 1)
    T(d, (L, 426), word, fit(D, word, R - L, 124), col, 1)
    txt(d, (L, 578), point, SB, 36, INKC)


def hl(d, x0, y0, x1, y1, col, a):
    if a > 0: d.rounded_rectangle((x0, y0, x1, y1), 8, fill=C(col, a * 0.28))


# ---------- scenes ----------
def s_hook(d, t):
    T(d, (L, 300), '6 AI WORDS', D(128), INKC, 1)
    T(d, (L, 440), 'EVERYONE', D(128), INKC, 1)
    T(d, (L, 580), 'MIXES UP.', D(128), INDI, 1)
    txt(d, (L, 744), "Leo uploads his bike shop's manual to his chatbot.", SB, 32, INKC)
    txt(d, (L, 790), 'Each word is one job that happens to it:', SB, 32, INDI)
    # 6 stations in 3 rows x 2; the manual hops through them, starting at frame 1
    cw, ch, gx, gy = (R - L + 28 - 20) / 2, 124, 20, 16
    hop = 0.75
    pos = []
    for i, (nm, col) in enumerate(STEPS):
        r, c = i // 2, i % 2
        x = L - 14 + c * (cw + gx); y = 852 + r * (ch + gy)
        pos.append((x, y))
        lit = prog(t, i * hop + 0.15, 0.3)
        d.rounded_rectangle((x, y, x + cw, y + ch), 22, fill=C(SOFT[col], 0.55 + 0.45 * lit), outline=C(col, 0.35 + 0.65 * lit), width=3)
        badge(d, x + 20, y + 30, str(i + 1), col, 64, 0.45 + 0.55 * lit)
        T(d, (x + 102, y + ch / 2 + 2), nm, D(54), col, 0.45 + 0.55 * lit, 'lm')
    # the hopping manual
    k = t / hop
    i0 = int(clamp(k, 0, 5)); f = ease(clamp(k - i0) * 1.6) if k < 5 else 0
    i1 = min(5, i0 + 1)
    (xa, ya), (xb, yb) = pos[i0], pos[i1]
    x = xa + (xb - xa) * f + cw - 96; y = ya + (yb - ya) * f + 14 - 30 * math.sin(math.pi * f)
    doc(d, x, y, 72, 96, INDI, 1, None, 4)
    txt(d, (MID, 1300), 'Same document. 6 different jobs.', SB, 38, INKC, prog(t, 4.6, 0.3), None, 'mm')
    txt(d, (MID, 1352), "Let's follow it, one step at a time.", SR, 32, GREY, prog(t, 5.0, 0.3), None, 'mm')


RAW = ('%PDF-1.7  4 0 obj <</Font /F1>>', 'BT 72 712 Td (Retu) Tj', '(rns) Tj 0 -14 Td (E-b) Tj',
       '(ikes: 30) Tj ... ET', 'stream x\u0153\u00ed\u00bdk\u00db\u00b6...')
CLEAN = (('# RETURNS', INDI), ('E-bikes: 30 days, unused, with receipt.', INKC),
         ('| Model       | Price  |', GREY), ('| City e-bike | $2,400 |', GREY))


def s_parse(d, t):
    step_head(d, 0, 'PARSING', 'Turn the file into clean text a computer can read.')
    # what you see vs what the computer gets
    a = prog(t, 0.3, 0.4)
    card(d, 640, 930, INDI, a, L - 14, L + 290)
    T(d, (L + 4, 672), 'WHAT YOU SEE', MB(24), INDI, a, 'lm')
    if a > 0:
        x, y = L + 20, 700
        d.rectangle((x, y, x + 236, y + 212), fill=C(WHITE, a), outline=C((200, 205, 216), a), width=2)
        T(d, (x + 12, y + 16), 'RETURNS', D(28), INKC, a)
        for c in range(2):
            for k in range(4):
                d.rounded_rectangle((x + 12 + c * 112, y + 60 + k * 16, x + 100 + c * 112 - (20 if k == 3 else 0), y + 66 + k * 16), 3, fill=C((190, 196, 208), a))
        for k in range(3):
            d.rectangle((x + 12, y + 136 + k * 22, x + 224, y + 158 + k * 22), outline=C((170, 178, 192), a), width=2)
        d.line((x + 118, y + 136, x + 118, y + 202), fill=C((170, 178, 192), a), width=2)
    a = prog(t, 1.2, 0.4)
    if a > 0:
        d.rounded_rectangle((L + 304, 640, R + 14, 930), 24, fill=C(DARK, a))
        T(d, (L + 324, 672), 'WHAT THE COMPUTER GETS', MB(24), (255, 214, 150), a, 'lm')
        ff = fit(lambda s: M(s, 600), RAW[2], R - L - 330, 24)
        s0 = 1.5
        for k, ln in enumerate(RAW):
            T(d, (L + 324, 720 + k * 42), typed(ln, t, s0, 45), ff, (190, 200, 220), a, 'lm')
            s0 += len(ln) / 45
    # after parsing
    a = prog(t, 3.0, 0.4)
    if a > 0:
        arrow(d, MID, 938, MID, 978, INDI, a, 5, 14)
        card(d, 984, 1196, INDI, a)
        T(d, (L + 4, 1014), 'AFTER PARSING: TEXT + LAYOUT KEPT', MB(24), INDI, a, 'lm')
        for k, (ln, col) in enumerate(CLEAN):
            T(d, (L + 4, 1056 + k * 38), ln, fit(lambda s: M(s, 700), CLEAN[1][0], R - L - 20, 26), col, prog(t, 3.3 + k * 0.25, 0.3), 'lm')
    a = prog(t, 4.8, 0.4)
    card(d, 1216, 1410, INKC, a)
    txt(d, (L + 4, 1244), 'ALSO HEARD: OCR', MB, 26, INDI, a)
    txt(d, (L + 4, 1284), 'Reading the words in a PICTURE of a page', SB, 30, INKC, a, R - L - 10)
    txt(d, (L + 4, 1322), '(a scan or phone photo). Parsers do this too.', SR, 28, GREY, a, R - L - 10)
    txt(d, (L + 4, 1364), 'Bad parsing = jumbled tables = wrong answers later.', SB, 28, REDC, prog(t, 5.4, 0.3), R - L - 10)


FIELDS = (('MODEL', 'City e-bike', (L + 4, 0)), ('PRICE', '$2,400', (L + 404, 0)),
          ('WARRANTY', '2 years', (L + 4, 1)), ('RETURN WINDOW', '30 days', (L + 404, 1)))


def s_extract(d, t):
    step_head(d, 1, 'EXTRACTING', 'Pull out specific facts into neat, labeled boxes.')
    # parsed text with highlights
    a = 1
    card(d, 640, 860, INKC, a)
    T(d, (L + 4, 668), 'THE PARSED TEXT', MB(24), GREY, a, 'lm')
    f = SB(30)
    lines = (('The ', 'City e-bike', ' costs ', '$2,400', '.'),
             ('It comes with a ', '2 years', ' warranty.', '', ''),
             ('Return it within ', '30 days', ', unused.', '', ''))
    order = {'City e-bike': 0, '$2,400': 1, '2 years': 2, '30 days': 3}
    for k, parts in enumerate(lines):
        x, y = L + 4, 712 + k * 46
        for p in parts:
            if not p: continue
            if p in order:
                ha = prog(t, 0.6 + order[p] * 0.6, 0.3)
                hl(d, x - 4, y - 2, x + tw(p, f) + 4, y + 38, PURP, ha)
            T(d, (x, y), p, f, INKC, 1)
            x += tw(p, f)
    # facts fly into labeled boxes
    for i, (k, v, (x, r)) in enumerate(FIELDS):
        a = prog(t, 1.0 + i * 0.6, 0.45)
        if a <= 0: continue
        y = 900 + r * 130 + (1 - a) * -60
        d.rounded_rectangle((x - 14, y, x + 376, y + 112), 20, fill=C(WHITE, a), outline=C(PURP, a), width=3)
        T(d, (x + 4, y + 30), k, MB(24), PURP, a, 'lm')
        T(d, (x + 4, y + 76), v, SB(36), INKC, a, 'lm')
    a = prog(t, 4.0, 0.4)
    card(d, 1180, 1410, PURP, a)
    txt(d, (L + 4, 1208), 'WHY BOTHER?', MB, 26, PURP, a)
    txt(d, (L + 4, 1250), 'Exact questions get exact answers:', SB, 31, INKC, a, R - L - 10)
    txt(d, (L + 4, 1294), '"Which e-bike costs under $2,500?"', SB, 31, PURP, prog(t, 4.4, 0.3), R - L - 10)
    txt(d, (L + 4, 1348), 'Optional: many chatbots skip this step.', SR, 28, GREY, prog(t, 4.9, 0.3), R - L - 10)


CHUNKS = (('Returns', 'p. 4'), ('Warranty', 'p. 6'), ('Tires', 'p. 12'), ('Batteries', 'p. 15'))


def s_chunk(d, t):
    step_head(d, 2, 'CHUNKING', 'Cut the text into bite-size passages.')
    # a long strip of text that gets cut into 4 pieces
    sep = prog(t, 1.6, 0.6)
    pw = (R - L + 28 - 3 * 16) / 4
    for i, (sec, pg) in enumerate(CHUNKS):
        x = L - 14 + i * pw + i * 16 * sep
        y = 650 + (i % 2) * 24 * sep
        d.rectangle((x, y, x + pw, y + 200), fill=C(WHITE, 1), outline=C(ORNG, 1), width=3)
        T(d, (x + 14, y + 26), sec.upper(), fit(D, sec.upper(), pw - 28, 30), INKC, 1, 'lm')
        for k in range(6):
            d.rounded_rectangle((x + 14, y + 56 + k * 22, x + pw - 14 - (30 if k == 5 else 0), y + 63 + k * 22), 3, fill=C((200, 205, 216), 1))
        # the label (metadata) on each piece
        la = prog(t, 2.6 + i * 0.25, 0.3)
        lab = pg
        if la > 0:
            d.rounded_rectangle((x + 6, y + 210, x + pw - 6, y + 254), 22, fill=C(ORNG, la))
            T(d, (x + pw / 2, y + 233), lab, MB(26), WHITE, la, 'mm')
    # cut lines + scissors before they separate
    ca = prog(t, 0.5, 0.3) * (1 - sep)
    for i in range(1, 4):
        x = L - 14 + i * pw
        cy = 650 + 200 * clamp((t - 0.5 - (i - 1) * 0.3) / 0.4)
        for yy in range(650, int(cy), 18):
            d.line((x, yy, x, yy + 9), fill=C(ORNG, ca), width=4)
    txt(d, (L, 936), 'Each piece gets a label: METADATA (section, page, date).', SB, 29, ORNG, prog(t, 3.4, 0.3))
    a = prog(t, 4.0, 0.4)
    card(d, 990, 1180, ORNG, a)
    txt(d, (L + 4, 1018), 'WHY CUT IT UP?', MB, 26, ORNG, a)
    txt(d, (L + 4, 1060), 'A search can point to the exact paragraph,', SB, 31, INKC, a, R - L - 10)
    txt(d, (L + 4, 1102), 'so the AI only gets the part it needs.', SB, 31, INKC, a, R - L - 10)
    a = prog(t, 5.0, 0.4)
    card(d, 1200, 1410, INKC, a)
    txt(d, (L + 4, 1228), 'HOW BIG?', MB, 26, GREY, a)
    txt(d, (L + 4, 1268), 'Too big: the answer is buried in noise.', SB, 30, INKC, a, R - L - 10)
    txt(d, (L + 4, 1308), 'Too small: it loses the context around it.', SB, 30, INKC, a, R - L - 10)
    txt(d, (L + 4, 1352), 'Usual: about a paragraph, with a little overlap.', SB, 30, GRN, prog(t, 5.6, 0.3), R - L - 10)


DOTS = (('"E-bike returns: 30 days"', 0.66, 0.30, TEAL, True), ('"send back my electric bike"', 0.76, 0.62, PINK, True),
        ('"tire pressure: 50 PSI"', 0.10, 0.80, GREY, False), ('"charge the battery fully"', 0.12, 0.24, GREY, False))


def s_embed(d, t):
    step_head(d, 3, 'EMBEDDING', 'Turn each passage into numbers that capture its meaning.')
    a = 1
    y = 648
    d.rounded_rectangle((L - 14, y, L + 300, y + 96), 16, fill=C(WHITE, a), outline=C(TEAL, a), width=3)
    T(d, (L + 4, y + 30), 'RETURNS · p. 4', MB(22), ORNG, a, 'lm')
    T(d, (L + 4, y + 66), 'E-bikes: 30 days...', SB(27), INKC, a, 'lm')
    a = prog(t, 0.4, 0.3)
    arrow(d, L + 312, y + 48, L + 360, y + 48, TEAL, a, 5, 14)
    if a > 0:
        d.rounded_rectangle((L + 370, y, L + 556, y + 96), 16, fill=C(TEAL, a))
        T(d, (L + 463, y + 32), 'EMBEDDING', MB(22), WHITE, a, 'mm')
        T(d, (L + 463, y + 64), 'MODEL', MB(22), WHITE, a, 'mm')
    a = prog(t, 0.9, 0.3)
    arrow(d, L + 566, y + 48, L + 612, y + 48, TEAL, a, 5, 14)
    nums = '[0.12, -0.83, 0.47 ...]'
    T(d, (L + 622, y + 34), typed(nums, t, 1.0, 26), fit(MB, nums, R - L - 622, 26), TEAL, a, 'lm')
    T(d, (L + 622, y + 70), 'a VECTOR', SB(26), GREY, prog(t, 1.8, 0.3), 'lm')
    txt(d, (L, 778), 'Real ones are hundreds or thousands of numbers long.', SR, 28, GREY, prog(t, 1.8, 0.3))
    # the meaning map
    a = prog(t, 2.2, 0.4)
    mx0, my0, mx1, my1 = L - 14, 830, R + 14, 1160
    if a > 0:
        d.rounded_rectangle((mx0, my0, mx1, my1), 24, fill=C(SOFT[TEAL], a * 0.96))
        T(d, (mx0 + 18, my0 + 30), 'THE MEANING MAP', MB(24), TEAL, a, 'lm')
        for k, (lab, px, py, col, close) in enumerate(DOTS):
            da = prog(t, 2.5 + k * 0.4, 0.3)
            X, Y = mx0 + 40 + (mx1 - mx0 - 80) * px, my0 + 70 + (my1 - my0 - 110) * py
            d.ellipse((X - 14, Y - 14, X + 14, Y + 14), fill=C(col, da))
            ff = SB(26)
            lx = X - tw(lab, ff) / 2
            lx = clamp(lx, mx0 + 14, mx1 - 14 - tw(lab, ff))
            T(d, (lx, Y - 58 if k == 0 else Y + 22), lab, ff, INKC if close else GREY, da)
        ra = prog(t, 4.2, 0.4)
        if ra > 0:
            (x1, y1), (x2, y2) = [(mx0 + 40 + (mx1 - mx0 - 80) * p[1], my0 + 70 + (my1 - my0 - 110) * p[2]) for p in DOTS[:2]]
            d.line((x1, y1, x2, y2), fill=C(TEAL, ra), width=5)
            T(d, (mx1 - 20, my0 + 30), 'CLOSE = SIMILAR', MB(24), PINK, ra, 'rm')
    a = prog(t, 4.6, 0.4)
    card(d, 1180, 1410, INKC, a)
    txt(d, (L + 4, 1210), 'Same meaning = close numbers,', SB, 38, TEAL, a, R - L - 10)
    txt(d, (L + 4, 1260), 'even with different words.', SB, 38, TEAL, a, R - L - 10)
    txt(d, (L + 4, 1330), '"Return" and "send back" land side by side.', SR, 29, GREY, prog(t, 5.2, 0.3), R - L - 10)


def s_index(d, t):
    step_head(d, 4, 'INDEXING', 'File the numbers so the right ones are fast to find.')
    # left: no index, check every piece one by one
    a = 1
    card(d, 640, 1010, REDC, a, L - 14, MID - 10)
    T(d, (L + 4, 672), 'NO INDEX', MB(26), REDC, a, 'lm')
    import random as _r
    rnd = _r.Random(3)
    pts = [(L + 20 + rnd.random() * (MID - L - 60), 710 + rnd.random() * 200) for _ in range(46)]
    n = int(clamp((t - 0.3) * 9, 0, len(pts)))
    for k, (x, y) in enumerate(pts):
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=C(REDC if k < n else (180, 186, 200), 1))
    checked = int(clamp((t - 0.3) / 5.0) * 10000)
    T(d, (L + 4, 960), f'checked {checked:,} of 10,000', fit(MB, 'checked 10,000 of 10,000', MID - L - 30, 24), REDC, 1, 'lm')
    # right: grouped neighborhoods, jump straight there
    a = prog(t, 0.8, 0.4)
    card(d, 640, 1010, GRN, a, MID + 10, R + 14)
    T(d, (MID + 28, 672), 'WITH AN INDEX', MB(26), GRN, a, 'lm')
    groups = (('Returns', MID + 110, 770, True), ('Tires', MID + 330, 760, False), ('Batteries', MID + 230, 890, False))
    for g, (nm, cx, cy, hit) in enumerate(groups):
        ga = prog(t, 1.2 + g * 0.3, 0.3)
        if ga <= 0: continue
        on = hit and t > 3.0
        d.ellipse((cx - 78, cy - 46, cx + 78, cy + 46), fill=C(SOFT[GRN] if not on else (190, 236, 214), ga), outline=C(GRN, ga), width=3)
        r2 = _r.Random(g)
        for k in range(6):
            x, y = cx - 50 + r2.random() * 100, cy - 26 + r2.random() * 40
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=C(GRN if on else (150, 160, 176), ga))
        T(d, (cx, cy + 34), nm, SB(24), INKC, ga, 'mm')
    ja = prog(t, 2.4, 0.6)
    if ja > 0:
        sx, sy, ex, ey = MID + 380, 960, MID + 150, 752
        x = sx + (ex - sx) * ja; y = sy + (ey - sy) * ja - 60 * math.sin(math.pi * ja)
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=C(PINK, 1))
        T(d, (MID + 28, 960), 'jump straight there', fit(MB, 'jump straight there', R - MID - 40, 24), GRN, prog(t, 3.0, 0.3), 'lm')
    # two kinds
    a = prog(t, 3.6, 0.4)
    card(d, 1030, 1230, INKC, a)
    txt(d, (L + 4, 1058), '2 KINDS OF INDEX', MB, 26, GRN, a)
    txt(d, (L + 4, 1100), '1  Vector index: finds by MEANING.', SB, 31, INKC, a, R - L - 10)
    txt(d, (L + 4, 1144), '2  Keyword index: finds exact WORDS,', SB, 31, INKC, prog(t, 4.0, 0.3), R - L - 10)
    txt(d, (L + 4, 1184), '    like the index at the back of a book.', SR, 28, GREY, prog(t, 4.0, 0.3), R - L - 10)
    a = prog(t, 4.8, 0.4)
    card(d, 1250, 1410, GRN, a)
    txt(d, (L + 4, 1278), 'Both live in a VECTOR DATABASE', SB, 31, INKC, a, R - L - 10)
    txt(d, (L + 4, 1322), '(Pinecone, pgvector, Chroma...)', MB, 24, GRN, a, R - L - 10)
    txt(d, (L + 4, 1362), 'Embedding MAKES the numbers. Indexing FILES them.', SB, 28, GRN, prog(t, 5.3, 0.3), R - L - 10)


Q = 'Can I send back my electric bike after 3 weeks?'
HITS = ('1  Returns · p. 4: e-bikes 30 days, unused', '2  Returns · p. 4: bring the receipt', '3  Returns · p. 5: refund to the same card')


def s_retrieve(d, t):
    step_head(d, 5, 'RETRIEVAL', 'When someone asks, fetch the best-matching passages.')
    fq = SB(30)
    bubble(d, R - tw(Q, fq) - 40, 640, R, 704, INDI, 1, me=True)
    T(d, (R - tw(Q, fq) - 20, 672), Q, fq, WHITE, 1, 'lm')
    a = prog(t, 0.05, 0.4)
    card(d, 730, 1070, PINK, a)
    txt(d, (L + 4, 760), 'The question becomes numbers with the SAME', SB, 29, INKC, a, R - L - 10)
    txt(d, (L + 4, 798), 'embedding model, then the index finds the closest:', SB, 29, INKC, a, R - L - 10)
    for k, h in enumerate(HITS):
        ha = prog(t, 0.9 + k * 0.4, 0.3)
        yy = 840 + k * 72
        d.rounded_rectangle((L + 4, yy, R - 4, yy + 60), 14, fill=C(WHITE, ha), outline=C(PINK if k == 0 else (200, 205, 216), ha), width=3)
        T(d, (L + 22, yy + 31), h, fit(SB, HITS[0], R - L - 50, 27), INKC, ha, 'lm')
    a = prog(t, 3.0, 0.4)
    card(d, 1086, 1196, INKC, a)
    txt(d, (L + 4, 1112), 'ALSO HEARD: RERANKING', MB, 24, PINK, a)
    txt(d, (L + 4, 1150), 'A second, closer look that puts the best one first.', SR, 28, INKC, a, R - L - 10)
    # the answer
    a = prog(t, 4.0, 0.4)
    if a > 0:
        bot_icon(d, L + 26, 1250, 28, TEAL, a)
        bubble(d, L + 66, 1214, R + 14, 1330, TEAL, a)
        T(d, (L + 88, 1248), typed('Yes! E-bikes can go back within 30 days', t, 4.2, 40), SB(29), INKC, a, 'lm')
        T(d, (L + 88, 1290), typed('if unused.  Source: Returns, p. 4', t, 5.2, 40), SB(29), INKC, a, 'lm')
    txt(d, (L, 1366), 'Retrieval only FETCHES. The AI writing the reply is GENERATION.', SB, 27, PINK, prog(t, 6.0, 0.3))


MIX = (('PARSING', 'EXTRACTING', INDI, PURP, 'Reads the WHOLE file', 'Picks out SPECIFIC facts',
        'Reading the whole menu vs. writing down just the prices.'),
       ('EMBEDDING', 'INDEXING', TEAL, GRN, 'MAKES the numbers', 'FILES them for fast search',
        'Taking the photos vs. sorting them into albums.'),
       ('RETRIEVAL', 'GENERATION', PINK, INDI, 'FETCHES the right pages', 'WRITES the answer',
        'The librarian finds the book; the writer writes the reply.'))


def s_mix(d, t):
    pill(d, L, 326, 'DON\'T MIX THEM UP', REDC, 1, MB(26), h=52)
    T(d, (L, 384), 'THE 3 MIX-UPS', fit(D, 'THE 3 MIX-UPS', R - L, 130), REDC, 1)
    txt(d, (L, 548), 'The pairs people swap all the time:', SB, 36, INKC)
    for i, (w1, w2, c1, c2, d1, d2, ana) in enumerate(MIX):
        a = prog(t, 0.05 + i * 1.8, 0.4)
        if a <= 0: continue
        yy = 612 + i * 268 + (1 - a) * 12
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 252), 24, fill=C(SOFT[INKC], a * 0.96))
        badge(d, L + 2, yy + 18, str(i + 1), REDC, 54, a)
        T(d, (L + 74, yy + 46), w1, D(46), c1, a, 'lm')
        T(d, (MID + 30, yy + 46), w2, D(46), c2, a, 'lm')
        T(d, (MID + 2, yy + 46), 'vs', SB(28), GREY, a, 'mm')
        txt(d, (L + 6, yy + 106), d1, SB, 30, INKC, a, MID - L - 20, 'lm')
        txt(d, (MID + 30, yy + 106), d2, SB, 30, INKC, a, R - MID - 36, 'lm')
        txt(d, (L + 6, yy + 176), ana, SR, 28, GREY, prog(t, 0.9 + i * 1.8, 0.35), R - L - 12, 'lm')


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', INDI, 1, solid=int(t * 2) % 2 == 0, f=MB(30))
    T(d, (L, 396), 'PDF TO ANSWER', fit(D, 'PDF TO ANSWER', R - L, 120), INKC, 1)
    txt(d, (L, 552), '6 steps, 6 different jobs:', SB, 34, INDI, prog(t, 0.1, 0.3))
    rows = (('PARSE', 'read the file into clean text'), ('EXTRACT', 'pull out key facts (optional)'),
            ('CHUNK', 'cut into bite-size passages'), ('EMBED', 'meaning into numbers'),
            ('INDEX', 'file them for fast search'), ('RETRIEVE', 'fetch the best passages'))
    card(d, 596, 952, INKC, prog(t, 0.2, 0.3))
    T(d, (L + 4, 624), 'BUILD ONCE', MB(24), GREY, prog(t, 0.2, 0.3), 'lm')
    for k, ((nm, v), (_, col)) in enumerate(zip(rows, STEPS)):
        aa = prog(t, 0.4 + k * 0.3, 0.3)
        yy = 650 + k * 58
        if k == 5:
            card(d, 968, 1110, PINK, aa)
            T(d, (L + 4, 996), 'EVERY QUESTION', MB(24), PINK, aa, 'lm')
            yy = 1030
        badge(d, L + 4, yy + 2, str(k + 1), col, 46, aa)
        pill(d, L + 64, yy, nm, col, aa, MB(24), h=50)
        txt(d, (L + 280, yy + 26), v, SB, 30, INKC, aa, R - L - 286, 'lm')
    T(d, (MID, 1160), '...then the AI writes the answer (GENERATION).', fit(SB, '...then the AI writes the answer (GENERATION).', R - L, 30), GREY, prog(t, 2.4, 0.3), 'mm')
    T(d, (MID, 1270), 'Which of these words was new to you?', fit(SB, 'Which of these words was new to you?', R - L, 40), INKC, prog(t, 3.4, 0.3), 'mm')
    T(d, (MID, 1330), 'Tell me in the comments', SR(32), GREY, prog(t, 3.8, 0.3), 'mm')


DUR = [8.0, 12.5, 11.5, 12.0, 12.0, 12.0, 13.0, 11.5, 10.0]
SCENES = [s_hook, s_parse, s_extract, s_chunk, s_embed, s_index, s_retrieve, s_mix, s_cheat]
