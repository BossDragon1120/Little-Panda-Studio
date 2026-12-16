"""AI Concepts training video: DATABASES FOR AI, for someone new to AI and data science (draft, 2026-12-16).

Dana's brief: a training on databases for someone new to AI and new to data science. Explain SQL vs NoSQL,
relational vs non-relational, some other types, and why it matters when you're upskilling in AI.

Story (fun device: quiz, then a "which database?" game):
  1 hook quiz: your bank, an online shopping cart and an AI chatbot all store data. Same kind of database? A) yes B) no -> B
  2 answer: 3 apps, 3 kinds + what a database is (and what a "query" is)
  3 relational = SQL: linked tables, a query typed out, good at things that must add up
  4 non-relational = NoSQL: 3 shapes you'll meet (document, key-value, graph)
  5 SQL vs NoSQL side by side: same split, two names; the line is blurring
  6 3 more you'll hear in AI: vector, data warehouse, time-series
  7 why it matters for AI: training data, RAG, agents that write SQL, memory
  8 game: WHICH DATABASE? 4 rounds, each answer with a one-line why
  9 cheat sheet + "which will you learn first?" ask

Look: house frosted panel over Dana's bar photo (rows of bottles on shelves under the panel).
Render:
  BG=assets/photos/bar-interior.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import math
import course_explainer as ce
from course_explainer import *

INDI, ORNG, TEAL, PURP = (79, 70, 229), (222, 106, 24), (13, 128, 128), (147, 51, 180)
REDC, GRN = (206, 52, 52), (16, 140, 96)
INKC, GREY = (20, 28, 46), (96, 104, 120)
SOFT = {INDI: (230, 230, 252), ORNG: (253, 236, 220), TEAL: (220, 242, 240), PURP: (243, 228, 250),
        REDC: (252, 226, 226), INKC: (234, 236, 242), GRN: (222, 244, 234)}
L, R = X0, X1
MID = (L + R) / 2
META = {'series': 'AI CONCEPTS', 'course_tag': 'DATABASES 101', 'output': 'databases-silent.mp4',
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


def card(d, y0, y1, col, a, x0=None, x1=None):
    if a > 0: d.rounded_rectangle((L - 14 if x0 is None else x0, y0, R + 14 if x1 is None else x1, y1), 24, fill=C(SOFT[col], a * 0.96))


def line(d, xy, text, font, size, col, a=1, maxw=None, anchor='la'):
    T(d, xy, text, fit(font, text, maxw or (R - xy[0] if anchor == 'la' else R - L), size), col, a, anchor)


def cyl(d, cx, cy, w, h, col, a=1, fill=None):
    """A database drum (the usual database symbol)."""
    if a <= 0: return
    e = h * 0.22
    fc = C(fill or col, a)
    d.rectangle((cx - w / 2, cy - h / 2 + e / 2, cx + w / 2, cy + h / 2 - e / 2), fill=fc)
    d.ellipse((cx - w / 2, cy + h / 2 - e, cx + w / 2, cy + h / 2), fill=fc)
    for k in (0.36, 0.64):
        yy = cy - h / 2 + h * k
        d.arc((cx - w / 2, yy - e / 2, cx + w / 2, yy + e / 2), 0, 180, fill=C(WHITE, a * 0.7), width=3)
    d.ellipse((cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + e), fill=C(tuple(min(255, c + 60) for c in (fill or col)), a))


def grid_table(d, x, y, name, cols, rows, widths, col, a=1, hl=None, rh=46):
    """A small table: name tag, header row, data rows (row index hl highlighted)."""
    if a <= 0: return
    w = sum(widths)
    T(d, (x, y), name, M(22, 800), col, a)
    y += 34
    d.rounded_rectangle((x, y, x + w, y + rh * (len(rows) + 1)), 10, fill=C(WHITE, a), outline=C(col, a), width=3)
    d.rounded_rectangle((x, y, x + w, y + rh), 10, fill=C(col, a))
    cx = x
    for c, cw in zip(cols, widths):
        T(d, (cx + 12, y + rh / 2), c, fit(lambda s: M(s, 800), c, cw - 16, 20), WHITE, a, 'lm'); cx += cw
    for i, r in enumerate(rows):
        ra = a * (r[-1] if isinstance(r[-1], float) else 1)
        vals = r[:-1] if isinstance(r[-1], float) else r
        yy = y + rh * (i + 1)
        if hl is not None and i == hl[0] and hl[1] > 0:
            d.rectangle((x + 3, yy + 2, x + w - 3, yy + rh - 2), fill=C(SOFT[col], hl[1]))
        cx = x
        for v, cw in zip(vals, widths):
            T(d, (cx + 12, yy + rh / 2), v, fit(SR, v, cw - 16, 24), INKC, ra, 'lm'); cx += cw
        if i < len(rows) - 1: d.line((x + 6, yy + rh, x + w - 6, yy + rh), fill=C((214, 218, 228), a), width=2)


def typed(text, t, s, cps=22):
    n = int(clamp((t - s) * cps, 0, len(text)))
    return text[:n]


# app icons for the hook
def ico_bank(d, cx, cy, s, col, a):
    if a <= 0: return
    d.polygon([(cx - s, cy - s * 0.35), (cx, cy - s), (cx + s, cy - s * 0.35)], fill=C(col, a))
    for k in range(4):
        x = cx - s * 0.75 + k * s * 0.5
        d.rectangle((x - s * 0.09, cy - s * 0.3, x + s * 0.09, cy + s * 0.55), fill=C(col, a))
    d.rectangle((cx - s, cy + s * 0.6, cx + s, cy + s * 0.8), fill=C(col, a))


def ico_cart(d, cx, cy, s, col, a):
    if a <= 0: return
    d.line((cx - s, cy - s * 0.7, cx - s * 0.65, cy - s * 0.7, cx - s * 0.4, cy + s * 0.35, cx + s * 0.75, cy + s * 0.35), fill=C(col, a), width=int(s * 0.16), joint='curve')
    d.polygon([(cx - s * 0.55, cy - s * 0.45), (cx + s, cy - s * 0.45), (cx + s * 0.8, cy + s * 0.15), (cx - s * 0.42, cy + s * 0.15)], fill=C(col, a))
    for x in (cx - s * 0.3, cx + s * 0.6):
        d.ellipse((x - s * 0.16, cy + s * 0.55, x + s * 0.16, cy + s * 0.87), fill=C(col, a))


def ico_chat(d, cx, cy, s, col, a):
    if a <= 0: return
    d.rounded_rectangle((cx - s, cy - s * 0.75, cx + s, cy + s * 0.45), s * 0.3, fill=C(col, a))
    d.polygon([(cx - s * 0.5, cy + s * 0.4), (cx - s * 0.65, cy + s * 0.85), (cx - s * 0.1, cy + s * 0.4)], fill=C(col, a))
    T(d, (cx, cy - s * 0.15), 'AI', D(int(s * 0.8)), WHITE, a, 'mm')


APPS = (('Your bank', ico_bank, INDI), ('A shopping cart', ico_cart, ORNG), ('An AI chatbot', ico_chat, TEAL))


# ---------- scenes ----------
def s_hook(d, t):
    big = fit(D, 'DATABASES', R - L, 210)
    T(d, (L, 316), 'DATABASES', big, INKC, 1)
    T(d, (L, 540), 'FOR AI', fit(D, 'FOR AI', 400, 120), INDI, 1)
    s = 'No tech background needed.'
    T(d, (L + 420, 600), s, fit(SB, s, R - L - 420, 32), GREY, 1, 'lm')
    # three apps, each sending data into a drum that keeps pulsing
    cw = (R - L) / 3
    for i, (name, fn, col) in enumerate(APPS):
        cx = L + cw * i + cw / 2
        pop = 1
        bounce = 1 + 0.12 * math.sin(max(0, t * 5 - i * 1.2))
        fn(d, cx, 730, 42 * bounce, col, pop)
        T(d, (cx, 800), name, fit(SB, name, cw - 16, 28), INKC, pop, 'mm')
        cyl(d, cx, 920, 92, 96, col, pop)
        for k in range(3):   # data dots dropping into each drum, looping
            ph = ((t * 0.9 + k / 3 + i * 0.17) % 1.0)
            yy = 830 + ph * 60
            d.ellipse((cx - 8, yy - 8, cx + 8, yy + 8), fill=C(col, pop * (1 - ph)))
    q = 'All 3 store your data. Same kind of database?'
    T(d, (L, 1000), q, fit(SB, q, R - L, 40), INKC, 1)
    opts = (('A', 'Yes. A database is a database.', GREY), ('B', 'No. 3 different kinds.', INDI))
    for i, (k, txt, col) in enumerate(opts):
        yy = 1066 + i * 100
        a = 1
        card(d, yy - 10, yy + 78, INKC, a)
        badge(d, L + 6, yy, k, col, 62, a)
        T(d, (L + 96, yy + 31), txt, fit(SB, txt, R - L - 120, 38), INKC, a, 'lm')
    T(d, (MID, 1300), 'Lock in your answer.', SB(40), INKC, prog(t, 1.2, 0.3), 'mm')
    T(d, (MID, 1356), 'Most people pick A.', SR(30), GREY, prog(t, 1.6, 0.3), 'mm')


def s_answer(d, t):
    pill(d, L, 326, 'ANSWER: B', INDI, 1, M(30, 800), h=56)
    T(d, (L, 398), '3 APPS, 3 KINDS', fit(D, '3 APPS, 3 KINDS', R - L, 120), INKC, 1)
    kinds = (('Your bank', ico_bank, INDI, 'RELATIONAL', 'tables'),
             ('Shopping cart', ico_cart, ORNG, 'KEY-VALUE', 'label + box'),
             ('AI chatbot', ico_chat, TEAL, 'VECTOR', 'search by meaning'))
    for i, (name, fn, col, kind, sub) in enumerate(kinds):
        a = prog(t, 0.3 + i * 0.7, 0.4)
        yy = 560 + i * 116
        card(d, yy, yy + 100, col, a)
        fn(d, L + 46, yy + 50, 30, col, a)
        T(d, (L + 100, yy + 50), name, SB(34), INKC, a, 'lm')
        arrow(d, L + 360, yy + 50, L + 430, yy + 50, col, a, 5, 16)
        T(d, (L + 450, yy + 34), kind, D(40), col, a, 'lm')
        T(d, (L + 450, yy + 74), sub, SR(24), GREY, a, 'lm')
    a = prog(t, 2.8, 0.4)
    card(d, 940, 1400, INKC, a)
    T(d, (L + 10, 972), 'SO WHAT IS A DATABASE?', M(26, 800), INDI, a)
    s1, s2 = 'An organized place to keep data', 'so apps can find it, change it and trust it.'
    T(d, (L + 10, 1020), s1, fit(SB, s2, R - L - 20, 38), INKC, a)
    T(d, (L + 10, 1070), s2, fit(SB, s2, R - L - 20, 38), INKC, a)
    a2 = prog(t, 3.8, 0.4)
    s3 = 'A question you ask a database is a QUERY.'
    T(d, (L + 10, 1160), s3, fit(SB, s3, R - L - 20, 36), INDI, a2)
    s4 = 'Different data, different questions, so different kinds.'
    T(d, (L + 10, 1230), s4, fit(SR, s4, R - L - 20, 32), GREY, prog(t, 4.4, 0.4))
    s5 = 'Two big families: relational and non-relational.'
    T(d, (L + 10, 1300), s5, fit(SB, s5, R - L - 20, 34), INKC, prog(t, 5.0, 0.4))


def s_sql(d, t):
    pill(d, L, 326, 'FAMILY 1 OF 2', INDI, 1, M(26, 800), h=52)
    T(d, (L, 394), 'RELATIONAL = SQL', fit(D, 'RELATIONAL = SQL', R - L, 120), INDI, 1)
    pt = 'Data lives in tables, like linked spreadsheets.'
    T(d, (L, 540), pt, fit(SB, pt, R - L, 38), INKC, 1)
    hl = prog(t, 2.6, 0.4)
    rows1 = [('1', 'Ana', 'Austin', prog(t, 0.4, 0.3)), ('2', 'Ben', 'Boston', prog(t, 0.6, 0.3)), ('3', 'Cy', 'Austin', prog(t, 0.8, 0.3))]
    grid_table(d, L, 600, 'CUSTOMERS', ('id', 'name', 'city'), rows1, (70, 140, 170), INDI, prog(t, 0.2, 0.3), hl=(1, hl))
    rows2 = [('101', '2', '$40', prog(t, 1.2, 0.3)), ('102', '1', '$15', prog(t, 1.4, 0.3)), ('103', '2', '$90', prog(t, 1.6, 0.3))]
    grid_table(d, L + 440, 600, 'ORDERS', ('order', 'cust_id', 'total'), rows2, (130, 150, 136), ORNG, prog(t, 1.0, 0.3))
    if hl > 0:   # link: Ben (id 2) -> his orders
        for r in (0, 2):
            y2 = 634 + 46 * (r + 1) + 23
            d.rectangle((L + 443, y2 - 21, L + 440 + 416 - 3, y2 + 21), outline=C(INDI, hl), width=3)
        arrow(d, L + 384, 634 + 46 * 2 + 23, L + 440 + 2, 634 + 46 * 1 + 23, INDI, hl, 4, 14)
        T(d, (MID, 852), 'Linked by id: Ben placed orders 101 and 103', fit(SB, 'Linked by id: Ben placed orders 101 and 103', R - L, 28), INDI, hl, 'mm')
    # typed query
    a = prog(t, 3.6, 0.3)
    if a > 0:
        d.rounded_rectangle((L - 14, 900, R + 14, 1040), 18, fill=C((22, 26, 36), a))
        q = "SELECT name FROM customers WHERE city = 'Austin';"
        T(d, (L + 6, 940), typed(q, t, 3.8, 24), fit(lambda s: M(s, 700), q, R - L - 20, 28), (180, 230, 255), a, 'lm')
        r = prog(t, 6.0, 0.3)
        T(d, (L + 6, 998), '-> Ana, Cy', M(28, 700), (150, 240, 190), r, 'lm')
    a = prog(t, 6.4, 0.4)
    s = 'SQL (Structured Query Language) = how you ask.'
    T(d, (L, 1074), s, fit(SB, s, R - L, 34), INKC, a)
    x = L
    for k, nm in enumerate(('PostgreSQL', 'MySQL', 'SQLite', 'SQL Server', 'Oracle')):
        f = M(20, 800); w = tw(nm, f) + 30
        pill(d, x, 1134, nm, INDI, prog(t, 6.8 + k * 0.15, 0.25), f, h=42); x += w + 10
    a = prog(t, 7.8, 0.4)
    card(d, 1210, 1400, INDI, a)
    T(d, (L + 10, 1238), 'GOOD AT', M(24, 800), INDI, a)
    s = 'Things that must add up exactly.'
    T(d, (L + 10, 1276), s, fit(SB, s, R - L - 20, 40), INKC, a)
    s = 'Money, orders, inventory, bookings.'
    T(d, (L + 10, 1336), s, fit(SR, s, R - L - 20, 32), GREY, prog(t, 8.2, 0.4))


NOSQL = (('DOCUMENT', 'One whole record in one file (JSON).', 'MongoDB', 'Product pages, user profiles'),
         ('KEY-VALUE', 'A label and its box. Super fast lookups.', 'Redis, DynamoDB', 'Shopping carts, logins'),
         ('GRAPH', 'Dots and lines: who is connected to whom.', 'Neo4j', 'Fraud rings, "people you may know"'))


def mini_doc(d, x, y, a):
    lines = ('{ "name": "Ana",', '  "cart": ["mug", "tea"],', '  "vip": true }')
    for k, s in enumerate(lines): T(d, (x, y + k * 26), s, M(19, 700), ORNG, a)


def mini_kv(d, x, y, a):
    pill(d, x, y + 8, 'cart:812', ORNG, a, M(19, 800), h=38)
    arrow(d, x + 136, y + 27, x + 176, y + 27, ORNG, a, 4, 12)
    if a > 0: d.rounded_rectangle((x + 182, y + 4, x + 262, y + 52), 8, outline=C(ORNG, a), width=3)
    T(d, (x + 222, y + 28), '2 items', SR(17), INKC, a, 'mm')


def mini_graph(d, x, y, a, t):
    pts = [(x + 20, y + 40), (x + 100, y + 8), (x + 110, y + 70), (x + 190, y + 36), (x + 250, y + 70)]
    for i, j in ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4)):
        d.line((pts[i], pts[j]), fill=C(ORNG, a * 0.7), width=3)
    hot = int(t * 1.5) % len(pts)
    for k, (px, py) in enumerate(pts):
        r = 13 if k == hot else 10
        d.ellipse((px - r, py - r, px + r, py + r), fill=C(ORNG if k != hot else REDC, a))


def s_nosql(d, t):
    pill(d, L, 326, 'FAMILY 2 OF 2', ORNG, 1, M(26, 800), h=52)
    T(d, (L, 394), 'NON-RELATIONAL', fit(D, 'NON-RELATIONAL', R - L, 120), ORNG, 1)
    pt = '= NoSQL ("not only SQL"). No fixed tables.'
    T(d, (L, 536), pt, fit(SB, pt, R - L, 36), INKC, 1)
    pt2 = 'Data is saved in the shape the app uses. 3 shapes:'
    T(d, (L, 586), pt2, fit(SR, pt2, R - L, 32), GREY, prog(t, 0.2, 0.3))
    for i, (nm, what, ex, seen) in enumerate(NOSQL):
        a = prog(t, 0.8 + i * 2.0, 0.4)
        if a <= 0: continue
        yy = 646 + i * 250 + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 232), 24, fill=C(SOFT[ORNG], a * 0.96))
        badge(d, L + 2, yy + 18, str(i + 1), ORNG, 58, a)
        T(d, (L + 76, yy + 48), nm, D(46), ORNG, a, 'lm')
        T(d, (L + 6, yy + 104), what, fit(SB, what, R - L - 12, 30), INKC, a, 'lm')
        T(d, (L + 6, yy + 150), 'e.g. ' + ex, fit(M, 'e.g. ' + ex, 370, 21), GREY, a, 'lm')
        T(d, (L + 6, yy + 196), seen, fit(SR, seen, 400, 24), INKC, a, 'lm')
        ia = prog(t, 1.4 + i * 2.0, 0.4)
        if i == 0: mini_doc(d, L + 470, yy + 138, ia)
        elif i == 1: mini_kv(d, L + 490, yy + 140, ia)
        else: mini_graph(d, L + 500, yy + 136, ia, t)


CMP = (('SHAPE', 'Fixed tables, set up first', 'Flexible, changes anytime'),
       ('ASK WITH', 'SQL, one shared language', 'Each has its own way'),
       ('GROWS BY', 'Usually a bigger server', 'Adding more servers'),
       ('BEST AT', 'Exact, linked data', 'Huge, fast, changing data'))


def s_compare(d, t):
    T(d, (L, 322), 'SAME SPLIT,', fit(D, 'SAME SPLIT,', R - L, 116), INKC, 1)
    T(d, (L, 440), 'TWO NAMES', fit(D, 'SAME SPLIT,', R - L, 116), INDI, 1)
    a = prog(t, 0.3, 0.4)
    cw = (R - L - 20) / 2
    card(d, 600, 690, INDI, a, L - 14, L + cw)
    card(d, 600, 690, ORNG, a, L + cw + 20, R + 14)
    T(d, (L + cw / 2 - 7, 628), 'SQL', D(40), INDI, a, 'mm')
    T(d, (L + cw / 2 - 7, 668), '= relational', SB(24), INKC, a, 'mm')
    T(d, (L + cw * 1.5 + 27, 628), 'NoSQL', D(40), ORNG, a, 'mm')
    T(d, (L + cw * 1.5 + 27, 668), '= non-relational', SB(24), INKC, a, 'mm')
    for i, (k, l1, r1) in enumerate(CMP):
        a = prog(t, 1.0 + i * 0.8, 0.35)
        yy = 712 + i * 108
        T(d, (MID, yy + 16), k, M(20, 800), GREY, a, 'mm')
        T(d, (L + cw / 2 - 7, yy + 58), l1, fit(SB, l1, cw - 20, 28), INKC, a, 'mm')
        T(d, (L + cw * 1.5 + 27, yy + 58), r1, fit(SB, r1, cw - 20, 28), INKC, a, 'mm')
        if a > 0: d.line((L, yy + 98, R, yy + 98), fill=C((205, 210, 222), a), width=2)
    a = prog(t, 4.6, 0.4)
    card(d, 1160, 1400, GRN, a)
    T(d, (L + 10, 1188), 'TODAY THE LINE IS BLURRY', M(24, 800), GRN, a)
    s = 'PostgreSQL stores JSON documents. MongoDB'
    T(d, (L + 10, 1232), s, fit(SR, s, R - L - 20, 30), INKC, a)
    s2 = 'does all-or-nothing transactions.'
    T(d, (L + 10, 1272), s2, fit(SR, s, R - L - 20, 30), INKC, a)
    s3 = 'Most real apps use both.'
    T(d, (L + 10, 1328), s3, fit(SB, s3, R - L - 20, 38), GRN, prog(t, 5.4, 0.4))


def mini_vec(d, x, y, w, h, a, t):
    """Dots on a map of meaning; the question lands and its nearest neighbours light up."""
    if a <= 0: return
    pts = [(0.12, 0.25), (0.2, 0.7), (0.35, 0.4), (0.7, 0.2), (0.78, 0.35), (0.66, 0.42), (0.9, 0.8), (0.45, 0.85)]
    near = {3, 4, 5}
    q = prog(t, 0.8, 0.6)
    qx, qy = x + w * (0.1 + 0.64 * q), y + h * (0.9 - 0.58 * q)
    for k, (px, py) in enumerate(pts):
        X, Y = x + w * px, y + h * py
        on = k in near and q >= 1
        if on: d.line((qx, qy, X, Y), fill=C(TEAL, a), width=3)
        r = 9
        d.ellipse((X - r, Y - r, X + r, Y + r), fill=C(TEAL if on else (170, 178, 192), a))
    d.ellipse((qx - 12, qy - 12, qx + 12, qy + 12), fill=C(ORNG, a))


MORE = (('VECTOR', 'Finds things by MEANING, not exact words.', '"cheap flights" finds "budget airfare"', 'Pinecone, pgvector, Chroma'),
        ('DATA WAREHOUSE', "All of a company's data, copied in for analysis.", 'Dashboards, reports, AI training data', 'Snowflake, BigQuery'),
        ('TIME-SERIES', 'Readings stamped with a time.', 'Sensors, prices, app speed', 'InfluxDB, TimescaleDB'))


def s_more(d, t):
    T(d, (L, 322), '3 MORE YOU\'LL', fit(D, '3 MORE YOU\'LL', R - L, 116), INKC, 1)
    T(d, (L, 440), 'HEAR IN AI', fit(D, '3 MORE YOU\'LL', R - L, 116), TEAL, 1)
    for i, (nm, what, eg, ex) in enumerate(MORE):
        a = prog(t, 0.4 + i * 2.2, 0.4)
        if a <= 0: continue
        h = 280 if i == 0 else 196
        yy = (600 if i == 0 else 900 + (i - 1) * 214) + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + h), 24, fill=C(SOFT[TEAL], a * 0.96))
        badge(d, L + 2, yy + 16, str(i + 1), TEAL, 56, a)
        T(d, (L + 74, yy + 44), nm, D(44), TEAL, a, 'lm')
        if i == 0:
            T(d, (L + 6, yy + 98), 'Finds things by', SB(30), INKC, a, 'lm')
            T(d, (L + 6, yy + 136), 'MEANING, not', SB(30), INKC, a, 'lm')
            T(d, (L + 6, yy + 174), 'exact words.', SB(30), INKC, a, 'lm')
            T(d, (L + 6, yy + 216), eg, fit(SR, eg, 470, 22), GREY, a, 'lm')
            T(d, (L + 6, yy + 252), ex, fit(M, ex, 470, 20), GREY, a, 'lm')
            mini_vec(d, L + 530, yy + 30, 320, 220, a, t - 0.4)
        else:
            T(d, (L + 6, yy + 100), what, fit(SB, what, R - L - 12, 30), INKC, a, 'lm')
            T(d, (L + 6, yy + 144), eg, fit(SR, eg, 500, 24), GREY, a, 'lm')
            T(d, (R, yy + 144), ex, fit(M, ex, 330, 20), GREY, a, 'rm')


WHY = (('TRAINING DATA', 'Models learn from data pulled out of databases, often with SQL.'),
       ('RAG', 'Chatbots answer from your documents by searching a vector database.'),
       ('AGENTS', 'You ask in English; the AI writes the SQL and runs it.'),
       ('MEMORY', 'Chat history and what an agent remembers live in a database.'))


def s_why(d, t):
    T(d, (L, 322), 'WHY THIS MATTERS', fit(D, 'WHY THIS MATTERS', R - L, 116), INKC, 1)
    T(d, (L, 440), 'FOR AI', fit(D, 'WHY THIS MATTERS', R - L, 116), TEAL, 1)
    pt = 'AI is only as good as the data it can reach.'
    T(d, (L, 598), pt, fit(SB, pt, R - L, 38), INKC, 1)
    # hub: AI in the middle, pulling from a drum (loops)
    for i, (nm, txt) in enumerate(WHY):
        a = prog(t, 0.6 + i * 1.6, 0.4)
        if a <= 0: continue
        yy = 660 + i * 182 + (1 - a) * 12
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 166), 22, fill=C(SOFT[TEAL], a * 0.96))
        badge(d, L + 2, yy + 18, str(i + 1), TEAL, 54, a)
        T(d, (L + 72, yy + 45), nm, D(40), TEAL, a, 'lm')
        ws = wrap(txt, SR(28), R - L - 20)
        for k, ln in enumerate(ws[:2]): T(d, (L + 6, yy + 96 + k * 36), ln, SR(28), INKC, a, 'lm')
    a = prog(t, 7.4, 0.4)
    s = "Data jobs and AI jobs both start here."
    T(d, (MID, 1400), s, fit(SB, s, R - L, 32), INDI, a, 'mm')


GAME = (('Move $500 from savings to checking', 'RELATIONAL', INDI, 'It has to add up exactly, every time.'),
        ('A store where every product has different details', 'DOCUMENT', ORNG, 'Each item keeps its own shape.'),
        ('A chatbot finding the right page in 1,000 manuals', 'VECTOR', TEAL, 'It matches meaning, not exact words.'),
        ('Spot a ring of fake accounts', 'GRAPH', PURP, 'It follows who is connected to whom.'))


def s_game(d, t):
    T(d, (L, 322), 'WHICH DATABASE?', fit(D, 'WHICH DATABASE?', R - L, 120), INKC, 1)
    pt = '4 jobs. Guess before the answer pops up.'
    T(d, (L, 470), pt, fit(SB, pt, R - L, 36), GREY, 1)
    for i, (job, ans, col, why) in enumerate(GAME):
        s0 = 0.3 + i * 2.6
        a = prog(t, s0, 0.35)
        if a <= 0: continue
        yy = 530 + i * 218
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 202), 22, fill=C(SOFT[col] if t > s0 + 1.4 else SOFT[INKC], a * 0.96))
        badge(d, L + 2, yy + 16, str(i + 1), INKC, 50, a)
        T(d, (L + 68, yy + 41), job, fit(SB, job, R - L - 80, 30), INKC, a, 'lm')
        # countdown dots, then the answer
        ra = prog(t, s0 + 1.4, 0.3)
        if ra <= 0:
            k = int((t - s0) / 0.45)
            for j in range(3):
                d.ellipse((L + 10 + j * 34, yy + 100, L + 32 + j * 34, yy + 122), fill=C(GREY if j <= k else (200, 205, 216), a))
        pill(d, L + 4, yy + 86, ans, col, ra, M(28, 800), h=52)
        T(d, (L + 6, yy + 170), why, fit(SR, why, R - L - 12, 28), INKC, prog(t, s0 + 1.8, 0.3), 'lm')


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', INDI, 1, solid=int(t * 2) % 2 == 0, f=M(30, 800))
    T(d, (L, 396), 'DATABASES FOR AI', fit(D, 'DATABASES FOR AI', R - L, 116), INKC, 1)
    rows = (('RELATIONAL', INDI, 'SQL. Tables. Must add up.'),
            ('DOCUMENT', ORNG, 'One record, one file'),
            ('KEY-VALUE', ORNG, 'Label + box. Fast.'),
            ('GRAPH', PURP, 'Who connects to whom'),
            ('VECTOR', TEAL, 'Search by meaning (RAG)'),
            ('LEARN FIRST', GRN, 'SQL. It shows up everywhere.'))
    y = 540
    for i, (k, col, v) in enumerate(rows):
        a = prog(t, 0.2 + i * 0.35, 0.3)
        pill(d, L, y, k, col, a, M(21, 800), h=46)
        T(d, (L + 250, y + 23), v, fit(SB, v, R - L - 250, 30), INKC, a, 'lm')
        y += 70
    a = prog(t, 2.6, 0.35)
    T(d, (MID, 1010), 'WHICH WILL YOU LEARN FIRST?', fit(D, 'WHICH WILL YOU LEARN FIRST?', R - L, 80), INKC, a, 'mm')
    opts = (('A  SQL', INDI), ('B  VECTOR', TEAL), ('C  GRAPH', PURP))
    f = M(26, 800); ws = [tw(o, f) + 36 for o, _ in opts]; x = MID - (sum(ws) + 28) / 2
    for i, (o, col) in enumerate(opts):
        pill(d, x, 1086, o, col, prog(t, 3.0 + i * 0.2, 0.25), f, h=54); x += ws[i] + 14
    T(d, (MID, 1210), 'Comment A, B or C', SB(42), INKC, prog(t, 3.8, 0.3), 'mm')
    s = 'Quiz answer: B. Bank, cart and chatbot each use a different kind.'
    T(d, (MID, 1290), s, fit(SR, s, R - L, 26), GREY, prog(t, 4.2, 0.3), 'mm')


DUR = [7.0, 10.0, 13.5, 11.0, 10.0, 9.5, 12.5, 15.5, 9.5]
SCENES = [s_hook, s_answer, s_sql, s_nosql, s_compare, s_more, s_why, s_game, s_cheat]
