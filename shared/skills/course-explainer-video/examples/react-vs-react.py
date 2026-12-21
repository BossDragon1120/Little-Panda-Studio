"""AI Concepts training video: React (the website toolkit) vs. ReAct (the AI agent loop) (draft v1, 2026-12-21).

Dana's ask: "Make a video about reACT vs react".
House rules (2026-12-16): no opening quiz, teach through one running story, explain every word on screen, big text (nothing
under ~22 design px), bigger panel (ce.SAFE below), topic name big, animated first frame.

Story: Mia (made up) is a new hire. Her boss asks for "a ReAct agent by Friday", and she signs up for a React course.
  1 hook: React vs. ReAct, one capital letter, the mix-up in a chat, WRONG ONE stamp
  2 React = the website toolkit (like button, Lego-block components, made at Facebook, free since 2013)
  3 ReAct = REason + ACT (letters split apart, think / use a tool / look / repeat, 2022 research paper)
  4 the loop, live: Mia's picnic question, THOUGHT / ACTION / OBSERVATION rows, answer
  5 why both: think only makes things up, act only gets lost, think + act checks
  6 side by side table
  7 the twist: they work together (React = the screen, ReAct = the thinking behind it)
  8 cheat sheet + memory trick (no call to action, Dana 2026-12-21)

Look: house frosted panel over Dana's Golden Gate photo (v2, 2026-12-21), zoomed 1.37x and shifted so the bridge tower shows big
above the panel:
  python3 -c "from PIL import Image; im=Image.open('assets/photos/golden-gate-rocks-clouds.jpg'); s=1920/im.height*1.37; r=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); t=min(max(0,int(.29*r.height-90)),r.height-1920); r.crop((0,t,1080,t+1920)).save('/tmp/bg.jpg')"
v1 used the ginkgo leaves photo, leaves only (no shoes), same crop as the pipeline-terms video:
  python3 -c "from PIL import Image; im=Image.open('assets/photos/ginkgo-leaves-sneakers.jpg'); h=int(im.height*0.70); w=int(h*1080/1920); l=(im.width-w)//2; im.crop((l,0,l+w,h)).resize((1080,1920),Image.LANCZOS).save('/tmp/bg.jpg')"
Render:
  BG=/tmp/bg.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

INDI, ORNG, TEAL, PURP = (79, 70, 229), (222, 106, 24), (13, 128, 128), (147, 51, 180)
REDC, GRN, PINK, SKY = (206, 52, 52), (16, 140, 96), (196, 38, 110), (8, 126, 164)
INKC, GREY = (20, 28, 46), (96, 104, 120)
SOFT = {INDI: (230, 230, 252), ORNG: (253, 236, 220), TEAL: (220, 242, 240), PURP: (243, 228, 250),
        REDC: (252, 226, 226), INKC: (234, 236, 242), GRN: (222, 244, 234), PINK: (252, 228, 240), SKY: (222, 240, 248)}
L, R = X0, X1
MID = (L + R) / 2
ce.SAFE = (40, 320, 1040, 1540)   # bigger panel, like the databases, RAG and pipeline-terms videos
META = {'series': 'AI CONCEPTS', 'course_tag': 'REACT vs. ReAct', 'output': 'react-vs-react-silent.mp4',
        'start_in': 0.3, 'speed': 0.72}

WEB, AI = SKY, ORNG          # React = blue (websites), ReAct = orange (AI agents), on every scene


def SB(s): return S(s, 800)
def SR(s): return S(s, 600)
def MB(s): return M(s, 800)


# ---------- pieces ----------
def badge(d, x, y, text, col, size=70, a=1):
    if a <= 0: return
    d.ellipse((x, y, x + size, y + size), fill=C(col, a))
    T(d, (x + size / 2, y + size / 2 + 2), text, D(int(size * 0.62)), WHITE, a, 'mm')


def pill(d, x, y, text, col, a=1, f=None, anchor='l', h=50):
    if a <= 0: return 0
    f = f or MB(26)
    w = tw(text, f) + 36
    x0 = x if anchor == 'l' else (x - w if anchor == 'r' else x - w / 2)
    d.rounded_rectangle((x0, y, x0 + w, y + h), h // 2, fill=C(col, a))
    T(d, (x0 + w / 2, y + h / 2 + 1), text, f, WHITE, a, 'mm')
    return w


def card(d, y0, y1, col, a, x0=None, x1=None):
    if a > 0: d.rounded_rectangle((L - 14 if x0 is None else x0, y0, R + 14 if x1 is None else x1, y1), 24, fill=C(SOFT[col], a * 0.96))


def txt(d, xy, s, font, size, col, a=1, maxw=None, anchor='la'):
    T(d, xy, s, fit(font, s, maxw or (R - L), size), col, a, anchor)


def typed(text, t, s, cps=22):
    return text[:int(clamp((t - s) * cps, 0, len(text)))]


def bubble(d, x0, y0, x1, y1, col, a, me=False):
    if a <= 0: return
    if me:
        d.rounded_rectangle((x0, y0, x1, y1), 26, fill=C(col, a))
        d.polygon([(x1 - 40, y1 - 2), (x1 + 4, y1 + 18), (x1 - 12, y1 - 22)], fill=C(col, a))
    else:
        d.rounded_rectangle((x0, y0, x1, y1), 26, fill=C(WHITE, a), outline=C(col, a), width=3)


def face(d, cx, cy, r, col, letter, a):
    if a <= 0: return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C(col, a))
    T(d, (cx, cy + 1), letter, D(int(r * 0.95)), WHITE, a, 'mm')


def stamp(d, cx, cy, text, col, a, size=64, ang=-8):
    if a <= 0: return
    f = D(int(size * (1 + 0.5 * (1 - a))))
    w, h = tw(text, f) + 50, size * 1.45
    im = Image.new('RGBA', (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.rounded_rectangle((10, 10, w + 10, h + 10), 12, fill=C(WHITE, a * 0.9), outline=C(col, a), width=7)
    g.text(((w + 20) / 2, (h + 20) / 2 + 2), text, font=f, fill=C(col, a), anchor='mm')
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    d._image.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def word(d, x, y, size, capA, a=1, bob=0.0, anchor='l'):
    """'React' (all blue) or 'ReAct' (capital A in orange, can bob up and down)."""
    if a <= 0: return 0
    f = D(size)
    parts = (('Re', INKC), ('A', AI), ('ct', INKC)) if capA else (('React', INKC),)
    total = sum(tw(p, f) for p, _ in parts)
    xx = x - (total / 2 if anchor == 'm' else total if anchor == 'r' else 0)
    for p, col in parts:
        dy = -bob if p == 'A' else 0
        T(d, (xx, y + dy), p, f, col if capA else WEB, a)
        xx += tw(p, f)
    return total


def header(d, num, tag, col, capA, point, t):
    """Chapter number tag / big word / plain point under it."""
    pill(d, L, 326, f'{num}  {tag}', col, 1, MB(26), h=52)
    word(d, L, 384, 150, capA, 1, 10 * abs(math.sin(t * 3)) if capA else 0)
    txt(d, (L, 586), point, SB, 36, INKC)


def check(d, x, y, col, a, s=1.0):
    if a > 0: d.line((x, y + 14 * s, x + 12 * s, y + 26 * s, x + 34 * s, y), fill=C(col, a), width=int(7 * s), joint='curve')


def cross(d, x, y, col, a, s=1.0):
    if a > 0:
        d.line((x, y, x + 26 * s, y + 26 * s), fill=C(col, a), width=int(7 * s))
        d.line((x + 26 * s, y, x, y + 26 * s), fill=C(col, a), width=int(7 * s))


def phone(d, x, y, w, h, a):
    if a <= 0: return
    d.rounded_rectangle((x, y, x + w, y + h), 36, fill=C(INKC, a))
    d.rounded_rectangle((x + 12, y + 12, x + w - 12, y + h - 12), 26, fill=C(WHITE, a))
    d.rounded_rectangle((x + w / 2 - 40, y + 20, x + w / 2 + 40, y + 30), 5, fill=C(INKC, a))


def heart(d, cx, cy, s, col, a, filled=True):
    if a <= 0: return
    pts = []
    for k in range(40):
        th = k / 40 * 2 * math.pi
        hx = 16 * math.sin(th) ** 3
        hy = -(13 * math.cos(th) - 5 * math.cos(2 * th) - 2 * math.cos(3 * th) - math.cos(4 * th))
        pts.append((cx + hx * s, cy + hy * s))
    if filled: d.polygon(pts, fill=C(col, a))
    else: d.line(pts + [pts[0]], fill=C(col, a), width=4)


def loop_ring(d, cx, cy, r, t, a, labels=('THINK', 'DO', 'LOOK')):
    """Three stops on a circle with a dot running around it."""
    if a <= 0: return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=C(AI, a * 0.5), width=6)
    cols = (PURP, AI, TEAL)
    for k, lab in enumerate(labels):
        th = -math.pi / 2 + k * 2 * math.pi / 3
        x, y = cx + r * math.cos(th), cy + r * math.sin(th)
        f = MB(22); w = tw(lab, f) + 26
        d.rounded_rectangle((x - w / 2, y - 22, x + w / 2, y + 22), 22, fill=C(cols[k], a))
        T(d, (x, y + 1), lab, f, WHITE, a, 'mm')
    th = -math.pi / 2 + (t * 1.4) % (2 * math.pi)
    x, y = cx + r * math.cos(th + 0.5), cy + r * math.sin(th + 0.5)
    d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=C(AI, a))


# ---------- scenes ----------
def s_hook(d, t):
    # the two words, the capital A bobbing from frame 1
    w1 = word(d, L, 310, 168, False, 1)
    T(d, (L + w1 + 26, 400), 'vs.', SB(46), GREY, 1, 'lm')
    word(d, R, 310, 168, True, 1, 16 * abs(math.sin(t * 3.2)), 'r')
    T(d, (L, 548), 'ONE CAPITAL LETTER.', D(70), INKC, 1)
    T(d, (L, 634), 'TWO TOTALLY DIFFERENT THINGS.', fit(D, 'TWO TOTALLY DIFFERENT THINGS.', R - L, 70), AI, 1)
    # the mix-up chat: boss asks, Mia answers with the wrong one
    face(d, L + 26, 800, 28, GREY, 'B', 1)
    bubble(d, L + 70, 760, R + 14, 846, GREY, 1)
    txt(d, (L + 96, 803), typed('"Mia, can you build a ReAct agent by Friday?"', t, 0.0, 30), SB, 29, INKC, 1, R - L - 100, 'lm')
    a = prog(t, 1.7, 0.3)
    face(d, R - 12, 940, 28, WEB, 'M', a)
    bubble(d, L + 60, 896, R - 54, 984, WEB, a, me=True)
    txt(d, (L + 86, 940), typed('"On it! Signing up for a React course."', t, 1.8, 30), SB, 29, WHITE, a, R - L - 160, 'lm')
    stamp(d, MID + 150, 1040, 'WRONG ONE', REDC, prog(t, 3.4, 0.25), 66, -7)
    a = 1   # on screen from frame 1, so the opening frame is full
    card(d, 1130, 1400, INKC, a)
    if a > 0:
        T(d, (L + 4, 1160), 'SAME SOUND, DIFFERENT JOBS', MB(26), GREY, a, 'lm')
        word(d, L + 4, 1194, 72, False, a)
        txt(d, (L + 250, 1240), '= builds WEBSITES', SB, 36, WEB, a, R - L - 260, 'lm')
        word(d, L + 4, 1284, 72, True, 1, 8 * abs(math.sin(t * 3.2)))
        txt(d, (L + 250, 1330), '= runs AI AGENTS', SB, 36, AI, 1, R - L - 260, 'lm')


def s_react(d, t):
    header(d, 1, 'THE WEBSITE ONE', WEB, False, 'A free code toolkit for building the screens of apps.', t)
    # a phone with a post and a like button; tap -> 41 becomes 42, only that piece updates
    px, py, pw, ph = L - 6, 650, 330, 470
    phone(d, px, py, pw, ph, 1)
    d.rounded_rectangle((px + 30, py + 50, px + pw - 30, py + 250), 16, fill=C(SOFT[WEB], 1))
    T(d, (px + pw / 2, py + 150), 'PHOTO', MB(24), WEB, 1, 'mm')
    tapped = t > 1.4
    pop = 1 + 0.35 * math.sin(math.pi * clamp((t - 1.4) / 0.35))
    heart(d, px + 66, py + 300, 1.5 * pop, PINK if tapped else GREY, 1, tapped)
    T(d, (px + 104, py + 300), '42 likes' if tapped else '41 likes', SB(28), INKC, 1, 'lm')
    if 0.8 < t < 1.6:
        r = 20 + 30 * clamp((t - 0.8) / 0.6)
        d.ellipse((px + 66 - r, py + 300 - r, px + 66 + r, py + 300 + r), outline=C(PINK, 1 - clamp((t - 0.8) / 0.8)), width=4)
    for k in range(3):
        d.rounded_rectangle((px + 30, py + 350 + k * 26, px + pw - 30 - (60 if k == 2 else 0), py + 360 + k * 26), 4, fill=C((205, 210, 220), 1))
    ga = prog(t, 1.9, 0.3)
    if ga > 0:
        d.rounded_rectangle((px + 28, py + 272, px + 240, py + 328), 14, outline=C(GRN, ga), width=4)
    # right side: what just happened
    x0 = px + pw + 30
    txt(d, (x0, 670), 'You tap the heart...', SB, 30, INKC, prog(t, 0.6, 0.3), R + 14 - x0)
    txt(d, (x0, 716), 'only that piece changes.', SB, 30, GRN, prog(t, 1.9, 0.3), R + 14 - x0)
    txt(d, (x0, 762), 'The page REACTS. Hence', SR, 28, GREY, prog(t, 2.3, 0.3), R + 14 - x0)
    txt(d, (x0, 800), 'the name.', SR, 28, GREY, prog(t, 2.3, 0.3), R + 14 - x0)
    a = prog(t, 2.9, 0.3)
    txt(d, (x0, 870), 'Built from LEGO-like blocks', SB, 28, WEB, a, R + 14 - x0)
    txt(d, (x0, 906), 'called COMPONENTS:', SB, 28, WEB, a, R + 14 - x0)
    for k, nm in enumerate(('Button', 'Photo', 'Comments', 'Feed')):
        pill(d, x0 + (k % 2) * 180, 956 + (k // 2) * 62, nm, WEB, prog(t, 3.2 + k * 0.2, 0.3), MB(24), h=50)
    a = prog(t, 4.4, 0.4)
    card(d, 1150, 1410, WEB, a)
    txt(d, (L + 4, 1178), 'MADE BY: Facebook (now Meta). Free since 2013.', SB, 30, INKC, a, R - L - 10)
    txt(d, (L + 4, 1226), 'USED BY: web and app developers.', SB, 30, INKC, prog(t, 4.8, 0.3), R - L - 10)
    txt(d, (L + 4, 1274), 'SEEN IN: Facebook, Instagram, Netflix, Airbnb.', SB, 30, INKC, prog(t, 5.2, 0.3), R - L - 10)
    txt(d, (L + 4, 1336), 'Nothing to do with AI.', SB, 34, WEB, prog(t, 5.7, 0.3), R - L - 10)


def s_reasonact(d, t):
    header(d, 2, 'THE AI ONE (CAPITAL A)', AI, True, 'A way to make AI think AND use tools, step by step.', t)
    # Re + Act slide apart and grow into REASON + ACT
    sp = prog(t, 0.4, 0.7)
    y = 660
    fx = D(84)
    xa = L + 4; xr = xa + tw('Re', fx) + tw('ason', fx) * sp
    T(d, (xa, y), 'Re', fx, PURP, 1)
    T(d, (xa + tw('Re', fx), y), 'ason', fx, PURP, sp)
    T(d, (xr + 24 + 20 * sp, y + 56), '+', SB(64), GREY, sp, 'lm')
    T(d, (xr + 20 + 100 * sp, y), 'Act', fx, AI, 1)
    txt(d, (L + 4, 790), 'REASON: think out loud. "What do I need next?"', SB, 30, PURP, prog(t, 1.4, 0.3))
    txt(d, (L + 4, 836), 'ACT: use a tool. Search, calculator, calendar.', SB, 30, AI, prog(t, 2.0, 0.3))
    txt(d, (L + 4, 882), 'Then LOOK at what came back... and repeat.', SB, 30, TEAL, prog(t, 2.6, 0.3))
    a = prog(t, 3.0, 0.4)
    card(d, 940, 1170, AI, a)
    loop_ring(d, L + 120, 1058, 72, t, a)
    txt(d, (L + 250, 980), 'A LOOP, not one big guess.', SB, 32, INKC, a, R - L - 250)
    txt(d, (L + 250, 1026), 'The AI goes around until it', SR, 29, GREY, a, R - L - 250)
    txt(d, (L + 250, 1064), 'has what it needs, then', SR, 29, GREY, a, R - L - 250)
    txt(d, (L + 250, 1102), 'it answers.', SR, 29, GREY, a, R - L - 250)
    a = prog(t, 4.6, 0.4)
    card(d, 1190, 1410, INKC, a)
    txt(d, (L + 4, 1218), 'FROM: a 2022 research paper (Princeton + Google).', SB, 30, INKC, a, R - L - 10)
    txt(d, (L + 4, 1266), 'USED BY: people who build AI agents.', SB, 30, INKC, prog(t, 5.0, 0.3), R - L - 10)
    txt(d, (L + 4, 1332), 'Nothing to do with websites.', SB, 34, AI, prog(t, 5.5, 0.3), R - L - 10)


STEPS = (('THOUGHT', PURP, 'I need Saturday\'s forecast for Austin.'),
         ('ACTION', AI, 'search: "Austin weather Saturday"'),
         ('OBSERVATION', TEAL, '70% chance of rain.'),
         ('THOUGHT', PURP, 'Rain likely. Check Sunday as a backup.'),
         ('ACTION', AI, 'search: "Austin weather Sunday"'),
         ('OBSERVATION', TEAL, 'Sunny, 0% rain.'))


def s_live(d, t):
    pill(d, L, 326, '3  WATCH THE LOOP', AI, 1, MB(26), h=52)
    T(d, (L, 384), 'ReAct, LIVE', fit(D, 'ReAct, LIVE', R - L, 130), INKC, 1)
    txt(d, (L, 548), 'THOUGHT, ACTION, OBSERVATION. Repeat.', SB, 34, AI)
    # Mia asks; rows appear one by one
    face(d, R - 12, 650, 28, WEB, 'M', 1)
    bubble(d, L + 60, 610, R - 54, 692, WEB, 1, me=True)
    txt(d, (L + 86, 652), typed('"Will it rain at my picnic in Austin Saturday?"', t, 0.0, 34), SB, 28, WHITE, 1, R - L - 160, 'lm')
    fl = MB(24)
    for k, (lab, col, s) in enumerate(STEPS):
        a = prog(t, 1.4 + k * 0.75, 0.3)
        if a <= 0: continue
        y = 720 + k * 82 + (1 - a) * 14
        d.rounded_rectangle((L - 14, y + 8, R + 14, y + 72), 18, fill=C(SOFT[col], a * 0.96))
        w = tw('OBSERVATION', fl) + 30
        d.rounded_rectangle((L - 4, y + 16, L - 4 + w, y + 64), 24, fill=C(col, a))
        T(d, (L - 4 + w / 2, y + 41), lab, fl, WHITE, a, 'mm')
        txt(d, (L + w + 10, y + 40), s, SB if col != AI else lambda z: M(z, 700), 28, INKC, a, R - L - w - 14, 'lm')
    a = prog(t, 6.2, 0.35)
    if a > 0:
        y = 1222
        d.rounded_rectangle((L - 14, y, R + 14, y + 130), 22, fill=C(GRN, a))
        T(d, (L + 6, y + 34), 'ANSWER', MB(26), WHITE, a, 'lm')
        txt(d, (L + 6, y + 88), typed('Saturday looks rainy. Sunday is sunny: move it!', t, 6.4, 40), SB, 32, WHITE, a, R - L - 20, 'lm')
    txt(d, (MID, 1386), 'It checked before it answered. That is ReAct.', SB, 29, AI, prog(t, 7.6, 0.3), None, 'mm')


def s_why(d, t):
    pill(d, L, 326, '4  WHY BOTH?', AI, 1, MB(26), h=52)
    T(d, (L, 384), 'THINK + DO', fit(D, 'THINK + DO', R - L, 130), INKC, 1)
    txt(d, (L, 548), 'The 2022 paper compared 3 ways:', SB, 34, AI)
    rows = (('THINK ONLY', 'Answers from memory.', 'Can make up facts.', False, PURP),
            ('ACT ONLY', 'Searches with no plan.', 'Gets lost, repeats itself.', False, AI),
            ('THINK + ACT', 'Plans, checks, adjusts.', 'Then answers. = ReAct', True, GRN))
    for k, (nm, l1, l2, ok, col) in enumerate(rows):
        a = prog(t, 0.2 + k * 1.2, 0.4)
        if a <= 0: continue
        y = 612 + k * 186 + (1 - a) * 12
        d.rounded_rectangle((L - 14, y, R + 14, y + 170), 24, fill=C(SOFT[GRN if ok else INKC], a * 0.96),
                            outline=C(GRN, a) if ok else None, width=4)
        T(d, (L + 6, y + 50), nm, D(56), col, a, 'lm')
        txt(d, (L + 6, y + 106), l1, SB, 30, INKC, a, R - L - 110, 'lm')
        txt(d, (L + 6, y + 144), l2, SB, 30, GRN if ok else REDC, a, R - L - 110, 'lm')
        ma = prog(t, 0.7 + k * 1.2, 0.25)
        if ok: check(d, R - 60, y + 60, GRN, ma, 1.8)
        else: cross(d, R - 50, y + 60, REDC, ma, 1.6)
    a = prog(t, 4.4, 0.4)
    card(d, 1180, 1410, INKC, a)
    txt(d, (L + 4, 1208), 'TODAY', MB, 26, GREY, a)
    txt(d, (L + 4, 1250), 'Many AI agents that search the web or use', SB, 30, INKC, a, R - L - 10)
    txt(d, (L + 4, 1290), 'tools run a loop like this one.', SB, 30, INKC, a, R - L - 10)
    txt(d, (L + 4, 1344), 'Fewer made-up answers, because it checks.', SB, 30, GRN, prog(t, 5.0, 0.3), R - L - 10)


TABLE = (('WHAT IT IS', 'a code toolkit', 'a recipe for AI'),
         ('ITS JOB', 'builds screens', 'gets tasks done'),
         ('HOW', 'reacts to clicks', 'think, act, repeat'),
         ('FROM', 'Facebook, 2013', 'researchers, 2022'),
         ('YOU HEAR IT', 'web developers', 'AI builders'))


def s_table(d, t):
    pill(d, L, 326, '5  SIDE BY SIDE', INKC, 1, MB(26), h=52)
    word(d, L, 384, 120, False, 1)
    T(d, (L + 345, 440), 'vs.', SB(40), GREY, 1, 'lm')
    word(d, L + 440, 384, 120, True, 1, 10 * abs(math.sin(t * 3)))
    c1, c2 = L + 250, L + 560
    y0 = 560
    d.rounded_rectangle((c1 - 16, y0, c2 - 24, y0 + 60), 18, fill=C(WEB, 1))
    T(d, ((c1 + c2 - 40) / 2, y0 + 31), 'React', SB(30), WHITE, 1, 'mm')
    d.rounded_rectangle((c2 - 8, y0, R + 14, y0 + 60), 18, fill=C(AI, 1))
    T(d, ((c2 + R + 6) / 2, y0 + 31), 'ReAct', SB(30), WHITE, 1, 'mm')
    for k, (row, a1, a2) in enumerate(TABLE):
        a = prog(t, 0.3 + k * 0.8, 0.35)
        if a <= 0: continue
        y = 636 + k * 112
        d.rounded_rectangle((L - 14, y, R + 14, y + 100), 18, fill=C(WHITE, a * 0.9))
        txt(d, (L + 2, y + 50), row, MB, 24, GREY, a, c1 - L - 26, 'lm')
        txt(d, (c1, y + 50), a1, SB, 29, WEB, a, c2 - c1 - 40, 'lm')
        txt(d, (c2 + 8, y + 50), a2, SB, 29, AI, a, R - c2 - 4, 'lm')
    a = prog(t, 4.6, 0.4)
    card(d, 1212, 1410, INKC, a)
    txt(d, (L + 4, 1240), 'Both are said "ree-ACT".', SB, 34, INKC, a, R - L - 10)
    txt(d, (L + 4, 1290), 'Out loud, only the topic tells you which.', SR, 30, GREY, a, R - L - 10)
    txt(d, (L + 4, 1336), 'Written down, look for the capital A.', SB, 30, AI, prog(t, 5.2, 0.3), R - L - 10)


def s_together(d, t):
    pill(d, L, 326, '6  THE TWIST', PINK, 1, MB(26), h=52)
    T(d, (L, 384), 'THEY TEAM UP', fit(D, 'THEY TEAM UP', R - L, 130), INKC, 1)
    txt(d, (L, 548), 'One app can use both, for different jobs.', SB, 34, PINK)
    # phone (React) on the left, the loop (ReAct) on the right, messages flowing between
    px, py, pw, ph = L - 6, 620, 360, 540
    phone(d, px, py, pw, ph, 1)
    T(d, (px + pw / 2, py + 70), 'Trip Helper', SB(28), INKC, 1, 'mm')
    d.rounded_rectangle((px + 120, py + 110, px + pw - 30, py + 196), 20, fill=C(WEB, 1))
    txt(d, (px + 136, py + 134), 'Cheapest flight', SB, 24, WHITE, 1, pw - 170)
    txt(d, (px + 136, py + 164), 'to Denver?', SB, 24, WHITE, 1, pw - 170)
    a = prog(t, 3.2, 0.3)
    d.rounded_rectangle((px + 30, py + 220, px + pw - 80, py + 330), 20, fill=C(SOFT[AI], a), outline=C(AI, a), width=3)
    txt(d, (px + 46, py + 246), typed('Friday, $129.', t, 3.3, 30), SB, 24, INKC, a, pw - 140)
    txt(d, (px + 46, py + 280), typed('I checked 3 sites.', t, 3.8, 30), SB, 24, INKC, a, pw - 140)
    d.rounded_rectangle((px + 30, py + ph - 90, px + pw - 30, py + ph - 40), 24, outline=C((190, 196, 210), 1), width=3)
    T(d, (px + 50, py + ph - 65), 'Type a message', SR(22), GREY, 1, 'lm')
    T(d, (px + pw / 2, py + ph + 36), 'React = THE SCREEN', MB(24), WEB, 1, 'mm')
    # the agent loop
    cx, cy = R - 150, py + 250
    loop_ring(d, cx, cy, 120, t, 1, ('THINK', 'SEARCH', 'CHECK'))
    T(d, (cx, cy + 4), 'AGENT', D(40), AI, 1, 'mm')
    T(d, (cx, py + ph + 36), 'ReAct = THE THINKING', MB(24), AI, 1, 'mm')
    # question flies right, answer flies back
    q = clamp((t - 0.4) / 1.0); r_ = clamp((t - 2.4) / 0.8)
    if 0 < q < 1:
        x = px + pw + (cx - 140 - px - pw) * ease(q); d.ellipse((x - 11, cy - 11, x + 11, cy + 11), fill=C(WEB, 1))
    if 0 < r_ < 1:
        x = cx - 140 - (cx - 140 - px - pw) * ease(r_); d.ellipse((x - 11, cy + 60 - 11, x + 11, cy + 60 + 11), fill=C(AI, 1))
    a = prog(t, 4.8, 0.4)
    card(d, 1232, 1410, PINK, a)
    txt(d, (L + 4, 1260), 'Back to Mia: she shipped a ReAct agent...', SB, 31, INKC, a, R - L - 10)
    txt(d, (L + 4, 1310), '...with a very nice React screen on top.', SB, 31, PINK, prog(t, 5.6, 0.3), R - L - 10)


def s_cheat(d, t):
    chip(d, L, 330, 'CHEAT SHEET', INDI, 1, solid=True, f=MB(30))
    word(d, L, 396, 120, False, 1)
    T(d, (L + 345, 452), 'vs.', SB(40), GREY, 1, 'lm')
    word(d, L + 440, 396, 120, True, 1, 10 * abs(math.sin(t * 3)))
    for k, (capA, col, l1, l2, trick) in enumerate((
            (False, WEB, 'Code toolkit for app screens.', 'Facebook, 2013. Web developers.', 'React REACTS to your clicks.'),
            (True, AI, 'A think-act-look loop for AI agents.', 'Research paper, 2022. AI builders.', 'ReAct = REason + ACT.'))):
        a = prog(t, 0.2 + k * 0.8, 0.35)
        y = 580 + k * 296
        card(d, y, y + 276, col, a)
        if a <= 0: continue
        word(d, L + 4, y + 14, 66, capA, a)
        txt(d, (L + 4, y + 120), l1, SB, 31, INKC, a, R - L - 10)
        txt(d, (L + 4, y + 162), l2, SR, 28, GREY, a, R - L - 10)
        d.rounded_rectangle((L - 2, y + 206, R + 2, y + 262), 20, fill=C(col, a))
        T(d, (L + 16, y + 235), 'REMEMBER: ' + trick, fit(MB, 'REMEMBER: ' + trick, R - L - 36, 26), WHITE, a, 'lm')
    # no call to action (Dana, 2026-12-21): end on the takeaway instead
    T(d, (MID, 1240), 'Same sound. Different jobs.', fit(SB, 'Same sound. Different jobs.', R - L, 44), INKC, prog(t, 2.4, 0.3), 'mm')
    T(d, (MID, 1304), 'Look for the capital A.', SB(36), AI, prog(t, 2.8, 0.3), 'mm')


DUR = [9.0, 12.0, 11.5, 12.5, 11.0, 11.0, 11.5, 10.0]
SCENES = [s_hook, s_react, s_reasonact, s_live, s_why, s_table, s_together, s_cheat]
