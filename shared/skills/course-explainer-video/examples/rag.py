"""AI Concepts training video: RAG (retrieval-augmented generation), for adults new to AI (draft v1, 2026-12-17).

Dana's brief: "make a training on RAG". House rules (2026-12-16): no opening quiz, teach through one running story,
explain every word on screen, big text (nothing under ~22 design px), panel ~20% bigger (ce.SAFE below).

Story: Leo (made up) puts an AI chatbot on his bike shop's website.
  1 hook: a customer asks about returning an e-bike after 45 days; the bot says "60 days!" (wrong, it's 30)
  2 ch.1 why it guessed: the model read the public internet up to a date, never Leo's handbook -> hallucination;
         retraining is slow; give it the book instead
  3 ch.2 RAG = an open-book exam: R retrieve, A augment, G generate
  4 ch.3 build the library once: chunk, embed, store (vector database)
  5 ch.4 a question comes in: question -> numbers -> 3 closest passages -> the prompt the AI really gets
  6 ch.5 the new answer (30 days, with its source) + why RAG wins + where you already use it
  7 ch.6 3 ways RAG goes wrong (wrong pages found, old pages, answer cut in half) + agentic RAG
  8 cheat sheet: build once / every question + comment ask

Look: house frosted panel over Dana's fairy-light tree photo (assets/photos/fairy-light-tree.jpg, v2 2026-12-17), zoomed 1.15x:
  python3 -c "from PIL import Image; im=Image.open('assets/photos/fairy-light-tree.jpg'); s=1920/im.height*1.15; r=im.resize((int(im.width*s),int(im.height*s))); l=int(r.width*.5-540); t=min(int(r.height*.56-960), r.height-1920); r.crop((l,t,l+1080,t+1920)).save('/tmp/bg.jpg')"
v1 used assets/photos/cafe-bar-laptop.jpg zoomed 1.35x at (0.5, 0.40) to hide the mouse.
Render:
  BG=/tmp/bg.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

INDI, ORNG, TEAL, PURP = (79, 70, 229), (222, 106, 24), (13, 128, 128), (147, 51, 180)
REDC, GRN = (206, 52, 52), (16, 140, 96)
INKC, GREY = (20, 28, 46), (96, 104, 120)
DARK = (22, 26, 36)
SOFT = {INDI: (230, 230, 252), ORNG: (253, 236, 220), TEAL: (220, 242, 240), PURP: (243, 228, 250),
        REDC: (252, 226, 226), INKC: (234, 236, 242), GRN: (222, 244, 234)}
L, R = X0, X1
MID = (L + R) / 2
ce.SAFE = (40, 320, 1040, 1540)   # bigger panel, like the databases video v5
META = {'series': 'AI CONCEPTS', 'course_tag': 'RAG 101', 'output': 'rag-silent.mp4',
        'start_in': 0.3, 'speed': 0.72}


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


def cyl(d, cx, cy, w, h, col, a=1):
    """A database drum."""
    if a <= 0: return
    e = h * 0.22
    d.rectangle((cx - w / 2, cy - h / 2 + e / 2, cx + w / 2, cy + h / 2 - e / 2), fill=C(col, a))
    d.ellipse((cx - w / 2, cy + h / 2 - e, cx + w / 2, cy + h / 2), fill=C(col, a))
    for k in (0.36, 0.64):
        yy = cy - h / 2 + h * k
        d.arc((cx - w / 2, yy - e / 2, cx + w / 2, yy + e / 2), 0, 180, fill=C(WHITE, a * 0.7), width=3)
    d.ellipse((cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + e), fill=C(tuple(min(255, c + 60) for c in col), a))


def bubble(d, x0, y0, x1, y1, col, a, me=False):
    """Chat bubble; me=True is the customer's (right side, solid)."""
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


