"""AI Concepts video: WEBHOOKS vs. POLLING (push vs. pull). Animated version of the 2-slide post
(2026-12-09), made because Dana sees videos getting more engagement.

Fun device: quiz. The hook asks "which is smarter, A or B?": A) keep asking "Is it ready?" (polling, PULL)
or B) wait for the restaurant buzzer (webhook, PUSH). Scenes then show each one moving between two
apps, a race ("who finds out first?"), the answer, and a screenshot-this cheat sheet with a comment ask.

Look: "order-ticket" (same as the carousel): a cream order ticket over Dana's Golden Gate / Crissy Field
footbridge photo, lifted so the bridge shows above the ticket; Golden Gate orange (push) and bay
slate blue (pull). Pacing: no lull at the start (the hook is fully on screen at frame 1 and moving at
once, hard cuts, every header there at the cut), but a calm, readable pace overall (about 54 s).

Sources (fact check in script-and-caption.md):
  - Zapier, "How Zap triggers work": polling = "Zapier periodically asks your app for data"; free plan
    every 15 minutes; instant triggers = apps "send new data as each trigger event occurs, using webhooks."
  - Stripe, "Receive Stripe events in your webhook endpoint": register a publicly accessible HTTPS URL;
    Stripe "pushes real-time data to it when events happen" (e.g. payment_intent.succeeded).
Render:
  BG=assets/photos/golden-gate-footbridge.jpg python3 shared/skills/course-explainer-video/course_explainer.py <this file> render
"""
import os, math
from PIL import ImageFilter, ImageEnhance, ImageOps
import course_explainer as ce
from course_explainer import *

PAPER, INKC, GREY = (253, 250, 242), (24, 30, 46), (104, 108, 120)
ORANGE, SLATE, GREEN = (196, 58, 36), (52, 92, 138), (22, 128, 72)
SOFTO, SOFTS = (252, 232, 222), (228, 236, 246)
L, R = 70, 1010
BOX = (30, 200, 1050, 1520)


# ---------- look ----------
def base():
    p = os.environ.get('BG')
    if p and os.path.exists(p):
        im = ImageOps.exif_transpose(Image.open(p)).convert('RGB')
        im = ImageEnhance.Contrast(im).enhance(1.18); im = ImageEnhance.Color(im).enhance(1.15)
        im = im.resize((W, int(im.height * W / im.width)))
        dy = int(os.environ.get('PHOTO_DY', -290))           # lift the photo so the bridge sits above the ticket
        bg = Image.new('RGB', (W, H)); bg.paste(im, (0, dy)); bot = dy + im.height
        if bot < H:                                           # extend the calm water to the bottom edge
            bg.paste(im.crop((0, im.height - 260, W, im.height)).resize((W, H - bot + 260)), (0, bot - 260))
        bg = bg.convert('RGBA')
    else:
        bg = Image.new('RGB', (W, H)); d0 = ImageDraw.Draw(bg)
        for y in range(H):
            k = y / H; d0.line((0, y, W, y), fill=tuple(int(a + (b - a) * k) for a, b in zip((214, 232, 252), (176, 188, 196))))
        bg = bg.convert('RGBA')
    x0, y0, x1, y1 = ce.fit_safe(BOX); x0 -= 20; x1 += 20; y0 -= 24; y1 += 30
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x0, y0 + 14, x1, y1 + 14), fill=(20, 30, 50, 110))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(bg); z = 16; pts = [(x0, y0), (x1, y0), (x1, y1 - z)]; x = x1; up = False
    while x > x0:
        x -= z; pts.append((max(x, x0), y1 - (z if up else 0))); up = not up
    pts.append((x0, y1 - z)); d.polygon(pts, fill=PAPER + (250,))
    for xx in range(x0 + 18, x1 - 10, 26): d.ellipse((xx - 4, y0 + 12, xx + 4, y0 + 20), fill=(222, 214, 198, 255))
    return bg


def chrome(d, gt, si, lt):
    T(d, (L, 238), 'AI CONCEPTS', M(32, 800), INKC, 1, 'lm')
    T(d, (R, 238), 'PUSH vs. PULL', M(30, 800), ORANGE, 1, 'rm')
    n = len(DUR); gap = 10; sw = (R - L - gap * (n - 1)) / n
    for i in range(n):
        x = L + i * (sw + gap); d.rounded_rectangle((x, 278, x + sw, 286), 4, fill=(226, 220, 206))
        f = 1 if i < si else (clamp(lt / DUR[si]) if i == si else 0)
        if f > 0: d.rounded_rectangle((x, 278, x + max(sw * f, 8), 286), 4, fill=ORANGE)


