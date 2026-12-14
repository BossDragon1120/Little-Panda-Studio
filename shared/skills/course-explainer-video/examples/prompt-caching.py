"""AI Concepts video: PROMPT CACHING for laymen (draft, 2026-12-14).

Fun device: hook quiz "To reply 'lol' to your 50th message, your AI rereads... A) just your last message
B) the WHOLE chat" (answer B in scene 2), a "REUSE OR REREAD?" 3-round game (v3: plainer than HIT/MISS), and a cheat sheet with a
comment ask ("Did you guess right? Comment A or B").

Analogy: a bookmark. You don't restart a book from page 1 every night; caching saves the part already read.

Look: house frosted panel over Dana's string lights at night photo (assets/photos/string-lights-night.jpg; v1 used cliffs-and-water.jpg).
Colors: teal = saved (cache), orange = new / reread, red = miss.

Sources (fact check in script-and-caption.md):
  - Anthropic, "Prompt caching" (claude.com/resources/articles/prompt-caching): cost "up to 90%" and
    latency "up to 85%" lower for long prompts; chat-with-a-book test (100,000-token prompt):
    11.5 s -> 2.4 s to first token, 90% cheaper.
  - Anthropic docs: cache lasts 5 minutes by default (refreshed each time it is used), 1-hour option;
    the start of the prompt must match exactly. OpenAI caches automatically for prompts of 1,024+ tokens.
Render:
  BG=assets/photos/string-lights-night.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import course_explainer as ce
from course_explainer import *

TEAL, ORNG, REDC = (13, 128, 128), (222, 106, 24), (206, 52, 52)
INKC, GREY = (20, 28, 46), (96, 104, 120)
SOFT = {TEAL: (220, 242, 240), ORNG: (253, 236, 220), REDC: (252, 226, 226), INKC: (234, 236, 242)}
L, R = X0, X1
MID = (L + R) / 2

META = {'series': 'AI CONCEPTS', 'course_tag': 'PROMPT CACHING', 'output': 'prompt-caching.mp4',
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


# ---------- scenes ----------
def s_hook(d, t):
    big = fit(D, 'CACHING', R - L - 330, 190)
    T(d, (L, 318), 'PROMPT', big, INKC, 1)
    T(d, (L, 506), 'CACHING', big, TEAL, 1)
    # a chat that keeps growing, ending in "lol"
    cx0, cx1 = R - 300, R
    d.rounded_rectangle((cx0, 330, cx1, 740), 26, fill=C((255, 255, 255), 0.9))
    T(d, ((cx0 + cx1) / 2, 360), 'MESSAGE 50', M(20, 800), GREY, 1, 'mm')
    widths = (190, 150, 210, 120, 170)
    for i, w in enumerate(widths):
        a = 1 if i < 3 else prog(t, (i - 2) * 0.4, 0.25)
        right = i % 2 == 1
        x = cx1 - 20 - w if right else cx0 + 20
        bubble(d, x, 392 + i * 52, w, 38, ORNG if right else (190, 196, 208), a)
    a = prog(t, 1.3, 0.3)
    bubble(d, cx1 - 20 - 96, 664, 96, 46, TEAL, a, text='lol', f=SB(28))
    # the quiz
    y = 790
    q1 = "To reply 'lol' to your 50th message,"
    q2 = 'an AI with NO shortcut rereads...'
    T(d, (L, y), q1, fit(SB, q1, R - L, 44), INKC, 1)
    T(d, (L, y + 58), q2, fit(SB, q1, R - L, 44), INKC, 1)
    opts = (('A', 'Just your last message', ORNG), ('B', 'The WHOLE chat. All 50.', TEAL))
    for i, (k, txt, col) in enumerate(opts):
        a = 1
        yy = y + 150 + i * 110 + (1 - a) * 14
        card(d, yy - 14, yy + 82, col, a)
        badge(d, L + 6, yy, k, col, 68, a)
        T(d, (L + 100, yy + 34), txt, fit(SB, txt, R - L - 120, 44), INKC, a, 'lm')
    tagline(d, 1250, 'Lock in your guess.', prog(t, 1.2, 0.3), INKC, 44, SB)
    tagline(d, 1320, "Then I'll show you the shortcut that fixes it.", prog(t, 1.6, 0.3), GREY, 34)


def column(d, x, y, w, n, a, scan, col=ORNG, h=34, gap=10):
    """A stack of n message bars; `scan` (0..1) highlights them top to bottom."""
    lit = scan * n
    for i in range(n):
        k = clamp(lit - i)
        base = (200, 205, 216)
        c = tuple(int(base[j] + (col[j] - base[j]) * k) for j in range(3))
        d.rounded_rectangle((x, y + i * (h + gap), x + w, y + i * (h + gap) + h), h // 2, fill=C(c, a))


def s_reread(d, t):
    pill(d, L, 326, 'ANSWER: B', TEAL, 1, M(30, 800), h=56)
    T(d, (L, 400), 'IT REREADS', fit(D, 'IT REREADS', R - L, 140), INKC, 1)
    T(d, (L, 548), 'EVERYTHING', fit(D, 'IT REREADS', R - L, 140), ORNG, 1)
    pt = 'With no shortcut: every reply, from the top.'
    T(d, (L, 722), pt, fit(SB, pt, R - L, 44), INKC, 1)
    # three replies: each one rereads a longer chat
    for k in range(3):
        n = 2 + k * 2
        x = L + 10 + k * 290; w = 250
        a = prog(t, 0.3 + k * 1.4, 0.35)
        if a <= 0: continue
        T(d, (x + w / 2, 812), f'REPLY {k + 1}', M(26, 800), GREY, a, 'mm')
        column(d, x, 842, w, n, a, prog(t, 0.6 + k * 1.4, 0.9), h=30, gap=8)
        T(d, (x + w / 2, 842 + n * 38 + 22), f'reads {n} msgs', SB(30), ORNG, prog(t, 1.2 + k * 1.4, 0.3), 'mm')
    a = prog(t, 4.8, 0.4)
    card(d, 1140, 1400, ORNG, a)
    s1 = 'Longer chat = slower + pricier replies.'
    T(d, (L + 10, 1180), s1, fit(SB, s1, R - L - 20, 42), INKC, a)
    s2 = "Like a friend who rereads your ENTIRE"
    s3 = "text thread before every 'lol'."
    T(d, (L + 10, 1256), s2, fit(SR, s2, R - L - 20, 36), GREY, prog(t, 5.6, 0.4))
    T(d, (L + 10, 1310), s3, fit(SR, s2, R - L - 20, 36), GREY, prog(t, 5.6, 0.4))


def block(d, x, y, w, h, col, a, text, f=None, sub=None):
    if a <= 0: return
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=C(col, a))
    T(d, (x + 22, y + h / 2 + 1), text, f or SB(30), WHITE, a, 'lm')


def s_start(d, t):
    pill(d, L, 326, "WHAT'S \"THE START\"?", TEAL, 1, M(28, 800), h=56)
    T(d, (L, 400), 'THE START', fit(D, 'THE START', R - L, 140), TEAL, 1)
    pt1, pt2 = 'The stuff the AI gets again', 'every time, before your new question.'
    T(d, (L, 572), pt1, fit(SB, pt2, R - L, 44), INKC, 1)
    T(d, (L, 626), pt2, fit(SB, pt2, R - L, 44), INKC, 1)
    # two questions about the same contract, side by side
    w = 360; xa, xb = L + 6, R - 6 - w
    for k, (x, q) in enumerate(((xa, 'Due date?'), (xb, 'Who signed?'))):
        a = prog(t, 0.3 + k * 0.9, 0.4)
        if a <= 0: continue
        T(d, (x + w / 2, 718), f'QUESTION {k + 1}', M(26, 800), GREY, a, 'mm')
        block(d, x, 750, w, 78, TEAL, a, 'Instructions')
        block(d, x, 838, w, 78, TEAL, a, 'A contract')
        block(d, x, 946, w, 78, ORNG, prog(t, 0.6 + k * 0.9, 0.4), q)
    # SAME / NEW markers between the columns
    mx = (xa + w + xb) / 2
    a = prog(t, 2.2, 0.35)
    T(d, (mx, 806), '=', D(80), TEAL, a, 'mm'); T(d, (mx, 870), 'SAME', M(26, 800), TEAL, a, 'mm')
    a = prog(t, 2.8, 0.35)
    T(d, (mx, 978), '=', D(80), ORNG, a, 'mm'); d.line((mx + 14, 950, mx - 14, 1006), fill=C(ORNG, a), width=6) if a > 0 else None; T(d, (mx, 1044), 'NEW', M(26, 800), ORNG, a, 'mm')
    a = prog(t, 3.6, 0.4)
    card(d, 1090, 1400, TEAL, a)
    s1 = 'Top part = THE START. Same every time.'
    T(d, (L + 10, 1124), s1, fit(SB, s1, R - L - 20, 40), TEAL, a)
    s2 = 'Bottom part = your new question.'
    T(d, (L + 10, 1190), s2, fit(SB, s1, R - L - 20, 40), ORNG, prog(t, 4.2, 0.4))
    s3 = 'In a chat, the start is all your old messages.'
    T(d, (L + 10, 1270), s3, fit(SR, s3, R - L - 20, 34), GREY, prog(t, 4.8, 0.4))
    s4 = 'In an app, its instructions + your files.'
    T(d, (L + 10, 1322), s4, fit(SR, s3, R - L - 20, 34), GREY, prog(t, 4.8, 0.4))


def notepad(d, x, y, a, text='NOTES'):
    if a <= 0: return
    d.rounded_rectangle((x, y, x + 170, y + 110), 14, fill=C(TEAL, a))
    for k in range(3): d.line((x + 24, y + 58 + k * 16, x + 146, y + 58 + k * 16), fill=C((200, 240, 236), a), width=4)
    T(d, (x + 85, y + 28), text, M(24, 800), WHITE, a, 'mm')


def s_saves(d, t):
    pill(d, L, 326, 'HOW IT SAVES', TEAL, 1, M(28, 800), h=56)
    T(d, (L, 400), 'IT KEEPS NOTES', fit(D, 'IT KEEPS NOTES', R - L, 130), TEAL, 1)
    pt1, pt2 = 'Reads the start ONCE.', 'Reuses its notes after that.'
    T(d, (L, 572), pt1, fit(SB, pt2, R - L, 44), INKC, 1)
    T(d, (L, 626), pt2, fit(SB, pt2, R - L, 44), INKC, 1)
    # row 1: first question -> reads the whole start, saves notes
    a = prog(t, 0.2, 0.35)
    T(d, (L, 706), 'QUESTION 1', M(26, 800), GREY, a)
    sc = prog(t, 0.5, 1.2)
    d.rounded_rectangle((L, 744, L + 420, 834), 18, fill=C((200, 205, 216), a))
    if sc > 0: d.rounded_rectangle((L, 744, L + max(36, 420 * sc), 834), 18, fill=C(ORNG, a))
    T(d, (L + 22, 790), 'Reads the start', SB(32), WHITE, a, 'lm')
    a2 = prog(t, 1.8, 0.3)
    T(d, (L + 470, 790), '->', M(40, 800), GREY, a2, 'mm')
    notepad(d, L + 520, 734, a2, 'SAVED')
    T(d, (R, 790), 'slow', SB(34), ORNG, a2, 'rm')
    # row 2: next question -> grabs the notes, reads only the new question
    a3 = prog(t, 2.8, 0.35)
    T(d, (L, 884), 'QUESTION 2', M(26, 800), GREY, a3)
    notepad(d, L, 932, a3, 'NOTES')
    T(d, (L + 200, 985), '+', D(60), GREY, a3, 'mm')
    a4 = prog(t, 3.4, 0.35)
    d.rounded_rectangle((L + 240, 940, L + 560, 1030), 18, fill=C(ORNG, a4))
    T(d, (L + 400, 985), 'New question', SB(32), WHITE, a4, 'mm')
    T(d, (R, 985), 'fast', SB(34), TEAL, prog(t, 3.8, 0.3), 'rm')
    a5 = prog(t, 4.6, 0.4)
    card(d, 1100, 1400, TEAL, a5)
    s1 = "Like a bookmark."
    T(d, (L + 10, 1136), s1, fit(SB, s1, R - L - 20, 48), INKC, a5)
    s2 = "You don't restart a book from page 1"
    s3 = 'every night. You pick up where you left off.'
    T(d, (L + 10, 1214), s2, fit(SR, s3, R - L - 20, 36), GREY, prog(t, 5.2, 0.4))
    T(d, (L + 10, 1266), s3, fit(SR, s3, R - L - 20, 36), GREY, prog(t, 5.2, 0.4))
    s4 = 'This shortcut is called prompt caching.'
    T(d, (L + 10, 1330), s4, fit(SB, s4, R - L - 20, 36), TEAL, prog(t, 5.8, 0.4))


def bar(d, x, y, wmax, frac, col, a, label, val, h=64):
    if a <= 0: return
    d.rounded_rectangle((x, y, x + wmax, y + h), h // 2, fill=C((226, 229, 236), a))
    if frac > 0: d.rounded_rectangle((x, y, x + max(h, wmax * frac), y + h), h // 2, fill=C(col, a))
    T(d, (x - 16, y + h / 2), label, M(24, 800), GREY, a, 'rm')
    T(d, (x + max(h, wmax * frac) + 14, y + h / 2), val, SB(34), col, a, 'lm')


def s_payoff(d, t):
    T(d, (L, 322), 'THE PAYOFF', fit(D, 'THE PAYOFF', R - L, 140), INKC, 1)
    T(d, (L, 482), 'UP TO 90% CHEAPER', fit(D, 'UP TO 90% CHEAPER', R - L, 92), TEAL, 1)
    T(d, (L, 590), 'UP TO 85% FASTER', fit(D, 'UP TO 90% CHEAPER', R - L, 92), TEAL, 1)
    a = prog(t, 0.4, 0.4)
    card(d, 720, 1260, INKC, a)
    ex = 'Test: chatting with a whole book'
    T(d, (L + 10, 750), ex, fit(SB, ex, R - L - 20, 40), INKC, a)
    bx, bw = L + 200, R - L - 360
    T(d, (L + 10, 830), 'WAIT FOR THE FIRST WORD', M(24, 800), GREY, prog(t, 0.8, 0.3))
    bar(d, bx, 870, bw, prog(t, 1.0, 0.7), ORNG, prog(t, 0.8, 0.3), 'BEFORE', '11.5 s')
    bar(d, bx, 950, bw, 0.21 * prog(t, 1.9, 0.5), TEAL, prog(t, 1.8, 0.3), 'CACHED', '2.4 s')
    T(d, (L + 10, 1052), 'COST', M(24, 800), GREY, prog(t, 2.8, 0.3))
    bar(d, bx, 1090, bw, prog(t, 3.0, 0.7), ORNG, prog(t, 2.8, 0.3), 'BEFORE', '100%')
    bar(d, bx, 1170, bw, 0.1 * prog(t, 3.9, 0.5), TEAL, prog(t, 3.8, 0.3), 'CACHED', '10%')
    tagline(d, 1310, 'Same answer. Way less waiting.', prog(t, 4.8, 0.4), INKC, 44, SB)
    tagline(d, 1372, 'Source: Anthropic prompt caching test', prog(t, 5.0, 0.4), GREY, 26)


ROUNDS = (('Same contract. New question.', True, 'The start is the same. Notes still fit.'),
          ('One word in the instructions changed', False, "The start changed. Old notes don't fit."),
          ('You come back 30 minutes later', False, 'Notes get tossed after ~5 min unused.'))


def s_game(d, t):
    T(d, (L, 322), 'REUSE OR REREAD?', fit(D, 'REUSE OR REREAD?', R - L, 130), INKC, 1)
    pt = 'Notes only work if the start is EXACTLY the same.'
    T(d, (L, 482), pt, fit(SB, pt, R - L, 40), TEAL, 1)
    for i, (txt, hit, why) in enumerate(ROUNDS):
        s = 0.3 + i * 2.6
        a = prog(t, s, 0.4)
        if a <= 0: continue
        yy = 556 + i * 250 + (1 - a) * 16
        r = prog(t, s + 1.5, 0.3)
        col = TEAL if hit else REDC
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 230), 24, fill=C(SOFT[col] if r > 0.5 else SOFT[INKC], a * 0.96))
        badge(d, L + 4, yy + 20, str(i + 1), INKC, 62, a)
        T(d, (L + 88, yy + 51), txt, fit(SB, txt, R - L - 100, 38), INKC, a, 'lm')
        if r > 0:
            w = pill(d, L + 6, yy + 112 + (1 - r) * 10, 'REUSE' if hit else 'REREAD', col, r, D(40), h=70)
            T(d, (L + 6 + w + 24, yy + 147), why, fit(SR, why, R - L - w - 40, 34), col, r, 'lm')
    tagline(d, 1336, 'Techies call these a cache HIT or MISS.', prog(t, 8.2, 0.4), GREY, 30)


HABITS = (('Keep going in the same chat', "Don't paste it all into a new one."),
          ("Don't edit an old message near the top", 'That changes the start. Full reread.'),
          ('Took a long break? No problem.', 'The notes expire, so it rereads once.'))


def s_you(d, t):
    q = 'WHAT DO YOU HAVE TO DO?'
    T(d, (L, 322), q, fit(D, q, R - L, 96), INKC, 1)
    a = prog(t, 0.3, 0.35)
    sc = 1 + 0.25 * (1 - a)
    f = D(int(150 * sc))
    T(d, (MID, 520), 'NOTHING!', f, TEAL, a, 'mm')
    pt1, pt2 = 'Your AI apps already use this shortcut,', 'so they skip the rereading for you.'
    T(d, (L, 628), pt1, fit(SB, pt2, R - L, 40), INKC, prog(t, 1.0, 0.4))
    T(d, (L, 680), pt2, fit(SB, pt2, R - L, 40), INKC, prog(t, 1.0, 0.4))
    T(d, (L, 770), '3 HABITS THAT HELP', M(30, 800), GREY, prog(t, 2.0, 0.3))
    for i, (h, why) in enumerate(HABITS):
        a = prog(t, 2.4 + i * 1.3, 0.4)
        if a <= 0: continue
        yy = 820 + i * 196 + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 176), 24, fill=C(SOFT[TEAL], a * 0.96))
        badge(d, L + 4, yy + 20, str(i + 1), TEAL, 62, a)
        T(d, (L + 88, yy + 51), h, fit(SB, h, R - L - 100, 38), INKC, a, 'lm')
        T(d, (L + 88, yy + 118), why, fit(SR, why, R - L - 100, 34), GREY, a, 'lm')


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', TEAL, 1, solid=int(t * 2) % 2 == 0, f=M(30, 800))
    T(d, (L, 396), 'PROMPT CACHING', fit(D, 'PROMPT CACHING', R - L, 120), INKC, 1)
    rows = (('WHAT', 'AI keeps notes on the start, reuses them'),
            ('WHY', 'Up to 90% cheaper, up to 85% faster'),
            ('RULE', 'Keep the start the same. New stuff at the end.'),
            ('WHO', 'App builders turn it on. You feel the speed.'))
    y = 570
    for i, (k, v) in enumerate(rows):
        a = prog(t, 0.2 + i * 0.5, 0.35)
        pill(d, L, y, k, TEAL, a, M(26, 800), h=52)
        T(d, (L + 170, y + 26), v, fit(SB, v, R - L - 170, 36), INKC, a, 'lm')
        y += 94
    a = prog(t, 2.6, 0.35)
    T(d, (MID, 1010), 'DID YOU GUESS RIGHT?', fit(D, 'DID YOU GUESS RIGHT?', R - L, 96), INKC, a, 'mm')
    pill(d, MID - 20, 1090, 'A', ORNG, prog(t, 3.0, 0.25), D(40), 'r', 70)
    pill(d, MID + 20, 1090, 'B', TEAL, prog(t, 3.2, 0.25), D(40), 'l', 70)
    tagline(d, 1214, 'Comment A or B', prog(t, 3.6, 0.3), INKC, 44, SB)
    tagline(d, 1280, "(Now you know the shortcut behind fast AI replies.)", prog(t, 4.0, 0.3), GREY, 30)


def slow(fn, k=0.85):
    """Play a scene's animations a bit slower than META['speed'] (Dana, 2026-12-14: slower after the hook)."""
    return lambda d, t: fn(d, 0.3 + (t - 0.3) * k)


DUR = [8.0, 13.0, 12.5, 13.0, 12.5, 16.5, 14.0, 10.5]
SCENES = [s_hook] + [slow(f) for f in (s_reread, s_start, s_saves, s_payoff, s_game, s_you, s_cheat)]