def dots(d, x, y, t, col, a):
    for k in range(3):
        b = 0.5 + 0.5 * math.sin(t * 7 - k * 0.9)
        r = 8 + 3 * b
        d.ellipse((x + k * 34 - r, y - r - 6 * b, x + k * 34 + r, y + r - 6 * b), fill=C(col, a * (0.45 + 0.55 * b)))


def stamp(d, cx, cy, text, col, a, size=64, ang=-8):
    """A rubber-stamp word that thumps in."""
    if a <= 0: return
    f = D(int(size * (1 + 0.5 * (1 - a))))
    w, h = tw(text, f) + 50, size * 1.45
    im = Image.new('RGBA', (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.rounded_rectangle((10, 10, w + 10, h + 10), 12, outline=C(col, a), width=7)
    g.text(((w + 20) / 2, (h + 20) / 2 + 2), text, font=f, fill=C(col, a), anchor='mm')
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    d._image.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def doc(d, x, y, w, h, col, a, title=None, lines=5):
    """A paper page with a folded corner and gray text lines."""
    if a <= 0: return
    f = 30
    d.polygon([(x, y), (x + w - f, y), (x + w, y + f), (x + w, y + h), (x, y + h)], fill=C(WHITE, a), outline=C(col, a))
    d.line((x, y, x + w - f, y, x + w, y + f, x + w, y + h, x, y + h, x, y), fill=C(col, a), width=3)
    d.polygon([(x + w - f, y), (x + w - f, y + f), (x + w, y + f)], fill=C(SOFT[col], a))
    yy = y + 22
    if title:
        T(d, (x + 18, yy + 12), title, fit(MB, title, w - 50, 20), col, a, 'lm'); yy += 40
    for k in range(lines):
        if yy + 10 > y + h - 12: break
        ww = (w - 36) * (0.9 if k % 3 else 0.7)
        d.rounded_rectangle((x + 18, yy, x + 18 + ww, yy + 9), 4, fill=C((200, 205, 216), a)); yy += 24


def chapter(d, n, head, col, sub=None):
    pill(d, L, 326, f'CHAPTER {n}', col, 1, MB(26), h=52)
    T(d, (L, 384), head, fit(D, head, R - L, 120), col, 1)
    if sub: txt(d, (L, 548), sub, SB, 36, INKC)


# ---------- scenes ----------
Q = 'Can I return my e-bike after 45 days?'


def s_hook(d, t):
    T(d, (L, 300), 'RAG', D(250), INDI, 1)
    T(d, (L + 392, 372), 'HOW AI ANSWERS', fit(D, 'FROM YOUR DOCUMENTS', R - L - 392, 84), INKC, 1)
    T(d, (L + 392, 452), 'FROM YOUR DOCUMENTS', fit(D, 'FROM YOUR DOCUMENTS', R - L - 392, 84), INKC, 1)
    s = "Meet Leo. He puts an AI chatbot on his bike shop's website."
    txt(d, (L, 616), s, SB, 36, INKC)
    # chat window
    d.rounded_rectangle((L - 14, 680, R + 14, 1180), 26, fill=C((246, 247, 250), 0.96), outline=C((205, 210, 222), 1), width=3)
    T(d, (L + 10, 716), "LEO'S BIKES · HELP CHAT", MB(24), GREY, 1, 'lm')
    a = prog(t, 0.0, 0.35)
    fq = SB(32)
    qx0 = R - tw(Q, fq) - 40
    bubble(d, qx0, 758 + (1 - a) * 20, R, 838 + (1 - a) * 20, INDI, a, me=True)
    T(d, (qx0 + 20, 798 + (1 - a) * 20), Q, fq, WHITE, a, 'lm')
    bot_icon(d, L + 30, 910, 30, TEAL, 1)
    if t < 1.6:
        bubble(d, L + 76, 870, L + 236, 950, TEAL, 1)
        dots(d, L + 122, 912, t, TEAL, 1)
    else:
        a = prog(t, 1.6, 0.3)
        bubble(d, L + 76, 870, R - 60, 1010, TEAL, 1)
        T(d, (L + 100, 912), typed('Sure! You have 60 days to', t, 1.6, 30), SB(34), INKC, 1, 'lm')
        T(d, (L + 100, 962), typed('return it. Enjoy the ride!', t, 2.5, 30), SB(34), INKC, 1, 'lm')
    a = prog(t, 3.6, 0.25)
    stamp(d, R - 150, 1070, 'WRONG', REDC, a, 70, -8)
    txt(d, (L + 10, 1110), "Leo's policy: 30 days.", SB, 34, REDC, prog(t, 3.9, 0.3), R - L - 340)
    s = 'So why did it make that up, and how do you fix it?'
    txt(d, (L, 1236), s, SB, 36, INKC, prog(t, 4.6, 0.3))
    s = 'The fix has a name: RAG.'
    txt(d, (L, 1296), s, SB, 36, INDI, prog(t, 5.2, 0.3))


def s_why(d, t):
    chapter(d, 1, 'WHY IT GUESSED', REDC, 'The AI never read Leo\'s handbook.')
    # what the model knows
    a = prog(t, 0.3, 0.4)
    card(d, 600, 860, INDI, a, L - 14, MID - 10)
    T(d, (L + 6, 634), 'WHAT THE AI READ', MB(24), INDI, a)
    for k, s in enumerate(('A huge pile of the', 'public internet,', 'up to a cutoff date.')):
        T(d, (L + 6, 690 + k * 46), s, SB(32), INKC, a)
    a = prog(t, 1.4, 0.4)
    card(d, 600, 860, REDC, a, MID + 10, R + 14)
    T(d, (MID + 30, 634), 'WHAT IT NEVER SAW', MB(24), REDC, a)
    doc(d, MID + 24, 684, 110, 150, REDC, a, None, 5)
    for k, s in enumerate(("Leo's handbook:", 'private, and', 'updated last', 'week.')):
        T(d, (MID + 150, 680 + k * 42), s, fit(SB, "Leo's handbook:", R - MID - 150, 30), INKC, a)
    if a > 0:
        cx, cy = MID + 79, 759
        aa = prog(t, 1.9, 0.3)
        d.line((cx - 50, cy - 50, cx + 50, cy + 50), fill=C(REDC, aa), width=10)
        d.line((cx - 50, cy + 50, cx + 50, cy - 50), fill=C(REDC, aa), width=10)
    a = prog(t, 2.8, 0.4)
    card(d, 884, 1080, INKC, a)
    s = 'So it filled the gap with what SOUNDS right.'
    txt(d, (L + 10, 912), s, SB, 34, INKC, a, R - L - 20)
    s = 'That confident made-up answer is called a'
    txt(d, (L + 10, 966), s, SR, 30, GREY, a, R - L - 20)
    T(d, (L + 10, 1004), 'HALLUCINATION.', D(56), REDC, prog(t, 3.3, 0.3))
    a = prog(t, 4.4, 0.4)
    card(d, 1104, 1400, GRN, a)
    T(d, (L + 10, 1132), 'THE FIX?', MB(26), GRN, a)
    s = "Retrain the AI on Leo's files? Slow, costly,"
    txt(d, (L + 10, 1176), s, SR, 30, GREY, a, R - L - 20)
    s = 'and out of date the next time he edits one.'
    txt(d, (L + 10, 1218), s, SR, 30, GREY, a, R - L - 20)
    s = 'Easier: hand it the right pages'
    txt(d, (L + 10, 1280), s, SB, 38, INKC, prog(t, 5.2, 0.4), R - L - 20)
    s = 'every time someone asks.'
    txt(d, (L + 10, 1330), s, SB, 38, INKC, prog(t, 5.2, 0.4), R - L - 20)


RAG3 = (('R', 'RETRIEVAL', 'Find the right pages in your documents.', INDI),
        ('A', 'AUGMENTED', 'Add those pages to the question.', ORNG),
        ('G', 'GENERATION', 'The AI writes the answer from them.', TEAL))


def s_open(d, t):
    pill(d, L, 326, 'CHAPTER 2', INDI, 1, MB(26), h=52)
    T(d, (L, 380), 'RAG = AN OPEN-BOOK', fit(D, 'RAG = AN OPEN-BOOK', R - L, 120), INDI, 1)
    T(d, (L, 494), 'EXAM FOR AI', fit(D, 'RAG = AN OPEN-BOOK', R - L, 120), INKC, 1)
    s = 'It stands for Retrieval-Augmented Generation:'
    txt(d, (L, 656), s, SB, 30, GREY, prog(t, 0.2, 0.3))
    for i, (ltr, word, what, col) in enumerate(RAG3):
        a = prog(t, 0.7 + i * 1.3, 0.4)
        if a <= 0: continue
        yy = 712 + i * 150 + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 134), 24, fill=C(SOFT[col], a * 0.96))
        d.rounded_rectangle((L + 4, yy + 16, L + 106, yy + 118), 20, fill=C(col, a))
        T(d, (L + 55, yy + 69), ltr, D(74), WHITE, a, 'mm')
        T(d, (L + 132, yy + 44), word, D(48), col, a, 'lm')
        txt(d, (L + 132, yy + 98), what, SB, 30, INKC, a, R - L - 140, 'lm')
    a = prog(t, 5.0, 0.4)
    if a > 0:
        # mini flow: book -> pages -> question -> answer
        y = 1200
        doc(d, L, y, 110, 130, INDI, a, None, 4)
        doc(d, L + 14, y + 14, 110, 130, INDI, a, None, 4)
        arrow(d, L + 140, y + 70, L + 220, y + 70, ORNG, a, 5, 16)
        d.rounded_rectangle((L + 232, y + 18, L + 520, y + 122), 18, fill=C(WHITE, a), outline=C(ORNG, a), width=3)
        T(d, (L + 250, y + 48), '3 pages', SB(28), ORNG, a, 'lm')
        T(d, (L + 250, y + 92), '+ the question', SB(28), INKC, a, 'lm')
        arrow(d, L + 532, y + 70, L + 612, y + 70, TEAL, a, 5, 16)
        bot_icon(d, L + 660, y + 70, 40, TEAL, a)
        T(d, (L + 714, y + 70), 'answer', SB(32), TEAL, prog(t, 5.6, 0.3), 'lm')


