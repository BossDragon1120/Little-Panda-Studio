"""Animated infographic: silicon vs. optics, for a layman.

Takeaway: chips do the math with electricity; more and more, they move data to each other with light.
Run: python3 ../animated_infographic.py silicon-vs-optics.py render
"""
from animated_infographic import *

META = {
    'title': 'Silicon vs. optics',
    'series': 'AI CONCEPTS',
    'topic_tag': 'SILICON VS. OPTICS · 2/2',
    'bg': '/mnt/project-files/images/bg-alhambra.jpg',          # the bar photo; crop below hides the mouse on the table
    'bg_keep': 1.0, 'bg_dy': 0,
    'blur': 12, 'wash': 120,               # see-through frost (same as the ML toolbox post)
    'loop': 12.0,                          # seconds; motion periods below divide it, so the loop is seamless
    'output': '~/out/silicon-vs-optics.mp4',
    'caption': "Your AI chatbot thinks with electricity... but it's learning to talk with light 💡",
    'hashtags': ['#AIVocab', '#Photonics', '#Semiconductors', '#AIChips', '#DataCenters', '#Nvidia',
                 '#TechExplained', '#TechTok', '#LearnOnTikTok', '#ArtificialIntelligence'],
    'guesses': [
        'Series label: AI VOCAB (the Tech series has no name yet).',
        '"Thousands of chips" is a general figure; the biggest AI training runs use tens of thousands or more.',
        'Electricity vs. light trade-offs are simplified for a layman: both signals travel at similar speed; light wins on how much data it carries, how far, and how much heat it makes.',
    ],
}
PANEL_H = 1060

COPPER = (190, 105, 45); LIGHT = (40, 150, 230)

def lane(d, t, a, y, kind):
    """One link between two chips. Copper: a few pulses that fade with distance + heat squiggles.
    Fiber: a dense stream of bright pulses (more data, same distance, no heat)."""
    if a <= 0: return
    lx, rx = X0 + 110, X1 - 110
    for cx in (X0 + 60, X1 - 60):   # chips at each end
        d.rounded_rectangle((cx - 40, y - 34, cx + 40, y + 34), 10, fill=C(INK, a))
        for k in range(4):
            yy = y - 24 + k * 16
            d.line((cx - 50, yy, cx - 40, yy), fill=C(DIM, a), width=3); d.line((cx + 40, yy, cx + 50, yy), fill=C(DIM, a), width=3)
        d.rounded_rectangle((cx - 22, y - 16, cx + 22, y + 16), 6, outline=C((120, 128, 150), a), width=2)
    wire_end = lx + (rx - lx) * prog(t, 1.0 if kind == 'cu' else 1.3, 0.6)
    if kind == 'cu':
        d.line((lx, y, wire_end, y), fill=C(COPPER, a), width=10)
        for i in range(3):
            p = cyc(t, 3.0, i / 3); x = lx + (rx - lx) * p
            if x < wire_end: d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=C(ACC2, a * (1 - 0.8 * p)))   # signal weakens
        for k, hx in enumerate(range(lx + 80, rx - 40, 110)):   # heat
            if hx > wire_end: break
            ph = cyc(t, 1.5, k * 0.37); hy = y - 14 - ph * 14
            pts = [(hx + 6 * math.sin((j / 6 + ph) * 2 * math.pi), hy - j * 3) for j in range(11)]
            d.line(pts, fill=C(RED, a * (1 - ph) * 0.9), width=3)
    else:
        d.line((lx, y, wire_end, y), fill=C((200, 225, 245), a), width=12)
        d.line((lx, y, wire_end, y), fill=C(LIGHT, a * 0.5), width=4)
        for i in range(12):
            p = cyc(t, 3.0, i / 12); x = lx + (rx - lx) * p
            if x < wire_end:
                d.rounded_rectangle((x - 16, y - 5, x + 16, y + 5), 5, fill=C(LIGHT, a))
                d.ellipse((x + 8, y - 7, x + 22, y + 7), fill=C(WHITE, a))



import animated_infographic as _ai
def _chrome(d):
    m = META; y = top() - 52
    for txt, f, x, anc in ((m['series'], M(30, 800), X0 - 20, 'lm'), (m['topic_tag'], M(26, 800), X1 + 20, 'rm')):
        b = d.textbbox((x, y), txt, font=f, anchor=anc)
        d.rounded_rectangle((b[0] - 16, b[1] - 12, b[2] + 16, b[3] + 12), 22, fill=(18, 26, 44, 170))
        d.text((x, y), txt, font=f, fill=(255, 255, 255, 255), anchor=anc)
_ai.chrome = _chrome

def draw(d, t):
    y = top() + 34
    y = headline(d, t, y, 'CHIPS THINK.', 'LIGHT TALKS.',
                 "The chips that run AI do their math with electricity. To pass results to each other, they're starting to use light.")
    y += 8
    y = versus(d, t, y, ('ELECTRICITY (SILICON)', ACC2), ('LIGHT (OPTICS)', LIGHT), [
        ('MOVES IN', 'Metal wires', 'Thin glass cables'),
        ("YOU'VE USED", 'Phone chargers', 'Fiber home internet'),
        ('GREAT FOR', 'The math inside a chip', 'Sending lots of data far'),
        ('DOWNSIDE', 'Gets hot, weakens over distance', 'Must switch back to electricity'),
    ], s=0.9, rh=84, stagger=0.3)
    a = prog(t, 2.6); y0 = y + 8 + (1 - a) * 24
    f = S(25, 700); ls = wrap("Training one big AI takes thousands of chips passing data back and forth. Often the slowdown isn't the math. It's the traffic between chips.", f, X1 - X0 - 40)
    hh = 66 + len(ls) * 32 + 12
    card(d, (X0, y0, X1, y0 + hh), a, fill=(238, 237, 253), outline=ACC, width=4, r=20, op=225)
    chip(d, X0 + 18, y0 + 16, 'WHY IT MATTERS', ACC, a, f=M(22, 800), h=40)
    for k, ln in enumerate(ls): T(d, (X0 + 20, y0 + 66 + k * 32), ln, f, INK, a)
    y = y0 + hh + 18
    punchline(d, t, y, 'ELECTRICITY DOES THE MATH. LIGHT MOVES MORE OF THE DATA.', 3.2, ACC, 44)
