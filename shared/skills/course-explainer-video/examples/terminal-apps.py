"""AI Concepts video: TERMINAL APPS (Terminal, iTerm2, Ghostty, Warp). What a terminal app is, why people
swap the built-in one, and which to pick (draft, 2026-12-11).

Fun device: hook quiz "Why swap the Terminal your Mac came with? A) speed B) split screens C) AI help
D) all of the above" (answer D in scene 4), then a "WHICH ONE AM I?" 4-clue guessing game, then a
pick-yours cheat sheet with a comment ask.

Analogy: the terminal app is the TV, the commands are the show. Same shows on every TV.

Look: house frosted panel over Dana's cafe photo with the laptop (assets/photos/cafe-bar-laptop.jpg),
shifted down 300 px with a dark top fade so the mouse is cut off and the laptop + juice show under the panel.
Colors: Terminal = slate, iTerm2 = green, Ghostty = purple, Warp = orange.

Sources (fact check in the episode file / script-and-caption.md):
  - Ghostty 1.0 (Dec 2024, Mitchell Hashimoto, HashiCorp co-founder): GPU-accelerated, native UI, free,
    MIT; nonprofit under Hack Club fiscal sponsorship (Dec 2025); 1.3 (2026) added scrollback search.
  - Warp: AI built in (plain-English to command, agents); client open-sourced 2026-04-29 (AGPL);
    free for individuals, paid AI plans.
  - iTerm2: free GPL macOS terminal, split panes, search, deep settings; optional AI plugin (bring your key).
  - Terminal: built into macOS.
Render:
  BG=<bg-cafe-laptop-shifted.jpg> python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

TERM, ITERM, GHOST, WARP = (71, 85, 105), (22, 135, 74), (124, 58, 237), (217, 102, 20)
INKC, GREY = (20, 28, 46), (96, 104, 120)
SOFT = {TERM: (232, 235, 240), ITERM: (222, 243, 229), GHOST: (238, 230, 253), WARP: (252, 234, 216)}
SCREEN, PROMPT = (22, 26, 36), (110, 231, 160)
L, R = X0, X1
MID = (L + R) / 2

META = {'series': 'AI CONCEPTS', 'course_tag': 'TERMINAL APPS', 'output': 'terminal-apps.mp4',
        'start_in': 0.3, 'speed': 0.8}   # Dana likes slower builds (2026-12-11)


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


def tagline(d, y, text, a, col=GREY, size=34):
    T(d, (MID, y), text, fit(SR, text, R - L, size), col, a, 'mm')


def window(d, x0, y0, x1, y1, a=1, title=None):
    """A dark terminal window with the three traffic-light dots."""
    if a <= 0: return
    d.rounded_rectangle((x0, y0, x1, y1), 20, fill=C(SCREEN, a * 0.97))
    for k, col in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
        d.ellipse((x0 + 20 + k * 30, y0 + 18, x0 + 38 + k * 30, y0 + 36), fill=C(col, a))
    if title: T(d, ((x0 + x1) / 2, y0 + 27), title, M(20, 700), (150, 158, 176), a, 'mm')


def typed(d, t, s, xy, text, f, col, a=1, cps=16):
    """Type text out from time s; returns True once done."""
    n = int(clamp((t - s) * cps, 0, len(text)))
    if t < s or a <= 0: return False
    T(d, xy, text[:n], f, col, a)
    return n >= len(text)


def cursor(d, t, x, y, h, a=1):
    if a > 0 and int(t * 2.4) % 2 == 0: d.rectangle((x, y, x + 16, y + h), fill=C(PROMPT, a))


# ---------- scenes ----------
def s_hook(d, t):
    T(d, (L, 322), 'TERMINAL', fit(D, 'TERMINAL', R - L, 170), INKC, 1)
    T(d, (L, 500), 'APPS', fit(D, 'TERMINAL', R - L, 170), GHOST, 1)
    ax = L + tw('APPS', fit(D, 'TERMINAL', R - L, 170)) + 40
    T(d, (ax, 560), 'Same commands.', SB(44), INKC, 1)
    T(d, (ax, 616), 'Different window.', SB(44), GREY, 1)
    # a small terminal, cursor blinking
    window(d, L - 6, 712, R + 6, 868, 1, 'terminal')
    f = M(34, 700)
    T(d, (L + 22, 770), '$', f, PROMPT, 1)
    done = typed(d, t, 0.2, (L + 62, 770), 'open my-project', f, (230, 234, 242), 1, 14)
    cx = L + 62 + tw('open my-project'[:int(clamp((t - 0.2) * 14, 0, 15))], f) + 6
    cursor(d, t, cx, 774, 36)
    # the quiz
    y = 900
    q = 'Why swap the Terminal your Mac came with?'
    T(d, (L, y), q, fit(SB, q, R - L, 40), INKC, 1)
    opts = (('A', 'Speed'), ('B', 'Split screens'), ('C', 'AI help'), ('D', 'All of the above'))
    for i, (k, txt) in enumerate(opts):
        a = 1 if i == 0 else prog(t, i * 0.35, 0.3)
        col = (GHOST, ITERM, WARP, INKC)[i]
        yy = y + 70 + i * 86 + (1 - a) * 14
        badge(d, L + 10, yy, k, col, 58, a)
        T(d, (L + 92, yy + 29), txt, SB(40), INKC, a, 'lm')
    tagline(d, 1394, 'Lock in your guess. Answer coming up.', prog(t, 1.6, 0.3))


def s_what(d, t):
    chip(d, L, 330, 'FIRST, WHAT IS IT?', GHOST, 1, solid=True, f=M(28, 800))
    T(d, (L, 396), 'THE WINDOW', fit(D, 'THE WINDOW', R - L, 130), INKC, 1)
    T(d, (L, 530), 'WHERE YOU TYPE', fit(D, 'WHERE YOU TYPE', R - L, 92), GHOST, 1)
    T(d, (L, 650), 'commands to your computer', fit(SB, 'commands to your computer', R - L, 46), INKC, 1)
    # a little session typing out
    a = prog(t, 0.2, 0.35)
    window(d, L - 6, 730, R + 6, 1010, a, 'any terminal app')
    f = M(32, 700); lines = (('$', 'cd photos', 0.6), ('', 'beach.jpg  cat.jpg  dog.jpg', 1.9), ('$', 'mkdir trip', 2.6))
    for i, (p, txt, s) in enumerate(lines):
        yy = 786 + i * 64
        if t < s: continue
        if p: T(d, (L + 22, yy), p, f, PROMPT, a)
        typed(d, t, s, (L + 62 if p else L + 22, yy), txt, f, (230, 234, 242) if p else (160, 168, 186), a, 18 if p else 60)
    # TV analogy
    a2 = prog(t, 3.4, 0.45)
    if a2 > 0:
        yy = 1050 + (1 - a2) * 16
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 300), 24, fill=C(SOFT[GHOST], a2 * 0.96))
        # three little TVs showing the same "show"
        for k, col in enumerate((TERM, ITERM, WARP)):
            x = L + 24 + k * 118
            d.rounded_rectangle((x, yy + 34, x + 96, yy + 104), 10, fill=C(col, a2))
            T(d, (x + 48, yy + 70), '$ _', M(24, 800), WHITE, a2, 'mm')
            d.line((x + 36, yy + 104, x + 30, yy + 120), fill=C(col, a2), width=4)
            d.line((x + 60, yy + 104, x + 66, yy + 120), fill=C(col, a2), width=4)
        T(d, (L + 390, yy + 40), 'Think of it as a TV.', fit(SB, 'Think of it as a TV.', R - L - 400, 40), INKC, a2)
        T(d, (L + 390, yy + 92), 'Same shows, any TV.', fit(SR, 'Same shows, any TV.', R - L - 400, 34), GREY, a2)
        a3 = prog(t, 5.2, 0.45)
        T(d, (L + 6, yy + 162), 'The commands work the same in all of them.', fit(SB, 'The commands work the same in all of them.', R - L - 20, 36), INKC, a3)
        T(d, (L + 6, yy + 216), 'Swapping apps = a nicer TV, not new shows.', fit(SR, 'Swapping apps = a nicer TV, not new shows.', R - L - 20, 34), GHOST, a3)


APPS = (('TERMINAL', TERM, 'Comes with every Mac. Simple, zero setup.', ('FREE', 'BUILT IN')),
        ('iTERM2', ITERM, 'The Mac power-user classic. Endless settings.', ('FREE', 'MAC')),
        ('GHOSTTY', GHOST, 'Built for speed. Feels like a native app.', ('FREE', 'MAC + LINUX')),
        ('WARP', WARP, 'AI built in. Ask in plain English.', ('FREE TO START', 'AI')))


def s_meet(d, t):
    T(d, (L, 322), 'MEET 4 POPULAR ONES', fit(D, 'MEET 4 POPULAR ONES', R - L, 104), INKC, 1)
    y0 = 456
    for i, (name, col, line, tags) in enumerate(APPS):
        a = prog(t, 0.3 + i * 1.6, 0.5)
        if a <= 0: continue
        yy = y0 + i * 236 + (1 - a) * 18
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 218), 24, fill=C(SOFT[col], a * 0.96))
        badge(d, L + 4, yy + 22, str(i + 1), col, 64, a)
        T(d, (L + 88, yy + 4), name, fit(D, name, 380, 84), col, a)
        x = R
        for tag in reversed(tags):
            w = tw(tag, M(22, 800)) + 36
            pill(d, x, yy + 30, tag, col, a, M(22, 800), 'r', 44); x -= w + 10
        T(d, (L + 6, yy + 140), line, fit(SB, line, R - L - 20, 38), INKC, a)


def mini_split(d, t, x, y, a, s):
    """A window that splits into 2 then 4 panes."""
    w, h = 150, 110
    window(d, x, y, x + w, y + h, a)
    k = prog(t, s, 0.5); k2 = prog(t, s + 0.8, 0.5)
    if k > 0: d.line((x + w / 2, y + 44, x + w / 2, y + 44 + (h - 52) * k), fill=C(PROMPT, a), width=4)
    if k2 > 0: d.line((x + 8, y + 44 + (h - 52) / 2, x + 8 + (w - 16) * k2, y + 44 + (h - 52) / 2), fill=C(PROMPT, a), width=4)


def s_why(d, t):
    chip(d, L, 330, 'ANSWER: D. ALL OF THE ABOVE', INKC, 1, solid=True, f=M(28, 800))
    T(d, (L, 396), 'WHY PEOPLE SWITCH', fit(D, 'WHY PEOPLE SWITCH', R - L, 112), INKC, 1)
    rows = ((GHOST, '1  SPEED', 'Stays smooth even when tons of text pours in.', 'Ghostty draws with your graphics chip'),
            (ITERM, '2  SPLIT SCREENS', 'Several command windows side by side.', 'iTerm2, Ghostty, Warp'),
            (WARP, '3  AI HELP', '"find my biggest files" becomes a command.', 'Warp built in; iTerm2 add-on'))
    y0 = 556
    for i, (col, head, line, who) in enumerate(rows):
        s = 0.3 + i * 1.8
        a = prog(t, s, 0.5)
        if a <= 0: continue
        yy = y0 + i * 270 + (1 - a) * 16
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 244), 24, fill=C(SOFT[col], a * 0.96))
        ix = R - 150
        if i == 0:   # speed bar racing
            d.rounded_rectangle((ix, yy + 40, ix + 150, yy + 64), 12, fill=C((255, 255, 255), a))
            f = (math.sin((t - s) * 3.2) * 0.5 + 0.5) if t > s else 0
            d.rounded_rectangle((ix, yy + 40, ix + 24 + 126 * f, yy + 64), 12, fill=C(col, a))
            for k in range(3): d.line((ix - 10 + k * 20, yy + 80 + k * 12, ix + 40 + k * 20, yy + 80 + k * 12), fill=C(col, a * 0.7), width=5)
        elif i == 1:
            mini_split(d, t, ix, yy + 22, a, s + 0.5)
        else:        # chat bubble
            d.rounded_rectangle((ix - 10, yy + 24, ix + 150, yy + 104), 22, fill=C(col, a))
            d.polygon(((ix + 20, yy + 104), (ix + 44, yy + 104), (ix + 14, yy + 124)), fill=C(col, a))
            dots = int((t - s) * 3) % 4
            T(d, (ix + 70, yy + 62), '.' * dots if dots else 'AI', SB(36), WHITE, a, 'mm')
        T(d, (L + 6, yy + 18), head, fit(D, head, R - L - 200, 74), col, a)
        T(d, (L + 6, yy + 140), line, fit(SB, line, R - L - 20, 36), INKC, a)
        T(d, (L + 6, yy + 192), who, fit(lambda z: M(z, 700), who, R - L - 20, 26), GREY, a)


CLUES = (('"I came free with your Mac. Zero setup."', 'TERMINAL', TERM, 'Already in Applications > Utilities.'),
         ('"Type what you want in plain English. I write the command."', 'WARP', WARP, 'AI is built right in.'),
         ('"I\'m fast, free, and run as a nonprofit."', 'GHOSTTY', GHOST, 'Became a nonprofit project in Dec 2025.'),
         ('"Mac only. Split panes and a million settings."', 'iTERM2', ITERM, 'The power-user pick for years.'))
REV0, REVGAP = 3.6, 1.7


def s_quiz(d, t):
    chip(d, L, 330, 'QUICK GAME', WARP, 1, solid=True, f=M(28, 800))
    T(d, (L, 396), 'WHICH ONE AM I?', fit(D, 'WHICH ONE AM I?', R - L, 130), INKC, 1)
    sub = 'Pause and guess. Answers + why:'
    T(d, (L, 566), sub, fit(SB, sub, R - L, 38), GREY, 1)
    y = 626
    for i, (clue, ans, col, why) in enumerate(CLUES):
        a = prog(t, 0.3 + i * 0.7, 0.45); yy = y + i * 192 + (1 - a) * 16
        if a <= 0: continue
        rev = prog(t, REV0 + i * REVGAP, 0.4)
        fill = tuple(int(f + (g - f) * rev) for f, g in zip(WHITE, SOFT[col]))
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 178), 24, fill=C(fill, a * 0.94),
                            outline=C(col, rev) if rev > 0 else None, width=5)
        badge(d, L + 4, yy + 18, str(i + 1), GREY if rev < 0.5 else col, 56, a)
        lines = wrap(clue, SB(34), R - L - 90)
        for k, ln in enumerate(lines[:2]):
            T(d, (L + 78, yy + 16 + k * 44), ln, SB(34), INKC, a)
        if rev > 0:
            w = pill(d, L + 6, yy + 114, ans, col, rev, M(26, 800))
            T(d, (L + 6 + w + 18, yy + 140), why, fit(SR, why, R - L - w - 30, 30), INKC, rev, 'lm')
        else:
            T(d, (L + 10, yy + 140), '?', SB(44), GREY, a * (0.5 + 0.5 * math.sin(t * 6)), 'lm')


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', GHOST, 1, solid=int(t * 2) % 2 == 0, f=M(30, 800))
    T(d, (L, 396), 'WHICH ONE FOR YOU?', fit(D, 'WHICH ONE FOR YOU?', R - L, 104), INKC, 1)
    rows = (('Just starting out', 'TERMINAL', TERM), ('Love tweaking settings', 'iTERM2', ITERM),
            ('Want fast + simple', 'GHOSTTY', GHOST), ('Want AI help', 'WARP', WARP))
    y = 540
    for i, (k, v, col) in enumerate(rows):
        a = prog(t, 0.2 + i * 0.5, 0.35)
        T(d, (L, y + 30), k, fit(SB, k, 440, 40), INKC, a, 'lm')
        T(d, (L + 480, y + 30), '->', M(34, 800), GREY, a, 'lm')
        pill(d, R, y + 4, v, col, a, M(30, 800), 'r', 56)
        y += 96
    a = prog(t, 2.6, 0.35)
    T(d, (MID, 1010), 'WHICH ONE DO YOU USE?', fit(D, 'WHICH ONE DO YOU USE?', R - L, 96), INKC, a, 'mm')
    opts = (('TERMINAL', TERM), ('iTERM2', ITERM), ('GHOSTTY', GHOST), ('WARP', WARP), ('OTHER', INKC))
    f = M(24, 800)
    ws = [tw(o, f) + 36 for o, _ in opts]
    x = MID - (sum(ws) + 14 * 4) / 2
    for i, (o, col) in enumerate(opts):
        pill(d, x, 1100, o, col, prog(t, 3.0 + i * 0.2, 0.25), f)
        x += ws[i] + 14
    tagline(d, 1210, 'Tell me in the comments', prog(t, 4.0, 0.3), GREY, 42)
    tagline(d, 1272, 'All 4 run the same commands. Pick the window you like.', prog(t, 4.4, 0.3), GHOST, 30)


# speed 0.8: scene time runs 0.8x real time, so each DUR ~ (last cue + 0.5) / 0.8 + ~3 s reading
DUR = [7.5, 11.0, 11.5, 10.5, 13.5, 9.5]
SCENES = [s_hook, s_what, s_meet, s_why, s_quiz, s_cheat]