BUILD = (('CHUNK', 'Cut every document into small passages,', 'about a paragraph each.', INDI),
         ('EMBED', 'Turn each passage into a list of numbers', 'that captures its MEANING (an "embedding").', ORNG),
         ('STORE', 'Save them in a vector database,', 'built to find "close in meaning" fast.', TEAL))


def s_build(d, t):
    chapter(d, 3, 'BUILD THE LIBRARY', INDI, 'Done once, before anyone asks anything.')
    for i, (nm, l1, l2, col) in enumerate(BUILD):
        a = prog(t, 0.4 + i * 2.2, 0.4)
        if a <= 0: continue
        yy = 600 + i * 270 + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 250), 24, fill=C(SOFT[col], a * 0.96))
        badge(d, L + 2, yy + 18, str(i + 1), col, 60, a)
        T(d, (L + 82, yy + 49), nm, D(50), col, a, 'lm')
        txt(d, (L + 6, yy + 110), l1, SB, 30, INKC, a, R - L - 12, 'lm')
        txt(d, (L + 6, yy + 150), l2, SR, 29, GREY, a, R - L - 12, 'lm')
        ia = prog(t, 0.9 + i * 2.2, 0.5)
        gy = yy + 186
        if i == 0:
            # a page splitting into 4 passages
            for k in range(4):
                sx = L + 300 + k * 140 * ia
                d.rounded_rectangle((sx, gy, sx + 118, gy + 46), 10, fill=C(WHITE, a), outline=C(INDI, a), width=3)
                d.rounded_rectangle((sx + 12, gy + 12, sx + 100, gy + 19), 3, fill=C((200, 205, 216), a))
                d.rounded_rectangle((sx + 12, gy + 27, sx + 76, gy + 34), 3, fill=C((200, 205, 216), a))
            T(d, (L + 6, gy + 23), 'Returns policy', SB(26), INDI, a, 'lm')
        elif i == 1:
            d.rounded_rectangle((L + 6, gy - 4, L + 266, gy + 48), 10, fill=C(WHITE, a), outline=C(ORNG, a), width=3)
            T(d, (L + 20, gy + 22), '"30 days, unused"', SB(26), INKC, a, 'lm')
            arrow(d, L + 278, gy + 22, L + 330, gy + 22, ORNG, ia, 5, 14)
            nums = '[0.12, -0.83, 0.47, ...]'
            T(d, (L + 344, gy + 22), typed(nums, t, 1.3 + 2.2, 26), fit(MB, nums, R - L - 344, 28), ORNG, ia, 'lm')
        else:
            cyl(d, R - 60, gy + 6, 100, 108, TEAL, a)
            for k in range(5):
                f = clamp((t - (5.0 + k * 0.35)) / 0.6)
                if f <= 0 or f >= 1: continue
                x = L + 20 + (R - 140 - L - 20) * ease(f)
                d.rounded_rectangle((x, gy, x + 70, gy + 40), 8, fill=C(WHITE, a), outline=C(TEAL, a), width=3)
            txt(d, (L + 6, gy + 23), 'Pinecone, pgvector, Chroma...', MB, 24, TEAL, a, 560, 'lm')


