"""AI Concepts video: PROMPT CACHING for beginner developers (draft, 2026-12-14).

Dana found the layman version (prompt-caching.py) confusing and asked for one point of view: a beginner
developer who wants to turn prompt caching on.

Fun device: hook quiz "Your app sends the same 20-page manual with every question. You pay for those pages...
A) once B) every single call" (answer B, then the fix), a "WHY IS MY CACHE MISSING?" 3-bug game, a cheat
sheet, and a comment ask (A or B).

Look: house frosted panel over Dana's string lights at night photo (assets/photos/string-lights-night.jpg).
Colors: teal = cached, orange = paid in full / new, red = bug.

Sources (fact check in script-and-caption.md):
  - Anthropic prompt caching docs + claude-api skill: cache_control {"type": "ephemeral"} (top-level = automatic,
    or on a block); prefix match in order tools -> system -> messages; writes 1.25x (5 min) / 2x (1 h), reads
    ~0.1x base input (0.05x on Opus 5.5 / Sonnet 5.5); 5-minute default TTL refreshed on each read, 1-hour option;
    model-dependent minimum (512-4096 tokens); verify with usage.cache_read_input_tokens.
  - OpenAI: automatic for prompts of 1,024+ tokens, no code change; usage.prompt_tokens_details.cached_tokens.
  - Anthropic article: up to 90% cheaper / 85% faster for long prompts.
Render:
  BG=assets/photos/string-lights-night.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import course_explainer as ce
from course_explainer import *

TEAL, ORNG, REDC = (13, 128, 128), (222, 106, 24), (206, 52, 52)
INKC, GREY = (20, 28, 46), (96, 104, 120)
SOFT = {TEAL: (220, 242, 240), ORNG: (253, 236, 220), REDC: (252, 226, 226), INKC: (234, 236, 242)}
SCREEN, CODE = (22, 26, 36), (230, 234, 242)
L, R = X0, X1
MID = (L + R) / 2

META = {'series': 'AI CONCEPTS', 'course_tag': 'PROMPT CACHING · DEVS', 'output': 'prompt-caching-dev.mp4',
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


def code_window(d, x0, y0, x1, y1, a=1, title=None):
    if a <= 0: return
    d.rounded_rectangle((x0, y0, x1, y1), 20, fill=C(SCREEN, a * 0.97))
    for k, col in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
        d.ellipse((x0 + 20 + k * 30, y0 + 18, x0 + 38 + k * 30, y0 + 36), fill=C(col, a))
    if title: T(d, ((x0 + x1) / 2, y0 + 27), title, M(20, 700), (150, 158, 176), a, 'mm')


def request(d, x, y, w, a, big_col=ORNG, q='question', qcol=None, h_big=120, label=None):
    """One API call: a big stable block (the manual) + a small new question."""
    if a <= 0: return
    if label: T(d, (x + w / 2, y - 30), label, M(22, 800), GREY, a, 'mm')
    d.rounded_rectangle((x, y, x + w, y + h_big), 16, fill=C(big_col, a))
    T(d, (x + w / 2, y + h_big / 2), 'MANUAL', D(36), WHITE, a, 'mm')
    d.rounded_rectangle((x, y + h_big + 10, x + w, y + h_big + 60), 14, fill=C(qcol or (120, 128, 146), a))
    T(d, (x + w / 2, y + h_big + 35), q, SB(24), WHITE, a, 'mm')


# ---------- scenes ----------
def s_hook(d, t):
    big = fit(D, 'CACHING', R - L - 330, 180)
    T(d, (L, 318), 'PROMPT', big, INKC, 1)
    T(d, (L, 496), 'CACHING', big, TEAL, 1)
    pill(d, L, 700, 'FOR BEGINNER DEVS', INKC, 1, M(26, 800), h=52)
    # a request: huge manual + tiny question
    x0 = R - 300
    request(d, x0, 360, 300, 1, ORNG, 'Q: refund policy?', h_big=200, label='EVERY API CALL')
    T(d, (x0 + 150, 650), '20 pages + 1 line', SB(26), GREY, prog(t, 0.3, 0.3), 'mm')
    y = 790
    q1 = 'Your app sends the same 20-page manual'
    q2 = 'with every question. You pay for it...'
    T(d, (L, y), q1, fit(SB, q1, R - L, 42), INKC, 1)
    T(d, (L, y + 56), q2, fit(SB, q1, R - L, 42), INKC, 1)
    opts = (('A', 'Once', TEAL), ('B', 'Every single call', ORNG))
    for i, (k, txt, col) in enumerate(opts):
        yy = y + 146 + i * 110
        card(d, yy - 14, yy + 82, col, 1)
        badge(d, L + 6, yy, k, col, 68, 1)
        T(d, (L + 100, yy + 34), txt, fit(SB, txt, R - L - 120, 44), INKC, 1, 'lm')
    tagline(d, 1250, 'Lock in your guess.', prog(t, 1.0, 0.3), INKC, 44, SB)
    tagline(d, 1320, 'Then: the one line that fixes it.', prog(t, 1.4, 0.3), GREY, 34)


def s_bill(d, t):
    pill(d, L, 326, 'ANSWER: B', ORNG, 1, M(30, 800), h=56)
    T(d, (L, 400), 'EVERY CALL', fit(D, 'EVERY CALL', R - L, 140), INKC, 1)
    pt = 'The API bills every token you send. Every time.'
    T(d, (L, 580), pt, fit(SB, pt, R - L, 40), ORNG, 1)
    qs = ('Q: refunds?', 'Q: shipping?', 'Q: sizes?')
    for k in range(3):
        a = prog(t, 0.3 + k * 1.1, 0.4)
        x = L + k * 296
        request(d, x, 690, 264, a, ORNG, qs[k], label=f'CALL {k + 1}')
        T(d, (x + 132, 912), '$ manual + $ q', SB(26), ORNG, prog(t, 0.7 + k * 1.1, 0.3), 'mm')
    a = prog(t, 4.0, 0.4)
    card(d, 990, 1400, ORNG, a)
    s1 = 'You paid for the same manual 3 times.'
    T(d, (L + 10, 1028), s1, fit(SB, s1, R - L - 20, 42), INKC, a)
    s2 = 'And the model re-read it 3 times. Slow.'
    T(d, (L + 10, 1100), s2, fit(SR, s2, R - L - 20, 36), GREY, prog(t, 4.6, 0.4))
    s3 = '1,000 users x 50 questions = 50,000 manuals.'
    T(d, (L + 10, 1170), s3, fit(SB, s3, R - L - 20, 38), ORNG, prog(t, 5.4, 0.4))
    s4 = 'That is the problem caching solves.'
    T(d, (L + 10, 1290), s4, fit(SB, s4, R - L - 20, 42), TEAL, prog(t, 6.2, 0.4))


def s_fix(d, t):
    pill(d, L, 326, 'THE FIX', TEAL, 1, M(30, 800), h=56)
    T(d, (L, 400), 'CACHE THE MANUAL', fit(D, 'CACHE THE MANUAL', R - L, 130), TEAL, 1)
    pt1, pt2 = 'The API saves its work on the big part.', 'Next calls reuse it. Pay a fraction.'
    T(d, (L, 556), pt1, fit(SB, pt1, R - L, 40), INKC, 1)
    T(d, (L, 608), pt2, fit(SB, pt1, R - L, 40), INKC, 1)
    cols = ((ORNG, 'CALL 1', 'SAVE IT', 'costs 1.25x', ORNG), (TEAL, 'CALL 2', 'REUSE', '~10% price', TEAL), (TEAL, 'CALL 3', 'REUSE', '~10% price', TEAL))
    for k, (col, lab, tag, price, pc) in enumerate(cols):
        a = prog(t, 0.3 + k * 1.2, 0.4)
        x = L + k * 296
        request(d, x, 730, 264, a, col, ('Q: refunds?', 'Q: shipping?', 'Q: sizes?')[k], label=lab)
        if a > 0:
            pill(d, x + 132, 930, tag, col, prog(t, 0.8 + k * 1.2, 0.3), M(24, 800), 'c', 46)
            T(d, (x + 132, 1010), price, SB(32), pc, prog(t, 0.8 + k * 1.2, 0.3), 'mm')
    a = prog(t, 4.4, 0.4)
    card(d, 1080, 1400, TEAL, a)
    s1 = 'Up to 90% cheaper. Up to 85% faster.'
    T(d, (L + 10, 1116), s1, fit(SB, s1, R - L - 20, 44), TEAL, a)
    s2 = 'for long prompts, per Anthropic'
    T(d, (L + 10, 1180), s2, fit(SR, s2, R - L - 20, 30), GREY, a)
    s3 = 'The first call costs a little extra to save.'
    T(d, (L + 10, 1248), s3, fit(SR, s3, R - L - 20, 34), INKC, prog(t, 5.0, 0.4))
    s4 = 'It pays off from the 2nd call.'
    T(d, (L + 10, 1302), s4, fit(SR, s3, R - L - 20, 34), INKC, prog(t, 5.0, 0.4))


def s_turn_on(d, t):
    T(d, (L, 322), 'HOW TO TURN IT ON', fit(D, 'HOW TO TURN IT ON', R - L, 120), INKC, 1)
    pt = 'Claude: add one line. OpenAI: already on.'
    T(d, (L, 470), pt, fit(SB, pt, R - L, 40), TEAL, 1)
    a = prog(t, 0.2, 0.35)
    code_window(d, L - 6, 540, R + 6, 960, a, 'claude (python)')
    lines = (('client.messages.create(', CODE, 0.4), ('  model="claude-...",', (150, 158, 176), 0.6),
             ('  cache_control={"type": "ephemeral"},', (110, 231, 160), 1.2),
             ('  system=MANUAL,', (150, 158, 176), 0.8), ('  messages=[question],', (150, 158, 176), 0.9), (')', CODE, 1.0))
    f = M(28, 700)
    for i, (ln, col, s) in enumerate(lines):
        T(d, (L + 22, 596 + i * 56), ln, f, col, prog(t, s, 0.3))
    k = prog(t, 1.6, 0.3)
    if k > 0:
        d.rounded_rectangle((L + 6, 596 + 2 * 56 - 8, R - 6, 596 + 2 * 56 + 44), 10, outline=C((110, 231, 160), k), width=3)
        pill(d, R - 10, 548, 'THE ONE LINE', TEAL, k, M(22, 800), 'r', 40)
    a2 = prog(t, 3.2, 0.4)
    card(d, 1000, 1200, INKC, a2)
    T(d, (L + 10, 1034), 'OPENAI', D(48), INKC, a2)
    s = 'Automatic for prompts of 1,024+ tokens.'
    T(d, (L + 10, 1112), s, fit(SB, s, R - L - 20, 36), INKC, a2)
    s = 'Nothing to add. Your job: keep the order right.'
    T(d, (L + 10, 1160), s, fit(SR, s, R - L - 20, 32), GREY, a2)
    tagline(d, 1290, 'Short prompts never cache (roughly under 1,000 tokens).', prog(t, 4.2, 0.4), GREY, 30)


def s_order(d, t):
    T(d, (L, 322), 'SAME STUFF FIRST', fit(D, 'SAME STUFF FIRST', R - L, 120), TEAL, 1)
    T(d, (L, 448), 'NEW STUFF LAST', fit(D, 'SAME STUFF FIRST', R - L, 120), ORNG, 1)
    pt = 'The cache matches from the top, character by character.'
    T(d, (L, 600), pt, fit(SB, pt, R - L, 36), INKC, 1)
    rows = (('1  Tools', TEAL, 'never change'), ('2  System prompt (manual)', TEAL, 'never change'),
            ('3  Earlier messages', TEAL, 'only grow'), ('4  New question', ORNG, 'new every call'))
    for i, (lab, col, note) in enumerate(rows):
        a = prog(t, 0.3 + i * 0.7, 0.35)
        yy = 664 + i * 96
        block(d, L, yy, 500, 80, col, a, lab, SB(30))
        T(d, (R, yy + 40), note, SB(28), col, a, 'rm')
    a = prog(t, 3.4, 0.4)
    if a > 0:
        d.line((L - 10, 664 + 3 * 96 - 8, R + 10, 664 + 3 * 96 - 8), fill=C(INKC, a), width=4)
        pill(d, L + 510, 664 + 3 * 96 - 28, 'CACHE STOPS HERE', INKC, a, M(20, 800), 'l', 40)
    a = prog(t, 4.4, 0.4)
    card(d, 1060, 1400, REDC, a)
    s1 = 'Change 1 character near the top?'
    T(d, (L + 10, 1096), s1, fit(SB, s1, R - L - 20, 42), REDC, a)
    s2 = 'Everything after it misses. Full price again.'
    T(d, (L + 10, 1160), s2, fit(SR, s2, R - L - 20, 36), INKC, prog(t, 5.0, 0.4))
    s3 = 'So never put changing stuff at the top.'
    T(d, (L + 10, 1240), s3, fit(SB, s3, R - L - 20, 38), INKC, prog(t, 5.6, 0.4))


BUGS = (('"Today is Dec 14, 3:02 PM" at the top', 'Changes every call. Move it to the end.'),
        ('Your prompt is only a few lines long', 'Too short to cache. Nothing to fix.'),
        ('Next call comes 10 minutes later', 'Cache lasts 5 min. Use the 1-hour option.'))


def s_bugs(d, t):
    T(d, (L, 322), 'WHY IS MY CACHE', fit(D, 'WHY IS MY CACHE', R - L, 110), INKC, 1)
    T(d, (L, 436), 'MISSING?', fit(D, 'WHY IS MY CACHE', R - L, 110), REDC, 1)
    pt = '3 classic beginner bugs. Spot them.'
    T(d, (L, 590), pt, fit(SB, pt, R - L, 38), INKC, 1)
    for i, (bug, fix) in enumerate(BUGS):
        s = 0.3 + i * 2.6
        a = prog(t, s, 0.4)
        if a <= 0: continue
        yy = 654 + i * 232 + (1 - a) * 16
        r = prog(t, s + 1.5, 0.3)
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 216), 24, fill=C(SOFT[TEAL] if r > 0.5 else SOFT[REDC], a * 0.96))
        badge(d, L + 4, yy + 20, str(i + 1), REDC, 62, a)
        T(d, (L + 88, yy + 51), bug, fit(SB, bug, R - L - 100, 36), INKC, a, 'lm')
        if r > 0:
            w = pill(d, L + 6, yy + 112 + (1 - r) * 10, 'FIX', TEAL, r, D(38), h=64)
            T(d, (L + 6 + w + 24, yy + 144), fix, fit(SR, fix, R - L - w - 40, 34), TEAL, r, 'lm')


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', TEAL, 1, solid=int(t * 2) % 2 == 0, f=M(30, 800))
    T(d, (L, 396), 'PROMPT CACHING', fit(D, 'PROMPT CACHING', R - L, 120), INKC, 1)
    rows = (('ON', 'Claude: cache_control. OpenAI: automatic.'),
            ('ORDER', 'Same stuff first. New question last.'),
            ('SIZE', 'Long prompts only (~1,000+ tokens).'),
            ('CHECK', 'cache_read_input_tokens > 0'))
    y = 560
    for i, (k, v) in enumerate(rows):
        a = prog(t, 0.2 + i * 0.5, 0.35)
        pill(d, L, y, k, TEAL, a, M(24, 800), h=50)
        T(d, (L + 160, y + 25), v, fit(M if k == 'CHECK' else SB, v, R - L - 160, 32), INKC, a, 'lm')
        y += 90
    tagline(d, 942, 'OpenAI check: usage.prompt_tokens_details.cached_tokens', prog(t, 2.2, 0.3), GREY, 24)
    a = prog(t, 2.8, 0.35)
    T(d, (MID, 1050), 'DID YOU GUESS RIGHT?', fit(D, 'DID YOU GUESS RIGHT?', R - L, 92), INKC, a, 'mm')
    pill(d, MID - 20, 1126, 'A', TEAL, prog(t, 3.1, 0.25), D(40), 'r', 70)
    pill(d, MID + 20, 1126, 'B', ORNG, prog(t, 3.3, 0.25), D(40), 'l', 70)
    tagline(d, 1250, 'Comment A or B', prog(t, 3.7, 0.3), INKC, 44, SB)
    tagline(d, 1316, 'Building with an AI API? Turn this on today.', prog(t, 4.1, 0.3), TEAL, 32, SB)


def block(d, x, y, w, h, col, a, text, f=None):
    if a <= 0: return
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=C(col, a))
    T(d, (x + 22, y + h / 2 + 1), text, f or SB(30), WHITE, a, 'lm')


def slow(fn, k=0.85):
    """Play a scene's animations a bit slower than META['speed'] (Dana, 2026-12-14: slower after the hook)."""
    return lambda d, t: fn(d, 0.3 + (t - 0.3) * k)


DUR = [8.0, 14.0, 13.0, 12.0, 13.0, 15.5, 11.0]
SCENES = [s_hook] + [slow(f) for f in (s_bill, s_fix, s_turn_on, s_order, s_bugs, s_cheat)]
