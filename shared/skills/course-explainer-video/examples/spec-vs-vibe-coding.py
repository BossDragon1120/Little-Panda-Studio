"""AI Concepts video: VIBE CODING vs. SPEC-DRIVEN development (draft, 2026-12-11).

Fun device: "the ivy problem". Dana's ivy forest photo is the running metaphor: vibe code grows fast like ivy
and soon covers everything, so nobody can see what's underneath. A spec is the trellis: it still grows fast,
but where you planned. Hook quiz: "Which one was Collins Dictionary's Word of the Year 2025?" (answer in
scene 2: A, vibe coding). Scene 5 is a 4-job "vibe or spec?" quiz with a one-line why, scene 6 a screenshot
card + "team vibe or team spec?" comment ask.

Look: house frosted panel over Dana's ivy forest photo (assets/photos/ivy-forest.jpg, vertical).
Green = vibe (ivy), blueprint blue = spec, red = risk.

Sources (fact check in the episode / script-and-caption.md):
  - Karpathy's post (2025-02-02) coined "vibe coding": "fully give in to the vibes, embrace exponentials,
    and forget that the code even exists."
  - Collins Dictionary Word of the Year 2025 = "vibe coding" (announced 2025-11-06).
  - GitHub Spec Kit (open source, 2025-09-02): spec -> plan -> tasks -> implement.
  - Amazon Kiro (preview 2025-07-14): spec-driven agentic IDE (requirements, design, tasks).
  - Veracode 2025 GenAI Code Security Report (2025-07-30): in 45% of test cases (80 tasks, 100+ LLMs)
    the AI-written code had an OWASP Top 10 security flaw.
Render:
  BG=assets/photos/ivy-forest.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

VIBE, SPEC, BAD, INKC, GREY = (22, 135, 74), (37, 99, 235), (214, 60, 60), (20, 28, 46), (96, 104, 120)
SOFT_V, SOFT_S, SOFT_R = (222, 243, 229), (224, 234, 252), (252, 226, 226)
L, R = X0, X1
MID = (L + R) / 2

META = {'series': 'AI CONCEPTS', 'course_tag': 'VIBE vs. SPEC', 'output': 'spec-vs-vibe-coding.mp4',
        'start_in': 0.3, 'speed': 0.8}   # Dana likes slower builds (2026-12-11)


def SB(s): return S(s, 800)
def SR(s): return S(s, 600)


# ---------- pieces ----------
def badge(d, x, y, text, col, size=70, a=1):
    if a <= 0: return
    d.ellipse((x, y, x + size, y + size), fill=C(col, a))
    T(d, (x + size / 2, y + size / 2 + 2), text, D(int(size * 0.62)), WHITE, a, 'mm')


def pill(d, x, y, text, col, a=1, f=None, anchor='l'):
    if a <= 0: return 0
    f = f or M(26, 800)
    w = tw(text, f) + 36
    x0 = x if anchor == 'l' else (x - w if anchor == 'r' else x - w / 2)
    d.rounded_rectangle((x0, y, x0 + w, y + 50), 25, fill=C(col, a))
    T(d, (x0 + w / 2, y + 26), text, f, WHITE, a, 'mm')
    return w


def tagline(d, y, text, a, col=GREY, size=34):
    T(d, (MID, y), text, fit(SR, text, R - L, size), col, a, 'mm')


def leaf(d, x, y, s, ang, col, a):
    """An ivy-ish leaf: a pointed oval rotated by ang."""
    if a <= 0 or s <= 1: return
    pts = []
    for k in range(16):
        u = k / 16 * 2 * math.pi
        px, py = s * math.cos(u), 0.62 * s * math.sin(u) * (1 - 0.35 * math.cos(u))
        pts.append((x + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang)))
    d.polygon(pts, fill=C(col, a))


def vine(d, x0, y0, x1, y1, k, col, a, wig=26, ph=0.0, leaves=True):
    """A wiggly vine from (x0,y0) toward (x1,y1), grown to fraction k, with leaves."""
    if a <= 0 or k <= 0: return
    pts = []
    n = 40
    for i in range(int(n * k) + 1):
        u = i / n
        x = x0 + (x1 - x0) * u + wig * math.sin(u * 9 + ph)
        y = y0 + (y1 - y0) * u + wig * 0.5 * math.cos(u * 7 + ph)
        pts.append((x, y))
    if len(pts) > 1: d.line(pts, fill=C((70, 90, 50), a), width=5, joint='curve')
    if leaves:
        for i, (x, y) in enumerate(pts):
            if i % 3 == 1:
                leaf(d, x, y, 22 + 6 * math.sin(i), ph + i * 1.3, col, a)


def blueprint(d, x, y, w, h, a, k=1.0):
    """A small blueprint card: grid + a neat house outline drawn to fraction k."""
    if a <= 0: return
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=C(SPEC, a))
    for gx in range(int(x) + 20, int(x + w), 24): d.line((gx, y + 6, gx, y + h - 6), fill=C((120, 160, 245), a * 0.5), width=1)
    for gy in range(int(y) + 20, int(y + h), 24): d.line((x + 6, gy, x + w - 6, gy), fill=C((120, 160, 245), a * 0.5), width=1)
    cx, bw = x + w / 2, w * 0.5
    segs = [((cx - bw / 2, y + h * 0.48), (cx - bw / 2, y + h * 0.85)), ((cx - bw / 2, y + h * 0.85), (cx + bw / 2, y + h * 0.85)),
            ((cx + bw / 2, y + h * 0.85), (cx + bw / 2, y + h * 0.48)), ((cx - bw / 2 - 14, y + h * 0.5), (cx, y + h * 0.2)),
            ((cx, y + h * 0.2), (cx + bw / 2 + 14, y + h * 0.5))]
    for i, (p, q) in enumerate(segs):
        f = clamp(k * len(segs) - i)
        if f > 0: d.line((p, (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)), fill=C(WHITE, a), width=6)


# ---------- scenes ----------
def s_hook(d, t):
    T(d, (L, 330), 'VIBE CODING', fit(D, 'VIBE CODING', R - L, 150), VIBE, 1)
    T(d, (L, 500), 'vs. SPEC-DRIVEN', fit(D, 'vs. SPEC-DRIVEN', R - L, 132), SPEC, 1)
    T(d, (L, 668), 'Two ways to build an app with AI.', fit(SB, 'Two ways to build an app with AI.', R - L, 44), INKC, 1)
    # left: ivy vine growing wild, right: a neat blueprint
    d.rounded_rectangle((L - 14, 740, MID - 14, 960), 22, fill=C(SOFT_V, 0.95))
    vine(d, L + 20, 760, MID - 40, 940, prog(t, 0.0, 2.4) * 0.6 + 0.4, VIBE, 1, 30, t * 0.8)
    T(d, ((L + MID) / 2 - 7, 990), 'JUST CHAT', M(28, 800), VIBE, 1, 'mm')
    blueprint(d, MID + 14, 740, R + 14 - MID - 14, 220, 1, 0.3 + 0.7 * prog(t, 0.0, 2.0))
    T(d, ((MID + R) / 2 + 7, 990), 'PLAN FIRST', M(28, 800), SPEC, 1, 'mm')
    y = 1070
    for i, line in enumerate(("Quick guess: which one was", "a dictionary's Word of the Year?")):
        T(d, (L, y + i * 50), line, fit(SB, line, R - L, 42), INKC, 1)
    opts = (('A', 'Vibe coding', VIBE), ('B', 'Spec-driven', SPEC))
    for i, (k, txt, col) in enumerate(opts):
        a = 1 if i == 0 else prog(t, 0.35, 0.3)
        x = L + i * (R - L) / 2
        badge(d, x, 1196, k, col, 60, a)
        T(d, (x + 76, 1226), txt, SB(40), INKC, a, 'lm')
    tagline(d, 1330, 'Lock in your guess. Answer coming up.', prog(t, 1.4, 0.3))


CHAT = (('you', 'Make me a to-do app.'), ('ai', 'Done!'), ('you', 'Add dark mode.'), ('ai', 'Done!'),
        ('you', "It's broken. Fix it."), ('ai', 'Done!'))


def s_vibe(d, t):
    badge(d, L, 336, '1', VIBE, 76)
    T(d, (L + 96, 330), 'VIBE CODING', fit(D, 'VIBE CODING', R - L - 260, 100), VIBE, 1)
    T(d, (R, 360), '1 of 2', M(28, 800), GREY, 1, 'ra')
    T(d, (L, 460), "Just chat. Don't read the code.", fit(SB, "Just chat. Don't read the code.", R - L, 50), INKC, 1)
    y = 540
    for i, (who, msg) in enumerate(CHAT):
        a = prog(t, 0.2 + i * 0.75, 0.35)
        if a <= 0: continue
        f = SB(32)
        w = tw(msg, f) + 48
        yy = y + i * 70 + (1 - a) * 10
        if who == 'you':
            d.rounded_rectangle((R + 14 - w, yy, R + 14, yy + 58), 26, fill=C(VIBE, a))
            T(d, (R + 14 - w / 2, yy + 29), msg, f, WHITE, a, 'mm')
        else:
            d.rounded_rectangle((L - 14, yy, L - 14 + w + 60, yy + 58), 26, fill=C(WHITE, a))
            T(d, (L - 14 + 24, yy + 29), 'AI', M(26, 800), GREY, a, 'lm')
            T(d, (L - 14 + 70, yy + 29), msg, f, INKC, a, 'lm')
    a = prog(t, 5.0, 0.45)
    if a > 0:
        d.rounded_rectangle((L - 14, 976, R + 14, 1128), 22, fill=C(SOFT_V, a * 0.96))
        T(d, (L + 6, 990), 'Andrej Karpathy, AI researcher, Feb 2025:', fit(lambda z: M(z, 700), 'Andrej Karpathy, AI researcher, Feb 2025:', R - L - 20, 26), GREY, a)
        T(d, (L + 6, 1034), '"...forget that the code', fit(SB, '"...forget that the code', R - L - 20, 40), INKC, a)
        T(d, (L + 6, 1080), 'even exists."', fit(SB, 'even exists."', R - L - 20, 40), INKC, a)
    rev = prog(t, 6.8, 0.5)
    sc = 1 + 0.15 * (1 - rev)
    T(d, (MID, 1212), 'ANSWER: A. VIBE CODING!', fit(D, 'ANSWER: A. VIBE CODING!', (R - L) * sc, int(72 * sc)), VIBE, rev, 'mm')
    tagline(d, 1290, 'Collins Dictionary Word of the Year 2025.', prog(t, 7.3, 0.4), INKC, 34)


STEPS = (('SPEC', 'What + why', '"Users can add, check off and delete tasks."'),
         ('PLAN', 'How', 'Which tools, which screens, where data lives.'),
         ('TASKS', 'Small steps', 'A checklist the AI works through.'),
         ('BUILD', 'AI codes it', 'Each step is checked against the spec.'))


def s_spec(d, t):
    badge(d, L, 336, '2', SPEC, 76)
    T(d, (L + 96, 330), 'SPEC-DRIVEN', fit(D, 'SPEC-DRIVEN', R - L - 260, 100), SPEC, 1)
    T(d, (R, 360), '2 of 2', M(28, 800), GREY, 1, 'ra')
    T(d, (L, 460), 'Write the plan first. Then AI builds it.', fit(SB, 'Write the plan first. Then AI builds it.', R - L, 48), INKC, 1)
    y = 540
    for i, (big, short, line) in enumerate(STEPS):
        a = prog(t, 0.3 + i * 1.1, 0.45); yy = y + i * 150 + (1 - a) * 14
        if a <= 0: continue
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 124), 22, fill=C(WHITE, a * 0.93))
        d.rounded_rectangle((L - 14, yy, L + 190, yy + 124), 22, fill=C(SPEC, a))
        T(d, (L + 88, yy + 46), big, fit(D, big, 180, 54), WHITE, a, 'mm')
        T(d, (L + 88, yy + 96), f'step {i + 1}', M(22, 700), (210, 222, 250), a, 'mm')
        T(d, (L + 214, yy + 16), short, SB(38), SPEC, a)
        T(d, (L + 214, yy + 70), line, fit(SR, line, R - L - 224, 30), INKC, a)
        if i < len(STEPS) - 1 and prog(t, 0.3 + (i + 1) * 1.1, 0.3) > 0:
            arrow(d, L + 88, yy + 126, L + 88, yy + 148, SPEC, a, 4, 10)
    a = prog(t, 5.2, 0.45)
    T(d, (MID, 1170), 'e.g. GitHub Spec Kit, Amazon Kiro', fit(lambda z: M(z, 800), 'e.g. GitHub Spec Kit, Amazon Kiro', R - L, 30), GREY, a, 'mm')
    rev = prog(t, 6.0, 0.5)
    T(d, (MID, 1262), 'THE SPEC IS THE BOSS.', fit(D, 'THE SPEC IS THE BOSS.', R - L, 76), SPEC, rev, 'mm')


def s_ivy(d, t):
    T(d, (L, 330), 'THE IVY PROBLEM', fit(D, 'THE IVY PROBLEM', R - L, 130), VIBE, 1)
    T(d, (L, 488), 'Vibe code grows fast. Like ivy.', fit(SB, 'Vibe code grows fast. Like ivy.', R - L, 50), INKC, 1)
    # a tree trunk getting covered by ivy
    tx0, tx1, ty0, ty1 = L + 40, L + 200, 570, 1000
    d.rounded_rectangle((tx0, ty0, tx1, ty1), 20, fill=C((112, 84, 60), 1))
    for k in range(5): d.line((tx0 + 24 + k * 28, ty0 + 10, tx0 + 20 + k * 28, ty1 - 10), fill=C((90, 66, 46), 1), width=4)
    g = prog(t, 0.2, 4.2)
    for j in range(4):
        vine(d, tx0 + 20 + j * 40, ty1 - 10, tx0 + 10 + ((j * 53) % 140), ty0 + 10, g, VIBE, 1, 22, j * 1.7)
    if g > 0.75:
        for j in range(26):
            u = (j * 0.37) % 1
            leaf(d, tx0 + 10 + (j * 47) % 150, ty1 - 20 - u * (ty1 - ty0 - 30), 26, j * 0.9, (16, 110, 60), (g - 0.75) * 4)
    # timeline on the right
    rows = ((0.4, 'WEEK 1', '"Wow, it works!"', VIBE), (2.0, 'MONTH 3', '"What\'s under all this?"', BAD))
    for i, (s, when, say, col) in enumerate(rows):
        a = prog(t, s, 0.45); yy = 600 + i * 200 + (1 - a) * 12
        if a <= 0: continue
        pill(d, tx1 + 50, yy, when, col, a, M(26, 800))
        T(d, (tx1 + 50, yy + 70), say, fit(SB, say, R - tx1 - 50, 38), INKC, a)
    a = prog(t, 4.6, 0.45)
    if a > 0:
        d.rounded_rectangle((L - 14, 1030, R + 14, 1190), 22, fill=C(SOFT_R, a * 0.96))
        T(d, (L + 6, 1110), '45%', D(96), BAD, a, 'lm')
        T(d, (L + 250, 1062), 'of tests, the AI-written code had a', fit(SB, 'of tests, the AI-written code had a', R - L - 260, 32), INKC, a)
        T(d, (L + 250, 1104), 'security flaw', fit(SB, 'security flaw', R - L - 260, 32), BAD, a)
        T(d, (L + 250, 1148), 'Veracode, 2025', M(22, 700), GREY, a)
    a = prog(t, 6.2, 0.45)
    if a > 0:
        d.rounded_rectangle((L - 14, 1214, R + 14, 1330), 22, fill=C(SOFT_S, a))
        T(d, (MID, 1248), 'A SPEC = THE TRELLIS', D(50), SPEC, a, 'mm')
        tagline(d, 1300, 'It still grows fast, but where you planned.', a, INKC, 30)


JOBS = (('A birthday RSVP page for Saturday', 'VIBE', VIBE, 'Fun, quick, gone next week. Low risk.'),
        ('A checkout page that takes cards', 'SPEC', SPEC, 'Money + security: write the rules down first.'),
        ('Testing if an app idea is any good', 'VIBE', VIBE, 'Build it fast, show people, throw it away.'),
        ('An app a team will run for years', 'SPEC', SPEC, 'The spec tells the next person what it should do.'))
REV0, REVGAP = 3.6, 1.6


def s_quiz(d, t):
    chip(d, L, 336, 'QUICK QUIZ', SPEC, 1, solid=True, f=M(30, 800))
    T(d, (L, 404), 'VIBE OR SPEC?', fit(D, 'VIBE OR SPEC?', R - L, 140), INKC, 1)
    sub = 'Pause and guess each one. Answers + why:'
    T(d, (L, 572), sub, fit(SB, sub, R - L, 38), GREY, 1)
    y = 636
    for i, (job, ans, col, why) in enumerate(JOBS):
        a = prog(t, 0.3 + i * 0.7, 0.45); yy = y + i * 176 + (1 - a) * 16
        if a <= 0: continue
        rev = prog(t, REV0 + i * REVGAP, 0.4)
        fill = tuple(int(f + (g - f) * rev) for f, g in zip(WHITE, SOFT_V if col == VIBE else SOFT_S))
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 156), 24, fill=C(fill, a * 0.94),
                            outline=C(col, rev) if rev > 0 else None, width=5)
        badge(d, L + 6, yy + 44, str(i + 1), GREY if rev < 0.5 else col, 66, a)
        T(d, (L + 96, yy + 18), job, fit(SB, job, R - L - 110 - 140, 38), INKC, a)
        if rev > 0:
            pill(d, R, yy + 16, ans, col, rev, M(24, 800), 'r')
            T(d, (L + 96, yy + 108), why, fit(SR, why, R - L - 110, 32), INKC, rev, 'lm')
        else:
            T(d, (L + 96, yy + 108), '?', SB(40), GREY, a * (0.5 + 0.5 * math.sin(t * 6)), 'lm')


def s_cheat(d, t):
    chip(d, L, 336, 'SCREENSHOT THIS', SPEC, 1, solid=int(t * 2) % 2 == 0, f=M(32, 800))
    rows = (('VIBE', 'Fast + fun. For quick tests.', VIBE), ('SPEC', 'Plan first. For things that last.', SPEC),
            ('PRO', 'Vibe to explore, spec to ship.', INKC))
    y = 410
    for i, (k, v, col) in enumerate(rows):
        a = prog(t, 0.05 + i * 0.25, 0.25)
        T(d, (L, y), k, fit(D, k, 230, 104), col, a)
        T(d, (L + 250, y + 62), v, fit(SB, v, R - L - 250, 42), INKC, a, 'lm')
        y += 140
    a = prog(t, 1.2, 0.3)
    T(d, (MID, 900), 'ARE YOU TEAM VIBE', fit(D, 'ARE YOU TEAM VIBE', R - L, 100), VIBE, a, 'mm')
    T(d, (MID, 1016), 'OR TEAM SPEC?', fit(D, 'OR TEAM SPEC?', R - L, 100), SPEC, a, 'mm')
    opts = (('TEAM VIBE', VIBE), ('TEAM SPEC', SPEC), ('BOTH', INKC))
    f = M(28, 800)
    ws = [tw(o, f) + 36 for o, _ in opts]
    x = MID - (sum(ws) + 24 * 2) / 2
    for i, (o, col) in enumerate(opts):
        pill(d, x, 1100, o, col, prog(t, 1.6 + i * 0.2, 0.25), f)
        x += ws[i] + 24
    tagline(d, 1220, 'Tell me in the comments', prog(t, 2.2, 0.3), GREY, 42)


# speed 0.8: scene time t runs 0.8x real time, so each DUR ~ (last cue + 0.5) / 0.8 + ~3 s reading
DUR = [7.5, 13.0, 11.5, 11.5, 14.0, 8.0]
SCENES = [s_hook, s_vibe, s_spec, s_ivy, s_quiz, s_cheat]