def s_ask(d, t):
    chapter(d, 4, 'A QUESTION COMES IN', ORNG)
    fq = SB(30)
    a = 1
    bubble(d, R - tw(Q, fq) - 40, 550, R, 614, INDI, a, me=True)
    T(d, (R - tw(Q, fq) - 20, 582), Q, fq, WHITE, a, 'lm')
    # step 1: search by meaning
    a = prog(t, 0.4, 0.4)
    card(d, 636, 960, INDI, a)
    badge(d, L + 2, 654, '1', INDI, 52, a)
    txt(d, (L + 70, 680), 'RETRIEVE: the question becomes numbers', SB, 30, INKC, a, R - L - 80, 'lm')
    txt(d, (L + 70, 720), 'too. Find the 3 passages closest in meaning.', SR, 28, GREY, a, R - L - 80, 'lm')
    if a > 0:
        mx, my, mw, mh = L + 10, 756, 380, 190
        pts = [(0.1, 0.25), (0.2, 0.75), (0.34, 0.45), (0.72, 0.22), (0.84, 0.48), (0.64, 0.6), (0.92, 0.85), (0.48, 0.88), (0.12, 0.55)]
        near = (3, 4, 5)
        q = prog(t, 1.2, 0.7)
        qx, qy = mx + mw * (0.15 + 0.62 * q), my + mh * (0.95 - 0.55 * q)
        for k, (px, py) in enumerate(pts):
            X, Y = mx + mw * px, my + mh * py
            on = k in near and q >= 1
            if on: d.line((qx, qy, X, Y), fill=C(INDI, a), width=3)
            d.ellipse((X - 10, Y - 10, X + 10, Y + 10), fill=C(INDI if on else (175, 182, 196), a))
        d.ellipse((qx - 13, qy - 13, qx + 13, qy + 13), fill=C(ORNG, a))
        hits = ('Returns: 30 days, unused', 'Bring the receipt', 'Refund to the same card')
        for k, h in enumerate(hits):
            ha = prog(t, 2.2 + k * 0.3, 0.3)
            yy = 772 + k * 58
            d.rounded_rectangle((L + 420, yy, R, yy + 48), 10, fill=C(WHITE, ha), outline=C(INDI, ha), width=3)
            T(d, (L + 436, yy + 24), h, fit(SB, h, R - L - 452, 25), INKC, ha, 'lm')
    # step 2: the prompt
    a = prog(t, 3.6, 0.4)
    if a > 0:
        badge(d, L + 2, 986, '2', ORNG, 52, a)
        txt(d, (L + 70, 1012), 'AUGMENT: what the AI actually receives', SB, 30, INKC, a, R - L - 80, 'lm')
        d.rounded_rectangle((L - 14, 1054, R + 14, 1400), 18, fill=C(DARK, a))
        lines = (("Answer using ONLY the passages below.", (255, 214, 150)),
                 ("If the answer isn't there, say you don't know.", (255, 214, 150)),
                 ("[1] Returns: within 30 days, unused...", (180, 230, 255)),
                 ("[2] Bring the receipt...", (180, 230, 255)),
                 ("[3] Refunds go to the same card...", (180, 230, 255)),
                 ("Question: " + Q, (150, 240, 190)))
        ff = fit(lambda s: M(s, 700), lines[1][0], R - L - 16, 26)
        s0 = 3.9
        for k, (ln, col) in enumerate(lines):
            T(d, (L + 4, 1092 + k * 50), typed(ln, t, s0, 40), ff, col, a, 'lm')
            s0 += len(ln) / 40 + 0.1


