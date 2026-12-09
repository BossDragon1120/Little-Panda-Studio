"""Webhooks vs. polling, for a layman (AI CONCEPTS). 2-slide post Dana asked for on 2026-12-09
("make a training about webhooks and pulling"), on Dana's Golden Gate / Crissy Field footbridge photo.

Fun device: quiz. Slide 1 shows two ways to find out your food is ready: A) keep walking up to the
counter asking "Is it ready?" (polling), B) take the restaurant buzzer and wait for it to go off
(webhook). "Which one is smarter? Comment A or B." Slide 2 answers it and ties both to real apps.

Look: "order-ticket": a cream restaurant order ticket (perforated top, ticket number, zig-zag bottom)
floating over Dana's bright photo. Palette pulled from the photo: Golden Gate orange, bay slate blue,
golden-hill sand. The photo is placed so the bridge and footbridge show above the ticket; the calm
water below is stretched to fill the rest of the frame (nothing is covered by moving the ticket).

Sources (fact check in the episode / caption file):
  - Zapier, "How Zap triggers work": polling triggers = "Zapier periodically asks your app for data";
    interval depends on plan (Free 15 min, Professional 2 min, Team/Enterprise 1 min). Instant
    triggers: "apps automatically send new data as each trigger event occurs, using webhooks."
    https://help.zapier.com/hc/en-us/articles/8496244568589
  - Stripe, "Receive Stripe events in your webhook endpoint": you register a publicly accessible HTTPS
    URL; Stripe "pushes real-time data to it when events happen" (e.g. payment_intent.succeeded);
    in live mode it retries failed deliveries "for up to three days". https://docs.stripe.com/webhooks
Render (2 slides):
  MIN_SLIDES=2 BG=<photo> python3 ../explainer_carousel.py webhooks_polling.py --out out/webhooks
"""
import os
from PIL import ImageFilter, ImageEnhance
from explainer_carousel import *

FD = os.environ.get('FONT_DIR', os.path.expanduser('~/dd-fonts'))
def AN(s): return ImageFont.truetype(f'{FD}/fontsource-anton/files/anton-latin-400-normal.woff', s)

PAPER, INKC, GREY, RULE = (253, 250, 242), (24, 30, 46), (104, 108, 120), (226, 220, 206)
ORANGE, SLATE, SAND = (196, 58, 36), (52, 92, 138), (204, 168, 112)
SOFTO, SOFTS = (252, 232, 222), (228, 236, 246)
L, R = 70, 1010
BOX = (30, 200, 1050, 1520)


def base():
    p = os.environ.get('BG')
    if p and os.path.exists(p):
        im = ImageOps.exif_transpose(Image.open(p)).convert('RGB')
        im = ImageEnhance.Contrast(im).enhance(1.18); im = ImageEnhance.Color(im).enhance(1.15)
        s = W / im.width; im = im.resize((W, int(im.height * s)))
        dy = int(os.environ.get('PHOTO_DY', -290))           # lift the photo so the bridge sits above the ticket
        bg = Image.new('RGB', (W, H))
        bg.paste(im, (0, dy))
        bot = dy + im.height
        if bot < H:                                           # extend the calm water to the bottom edge
            strip = im.crop((0, im.height - 260, W, im.height)).resize((W, H - bot + 260))
            bg.paste(strip, (0, bot - 260))
            bg = bg.filter(ImageFilter.GaussianBlur(0))
        bg = bg.convert('RGBA')
    else:
        bg = Image.new('RGB', (W, H)); d0 = ImageDraw.Draw(bg)
        for y in range(H):
            k = y / H; d0.line((0, y, W, y), fill=tuple(int(a + (b - a) * k) for a, b in zip((214, 232, 252), (176, 188, 196))))
        bg = bg.convert('RGBA')
    x0, y0, x1, y1 = fit_safe(BOX); x0 -= 20; x1 += 20; y0 -= 24; y1 += 30
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x0, y0 + 14, x1, y1 + 14), fill=(20, 30, 50, 110))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(bg)
    # ticket body with a zig-zag bottom edge
    z = 16; pts = [(x0, y0), (x1, y0), (x1, y1 - z)]
    x = x1; up = False
    while x > x0:
        x -= z; pts.append((max(x, x0), y1 - (z if up else 0))); up = not up
    pts.append((x0, y1 - z))
    d.polygon(pts, fill=PAPER + (250,))
    # perforation holes near the top
    for xx in range(x0 + 18, x1 - 10, 26):
        d.ellipse((xx - 4, y0 + 16 - 4, xx + 4, y0 + 16 + 4), fill=(222, 214, 198, 255))
    return bg


