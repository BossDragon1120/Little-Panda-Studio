"""AI Concepts video: ALWAYS-ON AGENTS, the group that Meta's Muse, xAI's Grok Bot, OpenAI's dots,
Claude Duet and OpenClaw belong to, and what defines it (draft, 2026-12-10).

Fun device: mystery + quiz. The hook lines up the gang ("What do you call this gang?") with three
guesses: A) super chatbots, B) always-on agents, C) robot interns. Scene 2 reveals B and shows the core
idea on a night clock (chatbot sleeps, agent works). Scene 3 is the 5-point test, scene 4 a quick
"which one is the agent?" quiz, scene 5 meets the gang, scene 6 a screenshot-this card + comment ask.

Look: house frosted panel over the cafe bar photo with a CLOSED laptop on the table (the whole point:
laptop shut, agent still working). "Always-on" green + warm copper from the bottles. Pacing: full first
frame, hard cuts, headers on screen at the cut (start_in), ~9-11 s per scene with reading time.

Sources (fact check in script-and-caption.md):
  - Name: xAI "Introducing Grok Bot" ("a team of always-on agents", "AI teammates"); OpenAI dots
    coverage ("always-on AI agents with their own cloud computers", SiliconANGLE 2026-09-29);
    LangChain "Building Persistent Agents" (same group = "persistent agents": goal-oriented, always-on,
    improves over time, multiplayer).
  - Traits: llmpricing.dev "Always-on AI agents explained": own cloud computer, persistent memory,
    connections to your apps, ongoing or scheduled work, human approval before hard-to-undo steps.
  - Dates: Grok Bot beta 2026-08-11 (xAI); Muse 2026-09-08 (Meta; free tier); dots 2026-09-29;
    Claude Duet research preview 2026-10-21 (9to5Mac); OpenClaw: free, open source, run it yourself.
Render:
  BG=assets/photos/cafe-bar-laptop.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

ON, COP, INKC, GREY = (14, 138, 92), (176, 88, 28), (20, 28, 46), (96, 104, 120)
SOFT_ON, SOFT_C, SOFT_G = (222, 244, 234), (250, 234, 218), (232, 235, 240)
DARK = (24, 32, 50)
L, R = X0, X1
MID = (L + R) / 2

META = {'series': 'AI CONCEPTS', 'course_tag': 'ALWAYS-ON AGENTS', 'output': 'always-on-agents.mp4',
        'start_in': 0.3}


def SB(s): return S(s, 800)


# ---------- pieces ----------
def live_dot(d, x, y, t, r=11, a=1, col=ON):
    """A pulsing green 'on' light."""
    if a <= 0: return
    p = 0.5 + 0.5 * math.sin(t * 5)
    rr = r + 7 * p
    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=C(col, a * 0.25 * (1 - p) + 0.05))
    d.ellipse((x - r, y - r, x + r, y + r), fill=C(col, a))


def name_card(d, x, y, w, h, name, maker, t, a=1, col=INKC):
    if a <= 0: return
    d.rounded_rectangle((x, y, x + w, y + h), 22, fill=C(WHITE, a * 0.94), outline=C((210, 216, 226), a), width=3)
    T(d, (x + 26, y + 10), name, fit(D, name, w - 80, 54), col, a)
    T(d, (x + 26, y + 92), maker, M(26, 700), GREY, a)
    live_dot(d, x + w - 34, y + 36, t + x * 0.01, 10, a)


def badge(d, x, y, text, col, size=70, a=1):
    if a <= 0: return
    d.ellipse((x, y, x + size, y + size), fill=C(col, a)); T(d, (x + size / 2, y + size / 2 + 2), text, D(int(size * 0.62)), WHITE, a, 'mm')


def moon(d, cx, cy, r, a=1):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C((250, 214, 120), a))
    d.ellipse((cx - r + r * 0.55, cy - r - r * 0.15, cx + r + r * 0.55, cy + r - r * 0.15), fill=C(SOFT_G, a))


# ---------- scenes ----------
GANG = (('MUSE', 'Meta'), ('GROK BOT', 'xAI'), ('DOTS', 'OpenAI'),
        ('CLAUDE DUET', 'Anthropic'), ('OPENCLAW', 'open source'), ('+ MORE', 'every big AI lab'))


def s_hook(d, t):
    T(d, (L, 332), 'WHAT DO YOU CALL', fit(D, 'WHAT DO YOU CALL', R - L, 120), INKC, 1)
    T(d, (L, 478), 'THIS GANG?', fit(D, 'THIS GANG?', R - L, 150), ON, 1)
    # lineup: 2 columns x 3 rows, all on screen at frame 1, lights already blinking
    cw, ch, gx, gy = (R - L - 24) // 2, 136, 24, 16
    for i, (n, m) in enumerate(GANG):
        x = L + (i % 2) * (cw + gx); y = 670 + (i // 2) * (ch + gy)
        bob = 4 * math.sin(t * 3 + i)
        name_card(d, x, y + bob, cw, ch, n, m, t, 1, INKC if i < 5 else GREY)
    # three guesses
    y = 1136
    T(d, (L, y), 'Your guess?', SB(40), INKC, 1)
    opts = (('A', 'Super chatbots'), ('B', 'Always-on agents'), ('C', 'Robot interns'))
    for i, (k, txt) in enumerate(opts):
        a = 1 if i == 0 else prog(t, i * 0.3, 0.3)
        x = L + 290; yy = y - 6 + i * 66 + (1 - a) * 14
        badge(d, x, yy, k, COP, 56, a)
        T(d, (x + 72, yy + 28), txt, SB(38), INKC, a, 'lm')
    T(d, (MID, 1352), 'Hint: they work while you sleep. Answer next.', fit(lambda z: S(z, 700), 'Hint: they work while you sleep. Answer next.', R - L, 36), GREY, prog(t, 1.4, 0.3), 'mm')


def s_name(d, t):
    T(d, (L, 338), 'THE ANSWER: B', M(36, 800), COP, 1)
    a = prog(t, 0.0, 0.3); sc = 1 + 0.15 * (1 - a)
    T(d, (L, 384), 'ALWAYS-ON', fit(D, 'ALWAYS-ON', (R - L) * sc, int(160 * sc)), ON, a)
    T(d, (L, 560), 'AGENTS', fit(D, 'AGENTS', (R - L) * sc, int(160 * sc)), INKC, a)
    live_dot(d, R - 40, 470, t, 22, a)
    yy = 760
    for ln in wrap('AI that keeps working after you close the app.', SB(46), R - L):
        T(d, (L, yy), ln, SB(46), INKC, 1); yy += 58
    # night clock: 11 PM -> 7 AM while the two lanes play out
    y0 = yy + 30
    k = clamp((t - 0.9) / 5.0); hour = 23 + 8 * k
    hh = int(hour) % 24; lbl = f'{(hh % 12) or 12} {"PM" if 12 <= hh < 24 else "AM"}'
    d.rounded_rectangle((L - 10, y0, R + 10, y0 + 70), 20, fill=C(DARK, 1))
    moon(d, L + 40, y0 + 35, 20)
    T(d, (L + 80, y0 + 36), 'YOU CLOSE THE LAPTOP. NIGHT:', M(26, 800), (225, 230, 240), 1, 'lm')
    T(d, (R - 14, y0 + 36), lbl, D(46), (250, 214, 120), 1, 'rm')
    # lane 1: chatbot sleeps
    ly = y0 + 96
    d.rounded_rectangle((L - 10, ly, R + 10, ly + 96), 20, fill=C(SOFT_G, 1))
    T(d, (L + 14, ly + 30), 'CHATBOT', M(30, 800), GREY, 1, 'lm')
    T(d, (L + 14, ly + 70), 'waits for you', S(28, 600), GREY, 1, 'lm')
    for i in range(3):   # drifting z's
        ph = (t * 0.8 + i / 3) % 1
        T(d, (L + 330 + i * 40, ly + 64 - ph * 40), 'z', D(34 + i * 8), GREY, 0.8 * (1 - ph))
    # lane 2: agent works, tasks tick in
    ly2 = ly + 112
    d.rounded_rectangle((L - 10, ly2, R + 10, ly2 + 180), 20, fill=C(SOFT_ON, 1))
    T(d, (L + 14, ly2 + 30), 'ALWAYS-ON AGENT', M(30, 800), ON, 1, 'lm')
    live_dot(d, L + 330, ly2 + 30, t, 9)
    tasks = ('Sorted the inbox', 'Booked Friday dinner', 'Flight price dropped: texted you')
    for i, tx in enumerate(tasks):
        a2 = prog(t, 1.6 + i * 1.3, 0.35)
        yy2 = ly2 + 78 + i * 34 if False else ly2 + 66 + i * 36
        check(d, L + 16, yy2 + 16, ON, a2, 0.7)
        T(d, (L + 54, yy2 + 16), tx, S(30, 700), INKC, a2, 'lm')
    a3 = prog(t, 6.0, 0.35)
    alt = 'Also called: persistent agents, proactive agents, AI teammates.'
    T(d, (MID, 1360), alt, fit(lambda z: S(z, 700), alt, R - L, 32), GREY, a3, 'mm')


TEST = (('ITS OWN COMPUTER', 'Runs in the cloud, even with your laptop off'),
        ('MEMORY', 'Remembers you and your preferences'),
        ('YOUR APPS', 'Email, calendar, chat apps, a web browser'),
        ('A SCHEDULE', 'Wakes on a timer or an event, like a new email'),
        ('ASKS FIRST', 'Checks with you before it buys, sends or deletes'))


def s_test(d, t):
    T(d, (L, 332), 'THE 5-POINT TEST', fit(D, 'THE 5-POINT TEST', R - L, 130), ON, 1)
    T(d, (L, 498), 'It\'s an always-on agent if it has all 5:', fit(SB, 'It\'s an always-on agent if it has all 5:', R - L, 44), INKC, 1)
    y = 590
    for i, (big, small) in enumerate(TEST):
        a = prog(t, 0.3 + i * 0.9, 0.35); yy = y + i * 150 + (1 - a) * 18
        if a <= 0: continue
        d.rounded_rectangle((L - 14, yy - 10, R + 14, yy + 128), 22, fill=C(WHITE, a * 0.9))
        badge(d, L + 4, yy + 14, str(i + 1), ON, 76, a)
        T(d, (L + 104, yy + 6), big, fit(D, big, R - L - 190, 56), INKC, a)
        T(d, (L + 104, yy + 80), small, fit(lambda z: S(z, 600), small, R - L - 120, 32), GREY, a)
        ca = prog(t, 0.6 + i * 0.9, 0.3)
        check(d, R - 70, yy + 40, ON, ca, 1.4)


def s_quiz(d, t):
    chip(d, L, 336, 'QUICK QUIZ', COP, 1, solid=True, f=M(30, 800))
    q1 = 'WHICH ONE IS THE'
    T(d, (L, 404), q1, fit(D, q1, R - L, 104), INKC, 1)
    T(d, (L, 520), 'ALWAYS-ON AGENT?', fit(D, 'ALWAYS-ON AGENT?', R - L, 104), ON, 1)
    rev = prog(t, 4.2, 0.4)   # reveal after a few seconds to guess
    cards = (('A', 'You ask for a pasta recipe.', 'It answers. Then it waits.', False),
             ('B', 'It watches flight prices all week', 'and texts you when they drop.', True))
    y = 690
    for i, (k, l1, l2, right) in enumerate(cards):
        a = prog(t, 0.2 + i * 0.5, 0.3); yy = y + i * 230
        fill = SOFT_C
        if rev > 0: fill = tuple(int(f + (g - f) * rev) for f, g in zip(SOFT_C, SOFT_ON if right else SOFT_G))
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 200), 26, fill=C(fill, a),
                            outline=C(ON, rev) if right else None, width=6)
        badge(d, L + 10, yy + 22, k, ON if (right and rev > 0.5) else (GREY if rev > 0.5 else COP), 76, a)
        T(d, (L + 112, yy + 40), l1, fit(SB, l1, R - L - 130, 40), INKC, a)
        T(d, (L + 112, yy + 100), l2, fit(SB, l2, R - L - 130, 40), INKC, a)
        if rev > 0:
            tag = 'ALWAYS-ON: it works without being asked' if right else 'CHATBOT: it waits for you'
            T(d, (L + 112, yy + 160), tag, fit(lambda z: M(z, 800), tag, R - L - 130, 26), ON if right else GREY, rev)
    T(d, (MID, 1210), 'Pause and guess...', S(38, 700), GREY, prog(t, 1.2, 0.3) * (1 - rev), 'mm')
    a4 = prog(t, 4.8, 0.35)
    T(d, (MID, 1215), 'ANSWER: B', D(84), ON, a4, 'mm')
    T(d, (MID, 1318), 'It keeps going while you live your life.', fit(lambda z: S(z, 700), 'It keeps going while you live your life.', R - L, 36), GREY, prog(t, 5.2, 0.3), 'mm')


ROSTER = (('GROK BOT', 'xAI', 'AUG 2026', 'A team of bots that hand work to each other'),
          ('MUSE', 'Meta', 'SEP 2026', 'Everyday errands; has a free tier'),
          ('DOTS', 'OpenAI', 'SEP 2026', 'Lives inside ChatGPT'),
          ('CLAUDE DUET', 'Anthropic', 'OCT 2026', 'A work partner; early preview'),
          ('OPENCLAW', 'Open source', 'EARLY 2026', 'Free; you run it on your own machine'))


def s_gang(d, t):
    T(d, (L, 332), 'MEET THE GANG', fit(D, 'MEET THE GANG', R - L, 130), INKC, 1)
    T(d, (L, 498), '5 always-on agents you\'ll hear about:', fit(SB, '5 always-on agents you\'ll hear about:', R - L, 44), INKC, 1)
    y = 584
    for i, (n, mk, when, what) in enumerate(ROSTER):
        a = prog(t, 0.3 + i * 0.9, 0.35); yy = y + i * 150 + (1 - a) * 18
        if a <= 0: continue
        d.rounded_rectangle((L - 14, yy - 8, R + 14, yy + 130), 22, fill=C(WHITE, a * 0.9))
        badge(d, L + 4, yy + 14, str(i + 1), COP if i == 4 else ON, 70, a)
        T(d, (L + 96, yy + 2), n, fit(D, n, 330, 56), INKC, a)
        nx = L + 96 + tw(n, fit(D, n, 330, 56)) + 18
        T(d, (nx, yy + 44), f'{mk} · {when}', M(26, 700), COP, a, 'lm')
        T(d, (L + 96, yy + 82), what, fit(lambda z: S(z, 600), what, R - L - 110, 32), GREY, a)
        live_dot(d, R - 26, yy + 34, t + i, 9, a)


SHORT = ('runs with your laptop off', 'knows you', 'email, calendar, browser', 'a timer or an event', 'before it buys or sends')


def s_cheat(d, t):
    chip(d, L, 336, 'SCREENSHOT THIS', COP, 1, solid=int(t * 2) % 2 == 0, f=M(32, 800))
    T(d, (L, 404), 'ALWAYS-ON AGENT', fit(D, 'ALWAYS-ON AGENT', R - L, 150), ON, 1)
    T(d, (L, 580), '= a chatbot that keeps working, plus:', fit(SB, '= a chatbot that keeps working, plus:', R - L, 42), INKC, 1)
    y = 650
    for i, (big, small) in enumerate(TEST):
        a = prog(t, 0.1 + i * 0.15, 0.25)
        badge(d, L, y, str(i + 1), ON, 56, a)
        T(d, (L + 76, y + 28), big, M(30, 800), ON, a, 'lm')
        sm = SHORT[i]
        T(d, (L + 400, y + 30), sm, fit(lambda z: S(z, 700), sm, R - L - 400, 32), GREY, a, 'lm')
        y += 70
    a = prog(t, 1.2, 0.3)
    T(d, (MID, 1110), 'WHAT CHORE WOULD YOU', fit(D, 'WHAT CHORE WOULD YOU', R - L, 88), INKC, a, 'mm')
    T(d, (MID, 1214), 'HAND YOURS FIRST?', fit(D, 'HAND YOURS FIRST?', R - L, 88), COP, a, 'mm')
    T(d, (MID, 1318), 'Tell me in the comments', SB(42), GREY, prog(t, 1.5, 0.3), 'mm')


# calm pace: ~3-4 s to read after each scene's last animation
DUR = [6.5, 10.5, 9.5, 10.0, 9.5, 8.5]
SCENES = [s_hook, s_name, s_test, s_quiz, s_gang, s_cheat]