META = {'series': 'AI CONCEPTS', 'course_tag': 'WEBHOOKS vs. POLLING', 'output': 'webhooks-polling.mp4',
        'base': base, 'box': BOX, 'chrome': chrome,
        'start_in': 0.3,   # every scene opens 0.3 s into its animation: no near-empty frame at a cut
        'speed': 0.7}      # Dana (2026-12-09): v1 was too fast; slow every animation to the pace of the earlier videos


# ---------- pieces ----------
def pill(d, x, cy, text, col, a=1, anchor='r', size=30):
    f = M(size, 800); w = tw(text, f) + 36; x0 = x - w if anchor == 'r' else x
    if a > 0:
        d.rounded_rectangle((x0, cy - size * 0.8, x0 + w, cy + size * 0.8), int(size * 0.8), fill=C(col, a))
        T(d, (x0 + w / 2, cy + 1), text, f, PAPER, a, 'mm')
    return x0 + w


def bubble(d, x, y, text, f, side, fill, col, a=1, pad=(22, 12)):
    """Chat bubble; side 'l' = x is its left edge, 'r' = right edge. Pops up as a goes 0 -> 1. Returns bottom y."""
    w = tw(text, f) + 2 * pad[0]; h = f.size * 1.25 + 2 * pad[1]
    if a <= 0: return y + h
    y = y + (1 - a) * 18; x0 = x if side == 'l' else x - w
    d.rounded_rectangle((x0, y, x0 + w, y + h), int(h / 2), fill=C(fill, a))
    tx = x0 + 18 if side == 'l' else x0 + w - 18
    d.polygon([(tx - 10, y + h - 6), (tx + 10, y + h - 6), (tx + (-16 if side == 'l' else 16), y + h + 12)], fill=C(fill, a))
    T(d, (x0 + w / 2, y + h / 2 + 2), text, f, col, a, 'mm')
    return y + h


def pager(d, cx, cy, s=1.0, buzz=0.0, a=1):
    """Restaurant buzzer. buzz > 0 shakes it and lights the ring."""
    if a <= 0: return
    jx = math.sin(buzz * 40) * 7 * s if buzz > 0 else 0; cx += jx; r = 110 * s
    d.rounded_rectangle((cx - r, cy - r, cx + r, cy + r), int(42 * s), fill=C((36, 40, 52), a))
    d.rounded_rectangle((cx - r + 14 * s, cy - r + 14 * s, cx + r - 14 * s, cy + r - 14 * s), int(32 * s), outline=C((70, 76, 92), a), width=max(2, int(4 * s)))
    lit = buzz > 0 and int(buzz * 8) % 2 == 0
    for k in range(12):
        an = k * math.pi / 6; px, py = cx + 66 * s * math.cos(an), cy + 66 * s * math.sin(an)
        d.ellipse((px - 11 * s, py - 11 * s, px + 11 * s, py + 11 * s), fill=C((255, 92, 64) if (lit or buzz <= 0) else (150, 60, 50), a))
    d.ellipse((cx - 30 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s), fill=C((255, 200, 120), a))
    if buzz > 0:
        for side in (-1, 1):
            for k in range(3):
                x = cx + side * (r + 26 * s + k * 22 * s)
                d.line((x, cy - (40 - k * 4) * s, x + side * 10 * s, cy - (14 - k * 2) * s, x, cy + 12 * s, x + side * 10 * s, cy + (38 - k * 4) * s),
                       fill=C(ORANGE, a), width=max(2, int(6 * s)), joint='curve')


def app(d, x0, y, label, col, a=1, flash=0.0, shake=0.0):
    """An app icon: rounded square with a label under it."""
    if a <= 0: return
    x0 += math.sin(shake * 45) * 8 if shake > 0 else 0
    fill = tuple(int(c + (255 - c) * 0.35 * flash) for c in col)
    d.rounded_rectangle((x0, y, x0 + 220, y + 220), 50, fill=C(fill, a))
    d.rounded_rectangle((x0 + 50, y + 54, x0 + 170, y + 166), 18, outline=C(PAPER, a), width=8)
    d.line((x0 + 50, y + 90, x0 + 170, y + 90), fill=C(PAPER, a), width=8)
    T(d, (x0 + 110, y + 252), label, S(36, 800), INKC, a, 'mm')


