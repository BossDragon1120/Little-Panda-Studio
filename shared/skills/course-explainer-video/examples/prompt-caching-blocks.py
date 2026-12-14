"""AI Concepts video: PROMPT CACHING explained with a toy block tower (draft, 2026-12-14).

Dana asked to start from scratch and explain caching "like to a 3-year-old" after the layman and
beginner-dev versions were still confusing.

The picture: your chat with an AI is a tower of blocks; each new message is one block on top.
  - Without caching, the AI knocks the tower down and rebuilds it from the bottom every time you talk.
  - With caching, it keeps the tower and just adds your new block.
  - Rule 1: change a block at the bottom and everything above it gets rebuilt (prefix match).
  - Rule 2: walk away too long and the tower gets put away (cache expires after ~5 minutes unused).
Fun device: hook quiz "To add 1 block, would you A) keep the tower or B) knock it down and rebuild?"
("Without caching, AI picks B"), and a comment ask ("comment a block if it clicked").

Look: house frosted panel over Dana's string lights at night photo (assets/photos/string-lights-night.jpg).
Sources: Anthropic prompt caching docs/article (prefix match, 5-minute default, up to 90% cheaper / 85% faster).
Render:
  BG=assets/photos/string-lights-night.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

TEAL, ORNG, REDC = (13, 128, 128), (222, 106, 24), (206, 52, 52)
INKC, GREY = (20, 28, 46), (96, 104, 120)
SOFT = {TEAL: (220, 242, 240), ORNG: (253, 236, 220), REDC: (252, 226, 226), INKC: (234, 236, 242)}
TOY = [(79, 70, 229), (16, 150, 105), (234, 179, 8), (14, 165, 233), (168, 85, 247), (236, 72, 153)]
L, R = X0, X1
MID = (L + R) / 2
BW, BH = 220, 58          # block size
META = {'series': 'AI CONCEPTS', 'course_tag': 'PROMPT CACHING', 'output': 'prompt-caching-blocks.mp4',
        'start_in': 0.3, 'speed': 0.8}


def SB(s): return S(s, 800)
def SR(s): return S(s, 600)


# ---------- pieces ----------
def badge(d, x, y, text, col, size=70, a=1):
    if a <= 0: return
    d.ellipse((x, y, x + size, y + size), fill=C(col, a))
    T(d, (x + size / 2, y + size / 2 + 2), text, D(int(size * 0.62)), WHITE, a, 'mm')


def pill(d, x, y, text, col, a=1, f=None, anchor='l', h=50):
    if a <= 0: return 0
    f = f or M(26, 800)
    w = tw(text, f) + 36
    x0 = x if anchor == 'l' else (x - w if anchor == 'r' else x - w / 2)
    d.rounded_rectangle((x0, y, x0 + w, y + h), h // 2, fill=C(col, a))
    T(d, (x0 + w / 2, y + h / 2 + 1), text, f, WHITE, a, 'mm')
    return w


def tagline(d, y, text, a, col=GREY, size=34, font=None):
    T(d, (MID, y), text, fit(font or SR, text, R - L, size), col, a, 'mm')


def bubble(d, x0, y, w, h, col, a, right=False, text=None, f=None):
    if a <= 0: return
    d.rounded_rectangle((x0, y, x0 + w, y + h), h // 2 if h < 60 else 18, fill=C(col, a))
    if text: T(d, (x0 + w / 2, y + h / 2 + 1), text, f or SB(30), WHITE, a, 'mm')


def card(d, y0, y1, col, a):
    if a > 0: d.rounded_rectangle((L - 14, y0, R + 14, y1), 24, fill=C(SOFT[col], a * 0.96))


def toy(d, cx, y, col, a=1, text=None, dx=0, dy=0, outline=None):
    """One toy block, bottom-left anchored at (cx - BW/2 + dx, y + dy)."""
    if a <= 0: return
    x0 = cx - BW / 2 + dx; y0 = y + dy
    shade = tuple(int(c * 0.78) for c in col)
    d.rounded_rectangle((x0, y0, x0 + BW, y0 + BH), 14, fill=C(shade, a))
    d.rounded_rectangle((x0, y0, x0 + BW, y0 + BH - 8), 14, fill=C(col, a))
    for k in (0.3, 0.7):   # two little bumps on top
        bx = x0 + BW * k
        d.rounded_rectangle((bx - 22, y0 - 12, bx + 22, y0 + 4), 6, fill=C(col, a))
    if outline: d.rounded_rectangle((x0 - 6, y0 - 18, x0 + BW + 6, y0 + BH + 6), 18, outline=C(outline, a), width=5)
    if text: T(d, (x0 + BW / 2, y0 + BH / 2 - 3), text, SB(24), WHITE, a, 'mm')


def slot(base, i): return base - (i + 1) * (BH + 10)   # y of block i (0 = bottom)


def counter(d, x, y, label, n, col, a=1):
    if a <= 0: return
    T(d, (x, y), label, M(24, 800), GREY, a, 'mm')
    T(d, (x, y + 70), str(n), D(110), col, a, 'mm')


# ---------- scenes ----------
def s_hook(d, t):
    T(d, (L, 318), 'PROMPT', fit(D, 'CACHING', 470, 160), INKC, 1)
    T(d, (L, 478), 'CACHING', fit(D, 'CACHING', 470, 160), TEAL, 1)
    T(d, (L, 660), 'explained with', SB(38), GREY, 1)
    T(d, (L, 708), 'toy blocks', SB(44), INKC, 1)
    cx, base = R - 150, 900
    for i in range(5): toy(d, cx, slot(base, i), TOY[i])
    bob = 8 * math.sin(t * 4)
    toy(d, cx, slot(base, 5) - 70 + bob, ORNG, 1, 'NEW')
    y = 930
    q = 'To add 1 block on top, would you...'
    T(d, (L, y), q, fit(SB, q, R - L, 42), INKC, 1)
    opts = (('A', 'Keep the tower. Add 1 block.', TEAL), ('B', 'Knock it down. Rebuild it all.', REDC))
    for i, (k, txt, col) in enumerate(opts):
        yy = y + 80 + i * 106
        card(d, yy - 12, yy + 80, col, 1)
        badge(d, L + 6, yy, k, col, 68, 1)
        T(d, (L + 100, yy + 34), txt, fit(SB, txt, R - L - 120, 40), INKC, 1, 'lm')
    tagline(d, 1336, 'Easy, right? Without caching, AI picks B.', prog(t, 1.0, 0.3), INKC, 38, SB)


def s_without(d, t):
    T(d, (L, 322), 'WITHOUT CACHING', fit(D, 'WITHOUT CACHING', R - L, 116), REDC, 1)
    pt1, pt2 = 'Every time you talk, the AI', 'knocks the tower down and rebuilds it.'
    T(d, (L, 474), pt1, fit(SB, pt2, R - L, 42), INKC, 1)
    T(d, (L, 528), pt2, fit(SB, pt2, R - L, 42), INKC, 1)
    cx, base = L + 200, 1080
    fall = prog(t, 0.9, 0.7)
    built = 0
    for i in range(6):
        s = 2.0 + i * 0.5
        if t < 1.9:   # the old tower, then it falls
            dx = (1 if i % 2 else -1) * fall * (40 + i * 22)
            dy = fall * (i * 40)
            toy(d, cx, slot(base, i), TOY[i % 5] if i < 5 else ORNG, 1 - fall, dx=dx, dy=dy)
        else:
            k = prog(t, s, 0.35)
            if k > 0:
                built += 1
                toy(d, cx, slot(base, i) - (1 - k) * 120, TOY[i % 5] if i < 5 else ORNG, k, 'NEW' if i == 5 else None)
    a = prog(t, 1.9, 0.3)
    counter(d, R - 190, 690, 'BLOCKS BUILT', built, REDC, a)
    T(d, (R - 190, 860), 'for 1 new block', SB(30), GREY, a, 'mm')
    a2 = prog(t, 5.4, 0.4)
    card(d, 1120, 1400, REDC, a2)
    s1 = 'Your chat = the tower. Each message = a block.'
    T(d, (L + 10, 1156), s1, fit(SB, s1, R - L - 20, 38), INKC, a2)
    s2 = 'Rebuilding it all = slow, and you pay for every block.'
    T(d, (L + 10, 1230), s2, fit(SR, s2, R - L - 20, 34), REDC, prog(t, 6.0, 0.4))
    s3 = 'Long chat? Tall tower. Very slow.'
    T(d, (L + 10, 1300), s3, fit(SB, s3, R - L - 20, 36), INKC, prog(t, 6.6, 0.4))


def s_with(d, t):
    T(d, (L, 322), 'WITH CACHING', fit(D, 'WITH CACHING', R - L, 130), TEAL, 1)
    pt1, pt2 = 'The AI keeps the tower.', 'It just adds your new block.'
    T(d, (L, 492), pt1, fit(SB, pt2, R - L, 44), INKC, 1)
    T(d, (L, 548), pt2, fit(SB, pt2, R - L, 44), INKC, 1)
    cx, base = L + 200, 1080
    glow = prog(t, 0.5, 0.4)
    for i in range(5):
        toy(d, cx, slot(base, i), TOY[i])
    if glow > 0:
        d.rounded_rectangle((cx - BW / 2 - 16, slot(base, 4) - 26, cx + BW / 2 + 16, base + 4), 22, outline=C(TEAL, glow), width=6)
        pill(d, cx, base + 22, 'KEPT', TEAL, glow, M(24, 800), 'c', 44)
    k = prog(t, 1.4, 0.4)
    toy(d, cx, slot(base, 5) - (1 - k) * 160, ORNG, k, 'NEW')
    counter(d, R - 190, 690, 'BLOCKS BUILT', 1 if k > 0.5 else 0, TEAL, prog(t, 1.8, 0.3))
    T(d, (R - 190, 860), 'just the new one', SB(30), GREY, prog(t, 1.8, 0.3), 'mm')
    a2 = prog(t, 3.0, 0.4)
    card(d, 1150, 1400, TEAL, a2)
    s1 = 'That is prompt caching.'
    T(d, (L + 10, 1186), s1, fit(SB, s1, R - L - 20, 44), TEAL, a2)
    s2 = 'Up to 90% cheaper. Up to 85% faster.'
    T(d, (L + 10, 1262), s2, fit(SB, s2, R - L - 20, 40), INKC, prog(t, 3.6, 0.4))
    s3 = '(for long chats, per Anthropic)'
    T(d, (L + 10, 1320), s3, fit(SR, s3, R - L - 20, 28), GREY, prog(t, 3.6, 0.4))


def s_bottom(d, t):
    badge(d, L, 322, '1', INKC, 70, 1)
    T(d, (L + 90, 318), "DON'T TOUCH", fit(D, "DON'T TOUCH", R - L - 90, 116), INKC, 1)
    T(d, (L, 440), 'THE BOTTOM', fit(D, "DON'T TOUCH", R - L - 90, 116), REDC, 1)
    pt = 'Change a low block and everything above it falls.'
    T(d, (L, 590), pt, fit(SB, pt, R - L, 38), INKC, 1)
    cx, base = L + 200, 1130
    labels = ('rules', 'rules', 'old chat', 'old chat', 'old chat', 'new')
    hit = prog(t, 1.0, 0.3)
    fall = prog(t, 2.0, 0.6)
    rebuilt = 0
    for i in range(6):
        col = TOY[i % 5] if i < 5 else ORNG
        if i == 1 and hit > 0.5: col = REDC
        if i <= 1:
            toy(d, cx, slot(base, i), col, 1, 'CHANGED' if (i == 1 and hit > 0.5) else labels[i])
            continue
        if t < 3.0:
            dx = (1 if i % 2 else -1) * fall * (50 + i * 20); dy = fall * i * 30
            shake = 4 * math.sin(t * 40) if 1.4 < t < 2.0 else 0
            toy(d, cx, slot(base, i), col, 1 - fall, labels[i], dx=dx + shake, dy=dy)
        else:
            k = prog(t, 3.0 + (i - 2) * 0.45, 0.35)
            if k > 0:
                rebuilt += 1
                toy(d, cx, slot(base, i) - (1 - k) * 100, col, k, labels[i])
    a = prog(t, 1.0, 0.3)
    T(d, (R - 190, 700), 'oops, a low', SB(32), REDC, a, 'mm')
    T(d, (R - 190, 744), 'block changed', SB(32), REDC, a, 'mm')
    counter(d, R - 190, 830, 'REBUILT', rebuilt, REDC, prog(t, 3.0, 0.3))
    a2 = prog(t, 5.2, 0.4)
    card(d, 1160, 1400, TEAL, a2)
    s1 = 'Keep the low blocks the same.'
    T(d, (L + 10, 1194), s1, fit(SB, s1, R - L - 20, 42), TEAL, a2)
    s2 = 'Only ever add new blocks on top.'
    T(d, (L + 10, 1256), s2, fit(SB, s1, R - L - 20, 42), TEAL, a2)
    s3 = 'Low blocks = the AI app\'s rules + your old chat.'
    T(d, (L + 10, 1326), s3, fit(SR, s3, R - L - 20, 30), GREY, prog(t, 5.8, 0.4))


def s_away(d, t):
    badge(d, L, 322, '2', INKC, 70, 1)
    T(d, (L + 90, 318), "DON'T WALK", fit(D, "DON'T WALK", R - L - 90, 116), INKC, 1)
    T(d, (L, 440), 'AWAY TOO LONG', fit(D, 'AWAY TOO LONG', R - L, 116), REDC, 1)
    pt = 'Leave for a while and the tower gets put away.'
    T(d, (L, 584), pt, fit(SB, pt, R - L, 38), INKC, 1)
    cx, base = L + 200, 1080
    # clock on the right
    ccx, ccy, r = R - 190, 800, 110
    d.ellipse((ccx - r, ccy - r, ccx + r, ccy + r), fill=C(WHITE, 1), outline=C(INKC, 1), width=6)
    ang = -math.pi / 2 + clamp((t - 0.4) / 2.2) * 2 * math.pi * 0.85
    d.line((ccx, ccy, ccx + 0.8 * r * math.cos(ang), ccy + 0.8 * r * math.sin(ang)), fill=C(REDC, 1), width=8)
    d.ellipse((ccx - 10, ccy - 10, ccx + 10, ccy + 10), fill=C(INKC, 1))
    T(d, (ccx, ccy + r + 40), 'about 5 min', SB(32), INKC, 1, 'mm')
    away = prog(t, 2.8, 0.9)
    # toy box under the tower
    bx0, by0 = cx - BW / 2 - 30, base + 6
    for i in range(6):
        col = TOY[i % 5] if i < 5 else ORNG
        y = slot(base, i)
        toy(d, cx, y + away * (base - y - 20), col, 1 - away)
    a = prog(t, 2.6, 0.3)
    if a > 0:
        d.rounded_rectangle((bx0, by0 - 70, bx0 + BW + 60, by0 + 40), 16, fill=C((150, 96, 52), a))
        T(d, (cx, by0 - 15), 'TOY BOX', D(40), WHITE, a, 'mm')
    a2 = prog(t, 4.4, 0.4)
    card(d, 1170, 1400, REDC, a2)
    s1 = 'The AI tidies up after about 5 minutes.'
    T(d, (L + 10, 1204), s1, fit(SB, s1, R - L - 20, 40), INKC, a2)
    s2 = 'Come back later? It builds from the bottom again.'
    T(d, (L + 10, 1270), s2, fit(SR, s2, R - L - 20, 34), REDC, prog(t, 5.0, 0.4))
    s3 = 'A little slower. Nothing breaks.'
    T(d, (L + 10, 1328), s3, fit(SR, s3, R - L - 20, 30), GREY, prog(t, 5.6, 0.4))


def s_real(d, t):
    T(d, (L, 322), 'IN REAL LIFE', fit(D, 'IN REAL LIFE', R - L, 130), INKC, 1)
    pt1, pt2 = 'Notion added prompt caching to Notion AI', 'to make it faster and cheaper.'
    T(d, (L, 492), pt1, fit(SB, pt1, R - L, 40), TEAL, 1)
    T(d, (L, 544), pt2, fit(SB, pt1, R - L, 40), TEAL, 1)
    cx, base = R - 170, 1040
    labs = (('AI instructions', TOY[0]), ('your page', TOY[1]), ('your page', TOY[1]), ('your page', TOY[1]))
    for i, (lab, col) in enumerate(labs):
        toy(d, cx, slot(base, i), col, prog(t, 0.3 + i * 0.25, 0.3), lab)
    k = prog(t, 2.0, 0.4)
    toy(d, cx, slot(base, 4) - (1 - k) * 140, ORNG, k, 'your question')
    g = prog(t, 1.4, 0.3)
    if g > 0:
        d.rounded_rectangle((cx - BW / 2 - 14, slot(base, 3) - 24, cx + BW / 2 + 14, base + 4), 20, outline=C(TEAL, g), width=5)
    T(d, (L, 650), 'Bottom blocks:', SB(34), GREY, prog(t, 1.2, 0.3))
    T(d, (L, 696), 'the same every time', SB(40), TEAL, prog(t, 1.4, 0.3))
    T(d, (L, 760), 'KEPT', D(70), TEAL, prog(t, 1.6, 0.3))
    T(d, (L, 880), 'Top block:', SB(34), GREY, prog(t, 2.2, 0.3))
    T(d, (L, 926), 'new every time', SB(40), ORNG, prog(t, 2.2, 0.3))
    T(d, (L, 990), 'ADDED', D(70), ORNG, prog(t, 2.4, 0.3))
    a = prog(t, 3.6, 0.4)
    card(d, 1110, 1400, TEAL, a)
    q1 = '"We\'re excited to use prompt caching to make'
    q2 = 'Notion AI faster and cheaper..."'
    T(d, (L + 10, 1146), q1, fit(SR, q1, R - L - 20, 34), INKC, a)
    T(d, (L + 10, 1196), q2, fit(SR, q1, R - L - 20, 34), INKC, a)
    T(d, (L + 10, 1262), 'Simon Last, Notion co-founder', SB(30), TEAL, a)
    T(d, (L + 10, 1320), 'via Anthropic', SR(26), GREY, a)


AIS = (('CLAUDE', TOY[4], 'App builders switch it on.', 'Keeps the tower 5 min (or 1 hour).'),
       ('OPENAI', TEAL, 'On automatically.', 'Keeps it about 5 to 10 min.'),
       ('GEMINI', TOY[3], 'On automatically (newer models).', 'Plus a manual option.'))


def s_vary(d, t):
    T(d, (L, 322), 'EVERY AI DOES IT', fit(D, 'EVERY AI DOES IT', R - L, 116), INKC, 1)
    T(d, (L, 440), 'A BIT DIFFERENTLY', fit(D, 'EVERY AI DOES IT', R - L, 116), TEAL, 1)
    pt = 'Same idea. Different settings.'
    T(d, (L, 596), pt, fit(SB, pt, R - L, 40), INKC, 1)
    for i, (name, col, l1, l2) in enumerate(AIS):
        a = prog(t, 0.4 + i * 1.2, 0.4)
        if a <= 0: continue
        yy = 660 + i * 194 + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 178), 24, fill=C((255, 255, 255), a * 0.9))
        pill(d, L + 4, yy + 20, name, col, a, D(34), h=56)
        T(d, (L + 6, yy + 96), l1, fit(SB, l1, R - L - 20, 36), INKC, a)
        T(d, (L + 6, yy + 140), l2, fit(SR, l2, R - L - 20, 32), GREY, a)
    a = prog(t, 4.4, 0.4)
    card(d, 1250, 1400, ORNG, a)
    s1 = 'Tiny towers never get kept.'
    T(d, (L + 10, 1276), s1, fit(SB, s1, R - L - 20, 38), INKC, a)
    s2 = 'How big is "big enough"? Depends on the model.'
    T(d, (L + 10, 1336), s2, fit(SR, s2, R - L - 20, 32), ORNG, a)


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', TEAL, 1, solid=int(t * 2) % 2 == 0, f=M(30, 800))
    T(d, (L, 396), 'PROMPT CACHING', fit(D, 'PROMPT CACHING', R - L, 116), INKC, 1)
    T(d, (L, 530), '= keep the tower', fit(SB, '= keep the tower', R - L, 52), TEAL, 1)
    rows = (('Keep the tower. Add 1 block.', 'faster + cheaper', TEAL),
            ("Don't touch the bottom.", 'or it all gets rebuilt', REDC),
            ("Don't walk away too long.", 'it gets put away', REDC))
    y = 640
    for i, (k, v, col) in enumerate(rows):
        a = prog(t, 0.2 + i * 0.5, 0.35)
        badge(d, L, y, str(i + 1), col, 60, a)
        T(d, (L + 84, y + 4), k, fit(SB, k, R - L - 90, 38), INKC, a)
        T(d, (L + 84, y + 52), v, fit(SR, v, R - L - 90, 30), col, a)
        y += 116
    a = prog(t, 2.4, 0.35)
    T(d, (MID, 1068), 'DID BLOCKS MAKE IT CLICK?', fit(D, 'DID BLOCKS MAKE IT CLICK?', R - L, 84), INKC, a, 'mm')
    for i, col in enumerate((TOY[0], TOY[2], ORNG)):
        toy(d, MID - 250 + i * 250, 1150, col, prog(t, 2.8 + i * 0.2, 0.25))
    tagline(d, 1290, 'Comment a 🧱 if it did' if False else 'Comment "BLOCKS" if it did', prog(t, 3.6, 0.3), INKC, 42, SB)


def slow(fn, k=0.85):
    return lambda d, t: fn(d, 0.3 + (t - 0.3) * k)


DUR = [8.0, 13.5, 11.0, 13.5, 12.0, 12.5, 12.5, 10.0]
SCENES = [s_hook] + [slow(f) for f in (s_without, s_with, s_bottom, s_away, s_real, s_vary, s_cheat)]