WINS = (('UP TO DATE', 'Edit the document and the next answer changes.'),
        ('YOUR PRIVATE FILES', 'Not just the public internet.'),
        ('SHOWS ITS SOURCES', 'You can click and check.'),
        ('FEWER MADE-UP ANSWERS', 'Fewer, not zero.'))


def s_answer(d, t):
    chapter(d, 5, 'THE NEW ANSWER', GRN)
    a = 1
    bot_icon(d, L + 30, 594, 30, TEAL, a)
    bubble(d, L + 76, 556, R + 14, 760, TEAL, a)
    T(d, (L + 100, 598), typed('Sorry, e-bikes can be returned within', t, 0.1, 34), SB(32), INKC, a, 'lm')
    T(d, (L + 100, 642), typed('30 days, unused, with the receipt.', t, 1.2, 34), SB(32), INKC, a, 'lm')
    pill(d, L + 100, 682, 'SOURCE: Returns policy, sec. 2', TEAL, prog(t, 2.3, 0.3), MB(24), h=50)
    stamp(d, R - 100, 712, 'CORRECT', GRN, prog(t, 2.6, 0.25), 46, -8)
    a = prog(t, 3.3, 0.3)
    txt(d, (L, 794), 'WHY EVERYONE USES RAG', MB, 28, GRN, a)
    for i, (k, v) in enumerate(WINS):
        a = prog(t, 3.6 + i * 0.6, 0.35)
        yy = 836 + i * 84
        check(d, L + 6, yy + 30, GRN, a, 1.0)
        txt(d, (L + 56, yy + 18), k, SB, 32, INKC, a, R - L - 60, 'lm')
        txt(d, (L + 56, yy + 56), v, SR, 27, GREY, a, R - L - 60, 'lm')
    a = prog(t, 6.4, 0.4)
    card(d, 1186, 1400, INDI, a)
    txt(d, (L + 10, 1214), "YOU'VE ALREADY USED IT", MB, 26, INDI, a)
    for k, s in enumerate(('Chat-with-your-files tools (like Claude Projects)', 'Help-desk chatbots on company websites',
                           'AI search that cites its links (like Perplexity)')):
        txt(d, (L + 10, 1262 + k * 44), '· ' + s, SB, 29, INKC, prog(t, 6.8 + k * 0.35, 0.3), R - L - 20)


