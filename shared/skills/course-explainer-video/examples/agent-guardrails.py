"""AI Concepts video: agent guardrails, 3 examples, and the idea that a guardrail can sit on a request or a response.
The harness sits around the AI model. Messages travel USER -> AI -> TOOLS (requests) and back (responses);
a guardrail is a checkpoint on any of those 4 arrows. Fun device: quiz ("IN or OUT?" before each example).
All data on screen (SSN 000-12-3456, patient names, the key) is made up; 000 SSNs are never issued.
Render: BG=assets/photos/graffiti-building.jpg python3 ../course_explainer.py agent-guardrails.py render
"""
import math
from course_explainer import *

META = {
    'series': 'AI CONCEPTS',
    'course_tag': 'AGENT GUARDRAILS',
    'output': 'agent-guardrails.mp4',
}
DUR = [8.0, 14.0, 17.0, 14.0, 16.0, 11.0, 13.0]   # draft timing; refit to Dana's takes

REQ = ACC      # requests (arrows pointing right): indigo
RES = ACC2     # responses (arrows pointing left): orange
SOFT = (242, 241, 255)

# ---------- shared pieces ----------
def shield(d, cx, cy, s, col, a, lit, num=None):
    """Guardrail checkpoint: a small shield. Lit = filled with its lane colour."""
    if a <= 0: return
    pts = [(cx - s, cy - s * 0.95), (cx + s, cy - s * 0.95), (cx + s, cy + s * 0.05), (cx, cy + s * 1.15), (cx - s, cy + s * 0.05)]
    d.polygon(pts, fill=C(col if lit else WHITE, a), outline=C(col if lit else LINE, a))
    d.line(pts + [pts[0]], fill=C(col if lit else LINE, a), width=3)
    if num is not None: T(d, (cx, cy - s * 0.05), str(num), M(int(s * 1.05), 800), WHITE if lit else DIM, a, 'mm')

def word_node(d, cx, cy, r, text, a, hi=False):
    if a <= 0: return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C(INK if hi else CARD, a), outline=C(INK, a), width=4)
    T(d, (cx, cy), text, fit(D, text, r * 1.6, int(r * 0.62)), WHITE if hi else INK, a, 'mm')

GATES = {1: (0, 'top'), 2: (1, 'top'), 3: (1, 'bot'), 4: (0, 'bot')}   # 1 user request, 2 tool call, 3 tool result, 4 answer

def hmap(d, t, cy, r, a, lit=(), xs=(170, 512, 854), gs=26, packets=True, lane_labels=False, dim_gates=False):
    """USER, AI and TOOLS with a request lane (right) and a response lane (left) between each pair."""
    if a <= 0: return {}
    off = r * 0.5; pos = {}
    for k in range(2):
        xa, xb = xs[k] + r + 10, xs[k + 1] - r - 10
        arrow(d, xa, cy - off, xb, cy - off, REQ, a, 5, 16)
        arrow(d, xb, cy + off, xa, cy + off, RES, a, 5, 16)
        pos[(k, 'top')] = ((xa + xb) / 2, cy - off); pos[(k, 'bot')] = ((xa + xb) / 2, cy + off)
    if packets:   # one message makes the round trip: user -> AI -> tool -> AI -> user
        ph = (t * 0.3) % 1; legs = [(0, 'top'), (1, 'top'), (1, 'bot'), (0, 'bot')]
        k, lane = legs[int(ph * 4)]; f = (ph * 4) % 1
        xa, xb = xs[k] + r + 10, xs[k + 1] - r - 10
        x = xa + (xb - xa) * f if lane == 'top' else xb - (xb - xa) * f
        y = cy - off if lane == 'top' else cy + off; col = REQ if lane == 'top' else RES
        d.rounded_rectangle((x - 13, y - 9, x + 13, y + 9), 4, fill=C(col, a), outline=C(WHITE, a), width=2)
    for g, key in GATES.items():
        gx, gy = pos[key]; col = REQ if key[1] == 'top' else RES
        if g in lit or not dim_gates: shield(d, gx, gy + (-gs * 0.9 if key[1] == 'top' else gs * 0.9) * 0, gs, col, a, g in lit, g)
    for x, w in zip(xs, ['USER', 'AI', 'TOOLS']): word_node(d, x, cy, r, w, a, hi=(w == 'AI'))
    if lane_labels:
        T(d, ((xs[0] + xs[2]) / 2, cy - off - gs - 30), 'REQUESTS  >>', M(26, 800), REQ, a, 'mm')
        T(d, ((xs[0] + xs[2]) / 2, cy + off + gs + 34), '<<  RESPONSES', M(26, 800), RES, a, 'mm')
    return pos