def head(d, letter, name, tag, col, point):
    """Scene header, fully on screen at the cut: letter badge, big name, PULL/PUSH pill, the point in big type."""
    d.ellipse((L, 318, L + 96, 414), fill=col); T(d, (L + 48, 368), letter, D(60), PAPER, 1, 'mm')
    T(d, (L + 122, 300), name, D(124), col, 1)
    pill(d, L + 122 + tw(name, D(124)) + 30, 376, tag, col, anchor='l', size=38)
    y = 482
    for ln in wrap(point, S(50, 800), R - L): T(d, (L, y), ln, S(50, 800), INKC, 1); y += 62
    return y


def seen(d, t, s, y, text, col):
    a = prog(t, s, 0.3); yy = y + (1 - a) * 16
    if a <= 0: return
    f = S(40, 700); ls = wrap(text, f, R - L - 60); h = 80 + len(ls) * 50
    d.rounded_rectangle((L - 20, yy, R + 20, yy + h), 26, fill=C(INKC, a))
    T(d, (L + 10, yy + 22), 'SEEN IN REAL LIFE', M(28, 800), (255, 196, 170) if col == ORANGE else (180, 206, 240), a)
    for i, ln in enumerate(ls): T(d, (L + 10, yy + 64 + i * 50), ln, f, PAPER, a)


def flow(d, t, s, x0, x1, y, text, col, right=True, dur=0.35):
    """An arrow that shoots across from one app to the other with its message riding on it."""
    k = prog(t, s, dur)
    if k <= 0: return
    xa, xb = (x0, x1) if right else (x1, x0); xe = xa + (xb - xa) * k
    arrow(d, xa, y, xe, y, col, 1, w=8, head=26)
    f = S(36, 800); T(d, ((x0 + x1) / 2, y - 34), text, f, col, k, 'mm')


# ---------- scenes ----------
def s_hook(d, t):
    T(d, (L, 300), 'WEBHOOKS', fit(D, 'WEBHOOKS', R - L, 230), ORANGE, 1)
    T(d, (L, 560), 'vs. POLLING', D(132), SLATE, 1)
    T(d, (L, 740), 'Two ways to find out your food is ready:', fit(lambda s: S(s, 800), 'Two ways to find out your food is ready:', R - L, 46), INKC, 1)
    y0, y1 = 815, 1235; cw = (R - L - 30) // 2; ax0, ax1, bx0, bx1 = L, L + cw, R - cw, R
    d.rounded_rectangle((ax0, y0, ax1, y1), 26, fill=SOFTS)
    d.ellipse((ax0 + 24, y0 + 22, ax0 + 84, y0 + 82), fill=SLATE); T(d, (ax0 + 54, y0 + 52), 'A', D(40), PAPER, 1, 'mm')
    T(d, (ax0 + 100, y0 + 52), 'Keep asking', fit(lambda s: S(s, 800), 'Keep asking', cw - 250, 40), SLATE, 1, 'lm')
    pill(d, ax1 - 22, y0 + 52, 'PULL', SLATE)
    fb = S(32, 700); y = y0 + 108
    for k, (txt, you) in enumerate((('Is it ready?', 1), ('No.', 0), ('NOW??', 1), ('STILL NO.', 0))):
        a = 1 if k == 0 else prog(t, k * 0.4, 0.2)   # first bubble already up at frame 1
        if you: y = bubble(d, ax1 - 22, y, txt, fb, 'r', SLATE, PAPER, a) + 14
        else: y = bubble(d, ax0 + 22, y, txt, fb, 'l', (255, 255, 255), INKC, a) + 14
    d.rounded_rectangle((bx0, y0, bx1, y1), 26, fill=SOFTO)
    d.ellipse((bx0 + 24, y0 + 22, bx0 + 84, y0 + 82), fill=ORANGE); T(d, (bx0 + 54, y0 + 52), 'B', D(40), PAPER, 1, 'mm')
    T(d, (bx0 + 100, y0 + 52), 'Get buzzed', fit(lambda s: S(s, 800), 'Get buzzed', cw - 250, 40), ORANGE, 1, 'lm')
    pill(d, bx1 - 22, y0 + 52, 'PUSH', ORANGE)
    pager(d, (bx0 + bx1) / 2, y0 + 250, 0.95, buzz=max(0, t - 1.3))
    bubble(d, (bx0 + bx1) / 2 + 150, y0 + 375, 'BZZZ! Order up!', S(32, 800), 'r', ORANGE, PAPER, prog(t, 1.4, 0.2))
    a = prog(t, 1.8, 0.25); pulse = 1 + 0.04 * math.sin(max(0, t - 2.1) * 7)
    q = 'WHICH IS SMARTER? A OR B?'
    T(d, ((L + R) / 2, 1318), q, fit(D, q, (R - L) * pulse, int(84 * pulse)), INKC, a, 'mm')
    T(d, ((L + R) / 2, 1408), 'Guess now. The answer is coming.', S(38, 700), GREY, prog(t, 2.1, 0.25), 'mm')