def chrome(d, i, n):
    T(d, (L, 238), 'AI CONCEPTS', M(32, 800), INKC, 1, 'lm')
    T(d, (R, 238), f'ORDER #{i + 1} of {n}', M(30, 700), ORANGE, 1, 'rm')
    for xx in range(L, R, 22): d.line((xx, 282, xx + 11, 282), fill=GREY, width=3)


META = {'series': 'AI CONCEPTS', 'output': 'out/webhooks', 'base': base, 'chrome': chrome, 'box': BOX}


def bubble(d, x, y, text, f, side, fill, col, pad=(22, 12)):
    """Chat-style speech bubble. side 'l' = x is left edge, 'r' = x is right edge. Returns bottom y."""
    w = tw(text, f) + 2 * pad[0]; h = f.size * 1.25 + 2 * pad[1]
    x0 = x if side == 'l' else x - w
    d.rounded_rectangle((x0, y, x0 + w, y + h), int(h / 2), fill=fill)
    tx = x0 + 18 if side == 'l' else x0 + w - 18
    d.polygon([(tx - 10, y + h - 6), (tx + 10, y + h - 6), (tx + (-16 if side == 'l' else 16), y + h + 12)], fill=fill)
    T(d, (x0 + w / 2, y + h / 2 + 2), text, f, col, 1, 'mm')
    return y + h


def pager(d, cx, cy, s=1.0):
    """A restaurant buzzer: dark puck, lit red ring of lights, buzz marks."""
    r = 110 * s
    for k, a in ((3, 26), (2, 18)):
        g = (r + 46 * k * s)
    d.rounded_rectangle((cx - r, cy - r, cx + r, cy + r), int(42 * s), fill=(36, 40, 52))
    d.rounded_rectangle((cx - r + 14 * s, cy - r + 14 * s, cx + r - 14 * s, cy + r - 14 * s), int(32 * s), outline=(70, 76, 92), width=int(4 * s))
    import math
    for k in range(12):
        a = k * math.pi / 6; px, py = cx + 66 * s * math.cos(a), cy + 66 * s * math.sin(a)
        d.ellipse((px - 11 * s, py - 11 * s, px + 11 * s, py + 11 * s), fill=(255, 92, 64))
    d.ellipse((cx - 30 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s), fill=(255, 200, 120))
    # buzz marks
    for side in (-1, 1):
        for k in range(3):
            x = cx + side * (r + 26 * s + k * 22 * s)
            d.line((x, cy - (40 - k * 4) * s, x + side * 10 * s, cy - (14 - k * 2) * s, x, cy + 12 * s, x + side * 10 * s, cy + (38 - k * 4) * s),
                   fill=ORANGE, width=int(6 * s), joint='curve')


def pill(d, x, cy, text, col, anchor='r'):
    """Solid label chip (PULL / PUSH). anchor 'r': x is the right edge; 'l': x is the left edge. Returns the right edge."""
    f = M(30, 800); w = tw(text, f) + 36; x0 = x - w if anchor == 'r' else x
    d.rounded_rectangle((x0, cy - 24, x0 + w, cy + 24), 24, fill=col)
    T(d, (x0 + w / 2, cy + 1), text, f, PAPER, 1, 'mm')
    return x0 + w


