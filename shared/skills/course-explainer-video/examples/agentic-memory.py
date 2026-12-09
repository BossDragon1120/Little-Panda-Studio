"""AI Concepts video: AGENTIC MEMORY. How an AI agent remembers you between chats.
3 kinds of memory (a markdown notes file, a database, searching its own chat history),
a bonus on context compaction (what happens when a chat or coding session gets too long),
and a pro tip: let the agent quiz you with multiple choice questions, then save your answers.
Fun device: humor. A running joke: the AI forgets you're vegan and offers a steak recipe.
Paced for reading (works silent, no voiceover).
Final (posted 2026-12-09): little-panda-ai/episodes/ai-concepts/2026-12-08-010-agentic-memory.md
Render: BG=assets/photos/ferry-building-market.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

PLUM = (126, 34, 206)     # this video's accent (chrome progress bar too)
CORAL = (232, 84, 64)
TEAL = (13, 132, 140)
GOLD = (214, 150, 20)
SOFT = (247, 242, 255)
ce.ACC = PLUM

META = {
    'series': 'AI CONCEPTS',
    'course_tag': 'AGENTIC MEMORY',
    'output': 'agentic-memory.mp4',
}

MID = (X0 + X1) / 2

# ---------- shared pieces ----------
def bubble(d, x0, y, x1, text, f, a, me=True, col=None, lh=None):
    """Chat bubble. me=True: the user (right, dark). me=False: the AI (left, white)."""
    if a <= 0: return y
    lh = lh or int(f.size * 1.25); ls = wrap(text, f, x1 - x0 - 48)
    h = len(ls) * lh + 30
    fill = col or (INK if me else CARD)
    d.rounded_rectangle((x0, y, x1, y + h), 26, fill=C(fill, a), outline=C(fill if me else LINE, a), width=3)
    for i, ln in enumerate(ls): T(d, (x0 + 24, y + 15 + i * lh), ln, f, WHITE if me else INK, a)
    return y + h

def kicker(d, t, num, text, col=PLUM):
    rise(d, t, 0.05, (X0, 440), f'{num}  ·  {text}', M(34, 800), col, dist=12)

def big(d, t, text, y=488, size=128, col=INK, s=0.15):
    rise(d, t, s, (X0, y), text, fit(D, text, X1 - X0, size), col)

def seen_in(d, t, s, y, good, seen):
    """Two-line takeaway card: GOOD FOR + SEEN IN."""
    a = prog(t, s); yy = y + (1 - a) * 20
    if a <= 0: return
    box(d, (X0, yy, X1, yy + 262), a, fill=INK, outline=INK, r=24)
    T(d, (X0 + 28, yy + 24), 'GOOD FOR', M(26, 800), (200, 170, 255), a)
    para(d, t, s + 0.1, X0 + 28, yy + 58, good, S(38, 700), WHITE, X1 - X0 - 56, 46)
    T(d, (X0 + 28, yy + 168), 'SEEN IN', M(26, 800), (255, 190, 170), a)
    T(d, (X0 + 28, yy + 202), seen, fit(lambda z: S(z, 600), seen, X1 - X0 - 56, 36), WHITE, a)

def file_card(d, t, s, y, h, name, lines, a_mult=1.0, line_s=0.6, gap=0.7, glow=-1, typed=True):
    a = prog(t, s) * a_mult
    if a <= 0: return
    box(d, (X0, y, X1, y + h), a, outline=PLUM, width=4)
    d.rounded_rectangle((X0, y, X1, y + 64), 18, fill=C(PLUM, a))
    d.rectangle((X0, y + 40, X1, y + 64), fill=C(PLUM, a))
    T(d, (X0 + 26, y + 32), name, M(32, 800), WHITE, a, 'lm')
    for i, ln in enumerate(lines):
        st = s + line_s + i * gap; k = clamp((t - st) / 0.6) if typed else prog(t, st)
        if k <= 0: continue
        shown = ln[:max(1, int(len(ln) * k))] if typed else ln
        yy = y + 92 + i * 64
        if i == glow: d.rounded_rectangle((X0 + 14, yy - 8, X1 - 14, yy + 54), 12, fill=C((255, 236, 150), a))
        T(d, (X0 + 30, yy), shown, M(36, 700), INK, a)

# ---------- scenes ----------
TYPES = [('MARKDOWN FILE', PLUM), ('DATABASE', TEAL), ('SEARCH OLD CHATS', CORAL)]

def num_badge(d, cx, cy, r, n, col, a):
    if a <= 0: return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C(col, a))
    if n == '+':
        k = r * 0.5; d.line((cx - k, cy, cx + k, cy), fill=C(WHITE, a), width=8); d.line((cx, cy - k, cx, cy + k), fill=C(WHITE, a), width=8); return
    T(d, (cx, cy + 2), str(n), D(int(r * 1.25)), WHITE, a, 'mm')

def type_head(d, t, n, col, point):
    """Big, plain header: '1 of 3' badge, the type name, and the point in large type."""
    name = TYPES[n - 1][0]
    a = prog(t, 0.05)
    num_badge(d, X0 + 62, 506, 62, n, col, a)
    T(d, (X0 + 146, 458), f'MEMORY TYPE {n} OF 3', M(30, 800), col, a)
    T(d, (X0 + 146, 494), name, fit(D, name, X1 - X0 - 146, 92), INK, prog(t, 0.15))
    f = S(50, 800); ls = wrap(point, f, X1 - X0)
    for i, ln in enumerate(ls): rise(d, t, 0.5 + i * 0.1, (X0, 636 + i * 62), ln, f, INK)
    return 636 + len(ls) * 62

def seen(d, t, s, y, text, col):
    a = prog(t, s); yy = y + (1 - a) * 16
    if a <= 0: return
    box(d, (X0, yy, X1, yy + 84), a, fill=INK, outline=INK, r=42)
    T(d, (X0 + 30, yy + 42), 'SEEN IN', M(26, 800), (200, 170, 255), a, 'lm')
    T(d, (X0 + 170, yy + 42), text, fit(lambda z: S(z, 700), text, X1 - X0 - 200, 36), WHITE, a, 'lm')

def s_hook(d, t):
    T(d, (X0, 440), 'WHY DOES MY AI FORGET ME?', M(32, 800), PLUM, 1)
    T(d, (X0, 474), 'AGENTIC MEMORY', fit(D, 'AGENTIC MEMORY', X1 - X0, 150), INK, 1)
    y = bubble(d, X0 + 300, 660, X1, "Mon: I'm vegan.", S(40, 700), 1) + 14
    bubble(d, X0, y, X1 - 230, 'Tue: Steak recipe?', S(40, 800), 1, me=False)
    k = prog(t, 0.6, 0.25)
    if k > 0: T(d, (X1 - 150, y - 6), '?!', D(int(70 + 20 * k)), CORAL, k)
    T(d, (X0, 865), '3 TYPES OF AI MEMORY:', D(64), INK, 1)
    for i, (name, col) in enumerate(TYPES):
        y = 965 + i * 112
        box(d, (X0, y, X1, y + 98), 1, outline=col, width=4, r=49)
        num_badge(d, X0 + 49, y + 49, 38, i + 1, col, 1)
        T(d, (X0 + 112, y + 51), name, D(60), INK, 1, 'lm')
    T(d, (X0, 1310), '+ context compaction  + a pro tip', S(40, 700), DIM, 1)

def s_file(d, t):
    type_head(d, t, 1, PLUM, 'A notes file the AI reads at the start of every chat.')
    file_card(d, t, 1.2, 830, 290, 'memory.md', ['- User is vegan', '- Likes short answers', '- Prefers bullet points'], glow=0 if t > 4.4 else -1)
    rise(d, t, 4.2, (X0, 1160), 'Easy to read and edit yourself.', S(42, 700), PLUM)
    seen(d, t, 5.0, 1260, 'CLAUDE.md, AGENTS.md', PLUM)

def s_db(d, t):
    type_head(d, t, 2, TEAL, 'Saved memories it searches, pulling only what matches.')
    rows = ['Plays the ukulele', 'Hates cilantro', 'Eats plant-based', 'Learning Spanish', 'Night owl', 'Fav color: teal']
    bubble(d, X0 + 200, 830, X1, 'What should I cook?', S(38, 700), prog(t, 1.6))
    hit = 2; scan = t - 2.6
    for i, r in enumerate(rows):
        a = prog(t, 1.0 + i * 0.12)
        if a <= 0: continue
        cx = X0 + (i % 2) * ((X1 - X0) / 2 + 8); y = 930 + (i // 2) * 82; w = (X1 - X0) / 2 - 8
        on = scan > 0.9 and i == hit
        sc = scan > 0 and not on and int(scan * 6) % len(rows) == i and scan < 0.9
        fill = GOOD if on else ((255, 236, 150) if sc else CARD)
        dim = 0.35 if (scan > 0.9 and not on) else 1
        box(d, (cx, y, cx + w, y + 70), a * dim, fill=fill, outline=GOOD if on else LINE, width=3, r=14)
        T(d, (cx + 20, y + 35), r, fit(lambda z: S(z, 700), r, w - 40, 32), WHITE if on else INK, a * dim, 'lm')
    rise(d, t, 4.2, (X0, 1190), 'Finds by meaning: "cook" = "plant-based".', fit(lambda z: S(z, 700), 'Finds by meaning: "cook" = "plant-based".', X1 - X0, 40), TEAL)
    seen(d, t, 5.4, 1265, 'Vector databases, Mem0', TEAL)

def s_search(d, t):
    type_head(d, t, 3, CORAL, 'No notes at all. It searches your old chats when it needs to.')
    chats = [('NOV 28', 'Easy ukulele songs?'), ('DEC 1', "I'm vegan, btw"), ('DEC 3', 'Spanish practice'), ('DEC 5', 'Trivia team names')]
    found = t > 4.0
    for i, (dt, txt) in enumerate(chats):
        a = prog(t, 1.0 + i * 0.15)
        if a <= 0: continue
        y = 850 + i * 84; on = found and i == 1
        dim = 0.35 if (found and not on) else 1
        box(d, (X0, y, X1, y + 68), a * dim, fill=GOOD if on else CARD, outline=GOOD if on else LINE, width=3, r=14)
        T(d, (X0 + 22, y + 34), dt, M(28, 800), WHITE if on else DIM, a * dim, 'lm')
        T(d, (X0 + 180, y + 34), txt, S(36, 700), WHITE if on else INK, a * dim, 'lm')
    if 1.8 < t < 5.0:
        k = clamp((t - 1.8) / 2.2)
        y = 884 + 84 * (math.sin(k * math.pi * 1.5) ** 2 * 3 if t < 4.0 else 1)
        x = X1 - 80; a = 1 - prog(t, 4.3, 0.5)
        d.ellipse((x - 36, y - 36, x + 36, y + 36), outline=C(CORAL, a), width=8)
        d.line((x + 26, y + 26, x + 58, y + 58), fill=C(CORAL, a), width=12)
    rise(d, t, 4.4, (X0, 1200), 'Nothing to set up.', S(42, 700), CORAL)
    seen(d, t, 5.2, 1275, 'ChatGPT and Claude past-chat search', CORAL)

def s_compact(d, t):
    T(d, (X0, 440), 'BONUS  ·  WHEN CHATS GET LONG', M(30, 800), GOLD, prog(t, 0.05))
    T(d, (X0, 478), 'CONTEXT COMPACTION', fit(D, 'CONTEXT COMPACTION', X1 - X0, 120), INK, prog(t, 0.15))
    f = S(50, 800); pt = 'Chat too long? The AI shrinks the old part into a summary.'
    for i, ln in enumerate(wrap(pt, f, X1 - X0)): rise(d, t, 0.5 + i * 0.1, (X0, 640 + i * 62), ln, f, INK)
    SQ = 5.0
    fillk = clamp((t - 1.0) / 3.8) if t < SQ else 1 - 0.8 * prog(t, SQ, 0.8)
    y = 840
    pct = int(fillk * 100)
    col = CORAL if fillk > 0.8 else (GOLD if fillk > 0.5 else TEAL)
    a = prog(t, 0.8)
    if a > 0:
        T(d, (X0, y), 'MEMORY OF THIS CHAT', M(28, 800), DIM, a)
        T(d, (X1, y), f'{pct}% FULL', M(28, 800), col, a, 'ra')
        box(d, (X0, y + 42, X1, y + 96), a, fill=CARD, outline=LINE, r=27)
        if fillk > 0.02: d.rounded_rectangle((X0 + 6, y + 48, X0 + 6 + (X1 - X0 - 12) * fillk, y + 90), 21, fill=C(col, a))
    top = 960; sq = prog(t, SQ, 0.8)
    for i in range(6):
        a = prog(t, 1.0 + i * 0.55) * (1 - sq)
        if a <= 0: continue
        yy = top + i * 32; x0 = X0 + (60 if i % 2 == 0 else 0); x1 = X1 - (0 if i % 2 == 0 else 60)
        d.rounded_rectangle((x0, yy, x1, yy + 24), 12, fill=C(INK if i % 2 == 0 else (180, 186, 200), a))
    a = prog(t, SQ + 0.5)
    if a > 0:
        yy = top + (1 - a) * 20
        box(d, (X0, yy, X1, yy + 120), a, fill=SOFT, outline=PLUM, width=4)
        T(d, (X0 + 26, yy + 20), 'SUMMARY', M(26, 800), PLUM, a)
        T(d, (X0 + 26, yy + 60), 'User is vegan. Fixing the login bug...', S(36, 700), INK, a)
    a = prog(t, SQ + 1.4); yy = 1160 + (1 - a) * 20
    if a > 0:
        box(d, (X0, yy, X1, yy + 260), a, fill=INK, outline=INK, r=24)
        T(d, (X0 + 30, yy + 30), 'Small details can get lost.', S(44, 800), WHITE, a)
        rise(d, t, SQ + 2.6, (X0 + 30, yy + 100), 'So save what matters', S(44, 800), (200, 170, 255))
        rise(d, t, SQ + 2.8, (X0 + 30, yy + 160), 'to memory.', S(44, 800), (200, 170, 255))

def s_tip(d, t):
    T(d, (X0, 440), 'PRO TIP  ·  SAVING MEMORY', M(30, 800), GOOD, prog(t, 0.05))
    T(d, (X0, 478), 'LET IT QUIZ YOU', fit(D, 'LET IT QUIZ YOU', X1 - X0, 120), INK, prog(t, 0.15))
    f = S(50, 800); pt = 'Ask for multiple choice questions. Save your answers.'
    for i, ln in enumerate(wrap(pt, f, X1 - X0)): rise(d, t, 0.5 + i * 0.1, (X0, 640 + i * 62), ln, f, INK)
    y = 790; a = prog(t, 1.6)
    if a > 0:
        box(d, (X0, y, X1, y + 290), a, fill=CARD, outline=LINE, r=24)
        T(d, (X0 + 24, y + 20), 'Q1. How long should answers be?', S(38, 800), INK, a)
        for i, o in enumerate(['A. One line', 'B. A short paragraph', 'C. Deep dive']):
            aa = prog(t, 2.0 + i * 0.2) * a; yy = y + 80 + i * 68; on = t > 3.4 and i == 1
            if aa <= 0: continue
            d.rounded_rectangle((X0 + 24, yy, X1 - 24, yy + 58), 29, fill=C(GOOD if on else SOFT, aa), outline=C(GOOD if on else LINE, aa), width=3)
            T(d, (X0 + 48, yy + 29), o, S(36, 700), WHITE if on else INK, aa, 'lm')
            if on: check(d, X1 - 80, yy + 30, WHITE, prog(t, 3.5, 0.25), 0.9)
    file_card(d, t, 4.0, 1100, 150, 'memory.md', ['- Answers: short paragraph'], line_s=0.5)
    rise(d, t, 5.6, (X0, 1280), 'Fast for you. Exact for the AI:', S(42, 800), GOOD)
    rise(d, t, 5.8, (X0, 1336), 'it saves what you picked, not a guess.', fit(lambda z: S(z, 700), 'it saves what you picked, not a guess.', X1 - X0, 40), INK)

CHEAT = [('1', 'MARKDOWN FILE', 'notes it reads every chat', PLUM), ('2', 'DATABASE', 'searches, pulls what matches', TEAL),
         ('3', 'SEARCH OLD CHATS', 'looks back when needed', CORAL), ('+', 'COMPACTION', 'long chats get summarized', GOLD),
         ('+', 'PRO TIP', 'quiz me, save my answers', GOOD)]

def s_cheat(d, t):
    chip(d, X0, 432, 'SCREENSHOT THIS', PLUM, prog(t, 0.1), solid=int(t * 2) % 2 == 0, f=M(30, 800))
    T(d, (X0, 496), 'AGENTIC MEMORY', fit(D, 'AGENTIC MEMORY', X1 - X0, 120), INK, prog(t, 0.15))
    for i, (n, name, line, col) in enumerate(CHEAT):
        a = prog(t, 0.6 + i * 0.15); y = 670 + i * 106
        box(d, (X0, y, X1, y + 94), a, outline=col, width=4)
        num_badge(d, X0 + 50, y + 47, 32, n, col, a)
        T(d, (X0 + 100, y + 28), name, D(40), col, a, 'lm')
        T(d, (X0 + 100, y + 70), line, S(32, 700), INK, a, 'lm')
    rise(d, t, 2.2, (X0, 1218), "WHAT'S THE DUMBEST THING", fit(D, "WHAT'S THE DUMBEST THING", X1 - X0, 80), INK)
    rise(d, t, 2.4, (X0, 1310), 'YOUR AI FORGOT? COMMENT IT', fit(D, 'YOUR AI FORGOT? COMMENT IT', X1 - X0, 80), PLUM)

K = 1.6   # play every animation 1.6x faster, so each scene's content lands right away (Dana: no lag)
def fast(fn): return lambda d, t: fn(d, t * K + 0.6)   # start 0.6 s in: the header is already on screen at the cut

def frame_nofade(gt):
    """Same as course_explainer.frame, but a hard cut between scenes (no blank-panel fade)."""
    B = ce.bounds()
    for si, (a, b) in enumerate(B):
        if a <= gt < b or si == len(B) - 1: break
    lt = gt - B[si][0]
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ce.chrome(d, gt, si, lt); SCENES[si](d, lt)
    layer = lay.crop(ce.frost_box()).resize((ce.RECT[2] - ce.RECT[0], ce.RECT[3] - ce.RECT[1]), Image.BICUBIC)
    img = ce.BASE.copy(); img.alpha_composite(layer, ce.RECT[:2])
    return img.convert('RGB')
ce.frame = frame_nofade

# paced for reading: each scene ends a few seconds after its last animation (about 64 s total)
DUR = [5.0, 9.0, 9.5, 9.0, 11.0, 11.0, 9.0]
SCENES = [fast(f) for f in (s_hook, s_file, s_db, s_search, s_compact, s_tip, s_cheat)]
