"""AI Concepts video (training): IDEs vs. CODING AGENTS, how they are merging, and when to use which
(draft, 2026-12-10).

Fun device: "who's driving?" An IDE = YOU drive (the AI is lane assist). A coding agent = the AI drives
(you say where to go and check the route). Hook quiz: "Cursor is A) an IDE B) a coding agent C) both now",
answered in scene 3 after the dated convergence examples. Scene 4 is a 4-job "IDE or agent?" quiz,
scene 5 the rule of thumb, scene 6 a screenshot-this card + comment ask.

Look: house frosted panel over Dana's bar photo with two cocktails (assets/photos/bar-two-cocktails.jpg).
Blue = you drive (IDE), orange = AI drives (agent), purple = both (merged).

Sources (fact check in script-and-caption.md):
  - VS Code 1.109 (Jan 2026 release, blog 2026-02-05): Agent Sessions view runs Copilot, Claude and Codex
    agents, local / background / cloud.
  - GitHub changelog 2026-02-04: Claude and Codex coding agents in public preview; assign an issue, get a
    draft PR.
  - Cursor 3 (2026-04-02): Agents Window replaces Composer; parallel local + cloud agents.
  - Google Antigravity: 1.0 (Nov 2025) agent-first IDE on a VS Code fork; 2.0 at I/O (2026-05-19) is a
    desktop app + CLI + SDK and dropped the default IDE.
  - The New Stack 2026 comparison: many teams run two tools, a terminal agent for big refactors and an
    editor agent for everyday edits.
Render:
  BG=<bar-two-cocktails.jpg shifted down 260 px, dark fade on top> python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

YOU, AI, BOTH, INKC, GREY = (37, 99, 235), (217, 102, 20), (124, 58, 237), (20, 28, 46), (96, 104, 120)
SOFT_Y, SOFT_A, SOFT_B, SOFT_G = (224, 234, 252), (252, 234, 216), (238, 230, 253), (232, 235, 240)
L, R = X0, X1
MID = (L + R) / 2

META = {'series': 'AI CONCEPTS', 'course_tag': 'IDE vs. CODING AGENT', 'output': 'ide-vs-coding-agents.mp4',
        'start_in': 0.3, 'speed': 0.8}   # Dana 2026-12-11: builds slower in every scene


def SB(s): return S(s, 800)
def SR(s): return S(s, 600)


# ---------- pieces ----------
def wheel(d, cx, cy, r, col, a=1, spin=0.0):
    """A steering wheel: rim, hub, three spokes."""
    if a <= 0: return
    w = max(5, int(r * 0.2))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=C(col, a), width=w)
    for k in range(3):
        ang = spin + math.pi / 2 + k * 2 * math.pi / 3
        d.line((cx, cy, cx + (r - w / 2) * math.cos(ang), cy + (r - w / 2) * math.sin(ang)), fill=C(col, a), width=max(4, w - 2))
    hr = r * 0.26
    d.ellipse((cx - hr, cy - hr, cx + hr, cy + hr), fill=C(col, a))


def badge(d, x, y, text, col, size=70, a=1):
    if a <= 0: return
    d.ellipse((x, y, x + size, y + size), fill=C(col, a))
    T(d, (x + size / 2, y + size / 2 + 2), text, D(int(size * 0.62)), WHITE, a, 'mm')


def pill(d, x, y, text, col, a=1, f=None, anchor='l'):
    """Solid tag. anchor 'l' = x is the left edge, 'r' = the right edge."""
    if a <= 0: return
    f = f or M(26, 800)
    w = tw(text, f) + 36
    x0 = x if anchor == 'l' else x - w
    d.rounded_rectangle((x0, y, x0 + w, y + 50), 25, fill=C(col, a))
    T(d, (x0 + w / 2, y + 26), text, f, WHITE, a, 'mm')
    return w


def tagline(d, y, text, a, col=GREY, size=34):
    T(d, (MID, y), text, fit(SR, text, R - L, size), col, a, 'mm')


# ---------- scenes ----------
def s_hook(d, t):
    T(d, (L, 330), 'IDE vs.', fit(D, 'IDE vs.', R - L, 130), YOU, 1)
    T(d, (L, 470), 'CODING AGENT', fit(D, 'CODING AGENT', R - L, 150), AI, 1)
    # spell out IDE right away (Dana, 2026-12-11)
    d.rounded_rectangle((L - 14, 664, R + 14, 764), 22, fill=C(SOFT_Y, 0.96))
    T(d, (L + 6, 672), 'IDE = Integrated Development Environment', fit(SB, 'IDE = Integrated Development Environment', R - L - 20, 38), YOU, 1)
    T(d, (L + 6, 720), 'a fancy name for the app where you write code', fit(SR, 'a fancy name for the app where you write code', R - L - 20, 30), INKC, 1)
    T(d, (L, 784), "Who's driving your code?", fit(SB, "Who's driving your code?", R - L, 54), INKC, 1)
    # two wheels: you vs AI, gently turning
    wheel(d, L + 120, 920, 66, YOU, 1, 0.25 * math.sin(t * 2.2))
    T(d, (L + 120, 1012), 'YOU', M(30, 800), YOU, 1, 'mm')
    T(d, (MID, 920), 'or', SB(46), GREY, 1, 'mm')
    wheel(d, R - 120, 920, 66, AI, 1, 0.25 * math.sin(t * 2.2 + 1.5))
    T(d, (R - 120, 1012), 'THE AI', M(30, 800), AI, 1, 'mm')
    # the quiz
    y = 1056
    T(d, (L, y), 'Quick guess: Cursor is...', fit(SB, 'Quick guess: Cursor is...', R - L, 44), INKC, 1)
    opts = (('A', 'An IDE', YOU), ('B', 'A coding agent', AI), ('C', 'Both, now', BOTH))
    for i, (k, txt, col) in enumerate(opts):
        a = 1 if i == 0 else prog(t, i * 0.35, 0.3)
        yy = y + 66 + i * 70 + (1 - a) * 14
        badge(d, L + 10, yy, k, col, 58, a)
        T(d, (L + 92, yy + 29), txt, SB(40), INKC, a, 'lm')
    tagline(d, 1394, 'Lock in your guess. Answer coming up.', prog(t, 1.6, 0.3))


def driver_card(d, t, y, h, big, col, soft, line, does, examples, a, spin_ph):
    if a <= 0: return
    yy = y + (1 - a) * 18
    d.rounded_rectangle((L - 14, yy, R + 14, yy + h), 26, fill=C(soft, a * 0.96))
    wheel(d, R - 70, yy + 74, 50, col, a, 0.3 * math.sin(t * 2 + spin_ph))
    T(d, (L + 6, yy + 6), big, fit(D, big, R - L - 150, 96), col, a)
    T(d, (L + 8, yy + 132), line, fit(SB, line, R - L - 20, 38), INKC, a)
    T(d, (L + 8, yy + 184), does, fit(SR, does, R - L - 20, 32), INKC, a)
    T(d, (L + 8, yy + 238), examples, fit(lambda z: M(z, 700), examples, R - L - 20, 26), GREY, a)


def s_two(d, t):
    T(d, (L, 330), 'THE DIFFERENCE', fit(D, 'THE DIFFERENCE', R - L, 120), INKC, 1)
    driver_card(d, t, 490, 290, 'IDE = YOU DRIVE', YOU, SOFT_Y,
                'The app where you write code.',
                'You type. AI suggests the next line, like lane assist.',
                'e.g. VS Code, JetBrains, Xcode', prog(t, 0.2, 0.35), 0)
    driver_card(d, t, 810, 290, 'AGENT = AI DRIVES', AI, SOFT_A,
                'You give it a goal, not keystrokes.',
                'It reads the files, edits, runs the tests, shows you.',
                'e.g. Claude Code, OpenAI Codex, Copilot agent', prog(t, 2.0, 0.35), 2)
    tagline(d, 1180, 'Same goal, different driver.', prog(t, 3.6, 0.3), GREY, 36)


def merge_road(d, t, y0, y1):
    """Two lanes (blue, orange) bending into one purple road."""
    k = prog(t, 0.1, 2.0)
    ym = y0 + (y1 - y0) * 0.62
    pts_l, pts_r = [], []
    for i in range(41):
        u = i / 40
        if u > k: break
        y = y0 + (ym - y0) * u
        s = (1 - math.cos(math.pi * u)) / 2
        pts_l.append((L + 110 + (MID - 30 - L - 110) * s, y))
        pts_r.append((R - 110 - (R - 110 - MID - 30) * s, y))
    if len(pts_l) > 1:
        d.line(pts_l, fill=C(YOU, 1), width=22, joint='curve')
        d.line(pts_r, fill=C(AI, 1), width=22, joint='curve')
    k2 = prog(t, 2.0, 0.7)
    if k2 > 0:
        d.rounded_rectangle((MID - 52, ym - 6, MID + 52, ym + (y1 - ym) * k2), 16, fill=C(BOTH, 1))
    T(d, (L + 110, y0 - 34), 'IDEs', M(28, 800), YOU, 1, 'mm')
    T(d, (R - 110, y0 - 34), 'AGENTS', M(28, 800), AI, 1, 'mm')


FACTS = ((YOU, 'EDITORS GOT AGENTS', (('FEB 2026', 'VS Code runs Copilot, Claude + Codex agents'),
                                       ('APR 2026', 'Cursor 3 opens on an "Agents Window"'))),
         (AI, 'AGENTS GOT EDITORS', (('2025', 'Claude Code + Codex plug into VS Code'),
                                     ('MAY 2026', 'Google Antigravity 2.0 goes agent-first'))))


def s_merge(d, t):
    T(d, (L, 330), "THEY'RE MERGING", fit(D, "THEY'RE MERGING", R - L, 130), BOTH, 1)
    merge_road(d, t, 560, 650)
    y = 684
    n = 0
    for col, head, rows in FACTS:
        a = prog(t, 1.8 + n * 1.6, 0.45)
        T(d, (L, y), head, M(30, 800), col, a)
        y += 48
        for when, what in rows:
            a = prog(t, 2.1 + n * 1.6, 0.5); n += 1
            if a > 0:
                d.rounded_rectangle((L - 14, y - 4 + (1 - a) * 12, R + 14, y + 78 + (1 - a) * 12), 18, fill=C(WHITE, a * 0.9))
                pill(d, L, y + 10 + (1 - a) * 12, when, col, a, M(22, 800))
                T(d, (L + 160, y + 38 + (1 - a) * 12), what, fit(SB, what, R - L - 170, 32), INKC, a, 'lm')
            y += 94
        y += 14
    rev = prog(t, 8.6, 0.5)
    sc = 1 + 0.15 * (1 - rev)
    T(d, (MID, 1300), 'ANSWER: C. CURSOR IS BOTH NOW.', fit(D, 'ANSWER: C. CURSOR IS BOTH NOW.', (R - L) * sc, int(66 * sc)), BOTH, rev, 'mm')
    tagline(d, 1376, 'Same app, two modes: steer it, or hand it the keys.', prog(t, 9.3, 0.4), INKC, 32)


JOBS = (('Fix a typo you can already see', 'IDE', YOU, 'One line, and you know where. Faster to just fix it.'),
        ('Add a feature that touches 20 files', 'AGENT', AI, 'Lots of files + tests to run: let the AI do the legwork.'),
        ('Learn how the code actually works', 'IDE', YOU, 'You learn by driving, not by watching from the back seat.'),
        ('Clear 30 small bug tickets overnight', 'CLOUD AGENT', AI, 'It works while you sleep. You review the fixes at breakfast.'))
REV0, REVGAP = 4.6, 2.2   # first answer, then one every 1.4 s so each "why" can be read


def s_quiz(d, t):
    chip(d, L, 336, 'QUICK QUIZ', BOTH, 1, solid=True, f=M(30, 800))
    T(d, (L, 404), 'IDE OR AGENT?', fit(D, 'IDE OR AGENT?', R - L, 140), INKC, 1)
    sub = 'Pause and guess each one. Answers + why:'
    T(d, (L, 572), sub, fit(SB, sub, R - L, 38), GREY, 1)
    y = 636
    for i, (job, ans, col, why) in enumerate(JOBS):
        a = prog(t, 0.3 + i * 0.7, 0.45); yy = y + i * 176 + (1 - a) * 16
        if a <= 0: continue
        rev = prog(t, REV0 + i * REVGAP, 0.4)
        fill = tuple(int(f + (g - f) * rev) for f, g in zip(WHITE, SOFT_Y if col == YOU else SOFT_A))
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 156), 24, fill=C(fill, a * 0.94),
                            outline=C(col, rev) if rev > 0 else None, width=5)
        badge(d, L + 6, yy + 44, str(i + 1), GREY if rev < 0.5 else col, 66, a)
        T(d, (L + 96, yy + 18), job, fit(SB, job, R - L - 110 - 210, 38), INKC, a)
        if rev > 0:
            pill(d, R, yy + 16, ans, col, rev, M(24, 800), 'r')
            T(d, (L + 96, yy + 108), why, fit(SR, why, R - L - 110, 32), INKC, rev, 'lm')
        else:
            T(d, (L + 96, yy + 108), '?', SB(40), GREY, a * (0.5 + 0.5 * math.sin(t * 6)), 'lm')


RULES = (('SMALL + YOU KNOW WHERE', 'Drive it yourself in the IDE.', YOU),
         ('BIG + CLEAR GOAL', 'Hand it to an agent. Grab a coffee.', AI),
         ('ALWAYS', 'Read the changes before they ship.', BOTH))


def s_rule(d, t):
    T(d, (L, 330), 'WHEN TO USE WHAT', fit(D, 'WHEN TO USE WHAT', R - L, 120), INKC, 1)
    T(d, (L, 482), '3 rules:', SB(44), GREY, 1)
    y = 560
    for i, (big, small, col) in enumerate(RULES):
        a = prog(t, 0.4 + i * 1.5, 0.5); yy = y + i * 190 + (1 - a) * 18
        if a <= 0: continue
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 166), 24, fill=C(WHITE, a * 0.92))
        badge(d, L + 6, yy + 44, str(i + 1), col, 76, a)
        T(d, (L + 104, yy + 10), big, fit(D, big, R - L - 116, 64), col, a)
        T(d, (L + 104, yy + 98), small, fit(SB, small, R - L - 116, 38), INKC, a)
    a = prog(t, 5.0, 0.5)
    if a > 0:
        d.rounded_rectangle((L - 14, 1150, R + 14, 1290), 24, fill=C(SOFT_B, a))
        T(d, (MID, 1192), 'PRO MOVE: USE BOTH', D(52), BOTH, a, 'mm')
        tagline(d, 1252, 'An agent for the big jobs, the editor for quick fixes.', a, INKC, 32)


def s_cheat(d, t):
    chip(d, L, 336, 'SCREENSHOT THIS', BOTH, 1, solid=int(t * 2) % 2 == 0, f=M(32, 800))
    rows = (('IDE', 'You drive. AI assists.', YOU), ('AGENT', 'AI drives. You review.', AI), ('2026', 'One app, both modes.', BOTH))
    y = 410
    for i, (k, v, col) in enumerate(rows):
        a = prog(t, 0.05 + i * 0.2, 0.25)
        T(d, (L, y), k, fit(D, k, 250, 104), col, a)
        T(d, (L + 270, y + 62), v, fit(SB, v, R - L - 270, 46), INKC, a, 'lm')
        y += 140
    a = prog(t, 1.0, 0.3)
    T(d, (MID, 900), 'WOULD YOU LET AI', fit(D, 'WOULD YOU LET AI', R - L, 100), INKC, a, 'mm')
    T(d, (MID, 1016), 'DRIVE YOUR CODE?', fit(D, 'DRIVE YOUR CODE?', R - L, 100), AI, a, 'mm')
    opts = (('YES', AI), ('NO', YOU), ('WITH A SEATBELT', BOTH))
    f = M(28, 800)
    ws = [tw(o, f) + 36 for o, _ in opts]
    x = MID - (sum(ws) + 24 * 2) / 2
    for i, (o, col) in enumerate(opts):
        pill(d, x, 1100, o, col, prog(t, 1.4 + i * 0.2, 0.25), f)
        x += ws[i] + 24
    tagline(d, 1220, 'Tell me in the comments', prog(t, 2.0, 0.3), GREY, 42)


# calm pace: ~3-4 s to read after each scene's last animation
DUR = [7.5, 11.0, 14.8, 16.8, 9.5, 8.0]   # with speed 0.8: ~3 s of reading after each scene's last item
SCENES = [s_hook, s_two, s_merge, s_quiz, s_rule, s_cheat]