def s_hook(d, t):
    T(d, (L, 300), 'WEBHOOKS', fit(AN, 'WEBHOOKS', R - L, 230), ORANGE, 1)
    T(d, (L, 560), 'vs. POLLING', AN(132), SLATE, 1)
    T(d, (L, 740), 'Two ways to find out your food is ready:', fit(lambda s: S(s, 800), 'Two ways to find out your food is ready:', R - L, 46), INKC, 1)
    y0, y1 = 815, 1235; cw = (R - L - 30) // 2
    # A: keep asking
    ax0, ax1 = L, L + cw
    d.rounded_rectangle((ax0, y0, ax1, y1), 26, fill=SOFTS)
    d.ellipse((ax0 + 24, y0 + 22, ax0 + 84, y0 + 82), fill=SLATE); T(d, (ax0 + 54, y0 + 52), 'A', AN(40), PAPER, 1, 'mm')
    T(d, (ax0 + 100, y0 + 52), 'Keep asking', fit(lambda s: S(s, 800), 'Keep asking', cw - 250, 40), SLATE, 1, 'lm')
    pill(d, ax1 - 22, y0 + 52, 'PULL', SLATE)
    fb = S(32, 700); y = y0 + 108
    for k, (txt, you) in enumerate((('Is it ready?', 1), ('No.', 0), ('NOW??', 1), ('STILL NO.', 0))):
        if you: y = bubble(d, ax1 - 22, y, txt, fb, 'r', SLATE, PAPER) + 14
        else: y = bubble(d, ax0 + 22, y, txt, fb, 'l', (255, 255, 255), INKC) + 14
    assert y < y1 + 10, y
    # B: get buzzed
    bx0, bx1 = R - cw, R
    d.rounded_rectangle((bx0, y0, bx1, y1), 26, fill=SOFTO)
    d.ellipse((bx0 + 24, y0 + 22, bx0 + 84, y0 + 82), fill=ORANGE); T(d, (bx0 + 54, y0 + 52), 'B', AN(40), PAPER, 1, 'mm')
    T(d, (bx0 + 100, y0 + 52), 'Get buzzed', fit(lambda s: S(s, 800), 'Get buzzed', cw - 250, 40), ORANGE, 1, 'lm')
    pill(d, bx1 - 22, y0 + 52, 'PUSH', ORANGE)
    pager(d, (bx0 + bx1) / 2, y0 + 250, 0.95)
    bubble(d, (bx0 + bx1) / 2 + 150, y0 + 375, 'BZZZ! Order up!', S(32, 800), 'r', ORANGE, PAPER)
    # question + swipe
    y = 1262
    T(d, (L, y), 'Your apps do one of these all day.', S(42, 800), INKC, 1)
    T(d, (L, y + 58), 'Which is smarter? Comment A or B.', S(42, 500), INKC, 1)
    yb = y + 122
    d.rounded_rectangle((L, yb, L + 590, yb + 76), 14, fill=INKC)
    T(d, (L + 34, yb + 40), 'SWIPE FOR THE ANSWER', M(34, 800), PAPER, 1, 'lm')
    arrow(d, L + 500, yb + 38, L + 560, yb + 38, PAPER, 1, w=7, head=20)
    assert yb + 76 <= BOX[3] - 18, yb + 76


def card(d, y, h, soft, col, tag, name, tag2, kicker, body, seen):
    h = 116 + len(wrap(body, S(40, 500), R - L)) * 52 + 10 + len(wrap(seen, S(36, 700), R - L)) * 46 + 18
    d.rounded_rectangle((L - 20, y, R + 20, y + h), 24, fill=soft)
    d.ellipse((L, y + 22, L + 64, y + 86), fill=col); T(d, (L + 32, y + 54), tag, AN(44), PAPER, 1, 'mm')
    T(d, (L + 84, y + 14), name, AN(70), col, 1)
    x = L + 84 + tw(name, AN(70)) + 24
    x = pill(d, x, y + 56, tag2, col, anchor='l') + 16
    T(d, (x, y + 56), kicker, S(36, 700), INKC, 1, 'lm')
    yy = para(d, DONE, 0, L, y + 116, body, S(40, 500), INKC, R - L, 52)
    yy = para(d, DONE, 0, L, yy + 10, seen, S(36, 700), col, R - L, 46)
    assert yy < y + h - 6, (name, yy, y + h)
    return y + h


def s_info(d, t):
    f = fit(AN, 'WEBHOOKS vs. POLLING', R - L, 140)
    T(d, (L, 300), 'WEBHOOKS', f, ORANGE, 1); x = L + tw('WEBHOOKS ', f)
    T(d, (x, 300), 'vs.', f, INKC, 1); x += tw('vs. ', f)
    T(d, (x, 300), 'POLLING', f, SLATE, 1)
    y = para(d, DONE, 0, L, 478, 'How one app finds out that something new happened.', S(38, 600), GREY, R - L, 48)
    y = card(d, y + 22, 340, SOFTS, SLATE, 'A', 'POLLING', 'PULL', 'you keep asking',
             'Your app asks the other app on a timer: "Anything new?" Most answers: "Nope." Simple, but slow and wasteful.',
             'Seen in: Zapier\'s free plan checks every 15 minutes.')
    y = card(d, y + 20, 340, SOFTO, ORANGE, 'B', 'WEBHOOK', 'PUSH', 'the buzzer tells you',
             'You give the other app your address once. The moment something happens, it messages you.',
             'Seen in: you pay online, and Stripe tells the shop "payment succeeded" right away.')
    y += 22
    h = 134
    d.rounded_rectangle((L - 20, y, R + 20, y + h), 18, fill=INKC)
    T(d, (L + 4, y + 20), 'ANSWER: B, when the app offers it.', S(40, 800), PAPER, 1)
    para(d, DONE, 0, L + 4, y + 76, 'Catch: your app needs an always-on web address.', S(32, 600), (220, 226, 236), R - L - 20, 40)
    y += h + 14
    T(d, (L, y), 'SOURCES: ZAPIER "HOW ZAP TRIGGERS WORK" · STRIPE WEBHOOK DOCS', M(20, 700), GREY, 1)
    assert y + 26 < BOX[3] - 14, y + 26


SLIDES = [s_hook, s_info]