def quiz(d, t, y, reveal, answer, col):
    """'PAUSE: IN OR OUT?' chip that flips to the answer."""
    if t < reveal:
        a = prog(t, 0.6); chip(d, X0, y, 'PAUSE: REQUEST OR RESPONSE?', INK, a, f=M(26, 800))
    else:
        a = prog(t, reveal, 0.3); chip(d, X0, y, answer, col, a, solid=True, f=M(28, 800))

def card(d, t, s, y, h, tag, col, gate):
    a = prog(t, s); yy = y + (1 - a) * 20
    box(d, (X0, yy, X1, yy + h), a, fill=CARD, outline=col, width=3)
    T(d, (X0 + 24, yy + 22), tag, M(22, 800), col, a)
    shield(d, X1 - 40, yy + 36, 20, col, a, True, gate)
    return a, yy

def redact_line(d, x, y, parts, a, f, done):
    """parts: list of (text, secret). Secret text turns into a dark REDACTED bar once done > 0."""
    for txt, secret in parts:
        w = tw(txt, f)
        if secret and done > 0:
            d.rounded_rectangle((x - 2, y - 4, x - 2 + (w + 4) * done, y + f.size + 6), 6, fill=C(INK, a))
            if done >= 1: T(d, (x + w / 2, y + f.size / 2 + 2), 'REDACTED', M(int(f.size * 0.62), 800), WHITE, a, 'mm')
        else:
            T(d, (x, y), txt, f, RED if secret else INK, a)
        x += w

# ---------- scenes ----------
def s_hook(d, t):
    rise(d, t, 0.0, (X0, 440), 'YOUR AI AGENT NEEDS A BOUNCER', fit(lambda z: M(z, 800), 'YOUR AI AGENT NEEDS A BOUNCER', X1 - X0, 30), ACC, dist=12)
    rise(d, t, 0.25, (X0, 500), 'AGENT', fit(D, 'AGENT', X1 - X0, 230), INK)
    rise(d, t, 0.5, (X0, 735), 'GUARDRAILS', fit(D, 'GUARDRAILS', X1 - X0, 230), ACC)
    x = X0
    for i, (tag, col) in enumerate([('SSNs', REQ), ('KID-SAFE', GOOD), ('API KEYS', RES)]):
        x = chip(d, x, 1010 + (1 - prog(t, 1.6 + i * 0.15)) * 16, tag, col, prog(t, 1.6 + i * 0.15), f=M(26, 800)) + 14
    para(d, t, 2.4, X0, 1090, '3 real checks you can build into your agent. Guess where each one stands guard.', S(42, 800), INK, X1 - X0, 54)
    a = prog(t, 4.6)
    chip(d, X0, 1290 + (1 - a) * 14, 'GUESS: REQUEST OR RESPONSE?', INK, a, solid=True, f=M(32, 800))

def s_map(d, t):
    label(d, t, '01 / WHERE GUARDRAILS LIVE'); title(d, t, 'EVERY ARROW IS A DOOR')
    a = prog(t, 0.8)
    lit = tuple(g for g in (1, 2, 3, 4) if t > 6.0 + (g - 1) * 0.6)
    hmap(d, t, 800, 78, a, lit=lit, lane_labels=True, dim_gates=True)
    para(d, t, 2.0, X0, 960, 'Your agent harness is the code around the AI. Every message passes through it: your question going in, a tool call going out, the tool’s result, the final answer.', S(38, 600), INK, X1 - X0, 48)
    para(d, t, 8.6, X0, 1170, 'A guardrail can check any of these 4 doors, on the request or on the response.', S(38, 800), INK, X1 - X0, 48)
    rise(d, t, 10.8, (X0, 1300), 'CHECK BOTH WAYS.', fit(D, 'CHECK BOTH WAYS.', X1 - X0, 96), ACC)