YOU_X, STORE_X, ICON_Y = L + 10, R - 230, 760


def s_poll(d, t):
    head(d, 'A', 'POLLING', 'PULL', SLATE, 'Your app keeps asking the other app: "Anything new?"')
    app(d, YOU_X, ICON_Y, 'YOUR APP', SLATE)
    app(d, STORE_X, ICON_Y, 'THE STORE', (120, 128, 140), flash=1 if t > 3.9 else 0)
    ax0, ax1 = YOU_X + 240, STORE_X - 20
    # 4 checks, 0.75 s apart: ask -> "Nope." (the last one finds the new order)
    for k in range(4):
        s = 0.3 + k * 0.75; e = s + 0.75 if k < 3 else 99
        if not (s <= t < e): continue
        flow(d, t, s, ax0, ax1, ICON_Y + 70, 'Anything new?', SLATE, True, 0.25)
        last = k == 3
        flow(d, t, s + 0.35, ax0, ax1, ICON_Y + 170, 'Yes! 1 new order.' if last else 'Nope.', GREEN if last else GREY, False, 0.25)
    if t >= 0.3:
        n = min(4, int((t - 0.3) / 0.75) + 1)
        T(d, ((L + R) / 2, ICON_Y + 296), f'CHECK #{n}', M(36, 800), SLATE, 1, 'mm')
    rise(d, t, 3.6, (L, 1100), 'Simple, but slow and wasteful.', S(50, 800), SLATE)
    seen(d, t, 4.4, 1180, "Zapier's free plan asks your apps for news every 15 minutes.", SLATE)


def s_hook_push(d, t):
    head(d, 'B', 'WEBHOOK', 'PUSH', ORANGE, 'The other app messages you the moment it happens.')
    ax0, ax1 = YOU_X + 240, STORE_X - 20
    buzz = max(0, t - 2.6) if t < 3.8 else 0
    app(d, YOU_X, ICON_Y, 'YOUR APP', ORANGE, shake=buzz)
    app(d, STORE_X, ICON_Y, 'THE STORE', (120, 128, 140), flash=1 if 2.0 < t < 2.4 else 0)
    # 1) give your address once
    k = prog(t, 0.3, 0.6)
    if k > 0:
        x = ax0 + (ax1 - 230 - ax0) * k; f = M(28, 800)
        d.rounded_rectangle((x, ICON_Y + 50, x + 230, ICON_Y + 100), 12, fill=C(ORANGE, 1)); T(d, (x + 115, ICON_Y + 75), 'my address', f, PAPER, 1, 'mm')
        T(d, ((L + R) / 2, ICON_Y - 4), '1. Give your address once', S(34, 800), ORANGE, 1, 'mm')
    if 1.0 < t < 2.0: T(d, ((L + R) / 2, ICON_Y + 170), '...no asking...', S(34, 600), GREY, 1, 'mm')
    # 2) something happens -> it pushes the news to you
    if t >= 2.0:
        flow(d, t, 2.0, ax0, ax1, ICON_Y + 170, 'Payment succeeded!', ORANGE, False, 0.45)
        T(d, ((L + R) / 2, ICON_Y + 296), '2. It messages you right away', S(34, 800), ORANGE, prog(t, 2.2, 0.2), 'mm')
    if t >= 2.6: T(d, (YOU_X + 110, ICON_Y - 30), 'BZZZ!', D(54), ORANGE, prog(t, 2.6, 0.15), 'mm')
    rise(d, t, 3.6, (L, 1100), 'Fast, and no wasted asking.', S(50, 800), ORANGE)
    seen(d, t, 4.3, 1180, 'You pay online, and Stripe tells the shop "payment succeeded" right away.', ORANGE)