FAILS = (('WRONG PAGES FOUND', 'The customer says "refund", the handbook says', '"return", and the search misses it.',
          'Fix: search by meaning AND keywords.'),
         ('OLD PAGES IN THE LIBRARY', "Last year's 60-day policy is still in there,", 'so the AI quotes it, confidently.',
          'Fix: remove old versions, keep dates on pages.'),
         ('ANSWER CUT IN HALF', 'The passage ends right before', '"...except e-bikes: 14 days."',
          'Fix: overlap the passages a little.'))


def s_fail(d, t):
    chapter(d, 6, '3 WAYS RAG GOES WRONG', REDC, 'Bad pages in = bad answer out.')
    for i, (h, l1, l2, fx) in enumerate(FAILS):
        a = prog(t, 0.4 + i * 1.9, 0.4)
        if a <= 0: continue
        yy = 600 + i * 222 + (1 - a) * 12
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 206), 22, fill=C(SOFT[REDC], a * 0.96))
        badge(d, L + 2, yy + 16, str(i + 1), REDC, 56, a)
        T(d, (L + 76, yy + 44), h, fit(D, h, R - L - 90, 44), REDC, a, 'lm')
        txt(d, (L + 6, yy + 98), l1, SB, 29, INKC, a, R - L - 12, 'lm')
        txt(d, (L + 6, yy + 136), l2, SB, 29, INKC, a, R - L - 12, 'lm')
        txt(d, (L + 6, yy + 176), fx, SB, 28, GRN, prog(t, 0.9 + i * 1.9, 0.35), R - L - 12, 'lm')
    a = prog(t, 6.4, 0.4)
    card(d, 1272, 1400, INDI, a)
    txt(d, (L + 10, 1300), 'NEXT LEVEL: AGENTIC RAG', MB, 26, INDI, a)
    txt(d, (L + 10, 1344), 'The AI searches again and again until it has enough.', SR, 28, INKC, a, R - L - 20)


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', INDI, 1, solid=int(t * 2) % 2 == 0, f=MB(30))
    T(d, (L, 396), 'RAG IN ONE SCREEN', fit(D, 'RAG IN ONE SCREEN', R - L, 116), INKC, 1)
    txt(d, (L, 540), 'An open-book exam for AI: it answers from YOUR pages.', SB, 32, INDI, prog(t, 0.1, 0.3))
    rows = ((('BUILD ONCE', INDI), (('CHUNK', 'cut docs into passages'), ('EMBED', 'turn each into meaning numbers'),
                                     ('STORE', 'save in a vector database'))),
            (('EVERY QUESTION', TEAL), (('RETRIEVE', 'find the 3 closest passages'), ('AUGMENT', 'add them to the question'),
                                         ('GENERATE', 'answer from them, with sources'))))
    y = 604
    for g, ((head, col), items) in enumerate(rows):
        a = prog(t, 0.4 + g * 1.4, 0.3)
        card(d, y, y + 286, col, a)
        T(d, (L + 10, y + 34), head, MB(26), col, a, 'lm')
        for k, (nm, v) in enumerate(items):
            aa = prog(t, 0.6 + g * 1.4 + k * 0.3, 0.3)
            yy = y + 66 + k * 70
            pill(d, L + 10, yy, nm, col, aa, MB(24), h=52)
            txt(d, (L + 250, yy + 26), v, SB, 30, INKC, aa, R - L - 260, 'lm')
        y += 306
    T(d, (MID, 1268), 'What documents would YOU give your AI?', fit(SB, 'What documents would YOU give your AI?', R - L, 40), INKC, prog(t, 3.6, 0.3), 'mm')
    T(d, (MID, 1330), 'Tell me in the comments', SR(32), GREY, prog(t, 4.0, 0.3), 'mm')


DUR = [10.0, 12.0, 11.5, 13.0, 17.0, 14.0, 13.5, 10.0]
SCENES = [s_hook, s_why, s_open, s_build, s_ask, s_answer, s_fail, s_cheat]