def s_patients(d, t):
    label(d, t, '02 / PROTECT PATIENT DATA'); title(d, t, 'SSNs IN. NO MIX-UPS OUT.')
    rv = 4.0
    hmap(d, t, 680, 44, prog(t, 0.5), lit=(1, 4) if t > rv else (), xs=(230, 512, 794), gs=18, packets=False)
    quiz(d, t, 770, rv, 'BOTH: REQUEST + RESPONSE', INK)
    # request: user's message has an SSN
    a, y = card(d, t, rv + 0.4, 850, 190, 'REQUEST · USER > AI', REQ, 1)
    f = S(36, 600)
    redact_line(d, X0 + 24, y + 70, [('"My SSN is ', False), ('000-12-3456', True), (',', False)], a, f, prog(t, rv + 2.6, 0.7))
    T(d, (X0 + 24, y + 116), 'can I refill my prescription?"', f, INK, a)
    # response: the answer mentions another patient
    a, y = card(d, t, rv + 4.4, 1060, 200, 'RESPONSE · AI > USER', RES, 4)
    T(d, (X0 + 24, y + 70), 'Ana R.: refill approved', f, INK, a)
    check(d, X0 + 40 + tw('Ana R.: refill approved', f), y + 92, GOOD, a, 0.8)
    strike = prog(t, rv + 6.6, 0.5)
    T(d, (X0 + 24, y + 116), 'Ben K.: lab results ready', f, RED if strike > 0 else INK, a * (1 - 0.5 * strike))
    if strike > 0:
        w = tw('Ben K.: lab results ready', f); d.line((X0 + 22, y + 136, X0 + 22 + w * strike, y + 136), fill=C(RED, a), width=5)
        T(d, (X0 + 34 + w, y + 120), 'NOT YOUR PATIENT', M(22, 800), RED, a * strike)
    rise(d, t, rv + 8.8, (X0, 1300), 'BLOCK THE OTHER PATIENT.', fit(D, 'BLOCK THE OTHER PATIENT.', X1 - X0, 80), RES)

def s_kids(d, t):
    label(d, t, '03 / KEEP IT KID-SAFE'); title(d, t, 'CHECK BEFORE THEY SEE IT')
    rv = 4.0
    hmap(d, t, 680, 44, prog(t, 0.5), lit=(4,) if t > rv else (), xs=(230, 512, 794), gs=18, packets=False)
    quiz(d, t, 770, rv, 'RESPONSE (THE ANSWER)', RES)
    f = S(36, 600)
    a, y = card(d, t, rv + 0.4, 850, 300, 'RESPONSE · AI > KID', RES, 4)
    T(d, (X0 + 24, y + 66), 'Kid asks: "Tell me a scary story!"', f, DIM, a)
    bad = 'The monster had blood dripping from...'
    good = 'The ghost was just looking for a friend.'
    sw = prog(t, rv + 4.4, 0.5)
    T(d, (X0 + 24, y + 118), bad, f, RED, a * (1 - sw))
    if t > rv + 2.4:   # safety check bar
        m = prog(t, rv + 2.4, 1.2); bx0, bx1, by = X0 + 24, X1 - 230, y + 204
        T(d, (bx0, by - 6), 'SAFETY CHECK', M(22, 800), DIM, a, 'lb')
        d.rounded_rectangle((bx0, by + 6, bx1, by + 22), 8, fill=C(LINE, a))
        d.rounded_rectangle((bx0, by + 6, bx0 + max(14, (bx1 - bx0) * 0.88 * m), by + 22), 8, fill=C(RED, a))
        if m > 0.95: T(d, (X1 - 24, by + 14), 'TOO SCARY', M(26, 800), RED, a, 'rm')
    if sw > 0:
        T(d, (X0 + 24, y + 118), good, f, GOOD, a * sw)
        T(d, (X0 + 24, y + 250), 'Rewritten, then shown', S(30, 700), GOOD, a * prog(t, rv + 5.0))
        check(d, X0 + 40 + tw('Rewritten, then shown', S(30, 700)), y + 268, GOOD, a * prog(t, rv + 5.0), 0.7)
    para(d, t, rv + 6.0, X0, 1180, 'Bonus: also screen the request, so a bad prompt never reaches the AI.', S(36, 700), DIM, X1 - X0, 46)
    rise(d, t, rv + 7.4, (X0, 1300), 'THE ANSWER GETS CHECKED.', fit(D, 'THE ANSWER GETS CHECKED.', X1 - X0, 80), RES)

