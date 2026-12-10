"""AI Concepts video: AGENT BOUNDARIES, how to decide where one AI agent's job ends and the next begins
(draft, 2026-12-10).

Fun device: quiz. The hook asks "3 AI agents, 1 job: pick your next vacation city. A) split by STEP
(searcher -> reader -> writer) or B) split by CITY (each agent owns one city)?" Scenes: split by step
(the telephone game: the traveler's notes shrink at every handoff), split by city (3 lanes at once, one
short report back), the 3-question boundary test, toolbox decisions (in/out example + the 3-question tool test), 3 red flags, the answer + the cost catch, and a
screenshot-this cheat sheet with a comment ask.

Look: house frosted panel over a photo, good-boundary teal and bad-boundary coral. Pacing: no lull at
the start (hook fully on screen and moving at frame 1, hard cuts, start_in), calm read otherwise.

Sources (fact check in the episode / script-and-caption.md):
  - OWASP Top 10 for LLM apps, LLM06:2025 Excessive Agency: limit agents to the minimum tools needed,
    minimum functionality (read-only mail extension, not one that can send), human approval for
    high-impact actions; a malicious email can trick an agent into using a send tool.
  - Anthropic (claude.com), "Building multi-agent systems: when and how to use them": start with one
    agent; multi-agent helps for context protection, parallelization, specialization; "typically use
    3-10x more tokens"; split by context, not by type of work ("telephone game"); poor boundaries =
    sequential phases of the same work, tightly coupled components, shared state.
Render:
  BG=assets/photos/<photo>.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

TEAL, CORAL, INKC, GREY = (14, 112, 140), (206, 72, 58), (20, 28, 46), (96, 104, 120)
SOFT_T, SOFT_C = (222, 240, 244), (252, 228, 222)
DARK = (28, 36, 54)
L, R = X0, X1
MID = (L + R) / 2

META = {'series': 'AI CONCEPTS', 'course_tag': 'AGENT BOUNDARIES', 'output': 'agent-boundaries.mp4',
        'start_in': 0.3}


def SB(s): return S(s, 800)


# ---------- pieces ----------
def bot(d, cx, cy, s, col, a=1, label=''):
    """A small round robot head: an 'agent'."""
    if a <= 0: return
    r = 34 * s
    d.line((cx, cy - r, cx, cy - r - 14 * s), fill=C(col, a), width=max(2, int(4 * s)))
    d.ellipse((cx - 6 * s, cy - r - 22 * s, cx + 6 * s, cy - r - 10 * s), fill=C(col, a))
    d.rounded_rectangle((cx - r, cy - r, cx + r, cy + r), int(14 * s), fill=C(col, a))
    for ex in (-12, 12): d.ellipse((cx + ex * s - 6 * s, cy - 8 * s, cx + ex * s + 6 * s, cy + 4 * s), fill=C(WHITE, a))
    d.line((cx - 10 * s, cy + 14 * s, cx + 10 * s, cy + 14 * s), fill=C(WHITE, a), width=max(2, int(3 * s)))
    if label: T(d, (cx, cy + r + 26 * s), label, fit(SB, label, 220 * s, int(30 * s)), col, a, 'mm')


def badge(d, x, y, text, col, size=96):
    d.ellipse((x, y, x + size, y + size), fill=C(col, 1)); T(d, (x + size / 2, y + size / 2 + 2), text, D(int(size * 0.6)), WHITE, 1, 'mm')


def head(d, letter, name, col, point, y=338):
    badge(d, L, y + 14, letter, col)
    T(d, (L + 122, y), name, fit(D, name, R - L - 122, 120), col, 1)
    yy = y + 168
    for ln in wrap(point, SB(46), R - L): T(d, (L, yy), ln, SB(46), INKC, 1); yy += 58
    return yy


def numrow(d, t, s, y, n, big, small, col, w=R - L):
    a = prog(t, s, 0.35); yy = y + (1 - a) * 20
    if a <= 0: return
    d.ellipse((L, yy, L + 70, yy + 70), fill=C(col, a)); T(d, (L + 35, yy + 37), str(n), D(44), WHITE, a, 'mm')
    T(d, (L + 96, yy - 4), big, fit(SB, big, w - 96, 46), INKC, a)
    if small: T(d, (L + 96, yy + 52), small, fit(lambda z: S(z, 600), small, w - 96, 34), GREY, a)


def dark_card(d, t, s, y, kicker, text, kcol=(255, 210, 150), h=None):
    a = prog(t, s, 0.35); yy = y + (1 - a) * 16
    if a <= 0: return
    f = S(40, 700); ls = wrap(text, f, R - L - 50); h = h or 86 + len(ls) * 50
    d.rounded_rectangle((L - 20, yy, R + 20, yy + h), 26, fill=C(DARK, a))
    T(d, (L + 8, yy + 22), kicker, M(28, 800), kcol, a)
    for i, ln in enumerate(ls): T(d, (L + 8, yy + 66 + i * 50), ln, f, WHITE, a)


CITIES = ('LISBON', 'TOKYO', 'MEXICO CITY')
STEPS = ('SEARCH', 'READ', 'WRITE')


# ---------- scenes ----------
def s_hook(d, t):
    f = fit(D, 'AGENT BOUNDARIES', R - L, 200)
    T(d, (L, 330), 'AGENT', f, TEAL, 1); T(d, (L + tw('AGENT ', f), 330), 'BOUNDARIES', f, CORAL, 1)
    q1, q2 = '3 AI agents. 1 job: pick your next', 'vacation city. How do you split it?'
    T(d, (L, 556), q1, fit(SB, q1, R - L, 44), INKC, 1); T(d, (L, 610), q2, fit(SB, q2, R - L, 44), INKC, 1)
    y0, y1 = 690, 1170; cw = (R - L - 30) // 2; ax0, ax1, bx0, bx1 = L, L + cw, R - cw, R
    # A: by step, a relay line with a note passing along
    d.rounded_rectangle((ax0, y0, ax1, y1), 26, fill=SOFT_C)
    d.ellipse((ax0 + 22, y0 + 22, ax0 + 82, y0 + 82), fill=CORAL); T(d, (ax0 + 52, y0 + 54), 'A', D(40), WHITE, 1, 'mm')
    T(d, (ax0 + 98, y0 + 52), 'Split by', SB(38), CORAL, 1, 'lm'); T(d, (ax0 + 98, y0 + 96), 'STEP', SB(38), CORAL, 1, 'lm')
    for k, name in enumerate(STEPS):
        cy = y0 + 170 + k * 100; bot(d, ax0 + 70, cy, 0.8, CORAL)
        T(d, (ax0 + 130, cy), name, M(30, 800), INKC, 1, 'lm')
        if k < 2: arrow(d, ax0 + 70, cy + 40, ax0 + 70, cy + 64, CORAL, 1, w=4, head=10)
    k = (t * 0.7) % 2.0                                    # a note hops down the line
    ny = y0 + 170 + min(k, 2.0) * 100
    d.rounded_rectangle((ax1 - 120, ny - 24, ax1 - 30, ny + 24), 8, fill=(255, 246, 200), outline=(200, 170, 60), width=3)
    T(d, (ax1 - 75, ny), 'note', S(24, 700), (140, 110, 20), 1, 'mm')
    T(d, ((ax0 + ax1) / 2, y0 + 446), 'one hands off to the next', S(28, 600), GREY, 1, 'mm')
    # B: by city, three lanes filling at once
    d.rounded_rectangle((bx0, y0, bx1, y1), 26, fill=SOFT_T)
    d.ellipse((bx0 + 22, y0 + 22, bx0 + 82, y0 + 82), fill=TEAL); T(d, (bx0 + 52, y0 + 54), 'B', D(40), WHITE, 1, 'mm')
    T(d, (bx0 + 98, y0 + 52), 'Split by', SB(38), TEAL, 1, 'lm'); T(d, (bx0 + 98, y0 + 96), 'CITY', SB(38), TEAL, 1, 'lm')
    for k, city in enumerate(CITIES):
        cy = y0 + 170 + k * 100; bot(d, bx0 + 60, cy, 0.8, TEAL)
        T(d, (bx0 + 112, cy - 22), city, M(26, 800), INKC, 1, 'lm')
        bw = bx1 - bx0 - 140; fpart = (t * (0.32 + 0.05 * k)) % 1.0
        d.rounded_rectangle((bx0 + 112, cy + 6, bx0 + 112 + bw, cy + 26), 10, fill=(200, 214, 222))
        d.rounded_rectangle((bx0 + 112, cy + 6, bx0 + 112 + max(20, bw * fpart), cy + 26), 10, fill=TEAL)
    T(d, ((bx0 + bx1) / 2, y0 + 446), 'all at the same time', S(28, 600), GREY, 1, 'mm')
    a = prog(t, 1.6, 0.3); pulse = 1 + 0.04 * math.sin(max(0, t - 1.9) * 7)
    qq = 'WHICH WINS? A OR B?'
    T(d, (MID, 1262), qq, fit(D, qq, (R - L) * pulse, int(92 * pulse)), INKC, a, 'mm')
    T(d, (MID, 1356), 'Guess now. Answer at the end.', S(38, 700), GREY, prog(t, 2.0, 0.3), 'mm')


NOTES = ('Budget $2k. Hates crowds. Vegetarian.', 'Budget $2k. Hates crowds.', 'Budget $2k.')


def s_step(d, t):
    y = head(d, 'A', 'SPLIT BY STEP', CORAL, 'Each agent does one step, then passes a note to the next one.')
    y += 20
    for k, (name, note) in enumerate(zip(STEPS, NOTES)):
        s = 0.3 + k * 1.3; a = prog(t, s, 0.35); yy = y + k * 150
        bot(d, L + 50, yy + 50, 1.0, CORAL, a)
        T(d, (L + 50, yy + 118), name, M(26, 800), CORAL, a, 'mm')
        if a > 0:
            d.rounded_rectangle((L + 130, yy + 10, R, yy + 92), 14, fill=C((255, 246, 200), a), outline=C((200, 170, 60), a), width=3)
            T(d, (L + 154, yy + 51), note, fit(SB, note, R - L - 170, 40), INKC, a, 'lm')
        if k > 0:
            lost = NOTES[k - 1][len(note):].strip()
            T(d, (R, yy + 112), f'lost: {lost}', S(28, 700), CORAL, prog(t, s + 0.4, 0.3), 'rm')
    dark_card(d, t, 4.4, y + 470, 'THE TELEPHONE GAME', 'Every handoff drops details. Final pick: a packed city famous for steak.')


def s_city(d, t):
    y = head(d, 'B', 'SPLIT BY CITY', TEAL, 'Each agent owns one city from start to finish, at the same time.')
    y += 30; lw = R - L - 200
    for k, city in enumerate(CITIES):
        yy = y + k * 130; bot(d, L + 44, yy + 44, 0.9, TEAL)
        T(d, (L + 110, yy + 2), city, M(30, 800), INKC, 1)
        for j, st in enumerate(STEPS):                      # its own search -> read -> write, all lanes together
            on = clamp((t - 0.4 - j * 0.9) / 0.6); sw = lw / 3 - 10; x = L + 110 + j * (sw + 10)
            d.rounded_rectangle((x, yy + 48, x + sw, yy + 92), 12, fill=C(TEAL if on >= 1 else (206, 214, 222), 1))
            T(d, (x + sw / 2, yy + 70), st, M(22, 800), WHITE if on >= 1 else GREY, 1, 'mm')
        a = prog(t, 3.2 + k * 0.2, 0.3)
        if a > 0:
            d.rounded_rectangle((R - 70, yy + 40, R + 10, yy + 100), 10, fill=C((255, 246, 200), a), outline=C((200, 170, 60), a), width=3)
            T(d, (R - 30, yy + 70), '1 pg', S(22, 800), (140, 110, 20), a, 'mm')
    a = prog(t, 4.0, 0.35); by = y + 410
    if a > 0:
        bot(d, MID - 200, by + 50, 1.1, INKC, a)
        T(d, (MID - 130, by + 20), 'BOSS AGENT', M(30, 800), INKC, a)
        T(d, (MID - 130, by + 62), 'reads 3 short reports, picks', fit(SB, 'reads 3 short reports, picks', R - MID + 100, 36), INKC, a)
    dark_card(d, t, 4.8, by + 140, 'WHY IT WORKS', 'Nobody passes notes mid-job. Each agent keeps the whole story, and only a short report crosses the line.')


def s_test(d, t):
    T(d, (L, 338), 'THE BOUNDARY TEST', fit(D, 'THE BOUNDARY TEST', R - L, 140), TEAL, 1)
    T(d, (L, 510), 'Give a part its own agent only if it', SB(44), INKC, 1)
    T(d, (L, 564), 'gets a YES to one of these:', SB(44), INKC, 1)
    rows = ((1, 'OWN MESS?', 'Lots of messy digging, but only a short answer comes back'),
            (2, 'WORKS ALONE?', 'It can finish without checking in with the others'),
            (3, 'OWN TOOLBOX?', 'It needs a very different set of tools or rules'))
    for i, (n, big, small) in enumerate(rows): numrow(d, t, 0.4 + i * 1.0, 660 + i * 150, n, big, small, TEAL)
    dark_card(d, t, 3.6, 1120, 'NO TO ALL 3?', 'Keep it inside one agent.', kcol=(150, 230, 240))


def cross(d, x, y, col, a, s=1.0):
    if a > 0:
        r = 14 * s; w = int(7 * s)
        d.line((x, y - r, x + 2 * r, y + r), fill=C(col, a), width=w); d.line((x, y + r, x + 2 * r, y - r), fill=C(col, a), width=w)


def s_toolbox(d, t):
    T(d, (L, 338), 'TOOLBOX DECISIONS', fit(D, 'TOOLBOX DECISIONS', R - L, 140), TEAL, 1)
    T(d, (L, 506), "What goes in the Tokyo agent's toolbox?", fit(SB, "What goes in the Tokyo agent's toolbox?", R - L, 44), INKC, 1)
    y0 = 586; cw = (R - L - 30) // 2; ax0, ax1, bx0, bx1 = L, L + cw, R - cw, R
    a = prog(t, 0.2, 0.3)
    d.rounded_rectangle((ax0, y0, ax1, y0 + 470), 26, fill=C(SOFT_T, a))
    T(d, (ax0 + 26, y0 + 22), 'IN', D(56), TEAL, a)
    T(d, (ax0 + 100, y0 + 40), 'the job needs it', S(28, 700), GREY, a)
    for i, tool in enumerate(('Web search', 'Read reviews', 'Check weather', 'Compare hotels')):
        a2 = prog(t, 0.5 + i * 0.35, 0.3); yy = y0 + 130 + i * 82
        check(d, ax0 + 26, yy + 6, GOOD, a2, 1.0); T(d, (ax0 + 76, yy + 4), tool, fit(SB, tool, cw - 90, 38), INKC, a2, 'lm')
    a = prog(t, 2.0, 0.3)
    d.rounded_rectangle((bx0, y0, bx1, y0 + 470), 26, fill=C(SOFT_C, a))
    T(d, (bx0 + 26, y0 + 22), 'OUT', D(56), CORAL, a)
    T(d, (bx0 + 130, y0 + 40), 'not its job', S(28, 700), GREY, a)
    for i, (tool, why) in enumerate((('Book the flight', 'spends money'), ('Your credit card', 'spends money'),
                                     ('Email as you', 'speaks for you'), ('Delete files', "can't undo"))):
        a2 = prog(t, 2.3 + i * 0.35, 0.3); yy = y0 + 130 + i * 82
        cross(d, bx0 + 26, yy, CORAL, a2, 1.0)
        T(d, (bx0 + 76, yy - 14), tool, fit(SB, tool, cw - 90, 36), INKC, a2, 'lm')
        T(d, (bx0 + 76, yy + 20), why, S(24, 600), CORAL, a2, 'lm')
    dark_card(d, t, 4.0, 1090, 'WHY SO STRICT?', 'A sneaky web page can trick an agent into using ANY tool it holds (OWASP).')


def s_tooltest(d, t):
    T(d, (L, 338), 'THE TOOL TEST', fit(D, 'THE TOOL TEST', R - L, 140), CORAL, 1)
    T(d, (L, 510), 'Ask 3 questions about every tool:', fit(SB, 'Ask 3 questions about every tool:', R - L, 44), INKC, 1)
    rows = ((1, 'Does THIS job need it?', 'No? Leave it out. Search: yes. Your wallet: no.'),
            (2, 'Is "look only" enough?', 'A grader can read the homework, not edit it.'),
            (3, 'Can it be undone?', 'Spend, send, delete? Own agent + a human OK.'))
    for i, (n, big, small) in enumerate(rows): numrow(d, t, 0.4 + i * 1.0, 610 + i * 150, n, big, small, CORAL)
    dark_card(d, t, 3.6, 1070, 'TOO MANY TOOLS?', 'One agent with 40+ tools kept grabbing the wrong one. Fix: split it into specialists (Anthropic).', kcol=(150, 230, 240))


def s_bad(d, t):
    T(d, (L, 338), 'BAD BOUNDARIES', fit(D, 'BAD BOUNDARIES', R - L, 140), CORAL, 1)
    T(d, (L, 510), '3 red flags you split in the wrong spot:', fit(SB, '3 red flags you split in the wrong spot:', R - L, 44), INKC, 1)
    rows = ((1, 'Steps of the same job', 'Plan it, do it, check it: same job, same notes'),
            (2, 'Constant back-and-forth', 'They have to ask each other questions all day'),
            (3, 'One shared whiteboard', 'Both keep editing the same data'))
    for i, (n, big, small) in enumerate(rows): numrow(d, t, 0.4 + i * 1.0, 610 + i * 150, n, big, small, CORAL)
    dark_card(d, t, 3.6, 1070, 'THE FIX', 'Work that shares the same notes stays in ONE agent.')


def s_answer(d, t):
    T(d, (L, 338), 'THE ANSWER', M(40, 800), GREY, 1)
    a = prog(t, 0.15, 0.3); sc = 1 + 0.25 * (1 - a)
    T(d, (L, 390), 'B: SPLIT BY', fit(D, 'B: SPLIT BY', (R - L) * sc, int(150 * sc)), TEAL, a)
    T(d, (L, 560), 'CITY', fit(D, 'CITY', (R - L) * sc, int(190 * sc)), TEAL, a)
    y = 800
    for i, txt in enumerate(('Each agent keeps the whole story.', 'They work side by side.', 'Only a short report crosses the line.')):
        a2 = prog(t, 0.9 + i * 0.5, 0.3)
        check(d, L, y + 32, GOOD, a2, 1.2); T(d, (L + 62, y + 30), txt, fit(SB, txt, R - L - 62, 46), INKC, a2, 'lm'); y += 96
    dark_card(d, t, 2.8, y + 24, 'THE CATCH', 'More agents use 3 to 10x more AI tokens (Anthropic). Start with ONE agent. Split only when the test says yes.')


def s_cheat(d, t):
    chip(d, L, 338, 'SCREENSHOT THIS', CORAL, 1, solid=int(t * 2) % 2 == 0, f=M(32, 800))
    T(d, (L, 410), 'AGENT BOUNDARIES', fit(D, 'AGENT BOUNDARIES', R - L, 150), TEAL, 1)
    T(d, (L, 570), 'Split by who needs which notes,', fit(SB, 'Split by who needs which notes,', R - L, 44), INKC, 1)
    T(d, (L, 624), 'not by job title. Split only if:', fit(SB, 'not by job title. Split only if:', R - L, 44), INKC, 1)
    y = 704
    for i, (name, line) in enumerate((('OWN MESS', 'short answer back'), ('WORKS ALONE', 'no checking in'), ('OWN TOOLBOX', 'different tools'))):
        a = prog(t, 0.1 + i * 0.15, 0.25)
        d.ellipse((L, y, L + 60, y + 60), fill=C(TEAL, a)); T(d, (L + 30, y + 32), str(i + 1), D(38), WHITE, a, 'mm')
        T(d, (L + 82, y + 30), name, M(34, 800), TEAL, a, 'lm')
        T(d, (L + 380, y + 30), line, fit(lambda z: S(z, 700), line, R - L - 380, 36), INKC, a, 'lm'); y += 76
    tl = 'Tools: only what the job needs. Can\'t undo? Human OK.'
    T(d, (L, 944), tl, fit(SB, tl, R - L, 38), CORAL, prog(t, 0.6, 0.3))
    a = prog(t, 1.2, 0.3)
    T(d, (MID, 1080), 'HOW MANY AGENTS WOULD', fit(D, 'HOW MANY AGENTS WOULD', R - L, 84), INKC, a, 'mm')
    T(d, (MID, 1180), 'YOU USE TO PLAN A WEDDING?', fit(D, 'YOU USE TO PLAN A WEDDING?', R - L, 84), CORAL, a, 'mm')
    T(d, (MID, 1280), 'Comment a number', SB(46), GREY, prog(t, 1.5, 0.3), 'mm')


DUR = [7.5, 10.0, 10.5, 10.0, 10.5, 10.0, 9.5, 10.0, 9.5]
SCENES = [s_hook, s_step, s_city, s_test, s_toolbox, s_tooltest, s_bad, s_answer, s_cheat]
