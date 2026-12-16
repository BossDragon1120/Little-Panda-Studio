"""AI Concepts training video: DATABASES FOR AI, for someone new to AI and data science (draft v2, 2026-12-16).

Dana's brief: a training on databases for someone new to AI and new to data science. Explain SQL vs NoSQL,
relational vs non-relational, some other types, and why it matters when you're upskilling in AI.
v2 (Dana): no quiz at the start; teach through a story and explain it better.

Story: Maya's bakery (made up), one database at a time.
  1 hook: Maya logs orders in a spreadsheet; orders pour in (12 -> 50,000)
  2 ch.1 the spreadsheet breaks (3 ways) -> so she gets a database; what a query is
  3 ch.2 relational = SQL: customers + orders tables linked by id, a query typed out, why it fits money
  4 ch.3 she goes online: NoSQL shapes (document = product pages, key-value = carts, graph = "also bought")
  5 SQL vs NoSQL: same split, two names; Maya uses both
  6 ch.4 she adds AI: vector (gluten-free chatbot), data warehouse (forecast), time-series (oven sensors)
  7 payoff: she asks in English, an agent writes the SQL; why databases matter for AI (4 ways)
  8 Maya's data map (cheat sheet) + "learn SQL first" + comment ask

Look: house frosted panel over Dana's braided bread photo (rotated so the loaves run top to bottom).
v3 (Dana): a little slower (speed 0.72) and the bread photo.
v4 (Dana): bread bigger. The photo is zoomed 1.3x around (0.48, 0.52) before rendering:
  python3 -c "from PIL import Image; im=Image.open('assets/photos/braided-bread.jpg'); s=1920/im.height*1.3; r=im.resize((int(im.width*s),int(im.height*s))); l=int(r.width*.48-540); t=int(r.height*.52-960); r.crop((l,t,l+1080,t+1920)).save('/tmp/bg.jpg')"
  then render with BG=/tmp/bg.jpg
Render:
  BG=assets/photos/braided-bread.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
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
# v5 (Dana: text too small, make the whole box bigger): the panel fills more of the screen (about 20% bigger).
# It reaches x ~1000, near TikTok's right-side buttons, and y 1540, just above the caption.
ce.SAFE = (40, 320, 1040, 1540)
META = {'series': 'AI CONCEPTS', 'course_tag': 'DATABASES 101', 'output': 'databases-silent.mp4',
        'start_in': 0.3, 'speed': 0.72}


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
    T(d, (x, y), name, M(24, 800), col, a)
    y += 34
    d.rounded_rectangle((x, y, x + w, y + rh * (len(rows) + 1)), 10, fill=C(WHITE, a), outline=C(col, a), width=3)
    d.rounded_rectangle((x, y, x + w, y + rh), 10, fill=C(col, a))
    cx = x
    for c, cw in zip(cols, widths):
        T(d, (cx + 12, y + rh / 2), c, fit(lambda s: M(s, 800), c, cw - 16, 22), WHITE, a, 'lm'); cx += cw
    for i, r in enumerate(rows):
        ra = a * (r[-1] if isinstance(r[-1], float) else 1)
        vals = r[:-1] if isinstance(r[-1], float) else r
        yy = y + rh * (i + 1)
        if hl is not None and i == hl[0] and hl[1] > 0:
            d.rectangle((x + 3, yy + 2, x + w - 3, yy + rh - 2), fill=C(SOFT[col], hl[1]))
        cx = x
        for v, cw in zip(vals, widths):
            T(d, (cx + 12, yy + rh / 2), v, fit(SR, v, cw - 16, 27), INKC, ra, 'lm'); cx += cw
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


def mini_doc(d, x, y, a):
    lines = ('{ "item": "Birthday cake",', '  "sizes": ["6in", "9in"] }')
    for k, s in enumerate(lines): T(d, (x, y + k * 26), s, M(21, 700), ORNG, a)


def mini_kv(d, x, y, a):
    pill(d, x, y + 8, 'cart:812', ORNG, a, M(21, 800), h=40)
    arrow(d, x + 136, y + 27, x + 176, y + 27, ORNG, a, 4, 12)
    if a > 0: d.rounded_rectangle((x + 182, y + 4, x + 282, y + 54), 8, outline=C(ORNG, a), width=3)
    T(d, (x + 232, y + 29), '2 items', SB(21), INKC, a, 'mm')


def mini_graph(d, x, y, a, t):
    pts = [(x + 20, y + 40), (x + 100, y + 8), (x + 110, y + 70), (x + 190, y + 36), (x + 250, y + 70)]
    for i, j in ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4)):
        d.line((pts[i], pts[j]), fill=C(ORNG, a * 0.7), width=3)
    hot = int(t * 1.5) % len(pts)
    for k, (px, py) in enumerate(pts):
        r = 13 if k == hot else 10
        d.ellipse((px - r, py - r, px + r, py + r), fill=C(ORNG if k != hot else REDC, a))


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


# ---------- the story: Maya's bakery ----------
def sheet(d, x, y, w, rows_shown, t, a=1, rh=40, crowd=0.0):
    """A spreadsheet with order rows streaming in from the bottom."""
    if a <= 0: return
    h = rh * (rows_shown + 1)
    d.rounded_rectangle((x, y, x + w, y + h), 12, fill=C(WHITE, a), outline=C(GRN, a), width=3)
    d.rounded_rectangle((x, y, x + w, y + rh), 12, fill=C(GRN, a))
    for k, c in enumerate(('#', 'customer', 'item', 'paid')):
        T(d, (x + 14 + k * w / 4, y + rh / 2), c, M(20, 800), WHITE, a, 'lm')
    items = ('Croissant', 'Sourdough', 'Cake', 'Muffin', 'Baguette', 'Cookies', 'Bagel')
    names = ('Ana', 'Ben', 'Cy', 'Dee', 'Eli', 'Fay', 'Gus', 'Hal')
    n = int(t * 6)                              # rows keep arriving
    off = (t * 6) % 1
    for r in range(rows_shown + 1):
        idx = n - rows_shown + r
        if idx < 0: continue
        yy = y + rh * (r + 1) - off * rh
        if yy < y + rh - 1 or yy > y + h - rh + 1: continue
        vals = (str(idx + 1), names[idx % 8], items[idx % 7], f'${4 + idx % 9}')
        for k, v in enumerate(vals):
            T(d, (x + 14 + k * w / 4, yy + rh / 2), v, SR(23), INKC, a, 'lm')
        d.line((x + 4, yy + rh, x + w - 4, yy + rh), fill=C((214, 218, 228), a), width=1)


def s_hook(d, t):
    big = fit(D, 'DATABASES', R - L, 210)
    T(d, (L, 316), 'DATABASES', big, INKC, 1)
    T(d, (L, 540), 'FOR AI', fit(D, 'FOR AI', 400, 120), INDI, 1)
    s = 'The story of one bakery.'
    T(d, (L + 420, 600), s, fit(SB, s, R - L - 420, 32), GREY, 1, 'lm')
    s = 'Meet Maya. She opens a bakery and'
    T(d, (L, 700), s, fit(SB, s, R - L, 36), INKC, 1)
    s2 = 'logs every order in a spreadsheet.'
    T(d, (L, 746), s2, fit(SB, s, R - L, 36), INKC, 1)
    sheet(d, L, 820, R - L, 8, t + 1.6)
    cnt = int(12 + (min(t, 6) / 6) ** 2 * 49988)
    pill(d, R, 1214, f'{cnt:,} orders', ORNG if cnt > 5000 else GRN, 1, M(24, 800), 'r', 48)
    T(d, (L, 1300), 'Then business takes off...', SB(40), INKC, prog(t, 1.2, 0.3))


BREAKS = (('Two people edit at once', 'One of their changes gets lost.'),
          ('50,000 rows', 'Finding one order takes forever.'),
          ('One wrong paste', 'The totals quietly stop adding up.'))


def s_break(d, t):
    pill(d, L, 326, 'CHAPTER 1', REDC, 1, M(26, 800), h=52)
    T(d, (L, 394), 'THE SPREADSHEET', fit(D, 'THE SPREADSHEET', R - L, 116), INKC, 1)
    T(d, (L, 510), 'BREAKS', fit(D, 'THE SPREADSHEET', R - L, 116), REDC, 1)
    for i, (h, why) in enumerate(BREAKS):
        a = prog(t, 0.4 + i * 1.0, 0.4)
        if a <= 0: continue
        yy = 652 + i * 120 + (1 - a) * 12
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 106), 22, fill=C(SOFT[REDC], a * 0.96))
        badge(d, L + 2, yy + 22, str(i + 1), REDC, 56, a)
        T(d, (L + 76, yy + 34), h, fit(SB, h, R - L - 90, 32), INKC, a, 'lm')
        T(d, (L + 76, yy + 76), why, fit(SR, why, R - L - 90, 29), GREY, a, 'lm')
    a = prog(t, 3.8, 0.4)
    card(d, 1028, 1400, INDI, a)
    T(d, (L + 10, 1058), 'SO SHE GETS A DATABASE', M(26, 800), INDI, a)
    cyl(d, R - 50, 1110, 80, 86, INDI, a)
    s1, s2 = 'An organized place to keep data', 'so many people and apps can find it,'
    s3 = 'change it and trust it.'
    for k, ss in enumerate((s1, s2, s3)):
        T(d, (L + 10, 1104 + k * 46), ss, fit(SB, s2, R - L - 140, 34), INKC, a)
    s4 = 'A question you ask it is called a QUERY.'
    T(d, (L + 10, 1310), s4, fit(SB, s4, R - L - 20, 34), INDI, prog(t, 4.8, 0.4))


def s_sql(d, t):
    pill(d, L, 326, 'CHAPTER 2', INDI, 1, M(26, 800), h=52)
    T(d, (L, 394), 'RELATIONAL = SQL', fit(D, 'RELATIONAL = SQL', R - L, 120), INDI, 1)
    pt = 'She splits her data into tables that link.'
    T(d, (L, 540), pt, fit(SB, pt, R - L, 38), INKC, 1)
    hl = prog(t, 2.6, 0.4)
    rows1 = [('1', 'Ana', 'Austin', prog(t, 0.4, 0.3)), ('2', 'Ben', 'Boston', prog(t, 0.6, 0.3)), ('3', 'Cy', 'Austin', prog(t, 0.8, 0.3))]
    grid_table(d, L, 600, 'CUSTOMERS', ('id', 'name', 'city'), rows1, (70, 140, 170), INDI, prog(t, 0.2, 0.3), hl=(1, hl))
    rows2 = [('101', '2', 'Cake', prog(t, 1.2, 0.3)), ('102', '1', 'Bagel', prog(t, 1.4, 0.3)), ('103', '2', 'Muffin', prog(t, 1.6, 0.3))]
    grid_table(d, L + 440, 600, 'ORDERS', ('order', 'cust_id', 'item'), rows2, (130, 150, 136), ORNG, prog(t, 1.0, 0.3))
    if hl > 0:
        for r in (0, 2):
            y2 = 634 + 46 * (r + 1) + 23
            d.rectangle((L + 443, y2 - 21, L + 440 + 416 - 3, y2 + 21), outline=C(INDI, hl), width=3)
        arrow(d, L + 384, 634 + 46 * 2 + 23, L + 440 + 2, 634 + 46 * 1 + 23, INDI, hl, 4, 14)
        s = "Ben's name is saved once. His orders point to his id."
        T(d, (MID, 852), s, fit(SB, s, R - L, 28), INDI, hl, 'mm')
    a = prog(t, 3.8, 0.3)
    if a > 0:
        T(d, (L, 892), 'She asks with SQL (Structured Query Language):', fit(SB, 'She asks with SQL (Structured Query Language):', R - L, 28), GREY, a)
        d.rounded_rectangle((L - 14, 934, R + 14, 1064), 18, fill=C((22, 26, 36), a))
        q = "SELECT name FROM customers WHERE city = 'Austin';"
        T(d, (L + 6, 972), typed(q, t, 4.0, 24), fit(lambda s: M(s, 700), q, R - L - 20, 28), (180, 230, 255), a, 'lm')
        T(d, (L + 6, 1026), '-> Ana, Cy', M(28, 700), (150, 240, 190), prog(t, 6.2, 0.3), 'lm')
    x = L
    for k, nm in enumerate(('PostgreSQL', 'MySQL', 'SQLite', 'SQL Server', 'Oracle')):
        f = M(23, 800); w = tw(nm, f) + 26
        pill(d, x, 1086, nm, INDI, prog(t, 6.6 + k * 0.15, 0.25), f, h=48); x += w + 8
    a = prog(t, 7.6, 0.4)
    card(d, 1166, 1400, INDI, a)
    T(d, (L + 10, 1194), 'WHY THIS FITS', M(24, 800), INDI, a)
    s = 'Her money has to add up exactly.'
    T(d, (L + 10, 1234), s, fit(SB, s, R - L - 20, 40), INKC, a)
    s = 'Tables + rules = payments, orders and stock'
    s2 = 'stay correct, even with 3 staff at once.'
    T(d, (L + 10, 1296), s, fit(SR, s, R - L - 20, 30), GREY, prog(t, 8.0, 0.4))
    T(d, (L + 10, 1338), s2, fit(SR, s, R - L - 20, 30), GREY, prog(t, 8.0, 0.4))


NOSQL = (('DOCUMENT', 'Product pages. A cake has sizes and flavors,', 'a gift card just has an amount. Each keeps its own shape.', 'MongoDB'),
         ('KEY-VALUE', "Each shopper's cart: a label and its box.", 'Thousands of shoppers, instant lookups.', 'Redis, DynamoDB'),
         ('GRAPH', '"People who bought croissants also bought jam."', 'Dots and lines: what connects to what.', 'Neo4j'))


def s_nosql(d, t):
    pill(d, L, 326, 'CHAPTER 3', ORNG, 1, M(26, 800), h=52)
    T(d, (L, 394), 'SHE GOES ONLINE', fit(D, 'SHE GOES ONLINE', R - L, 120), ORNG, 1)
    pt = 'Some data no longer fits neat tables.'
    T(d, (L, 536), pt, fit(SB, pt, R - L, 36), INKC, 1)
    pt2 = 'Enter NON-RELATIONAL, or NoSQL ("not only SQL"):'
    T(d, (L, 586), pt2, fit(SB, pt2, R - L, 30), ORNG, prog(t, 0.2, 0.3))
    for i, (nm, l1, l2, ex) in enumerate(NOSQL):
        a = prog(t, 0.8 + i * 2.0, 0.4)
        if a <= 0: continue
        yy = 646 + i * 250 + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + 232), 24, fill=C(SOFT[ORNG], a * 0.96))
        badge(d, L + 2, yy + 18, str(i + 1), ORNG, 58, a)
        T(d, (L + 76, yy + 48), nm, D(46), ORNG, a, 'lm')
        T(d, (R, yy + 48), ex, fit(lambda s: M(s, 800), ex, 340, 28), ORNG, a, 'rm')
        T(d, (L + 6, yy + 104), l1, fit(SB, l1, R - L - 12, 30), INKC, a, 'lm')
        T(d, (L + 6, yy + 146), l2, fit(SR, l2, 440 if i else R - L - 12, 28), GREY, a, 'lm')
        ia = prog(t, 1.4 + i * 2.0, 0.4)
        if i == 0: mini_doc(d, L + 520, yy + 178, ia)
        elif i == 1: mini_kv(d, L + 490, yy + 140, ia)
        else: mini_graph(d, L + 500, yy + 136, ia, t)


CMP = (('SHAPE', 'Fixed tables, set up first', 'Flexible, changes anytime'),
       ('ASK WITH', 'SQL, one shared language', 'Each has its own way'),
       ('GROWS BY', 'Usually a bigger server', 'Adding more servers'),
       ('BEST AT', 'Exact, linked data', 'Huge, fast, changing data'))


def s_compare(d, t):
    T(d, (L, 322), 'SQL VS NOSQL:', fit(D, 'SQL VS NOSQL:', R - L, 116), INKC, 1)
    T(d, (L, 440), 'SAME SPLIT, 2 NAMES', fit(D, 'SAME SPLIT, 2 NAMES', R - L, 116), INDI, 1)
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
        T(d, (MID, yy + 16), k, M(24, 800), GREY, a, 'mm')
        T(d, (L + cw / 2 - 7, yy + 58), l1, fit(SB, l1, cw - 20, 28), INKC, a, 'mm')
        T(d, (L + cw * 1.5 + 27, yy + 58), r1, fit(SB, r1, cw - 20, 28), INKC, a, 'mm')
        if a > 0: d.line((L, yy + 98, R, yy + 98), fill=C((205, 210, 222), a), width=2)
    a = prog(t, 4.6, 0.4)
    card(d, 1160, 1400, GRN, a)
    T(d, (L + 10, 1188), 'SO WHICH ONE DID MAYA PICK?', M(24, 800), GRN, a)
    s = 'Both. Her payments live in SQL, her shop in NoSQL.'
    T(d, (L + 10, 1234), s, fit(SB, s, R - L - 20, 32), INKC, a)
    s2 = 'Most real apps mix them, and the line keeps blurring.'
    T(d, (L + 10, 1284), s2, fit(SR, s2, R - L - 20, 28), GREY, prog(t, 5.2, 0.4))
    s3 = '(PostgreSQL stores documents too.)'
    T(d, (L + 10, 1330), s3, fit(SR, s3, R - L - 20, 26), GREY, prog(t, 5.2, 0.4))


MORE = (('VECTOR', 'Her chatbot gets "anything gluten-free?"', 'Pinecone, pgvector'),
        ('DATA WAREHOUSE', '2 years of sales, so AI can forecast Saturday.', 'Snowflake, BigQuery'),
        ('TIME-SERIES', 'Oven temperature, every second.', 'InfluxDB, TimescaleDB'))


def s_ai(d, t):
    pill(d, L, 326, 'CHAPTER 4', TEAL, 1, M(26, 800), h=52)
    T(d, (L, 394), 'SHE ADDS AI', fit(D, 'SHE ADDS AI', R - L, 120), TEAL, 1)
    pt = 'Each AI job needs its own kind of database.'
    T(d, (L, 536), pt, fit(SB, pt, R - L, 36), INKC, 1)
    for i, (nm, what, ex) in enumerate(MORE):
        a = prog(t, 0.4 + i * 2.4, 0.4)
        if a <= 0: continue
        h = 330 if i == 0 else 176
        yy = (596 if i == 0 else 942 + (i - 1) * 192) + (1 - a) * 14
        d.rounded_rectangle((L - 14, yy, R + 14, yy + h), 24, fill=C(SOFT[TEAL], a * 0.96))
        badge(d, L + 2, yy + 16, str(i + 1), TEAL, 56, a)
        T(d, (L + 74, yy + 44), nm, D(44), TEAL, a, 'lm')
        T(d, (R, yy + 44), ex, fit(lambda s: M(s, 800), ex, 360, 28), TEAL, a, 'rm')
        if i == 0:
            T(d, (L + 6, yy + 100), what, fit(SB, what, R - L - 12, 30), INKC, a, 'lm')
            for k, ln in enumerate(('It searches by MEANING,', 'not exact words. It finds', 'the "made without wheat', 'flour" recipe.')):
                T(d, (L + 6, yy + 150 + k * 38), ln, SR(28), INKC, prog(t, 1.0, 0.4), 'lm')
            mini_vec(d, L + 520, yy + 100, 320, 210, a, t - 0.6)
        else:
            T(d, (L + 6, yy + 104), what, fit(SB, what, R - L - 12, 30), INKC, a, 'lm')
            sub = ('Every sale ever, in one place built for analysis.', 'Readings stamped with a time, for spotting trouble.')[i - 1]
            T(d, (L + 6, yy + 146), sub, fit(SR, sub, R - L - 12, 29), GREY, a, 'lm')


def s_agent(d, t):
    pill(d, L, 326, 'THE PAYOFF', INDI, 1, M(26, 800), h=52)
    T(d, (L, 394), 'SHE JUST ASKS', fit(D, 'SHE JUST ASKS', R - L, 120), INDI, 1)
    a = prog(t, 0.2, 0.3)
    q = 'How many croissants did we sell last Saturday?'
    if a > 0:
        d.rounded_rectangle((L + 120, 548, R + 14, 648), 26, fill=C(INDI, a))
        T(d, (L + 140, 598), q, fit(SB, q, R - L - 150, 30), WHITE, a, 'lm')
    a = prog(t, 1.2, 0.3)
    if a > 0:
        T(d, (L, 676), 'AI AGENT WRITES THE SQL', M(26, 800), TEAL, a)
        d.rounded_rectangle((L - 14, 710, R + 14, 870), 18, fill=C((22, 26, 36), a))
        q1 = "SELECT COUNT(*) FROM orders"
        q2 = "WHERE item = 'Croissant' AND day = 'Sat';"
        T(d, (L + 6, 750), typed(q1, t, 1.4, 22), M(28, 700), (180, 230, 255), a, 'lm')
        T(d, (L + 6, 800), typed(q2, t, 2.7, 22), fit(lambda s: M(s, 700), q2, R - L - 20, 28), (180, 230, 255), a, 'lm')
    a = prog(t, 4.8, 0.3)
    if a > 0:
        d.rounded_rectangle((L - 14, 896, L + 330, 980), 26, fill=C(SOFT[TEAL], a))
        T(d, (L + 12, 938), '212 croissants', SB(34), TEAL, a, 'lm')
    a = prog(t, 5.6, 0.4)
    s = 'AI is only as good as the data it can reach.'
    T(d, (L, 1020), s, fit(SB, s, R - L, 36), INKC, a)
    rows = (('TRAINING', 'Models learn from data pulled out of databases.'),
            ('RAG', 'Chatbots look up answers in a vector database.'),
            ('AGENTS', 'AI writes the query, like the one above.'),
            ('MEMORY', 'What an AI remembers is saved in a database.'))
    for i, (k, v) in enumerate(rows):
        a = prog(t, 6.2 + i * 0.5, 0.35)
        yy = 1086 + i * 80
        pill(d, L, yy, k, TEAL, a, M(23, 800), h=48)
        T(d, (L + 190, yy + 23), v, fit(SR, v, R - L - 190, 28), INKC, a, 'lm')


MAP = (('Payments + orders', 'RELATIONAL (SQL)', INDI),
       ('Product pages', 'DOCUMENT', ORNG),
       ('Shopping carts', 'KEY-VALUE', ORNG),
       ('"Also bought"', 'GRAPH', PURP),
       ('Chatbot search', 'VECTOR', TEAL),
       ('Sales history', 'DATA WAREHOUSE', TEAL),
       ('Oven sensors', 'TIME-SERIES', TEAL))


def s_cheat(d, t):
    chip(d, L, 330, 'SCREENSHOT THIS', INDI, 1, solid=int(t * 2) % 2 == 0, f=M(30, 800))
    T(d, (L, 396), "MAYA'S DATA MAP", fit(D, "MAYA'S DATA MAP", R - L, 116), INKC, 1)
    y = 542
    for i, (job, kind, col) in enumerate(MAP):
        a = prog(t, 0.2 + i * 0.3, 0.3)
        T(d, (L, y + 23), job, fit(SB, job, 360, 30), INKC, a, 'lm')
        arrow(d, L + 370, y + 23, L + 420, y + 23, col, a, 4, 12)
        pill(d, L + 436, y, kind, col, a, M(25, 800), h=50)
        y += 66
    a = prog(t, 2.6, 0.35)
    card(d, 1016, 1130, GRN, a)
    T(d, (L + 10, 1048), 'NEW TO ALL THIS? LEARN SQL FIRST.', fit(lambda s: M(s, 800), 'NEW TO ALL THIS? LEARN SQL FIRST.', R - L - 20, 28), GRN, a)
    s = 'It shows up in data jobs and AI jobs alike.'
    T(d, (L + 10, 1094), s, fit(SR, s, R - L - 20, 28), INKC, a)
    T(d, (MID, 1210), 'What would YOUR business store?', fit(SB, 'What would YOUR business store?', R - L, 40), INKC, prog(t, 3.4, 0.3), 'mm')
    T(d, (MID, 1270), 'Tell me in the comments 👇'.replace(' 👇', ''), SR(32), GREY, prog(t, 3.8, 0.3), 'mm')


DUR = [8.0, 11.5, 15.0, 12.0, 11.0, 12.5, 14.5, 10.5]
SCENES = [s_hook, s_break, s_sql, s_nosql, s_compare, s_ai, s_agent, s_cheat]