def s_keys(d, t):
    label(d, t, '04 / GUARD YOUR API KEYS'); title(d, t, 'NO PEEKING AT SECRETS')
    rv = 4.0
    hmap(d, t, 680, 44, prog(t, 0.5), lit=(2, 3) if t > rv else (), xs=(230, 512, 794), gs=18, packets=False)
    quiz(d, t, 770, rv, 'BOTH: TOOL CALL + TOOL RESULT', INK)
    f = M(34, 600)
    a, y = card(d, t, rv + 0.4, 850, 190, 'REQUEST · AI > TOOL', REQ, 2)
    T(d, (X0 + 24, y + 70), 'read_file(".env")', f, INK, a)
    if t > rv + 2.4:
        chip(d, X0 + 24, y + 120, 'BLOCKED: .env / .key FILE', RED, prog(t, rv + 2.4, 0.3), solid=True, f=M(24, 800))
    a, y = card(d, t, rv + 5.0, 1060, 200, 'RESPONSE · TOOL > AI', RES, 3)
    T(d, (X0 + 24, y + 66), 'read_file("config.py") returned:', S(28, 600), DIM, a)
    redact_line(d, X0 + 24, y + 116, [('API_KEY = "', False), ('sk-9f8a2c71e4b0', True), ('"', False)], a, f, prog(t, rv + 7.4, 0.7))
    rise(d, t, rv + 9.6, (X0, 1300), 'BLOCK THE CALL. SCRUB THE RESULT.', fit(D, 'BLOCK THE CALL. SCRUB THE RESULT.', X1 - X0, 80), REQ)

def s_recap(d, t):
    label(d, t, '05 / THE BIG PICTURE'); title(d, t, '1 HARNESS. 4 DOORS.')
    lit = tuple(g for g in (1, 2, 3, 4) if t > 1.0 + (g - 1) * 1.4)
    pos = hmap(d, t, 820, 72, prog(t, 0.5), lit=lit, gs=24)
    notes = {1: ('redact SSNs', REQ, -1), 2: ('block .env', REQ, -1), 3: ('scrub keys', RES, 1), 4: ('right patient,\nkid-safe', RES, 1)}
    for g, (txt, col, side) in notes.items():
        if g not in lit: continue
        gx, gy = pos[GATES[g]]; a = prog(t, 1.0 + (g - 1) * 1.4)
        for j, ln in enumerate(txt.split('\n')):
            yy = gy - 56 - (len(txt.split('\n')) - 1 - j) * 34 if side < 0 else gy + 50 + j * 34
            T(d, (gx, yy), ln, M(26, 800), col, a, 'mm')
    para(d, t, 6.6, X0, 1040, 'Request guardrails run before a step. Response guardrails run after it. Sensitive data usually needs both.', S(38, 700), INK, X1 - X0, 50)
    rise(d, t, 8.6, (X0, 1300), 'GUARD THE WAY IN AND OUT.', fit(D, 'GUARD THE WAY IN AND OUT.', X1 - X0, 84), ACC)

SHEET = [('1', 'REQUEST', 'User > AI', 'Redact SSNs and IDs', REQ),
         ('2', 'TOOL CALL', 'AI > tool', 'Block .env and .key files', REQ),
         ('3', 'TOOL RESULT', 'Tool > AI', 'Scrub API keys', RES),
         ('4', 'RESPONSE', 'AI > user', 'Right patient only. Kid-safe.', RES)]
def s_sheet(d, t):
    label(d, t, 'SCREENSHOT THIS')
    title(d, t, 'AGENT GUARDRAILS', size=120, col=ACC)
    y = 640
    for i, (n, k, path, v, col) in enumerate(SHEET):
        a = prog(t, 0.8 + i * 0.4)
        box(d, (X0, y, X1, y + 118), a)
        shield(d, X0 + 46, y + 56, 24, col, a, True, n)
        T(d, (X0 + 100, y + 34), k, M(26, 800), col, a, 'lm'); T(d, (X0 + 100 + tw(k, M(26, 800)) + 16, y + 34), path, M(24, 600), DIM, a, 'lm')
        T(d, (X0 + 100, y + 80), v, S(38, 700), INK, a, 'lm')
        y += 134
    a = prog(t, 4.0)
    T(d, (X0, 1196 + (1 - a) * 20), 'WHICH ONE WOULD YOU', D(64), INK, a)
    T(d, (X0, 1268 + (1 - a) * 20), 'ADD FIRST? COMMENT 1–4', D(64), ACC, a)
    T(d, (X0, 1404), 'All names, numbers and keys on screen are made up.', S(20, 500), DIM, prog(t, 2.0))

SCENES = [s_hook, s_map, s_patients, s_kids, s_keys, s_recap, s_sheet]