def s_race(d, t):
    T(d, (L, 300), 'WHO FINDS OUT FIRST?', fit(D, 'WHO FINDS OUT FIRST?', R - L, 120), INKC, 1)
    T(d, (L, 470), 'A customer pays at 12:00.', S(50, 800), INKC, 1)
    lanes = (('B  WEBHOOK', 'PUSH', ORANGE, 0.5, '12:00  knows right away'), ('A  POLLING', 'PULL', SLATE, 3.6, '12:15  next check finds it'))
    for i, (name, tag, col, done, msg) in enumerate(lanes):
        y = 620 + i * 320
        T(d, (L, y), name, D(70), col, 1); pill(d, L + tw(name, D(70)) + 24, y + 48, tag, col, anchor='l')
        by = y + 120; d.rounded_rectangle((L, by, R, by + 44), 22, fill=(234, 228, 214))
        k = clamp((t - 0.3) / (done - 0.3))
        if k > 0: d.rounded_rectangle((L, by, L + max(44, (R - L) * k), by + 44), 22, fill=col)
        if i == 1 and t < done:
            T(d, (R, y + 30), f'12:{int(15 * k):02d}', M(44, 800), SLATE, 1, 'rm')
        if t >= done:
            a = prog(t, done, 0.2); check(d, L, by + 100, GREEN if i == 0 else SLATE, a, 1.2)
            T(d, (L + 60, by + 100), msg, S(42, 800), INKC, a, 'lm')
    rise(d, t, 4.1, (L, 1280), "On Zapier's free plan, polling can be", S(42, 700), GREY)
    rise(d, t, 4.2, (L, 1336), 'up to 15 minutes late.', S(42, 800), SLATE)


def s_answer(d, t):
    T(d, (L, 300), 'THE ANSWER', M(40, 800), GREY, 1)
    a = prog(t, 0.15, 0.25); sc = 1 + 0.25 * (1 - a)
    T(d, (L, 350), 'B: WEBHOOKS', fit(D, 'B: WEBHOOKS', (R - L) * sc, int(190 * sc)), ORANGE, a)
    pill(d, L, 640, 'PUSH WINS', ORANGE, a, anchor='l', size=40)
    y = 730
    for i, (txt, col, ok) in enumerate((('Faster: the news arrives right away.', INKC, True), ('No wasted "anything new?" checks.', INKC, True))):
        a2 = prog(t, 0.8 + i * 0.4, 0.25)
        check(d, L, y + 32, GREEN, a2, 1.2); T(d, (L + 62, y + 30), txt, S(46, 800), col, a2, 'lm'); y += 100
    a3 = prog(t, 1.8, 0.3)
    d.rounded_rectangle((L - 20, y + 30, R + 20, y + 410), 26, fill=C(INKC, a3))
    T(d, (L + 10, y + 60), 'THE CATCH', M(30, 800), (255, 196, 170), a3)
    para(d, t, 1.9, L + 10, y + 108, 'Your app needs an always-on web address to receive the buzz.', S(46, 700), PAPER, R - L - 40, 58)
    para(d, t, 2.5, L + 10, y + 252, 'No webhooks offered? Polling (pull) is the backup.', S(42, 600), (220, 226, 236), R - L - 40, 54)


def s_cheat(d, t):
    chip(d, L, 300, 'SCREENSHOT THIS', ORANGE, 1, solid=int(t * 2) % 2 == 0, f=M(32, 800))
    f = fit(D, 'WEBHOOKS vs. POLLING', R - L, 130)
    T(d, (L, 370), 'WEBHOOKS', f, ORANGE, 1); x = L + tw('WEBHOOKS ', f)
    T(d, (x, 370), 'vs.', f, INKC, 1); T(d, (x + tw('vs. ', f), 370), 'POLLING', f, SLATE, 1)
    rows = (('POLLING', 'PULL', SLATE, SOFTS, 'You keep asking: "Anything new?"'), ('WEBHOOK', 'PUSH', ORANGE, SOFTO, 'They message you when it happens.'))
    for i, (name, tag, col, soft, line) in enumerate(rows):
        a = prog(t, 0.1 + i * 0.25, 0.25); y = 580 + i * 250
        d.rounded_rectangle((L - 20, y, R + 20, y + 220), 26, fill=C(soft, a))
        T(d, (L, y + 20), name, D(80), col, a); pill(d, L + tw(name, D(80)) + 26, y + 70, tag, col, a, anchor='l', size=36)
        T(d, (L, y + 150), line, fit(lambda s: S(s, 800), line, R - L, 44), INKC, a)
    a = prog(t, 0.9, 0.3)
    T(d, ((L + R) / 2, 1160), 'IN REAL LIFE, ARE YOU', fit(D, 'IN REAL LIFE, ARE YOU', R - L, 90), INKC, a, 'mm')
    T(d, ((L + R) / 2, 1270), 'A POLLER OR A WEBHOOK?', fit(D, 'A POLLER OR A WEBHOOK?', R - L, 90), ORANGE, a, 'mm')
    T(d, ((L + R) / 2, 1380), 'Comment A or B', S(44, 800), GREY, prog(t, 1.2, 0.3), 'mm')


# readable pace like the agentic memory video: about 3-4 s to read after each scene's last animation
DUR = [6.5, 10.5, 10.5, 10.0, 8.5, 8.0]
SCENES = [s_hook, s_poll, s_hook_push, s_race, s_answer, s_cheat]
