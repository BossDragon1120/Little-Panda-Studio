"""AI Concepts training video: the METR scale (time horizon) (draft v2, 2026-12-22).

Dana's ask: "I'd like to make one on the Mertz scale" (confirmed: METR's scale).
v2 (Dana, 2026-12-22): the made-up character is gone, everything else is the same.
House rules: no opening quiz, no call to action, explain every word on screen, big text, bigger panel,
topic name big, animated first frame.

Story: the headline "AI hits 40 hours" sounds like AI can do a whole work week. It doesn't mean that.
  1 hook: the headline, what it sounds like, NOT QUITE stamp
  2 who METR is, and the idea: a ruler marked in human time
  3 step 1: time the humans (five real tasks from METR's paper)
  4 step 2: test the AI, find the task size where it succeeds half the time
  5 the climb: 2 seconds (2019) to about 40 hours (2026)
  6 three things 40 hours does NOT mean
  7 how sure is METR: the range is 13 to 2,645 hours
  8 cheat sheet (ends on the takeaway)

Colors: human time = blue, AI = orange, on every scene.
Photo (v2, 2026-12-22): Dana's Ferris wheel over the bay, shifted up so the whole wheel shows above the panel. The trees at the
bottom come from their own place in the same photo; the join is a soft blend in the trees, behind the panel:
  python3 -c "from PIL import Image; im=Image.open('assets/photos/ferris-wheel-bay.jpg').convert('RGB'); top=im.crop((237,740,1317,1920)); bg=im.crop((237,0,1317,1920)); m=Image.new('L',(1,1180),255); [m.putpixel((0,y),int(255*(1175-y)/95) if y<1175 else 0) for y in range(1080,1180)]; bg.paste(top,(0,0),m.resize(top.size)); bg.save('/tmp/bg.jpg',quality=93)"
v1 used cliffs-and-water, zoomed 1.12x so the peak shows above the panel:
  python3 -c "from PIL import Image; im=Image.open('assets/photos/cliffs-and-water.jpg').convert('RGB'); s=1920/im.height*1.12; r=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); l=int((r.width-1080)*.62); r.crop((l,60,l+1080,1980)).save('/tmp/bg.jpg')"
Render:
  BG=/tmp/bg.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

ORNG, TEAL, PURP = (214, 98, 18), (13, 128, 128), (147, 51, 180)
REDC, GRN, SKY, INDI = (206, 52, 52), (16, 140, 96), (8, 116, 164), (79, 70, 229)
INKC, GREY = (20, 28, 46), (84, 92, 108)
SOFT = {ORNG: (253, 236, 220), TEAL: (220, 242, 240), PURP: (243, 228, 250), REDC: (252, 226, 226),
        INKC: (234, 236, 242), GRN: (222, 244, 234), SKY: (222, 240, 248), INDI: (230, 230, 252)}
L, R = X0, X1
MID = (L + R) / 2
ce.SAFE = (40, 320, 1040, 1540)   # bigger panel, like the other training videos
META = {'series': 'AI CONCEPTS', 'course_tag': 'THE METR SCALE', 'output': 'metr-scale-silent.mp4',
        'start_in': 0.3, 'speed': 0.72}
HUM, AI = SKY, ORNG


def SB(s): return S(s, 800)
def SR(s): return S(s, 600)
def MB(s): return M(s, 800)


# ---------- pieces ----------
def pill(d, x, y, text, col, a=1, f=None, h=52):
    if a <= 0: return
    f = f or MB(26)
    w = tw(text, f) + 36
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=C(col, a))
    T(d, (x + w / 2, y + h / 2 + 1), text, f, WHITE, a, 'mm')


def card(d, y0, y1, col, a, x0=None, x1=None):
    if a > 0: d.rounded_rectangle((L - 14 if x0 is None else x0, y0, R + 14 if x1 is None else x1, y1), 24, fill=C(SOFT[col], a * 0.96))


def txt(d, xy, s, font, size, col, a=1, maxw=None, anchor='la'):
    T(d, xy, s, fit(font, s, maxw or (R - L), size), col, a, anchor)


def typed(text, t, s, cps=26):
    return text[:int(clamp((t - s) * cps, 0, len(text)))]


def stamp(d, cx, cy, text, col, a, size=64, ang=-7):
    if a <= 0: return
    f = D(int(size * (1 + 0.5 * (1 - a))))
    w, h = tw(text, f) + 50, size * 1.45
    im = Image.new('RGBA', (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.rounded_rectangle((10, 10, w + 10, h + 10), 12, fill=C(WHITE, a * 0.92), outline=C(col, a), width=7)
    g.text(((w + 20) / 2, (h + 20) / 2 + 2), text, font=f, fill=C(col, a), anchor='mm')
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    d._image.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def tick(d, x, y, col, a, s=1.0):
    if a > 0: d.line((x, y + 14 * s, x + 12 * s, y + 26 * s, x + 34 * s, y), fill=C(col, a), width=int(7 * s), joint='curve')


def cross(d, x, y, col, a, s=1.0):
    if a > 0:
        d.line((x, y, x + 26 * s, y + 26 * s), fill=C(col, a), width=int(7 * s))
        d.line((x + 26 * s, y, x, y + 26 * s), fill=C(col, a), width=int(7 * s))


def clock(d, cx, cy, r, t, col, a=1, rate=2.2):
    if a <= 0: return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C(WHITE, a), outline=C(col, a), width=max(4, int(r * 0.12)))
    for k in range(12):
        th = k * math.pi / 6
        d.line((cx + r * .74 * math.cos(th), cy + r * .74 * math.sin(th), cx + r * .84 * math.cos(th), cy + r * .84 * math.sin(th)), fill=C(col, a * .7), width=3)
    for ln, sp, w in ((.42, rate / 12, 8), (.64, rate, 5)):
        th = -math.pi / 2 + t * sp
        d.line((cx, cy, cx + r * ln * math.cos(th), cy + r * ln * math.sin(th)), fill=C(INKC, a), width=w)
    d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=C(col, a))


def head(d, tag, col, big, point, size=130):
    pill(d, L, 326, tag, col)
    T(d, (L, 384), big, fit(D, big, R - L, size), INKC, 1)
    txt(d, (L, 556), point, SB, 36, col)


# ---------- scenes ----------
def s_hook(d, t):
    T(d, (L, 316), 'THE METR SCALE', fit(D, 'THE METR SCALE', R - L, 176), INKC, 1)
    txt(d, (L, 500), 'How big a job can AI handle?', SB, 46, AI)
    # the headline, with a counter that races up to 40
    d.rounded_rectangle((L - 14, 584, R + 14, 850), 24, fill=C(INKC, 1))
    T(d, (L + 14, 622), 'BREAKING NEWS', MB(26), (255, 196, 140), 1, 'lm')
    n = int(round(4 + 36 * ease((t - 0.3) / 1.6)))
    T(d, (L + 14, 738), f'AI HITS {n} HOURS', fit(D, 'AI HITS 40 HOURS', R - L - 220, 124), WHITE, 1, 'lm')
    clock(d, R - 84, 718, 80, t, AI, 1, 5)
    # what the headline sounds like
    a = 1
    d.rounded_rectangle((L - 14, 886, R + 14, 1040), 26, fill=C(WHITE, a), outline=C(HUM, a), width=3)
    txt(d, (L + 14, 908), typed('40 hours? That\'s a whole work week.', t, -0.2), SB, 40, INKC, a, R - L - 28)
    txt(d, (L + 14, 966), typed('So AI can do your job while you hit the beach!', t, 1.2), SB, 40, INKC, a, R - L - 28)
    stamp(d, MID + 150, 1090, 'NOT QUITE', REDC, prog(t, 3.6, 0.25), 76)
    card(d, 1180, 1410, AI, 1)
    txt(d, (L + 6, 1210), 'METR really did say 40.', SB, 44, INKC, 1, R - L - 12)
    a = prog(t, 4.3, 0.4)
    txt(d, (L + 6, 1270), 'But it doesn\'t mean what it', SB, 44, AI, a, R - L - 12)
    txt(d, (L + 6, 1330), 'sounds like.', SB, 44, AI, a, R - L - 12)


def s_who(d, t):
    head(d, '1  WHO IS METR?', PURP, 'SAY "MEE-ter"', 'A nonprofit that tests how capable AI is.')
    card(d, 626, 800, PURP, 1)
    txt(d, (L + 6, 650), 'METR = Model Evaluation', SB, 40, INKC, 1, R - L - 12)
    txt(d, (L + 6, 706), 'and Threat Research', SB, 40, INKC, 1, R - L - 12)
    a = prog(t, 1.6, 0.4)
    txt(d, (L, 838), 'THEIR IDEA: A RULER', D, 76, INKC, a)
    txt(d, (L, 936), 'Not marked in inches. Marked in HUMAN TIME.', SB, 36, HUM, a)
    # ruler drawn left to right
    k = prog(t, 2.0, 1.0)
    y0, y1 = 1010, 1130
    x1 = L - 14 + (R - L + 28) * k
    if k > 0.03:
        d.rounded_rectangle((L - 14, y0, x1, y1), 14, fill=C((255, 214, 120), 1), outline=C((190, 140, 40), 1), width=4)
        for i in range(1, 32):
            x = L - 14 + i * (R - L + 28) / 32
            if x < x1 - 8: d.line((x, y0 + 4, x, y0 + (40 if i % 4 == 0 else 22)), fill=C(INKC, 1), width=4)
        for i, s in enumerate(('seconds', 'minutes', 'hours', 'days')):
            x = L - 14 + (i + .5) * (R - L + 28) / 4
            T(d, (x, y0 + 84), s, SB(34), INKC, clamp((x1 - x - 60) / 40), 'mm')
    a = prog(t, 3.6, 0.4)
    card(d, 1180, 1410, HUM, a)
    txt(d, (L + 6, 1206), 'The question it answers:', SR, 36, GREY, a, R - L - 12)
    txt(d, (L + 6, 1264), 'How long would this job take a PERSON,', SB, 42, INKC, a, R - L - 12)
    txt(d, (L + 6, 1326), 'and can the AI do it?', SB, 42, AI, prog(t, 4.3, 0.4), R - L - 12)


TASKS = (('3 sec', 'Spot the right kind of file'), ('1 min', 'Look up a fact on Wikipedia'), ('9 min', 'Fix a bug in a setup file'),
         ('56 min', 'Write code to convert data'), ('8 hours', 'Make a slow program run fast'))


def s_humans(d, t):
    head(d, '2  STEP ONE', HUM, 'TIME THE HUMANS', 'Skilled people do each task, on the clock.')
    clock(d, R - 40, 352, 46, t, HUM, 1, 3)
    for k, (tm, name) in enumerate(TASKS):
        a = prog(t, 0.1 + k * 0.8, 0.35)
        if a <= 0: continue
        y = 630 + k * 112 + (1 - a) * 14
        d.rounded_rectangle((L - 14, y, R + 14, y + 98), 20, fill=C(WHITE, a * 0.92))
        d.rounded_rectangle((L - 4, y + 12, L + 206, y + 86), 16, fill=C(HUM, a))
        T(d, (L + 101, y + 50), tm, D(46), WHITE, a, 'mm')
        txt(d, (L + 230, y + 49), name, SB, 38, INKC, a, R - L - 226, 'lm')
    a = prog(t, 4.8, 0.4)
    card(d, 1210, 1410, HUM, a)
    txt(d, (L + 6, 1238), 'Longer for a person = higher on the scale.', SB, 40, INKC, a, R - L - 12)
    txt(d, (L + 6, 1300), 'These are real test tasks. Most are', SR, 36, GREY, prog(t, 5.5, 0.3), R - L - 12)
    txt(d, (L + 6, 1346), 'computer work, like coding.', SR, 36, GREY, prog(t, 5.5, 0.3), R - L - 12)


def s_ai(d, t):
    head(d, '3  STEP TWO', AI, 'NOW TEST THE AI', 'Same tasks. How often does it succeed?')
    # success falls as tasks get longer; 50% line finds the score (illustrative AI)
    bx0, by0, by1 = L + 10, 690, 1010
    vals = (('1 min', 97), ('10 min', 88), ('30 min', 71), ('1 hour', 50), ('4 hours', 22), ('8 hours', 9))
    step = (R - L - 10) / 6
    for k, (lab, v) in enumerate(vals):
        a = prog(t, 0.1 + k * 0.42, 0.5)
        x = bx0 + k * step
        hit = v == 50 and t > 3.4
        h = (by1 - by0) * v / 100 * a
        d.rounded_rectangle((x, by1 - h, x + step - 22, by1), 10, fill=C(AI if hit or t < 3.4 else (240, 190, 150), 1))
        T(d, (x + (step - 22) / 2, by1 - h - 24), f'{int(v * a)}%', SB(34), INKC, a, 'mm')
        T(d, (x + (step - 22) / 2, by1 + 30), lab, SB(29), HUM, 1, 'mm')
    T(d, (L, 1076), 'how long the task takes a person', SR(30), GREY, 1, 'lm')
    T(d, (R + 10, 1076), '(made-up example)', SR(30), GREY, 1, 'rm')
    k = prog(t, 2.9, 0.6)
    y = by1 - (by1 - by0) * .5
    if k > 0:
        for i in range(int(44 * k)):
            x = L - 8 + i * 20
            d.line((x, y, x + 11, y), fill=C(REDC, 1), width=5)
    a = prog(t, 3.6, 0.4)
    card(d, 1110, 1260, AI, a)
    txt(d, (L + 6, 1132), 'It gets 1-hour tasks right HALF the time.', SB, 40, INKC, a, R - L - 12)
    txt(d, (L + 6, 1192), 'So this AI scores 1 HOUR.', SB, 44, AI, prog(t, 4.3, 0.4), R - L - 12)
    a = prog(t, 5.2, 0.4)
    card(d, 1276, 1410, INKC, a)
    txt(d, (L + 6, 1296), 'METR calls that score the', SR, 36, GREY, a, R - L - 12)
    txt(d, (L + 6, 1342), 'TIME HORIZON', D, 50, INKC, a, R - L - 12)


CLIMB = (('2019', 'GPT-2', '2 seconds', 2), ('2023', 'GPT-4', '4 minutes', 210), ('Early 2025', 'o3', '2 hours', 7260),
         ('Late 2025', 'Claude Opus 4.5', '5 hours', 19200), ('2026', 'GPT-6 Astra', '40 hours', 144000))


def s_climb(d, t):
    head(d, '4  THE CLIMB', AI, 'SECONDS TO DAYS', 'The biggest task size AI gets right half the time:')
    for k, (yr, nm, val, sec) in enumerate(CLIMB):
        a = prog(t, 0.0 + k * 0.85, 0.3)
        if a <= 0: continue
        y = 622 + k * 112
        txt(d, (L, y + 4), f'{yr}  {nm}', SB, 33, GREY, a, R - L)
        frac = math.log10(sec) / math.log10(144000)
        w = max(18, (R - L - 290) * frac * prog(t, 0.1 + k * 0.85, 0.7))
        last = k == len(CLIMB) - 1
        d.rounded_rectangle((L, y + 50, L + w, y + 98), 12, fill=C(AI if last else (240, 164, 104), a))
        T(d, (L + w + 18, y + 74), val, D(54), AI if last else INKC, a, 'lm')
    txt(d, (L, 1192), 'Rounded. Bars are squeezed to fit: the real gaps are far bigger.', SR, 28, GREY, 1)
    a = prog(t, 4.9, 0.4)
    card(d, 1226, 1410, INKC, a)
    txt(d, (L + 6, 1248), 'It used to double about every 7 MONTHS.', SB, 40, INKC, a, R - L - 12)
    txt(d, (L + 6, 1306), 'METR now says about every 4.', SB, 44, AI, prog(t, 5.6, 0.4), R - L - 12)
    txt(d, (L + 6, 1364), 'November 2026 report', SR, 28, GREY, prog(t, 5.6, 0.4), R - L - 12)


def s_not(d, t):
    head(d, '5  THE MIX-UP', REDC, '40 HOURS IS NOT...', 'Three easy ways to misread the score:')
    rows = (('1. HOW LONG AI WORKS', 'It\'s the size of the task in human time.', 'The AI often finishes much faster.'),
            ('2. A PROMISE', 'At 40 hours it succeeds about half', 'the time. That\'s a coin flip.'),
            ('3. EVERY KIND OF JOB', 'The tests are mostly coding, with clear', 'goals. Real jobs are messier.'))
    for k, (nm, l1, l2) in enumerate(rows):
        a = prog(t, 0.0 + k * 1.9, 0.4)
        if a <= 0: continue
        y = 630 + k * 212 + (1 - a) * 12
        d.rounded_rectangle((L - 14, y, R + 14, y + 198), 24, fill=C(WHITE, a * 0.92))
        T(d, (L + 6, y + 46), nm, fit(D, nm, R - L - 100, 60), REDC, a, 'lm')
        cross(d, R - 44, y + 26, REDC, prog(t, 0.4 + k * 1.9, 0.25), 1.5)
        txt(d, (L + 6, y + 112), l1, SB, 38, INKC, a, R - L - 12, 'lm')
        txt(d, (L + 6, y + 160), l2, SB, 38, INKC, a, R - L - 12, 'lm')
    a = prog(t, 5.8, 0.4)
    card(d, 1278, 1410, GRN, a)
    txt(d, (MID, 1344), 'It measures the TASK, not the shift.', SB, 44, GRN, a, R - L - 12, 'mm')


def s_sure(d, t):
    head(d, '6  THE FINE PRINT', PURP, 'HOW SURE ARE THEY?', 'Not very, and METR says so.')
    # range bar on a squeezed scale, with a dot at 40
    card(d, 630, 960, PURP, 1)
    txt(d, (L + 6, 652), 'GPT-6 Astra: best guess 40 hours', SB, 38, INKC, 1, R - L - 12)
    x0, x1 = L + 50, R - 60
    pos = lambda h: x0 + (x1 - x0) * (math.log(h) - math.log(13)) / (math.log(2645) - math.log(13))
    k = prog(t, 0.3, 1.2); c = pos(40); y = 800
    a0, a1 = c - (c - x0) * k, c + (x1 - c) * k
    d.rounded_rectangle((a0, y - 16, a1, y + 16), 16, fill=C((206, 160, 224), 1))
    r = 26 + 3 * math.sin(t * 4)
    d.ellipse((c - r, y - r, c + r, y + r), fill=C(AI, 1))
    T(d, (c, y - 58), '40', D(52), AI, 1, 'mm')
    a = prog(t, 1.3, 0.3)
    T(d, (x0 - 36, y + 66), '13 hours', D(48), PURP, a, 'lm')
    T(d, (x1 + 40, y + 66), '2,645 hours', D(48), PURP, a, 'rm')
    txt(d, (MID, 924), 'The real number could be anywhere in here.', SB, 34, INKC, a, R - L - 12, 'mm')
    a = prog(t, 2.8, 0.4)
    txt(d, (L, 992), 'WHY SO FUZZY?', D, 64, INKC, a)
    for k, (s1, s2) in enumerate((('Few test tasks are long enough', 'to challenge the newest AI.'),
                                  ('Timing people for weeks is expensive,', 'so most human times are estimates.'))):
        a = prog(t, 3.2 + k * 1.2, 0.4)
        y = 1080 + k * 122
        d.rounded_rectangle((L - 14, y, R + 14, y + 110), 20, fill=C(WHITE, a * 0.92))
        txt(d, (L + 6, y + 32), s1, SB, 36, INKC, a, R - L - 12, 'lm')
        txt(d, (L + 6, y + 78), s2, SB, 36, INKC, a, R - L - 12, 'lm')
    txt(d, (MID, 1366), 'Trust the trend more than the exact number.', SB, 38, PURP, prog(t, 5.8, 0.4), None, 'mm')


def s_end(d, t):
    pill(d, L, 326, 'CHEAT SHEET', INDI)
    T(d, (L, 384), 'THE METR SCALE', fit(D, 'THE METR SCALE', R - L, 150), INKC, 1)
    rows = ((HUM, 'WHAT IT MEASURES', 'Task size, in human time'), (AI, 'THE SCORE', 'Where AI succeeds half the time'),
            (PURP, 'RIGHT NOW', 'About 40 hours, give or take a lot'))
    for k, (col, a1, a2) in enumerate(rows):
        a = prog(t, 0.0 + k * 0.7, 0.35)
        y = 580 + k * 148
        card(d, y, y + 134, col, a)
        T(d, (L + 6, y + 36), a1, MB(28), col, a, 'lm')
        txt(d, (L + 6, y + 88), a2, SB, 42, INKC, a, R - L - 12, 'lm')
    a = prog(t, 2.4, 0.4)
    if a > 0:
        d.rounded_rectangle((L - 14, 1040, R + 14, 1220), 24, fill=C(WHITE, a * 0.94), outline=C(HUM, a), width=3)
        txt(d, (L + 14, 1096), 'Best use: hand AI one task at a time.', SB, 40, INKC, a, R - L - 28, 'lm')
        txt(d, (L + 14, 1156), 'Then check its work.', SB, 40, GRN, prog(t, 3.1, 0.4), R - L - 100, 'lm')
        tick(d, R - 48, 1138, GRN, prog(t, 3.4, 0.3), 1.2)
    T(d, (MID, 1290), 'A bigger task.', fit(D, 'A bigger task.', R - L, 72), INKC, prog(t, 4.0, 0.3), 'mm')
    T(d, (MID, 1372), 'Not a replacement for your week.', fit(D, 'Not a replacement for your week.', R - L, 60), AI, prog(t, 4.5, 0.3), 'mm')


DUR = [11.0, 11.5, 12.5, 12.5, 12.5, 13.0, 13.0, 11.0]
SCENES = [s_hook, s_who, s_humans, s_ai, s_climb, s_not, s_sure, s_end]
