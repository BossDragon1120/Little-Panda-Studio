"""AI Concepts training video: PROMPT CACHING, for adults (draft, 2026-12-15).

Dana's brief (4th try): not dumbed down, for adults; use the example of caching a document you then ask
questions about, i.e. caching one part of an API call.

Story: a 100-page contract (~100K tokens) + 20 questions.
  1 hook quiz: how many times does the AI read the contract? A) once B) 20 times  -> B
  2 anatomy of one API call (instructions + contract + question), stateless, all tokens processed every call
  3 the cost without a cache (20 x full price, ~11.5 s to first word each in Anthropic's 100K test)
  4 cache the contract: breakpoint after the stable part; call 1 writes, calls 2-20 read
  5 the math (Claude Sonnet 5.5 list prices): $4.00 -> $0.44 input cost
  6 order: stable first, changing last (prefix match)
  7 three things that break it (change above the breakpoint, too short, gap longer than the TTL)
  8 cheat sheet + comment ask

Look: house frosted panel over Dana's string lights at night photo (assets/photos/string-lights-night.jpg).
Render:
  BG=assets/photos/string-lights-night.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import course_explainer as ce
from course_explainer import *

TEAL, ORNG, REDC = (13, 128, 128), (222, 106, 24), (206, 52, 52)
INDI, SLATE = (79, 70, 229), (100, 110, 130)
INKC, GREY = (20, 28, 46), (96, 104, 120)
SOFT = {TEAL: (220, 242, 240), ORNG: (253, 236, 220), REDC: (252, 226, 226), INKC: (234, 236, 242)}
SCREEN = (22, 26, 36)
L, R = X0, X1
MID = (L + R) / 2
META = {'series': 'AI CONCEPTS', 'course_tag': 'PROMPT CACHING', 'output': 'prompt-caching-contract.mp4',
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


def doc_icon(d, x, y, w, h, a=1, title='CONTRACT', sub='100 pages'):
    if a <= 0: return
    f = 34
    d.polygon([(x, y), (x + w - f, y), (x + w, y + f), (x + w, y + h), (x, y + h)], fill=C(WHITE, a), outline=C(INKC, a))
    d.polygon([(x + w - f, y), (x + w - f, y + f), (x + w, y + f)], fill=C((210, 214, 224), a))
    for k in range(6):
        d.line((x + 24, y + 70 + k * 24, x + w - 24 - (k % 3) * 30, y + 70 + k * 24), fill=C((200, 205, 216), a), width=6)
    T(d, (x + w / 2, y + 38), title, D(30), INKC, a, 'mm')
    T(d, (x + w / 2, y + h - 30), sub, SB(24), GREY, a, 'mm')


SEG = (('Rules', '2K tokens', SLATE, 0.18), ('The contract', '100K tokens', INDI, 0.62), ('Question', '50 tokens', ORNG, 0.2))


def call_bar(d, x, y, w, a=1, h=96, cols=None, show_tokens=True, cut=None, cutlab=None):
    """One API call drawn as a bar of its parts."""
    if a <= 0: return
    cx = x
    for i, (lab, tok, col, frac) in enumerate(SEG):
        c = cols[i] if cols else col
        sw = w * frac
        d.rounded_rectangle((cx, y, cx + sw - 6, y + h), 14, fill=C(c, a))
        T(d, (cx + (sw - 6) / 2, y + h / 2 - (12 if show_tokens else 0)), lab, fit(SB, lab, sw - 20, 28), WHITE, a, 'mm')
        if show_tokens: T(d, (cx + (sw - 6) / 2, y + h / 2 + 22), tok, M(20, 700), (235, 238, 245), a, 'mm')
        cx += sw
    if cut is not None and cut > 0:
        xc = x + w * 0.8 - 3
        d.line((xc, y - 30, xc, y + h + 16), fill=C(INKC, cut), width=5)
        if cutlab: pill(d, xc, y - 74, cutlab, INKC, cut, M(20, 800), 'c', 40)


def stat(d, x, y, label, val, col, a=1, size=96):
    if a <= 0: return
    T(d, (x, y), label, M(22, 800), GREY, a)
    T(d, (x, y + 30), val, D(size), col, a)


# ---------- scenes ----------
def s_hook(d, t):
    big = fit(D, 'CACHING', R - L - 300, 170)
    T(d, (L, 318), 'PROMPT', big, INKC, 1)
    T(d, (L, 488), 'CACHING', big, TEAL, 1)
    T(d, (L, 704), 'A 100-page contract. 20 questions.', fit(SB, 'A 100-page contract. 20 questions.', R - L - 290, 34), GREY, 1)
    doc_icon(d, R - 250, 330, 250, 330, 1)
    qs = ('Termination?', 'Renewal date?', 'Who pays fees?')
    for k, q in enumerate(qs):
        a = 1 if k == 0 else prog(t, k * 0.35, 0.25)
        pill(d, R - 2, 680 + k * 0, '', ORNG, 0)
    y = 780
    q1 = 'You ask an AI 20 questions about it.'
    q2 = 'How many times does it read the contract?'
    T(d, (L, y), q1, fit(SB, q2, R - L, 42), INKC, 1)
    T(d, (L, y + 56), q2, fit(SB, q2, R - L, 42), INKC, 1)
    opts = (('A', 'Once. It remembers it.', TEAL), ('B', '20 times. Once per question.', ORNG))
    for i, (k, txt, col) in enumerate(opts):
        yy = y + 150 + i * 110
        card(d, yy - 14, yy + 82, col, 1)
        badge(d, L + 6, yy, k, col, 68, 1)
        T(d, (L + 100, yy + 34), txt, fit(SB, txt, R - L - 120, 42), INKC, 1, 'lm')
    tagline(d, 1300, 'Lock in your answer.', prog(t, 1.0, 0.3), INKC, 42, SB)
    tagline(d, 1362, 'Most people get this wrong.', prog(t, 1.4, 0.3), GREY, 32)


def s_call(d, t):
    pill(d, L, 326, 'ANSWER: B', ORNG, 1, M(30, 800), h=56)
    T(d, (L, 400), 'EVERY CALL SENDS', fit(D, 'EVERY CALL SENDS', R - L, 116), INKC, 1)
    T(d, (L, 518), 'EVERYTHING', fit(D, 'EVERY CALL SENDS', R - L, 116), ORNG, 1)
    pt = 'The model has no memory between API calls.'
    T(d, (L, 678), pt, fit(SB, pt, R - L, 40), INKC, 1)
    T(d, (L, 764), 'ONE API CALL', M(24, 800), GREY, prog(t, 0.3, 0.3))
    call_bar(d, L, 800, R - L, prog(t, 0.4, 0.5))
    a = prog(t, 1.8, 0.4)
    if a > 0:
        d.line((L + (R - L) * 0.8, 910, L + (R - L) * 0.8, 930), fill=C(GREY, a), width=3)
        T(d, (L, 950), 'Same every call', SB(30), INDI, a)
        T(d, (R, 950), 'New', SB(30), ORNG, a, 'ra')
    a2 = prog(t, 3.0, 0.4)
    card(d, 1040, 1400, INKC, a2)
    s1 = 'Each question re-sends the whole contract.'
    T(d, (L + 10, 1076), s1, fit(SB, s1, R - L - 20, 40), INKC, a2)
    s2 = 'The model processes all ~102,000 tokens'
    s3 = 'before it writes a single word.'
    T(d, (L + 10, 1146), s2, fit(SR, s2, R - L - 20, 36), GREY, prog(t, 3.6, 0.4))
    T(d, (L + 10, 1196), s3, fit(SR, s2, R - L - 20, 36), GREY, prog(t, 3.6, 0.4))
    s4 = '20 questions = it reads the contract 20 times.'
    T(d, (L + 10, 1290), s4, fit(SB, s4, R - L - 20, 38), ORNG, prog(t, 4.4, 0.4))


def s_cost(d, t):
    T(d, (L, 322), 'NO CACHE', fit(D, 'NO CACHE', R - L, 140), REDC, 1)
    pt = '20 questions. Full price, full wait, every time.'
    T(d, (L, 498), pt, fit(SB, pt, R - L, 40), INKC, 1)
    for k in range(5):
        a = prog(t, 0.3 + k * 0.35, 0.3)
        call_bar(d, L, 566 + k * 72, R - L, a, h=60, show_tokens=False)
    T(d, (MID, 962), '... x 20', D(56), GREY, prog(t, 2.2, 0.3), 'mm')
    a = prog(t, 2.8, 0.4)
    card(d, 1010, 1400, REDC, a)
    stat(d, L + 10, 1036, 'WAIT PER QUESTION', '~11.5 s', REDC, a, 84)
    stat(d, MID + 20, 1036, 'INPUT COST (20 Qs)', '$4.00', REDC, a, 84)
    s = "Wait: Anthropic's 100K-token test. Cost: Claude Sonnet 5.5 list price."
    T(d, (L + 10, 1196), s, fit(SR, s, R - L - 20, 26), GREY, prog(t, 3.4, 0.4))
    s2 = 'Same contract. Paid for 20 times.'
    T(d, (L + 10, 1270), s2, fit(SB, s2, R - L - 20, 44), INKC, prog(t, 4.0, 0.4))


def s_fix(d, t):
    pill(d, L, 326, 'THE FIX', TEAL, 1, M(30, 800), h=56)
    T(d, (L, 400), 'CACHE THE CONTRACT', fit(D, 'CACHE THE CONTRACT', R - L, 116), TEAL, 1)
    pt1, pt2 = 'The model saves its processed work on the part', "that doesn't change, and reuses it next call."
    T(d, (L, 540), pt1, fit(SR, pt1, R - L, 36), INKC, 1)
    T(d, (L, 588), pt2, fit(SR, pt1, R - L, 36), INKC, 1)
    k = prog(t, 0.6, 0.5)
    cols = [tuple(int(SLATE[j] + (TEAL[j] - SLATE[j]) * k) for j in range(3)),
            tuple(int(INDI[j] + (TEAL[j] - INDI[j]) * k) for j in range(3)), ORNG]
    call_bar(d, L, 740, R - L, 1, cols=cols, cut=prog(t, 1.2, 0.3), cutlab='CACHE BREAKPOINT')
    T(d, (L, 860), 'Saved after call 1', SB(30), TEAL, prog(t, 1.4, 0.3))
    T(d, (R, 860), 'Fresh', SB(30), ORNG, prog(t, 1.4, 0.3), 'ra')
    rows = (('CALL 1', 'Process + save it', 'a bit more (1.25x)', ORNG),
            ('CALLS 2-20', 'Reuse it', 'a fraction (~5-10%)', TEAL))
    for i, (c, what, price, col) in enumerate(rows):
        a = prog(t, 2.2 + i * 0.9, 0.4)
        yy = 940 + i * 120
        card(d, yy, yy + 104, col, a)
        T(d, (L + 10, yy + 52), c, M(26, 800), col, a, 'lm')
        T(d, (L + 220, yy + 52), what, SB(34), INKC, a, 'lm')
        T(d, (R, yy + 52), price, SB(30), col, a, 'rm')
    a = prog(t, 4.4, 0.4)
    s = 'Claude: you mark it with cache_control.'
    T(d, (L, 1218), s, fit(M, s, R - L, 30), INKC, a)
    s = 'OpenAI + Gemini: they cache long prompts automatically.'
    T(d, (L, 1274), s, fit(SR, s, R - L, 32), GREY, a)
    s = 'Your job everywhere: keep the big part identical.'
    T(d, (L, 1330), s, fit(SB, s, R - L, 34), TEAL, prog(t, 5.0, 0.4))


def s_math(d, t):
    T(d, (L, 322), 'THE MATH', fit(D, 'THE MATH', R - L, 140), INKC, 1)
    pt = '100K-token contract, 20 questions, input cost only.'
    T(d, (L, 498), pt, fit(SB, pt, R - L, 38), GREY, 1)
    a = prog(t, 0.3, 0.4)
    card(d, 550, 800, REDC, a)
    T(d, (L + 10, 584), 'NO CACHE', M(26, 800), REDC, a)
    T(d, (L + 10, 636), '20 x $0.20', SB(44), INKC, a)
    T(d, (R - 10, 680), '$4.00', D(110), REDC, prog(t, 0.9, 0.3), 'rm')
    a = prog(t, 1.8, 0.4)
    card(d, 830, 1080, TEAL, a)
    T(d, (L + 10, 864), 'CACHED', M(26, 800), TEAL, a)
    T(d, (L + 10, 916), '$0.25 save', SB(40), INKC, a)
    T(d, (L + 10, 970), '+ 19 x $0.01 reuse', SB(40), INKC, prog(t, 2.4, 0.3))
    T(d, (R - 10, 960), '$0.44', D(110), TEAL, prog(t, 3.0, 0.3), 'rm')
    a = prog(t, 3.8, 0.4)
    T(d, (MID, 1170), '~90% LESS', D(120), TEAL, a, 'mm')
    s = 'And answers start in ~2.4 s instead of ~11.5 s.'
    T(d, (MID, 1280), s, fit(SB, s, R - L, 36), INKC, prog(t, 4.4, 0.4), 'mm')
    s = 'Claude Sonnet 5.5 list prices; speed from Anthropic\'s 100K test.'
    T(d, (MID, 1340), s, fit(SR, s, R - L, 24), GREY, prog(t, 4.4, 0.4), 'mm')


def s_order(d, t):
    T(d, (L, 322), 'STABLE FIRST', fit(D, 'CHANGING LAST', R - L, 120), TEAL, 1)
    T(d, (L, 448), 'CHANGING LAST', fit(D, 'CHANGING LAST', R - L, 120), ORNG, 1)
    pt = 'The cache only matches an identical beginning.'
    T(d, (L, 606), pt, fit(SB, pt, R - L, 38), INKC, 1)
    rows = (('1  Tools', TEAL), ('2  Instructions', TEAL), ('3  The contract', TEAL), ('4  The question', ORNG))
    for i, (lab, col) in enumerate(rows):
        a = prog(t, 0.3 + i * 0.5, 0.35)
        yy = 672 + i * 92
        block(d, L, yy, 470, 78, col, a, lab)
    a = prog(t, 2.4, 0.4)
    if a > 0:
        yl = 672 + 3 * 92 - 8
        d.line((L - 10, yl, L + 480, yl), fill=C(INKC, a), width=5)
        pill(d, L + 500, yl - 20, 'BREAKPOINT', INKC, a, M(20, 800), 'l', 40)
    a = prog(t, 3.0, 0.4)
    T(d, (L + 520, 700), 'Byte-for-byte', SB(32), TEAL, a)
    T(d, (L + 520, 742), 'the same', SB(32), TEAL, a)
    T(d, (L + 520, 784), 'every call', SB(32), TEAL, a)
    T(d, (L + 520, 960), 'Anything goes', SB(30), ORNG, a)
    a2 = prog(t, 4.0, 0.4)
    card(d, 1060, 1400, REDC, a2)
    s1 = 'Classic mistake:'
    T(d, (L + 10, 1094), s1, M(26, 800), REDC, a2)
    s2 = '"Today is Dec 15, 9:41 AM" at the top of the instructions.'
    T(d, (L + 10, 1140), s2, fit(SB, s2, R - L - 20, 34), INKC, a2)
    s3 = 'It changes every call, so nothing after it ever matches.'
    T(d, (L + 10, 1210), s3, fit(SR, s3, R - L - 20, 32), GREY, prog(t, 4.6, 0.4))
    s4 = 'Fix: put it after the breakpoint.'
    T(d, (L + 10, 1290), s4, fit(SB, s4, R - L - 20, 40), TEAL, prog(t, 5.2, 0.4))


BREAKS = (('Something above the breakpoint changed', 'A timestamp, a re-ordered file, one edited word.'),
          ('The prompt is too short', 'Minimums run about 500 to 4,000 tokens by model.'),
          ('The next call came too late', 'Claude keeps it 5 min (refreshed on use), or pay for 1 hour.'))


def s_breaks(d, t):
    T(d, (L, 322), '3 THINGS THAT', fit(D, '3 THINGS THAT', R - L, 116), INKC, 1)
    T(d, (L, 440), 'BREAK IT', fit(D, '3 THINGS THAT', R - L, 116), REDC, 1)
    pt = 'If your cache never hits, check these.'
    T(d, (L, 598), pt, fit(SB, pt, R - L, 38), INKC, 1)
    for i, (h, why) in enumerate(BREAKS):
        a = prog(t, 0.4 + i * 1.6, 0.4)
        if a <= 0: continue
        yy = 660 + i * 228 + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 210), 24, fill=C(SOFT[REDC], a * 0.96))
        badge(d, L + 4, yy + 22, str(i + 1), REDC, 62, a)
        T(d, (L + 88, yy + 53), h, fit(SB, h, R - L - 100, 36), INKC, a, 'lm')
        T(d, (L + 88, yy + 136), why, fit(SR, why, R - L - 100, 30), GREY, a, 'lm')


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', TEAL, 1, solid=int(t * 2) % 2 == 0, f=M(30, 800))
    T(d, (L, 396), 'PROMPT CACHING', fit(D, 'PROMPT CACHING', R - L, 116), INKC, 1)
    rows = (('WHAT', 'Reuse the processed work on a repeated prefix'),
            ('USE IT', 'Big docs, long instructions, long chats'),
            ('ORDER', 'Stable first. Breakpoint. Question last.'),
            ('PAYOFF', 'Up to 90% cheaper, up to 85% faster'),
            ('VERIFY', 'cache_read_input_tokens > 0'))
    y = 548
    for i, (k, v) in enumerate(rows):
        a = prog(t, 0.2 + i * 0.4, 0.35)
        pill(d, L, y, k, TEAL, a, M(22, 800), h=48)
        T(d, (L + 170, y + 24), v, fit(M if k == 'VERIFY' else SB, v, R - L - 170, 32), INKC, a, 'lm')
        y += 82
    a = prog(t, 2.6, 0.35)
    T(d, (MID, 1030), 'WHAT WOULD YOU CACHE?', fit(D, 'WHAT WOULD YOU CACHE?', R - L, 90), INKC, a, 'mm')
    opts = (('A CONTRACT', INDI), ('A CODEBASE', TEAL), ('A MANUAL', ORNG))
    f = M(24, 800); ws = [tw(o, f) + 36 for o, _ in opts]; x = MID - (sum(ws) + 28) / 2
    for i, (o, col) in enumerate(opts):
        pill(d, x, 1110, o, col, prog(t, 3.0 + i * 0.2, 0.25), f); x += ws[i] + 14
    tagline(d, 1230, 'Tell me in the comments', prog(t, 3.8, 0.3), INKC, 42, SB)
    tagline(d, 1296, 'Quiz answer: B. Without a cache, every question re-reads it.', prog(t, 4.2, 0.3), GREY, 28)


def block(d, x, y, w, h, col, a, text, f=None):
    if a <= 0: return
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=C(col, a))
    T(d, (x + 22, y + h / 2 + 1), text, f or SB(30), WHITE, a, 'lm')


def slow(fn, k=0.85):
    return lambda d, t: fn(d, 0.3 + (t - 0.3) * k)


DUR = [8.0, 13.0, 12.0, 14.0, 12.5, 13.5, 12.5, 11.0]
SCENES = [s_hook] + [slow(f) for f in (s_call, s_cost, s_fix, s_math, s_order, s_breaks, s_cheat)]
