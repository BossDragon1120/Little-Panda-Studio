"""Animated infographic: silicon vs. optics, for a layman.

Takeaway: chips do the math with electricity; more and more, they move data to each other with light.
Run: python3 ../animated_infographic.py silicon-vs-optics.py render
"""
from animated_infographic import *

META = {
    'title': 'Silicon vs. optics',
    'series': 'AI CONCEPTS',
    'topic_tag': 'SILICON VS. OPTICS · 1/2',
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
PANEL_H = 650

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
    y = top() + 44
    for i, (ln, col) in enumerate((('AI RUNS ON', INK), ('ELECTRICITY.', INK), ('SO WHY IS IT', ACC), ('STARTING TO USE LIGHT?', ACC))):
        rise(d, t, 0.2 + i * 0.2, (X0, y + i * 112), ln, fit(D, ln, X1 - X0, 108), col)
    y += 4 * 112 + 50
    a = prog(t, 1.2); xe = chip(d, X0, y, 'SWIPE FOR THE ANSWER', INK, a, f=M(26, 800), h=56)
    arrow(d, xe + 16, y + 28, xe + 80, y + 28, INK, a, w=6, head=18)
