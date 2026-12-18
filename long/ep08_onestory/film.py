"""Ep 8, one story. python3 film.py W stills out.jpg t... | render out.mp4"""
import home as H, numpy as np
from home import *
import kit, s1, s2, s3
from kit import F as KF_, PB, PM, AB, AM, GF, fixar, ribbon, pill, big_ar, nt, mix_w, mixed, GOLD, MINT, CREAM, WHITE, NAVY, kk
import script
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter
import subprocess, json, os
if __name__ == "__main__" or True: W = os.environ["EP8W"]
M = json.load(open(W + "/marks.json")); CAPS = script.build(W); END = M["END"][1]; FPS = 25
_v = np.fromfile(W + "/voice.f32", np.float32); _n = len(_v) // 1920; ENV = np.sqrt((_v[:_n * 1920].reshape(-1, 1920) ** 2).mean(1)); ENV = np.clip(ENV / np.percentile(ENV, 93), 0, 1.15)
WHO = [(c[0], c[1], c[2]) for c in CAPS]
def talk(t, who):
    for a, b, w in WHO:
        if a - .05 <= t <= b + .1: return float(ENV[min(_n - 1, int(t * 25))]) * .55 if (w == who) else 0.
    return 0.
def Q(t): return cl((t - 60) / 190)      # the evening: afternoon -> night by the verse of hope
def stime(a): return next(c[0] for c in CAPS if c[3].startswith(a))
def et(a): return next(c[1] for c in CAPS if c[3].startswith(a))
BL = lambda t, p=0: blink(t % 3.7, [1.2 + p]) if int(t / 3.7) % 2 else blink(t % 3.7, [.6 + p, 2.9])
# ---------- home shots ----------
def two(cr, t, u, k, df={}, bf={}, items="", z=1., zx=960):
    """both at the table"""
    q = Q(t); cam(cr, z * (1.0 + .045 * k), zx, 560); room(cr, q, t, table=False); D = dict(tilt=-.02 + .015 * math.sin(t * .9), turn=-.45, look=(-.6, .25), lid=BL(t, .3), smile=.35, brow=(4, 3), mo=talk(t, "D")); D.update(df); B = dict(tilt=.02 + .02 * math.sin(t * 1.1), turn=.42, look=(.55, -.35), lid=BL(t), smile=.2, brow=(3, 3), mo=talk(t, "B")); B.update(bf)
    dad(cr, 1170, 430, 1.42, t, **D); boy(cr, 650, 600, 1.24, t, **B); shade(cr, q); tabletop(cr, q)
    if "p" in items: lay_phone(cr, 800, 930, .5, "d" in items)
    if "g" in items: glass(cr, 900, 960, .72, t)
    if "f" in items: [side_plate(cr, x, 940, 1.0) for x in (600, 1190)]
    motes(cr, t)
def shade(cr, q): glow(cr, 1010, 200, 900, h("FFC46E"), .16 * lampglow(q))
def lay_phone(cr, x, y, s, dark): cr.save(); cr.translate(x, y); cr.scale(s, s * .34); cr.rotate(-.18); rr(cr, -110, -210, 220, 420, 34); paint(cr, h("22242E"), lw=6, hi=2.0); rr(cr, -96, -190, 192, 380, 24); fill(cr, h("2C2F3B") if dark else h("F3EEE6")); cr.restore()
def side_plate(cr, x, y, s): cr.save(); cr.translate(x, y); cr.scale(s, s); soft(cr, 0, 8, 170, 30, (0, 0, 0), .35); ell(cr, 0, 0, 150, 34); paint(cr, h("F7F1E6"), lw=3, lo=.85); ell(cr, 0, -4, 108, 22); paint(cr, h("EFE6D6"), lw=0); ell(cr, -30, -16, 56, 22); paint(cr, h("FFFBF0"), lw=2); path(cr, [(16, -14), (36, -40), (70, -38), (84, -16), (60, -6)]); paint(cr, h("B9682F"), lw=3, hi=1.35); cr.restore()
def cu(cr, t, u, k, who, x=None, y=560, s=2.35, steam=False, **f):
    """close-up in the same room, background thrown out of focus by frame()"""
    x = x or {"B": 800, "D": 1120, "G": 960}[who]
    if who == "B": B = dict(tilt=.03 * math.sin(t * .9), turn=.25, look=(.5, -.25), lid=BL(t), smile=.2, brow=(3, 3), mo=talk(t, "B")); B.update(f); boy(cr, x, y, s * (1 + .035 * k), t, **B)
    elif who == "D": D = dict(tilt=.02 * math.sin(t * .8), turn=-.28, look=(-.45, .2), lid=BL(t, .3), smile=.3, brow=(3, 3), mo=talk(t, "D")); D.update(f); dad(cr, x, y, s * .95 * (1 + .035 * k), t, **D)
    else: G = dict(tilt=.02 * math.sin(t * .7), turn=0., look=(0, .2), lid=BL(t, .2)); G.update(f); gran(cr, x, y, s * .92 * (1 + .03 * k), t, **G)
def CU(who, **kw):
    ex = {n: kw.pop(n) for n in ("glowp", "dk") if n in kw}; ex["who"] = who; return ("cu", lambda cr, t, u, k: cu(cr, t, u, k, who, **{a: (b(t, u) if callable(b) else b) for a, b in kw.items()}), ex)
def TW(df={}, bf={}, items="", z=1., zx=960):
    ev = lambda d, t, u: {a: (b(t, u) if callable(b) else b) for a, b in d.items()}
    return ("full", lambda cr, t, u, k: two(cr, t, u, k, ev(df, t, u), ev(bf, t, u), items, z, zx))
# hook
def o1(cr, t, u, k): q = 0; cam(cr, 1.0 + .05 * k, 960, 560); room(cr, q, t); 
def o2(cr, t, u, k): cam(cr, 1.0 + .20 * k, 960, 560); hallview(cr, 0, -40, 1920, 1180, .05, t, None, .8)
def o4(cr, t, u, k): cam(cr, 1.0 + .03 * k, 960, 560); hallview(cr, 0, -40, 1920, 1180, .05, t, .9 + .0 * k, .8)
MSG = "Sorry… not sorry"
def phone_shot(typed, sent, z0=1.0, z1=1.06, q=None):
    def f(cr, t, u, k): cam(cr, lerp(z0, z1, k), 960, 600); vg2(cr, -300, -200, 2520, 1500, mix(h("C08A5C"), h("4A3648"), q or Q(t)), mix(h("8A5632"), h("30222F"), q or Q(t))); [stroke(cr, [(-200, 60 + i * 190), (900, 70 + i * 190), (2200, 56 + i * 190)], h("5E3A24"), 4, .35) for i in range(6)]; phone(cr, t); chat(cr, t, u, typed, sent)
    return f
def chat(cr, t, u, typed, sent):
    rr(cr, PX + 16, PY + 16, PW - 32, 112, 40); fill(cr, h("E4DCEF")); ell(cr, PX + 84, PY + 76, 32, 32); fill(cr, h("CFC0E2")); ell(cr, PX + 84, PY + 78, 17, 19); fill(cr, h("D6A27C"))
    y = PY + 250; p = spring(u - sent, 1.8, 7) if sent is not None else 1
    if sent is None or u > sent: cr.save(); cr.translate(PX + PW - 40, y + 60); cr.scale(max(.01, p), max(.01, p)); cr.translate(-(PX + PW - 40), -(y + 60)); rr(cr, PX + 70, y, PW - 108, 190, 34); fill(cr, h("3F8F8A")); emoji(cr, PX + PW / 2 + 16, y + 132, 36); cr.restore()
    rr(cr, PX + 40, PY + PH - 130, PW - 80, 78, 38); fill(cr, h("FFFFFF"))
def chat_text(typed, sent):
    def f(im, t, u, z):
        d = ImageDraw.Draw(im); P = lambda x, y: (960 + (x - 960) * z, 600 + (y - 600) * z)
        d.text(P(PX + 132, PY + 76), "Grandma", font=KF_(PB, int(34 * z)), fill=(60, 48, 74), anchor="lm")
        if sent is None or u > sent + .18: d.text(P(PX + PW / 2 + 16, PY + 302), MSG, font=KF_(PB, int(34 * z)), fill=(255, 255, 255), anchor="mm")
        if typed and u < sent: n = int(len(MSG) * cl(u / typed)); d.text(P(PX + 66, PY + PH - 91), MSG[:n] + ("|" if int(t * 3) % 2 else ""), font=KF_(PM, int(27 * z)), fill=(70, 70, 84), anchor="lm")
    return f
# past: told as memory. story frame from Ep 8's kit
def past(fn): return ("past", fn)
def into(cr, t, u, k, inner, frame_fn, rect0, t0, dur):
    """the thing on screen opens up and becomes the next place"""
    frame_fn(cr, t, u, k); q = io((u - t0) / dur)
    if q <= 0: return
    x, y, w, hh = rect0; x, y, w, hh = lerp(x, 0, q), lerp(y, 0, q), lerp(w, 1920, q), lerp(hh, 1080, q); cr.save(); cr.identity_matrix(); rr(cr, x, y, w, hh, lerp(42, 1, q)); cr.clip(); sc = max(w / 1920, hh / 1080); cr.translate(x + w / 2, y + hh / 2); cr.scale(sc, sc); cr.translate(-960, -540); cr.push_group(); inner(cr, t, u, k * .3); cr.pop_group_to_source(); cr.paint_with_alpha(cl(q * 3)); cr.restore()
def p2g(cr, t, u, k): into(cr, t, u, k, lambda c, t, u, k: s1.town_wide(c, t, 0), lambda c, t, u, k: phone_shot(0, None, 1, 1, .12)(c, t, u, 0), (PX + 16, PY + 16, PW - 32, PH - 32), .35, 1.5)
def walkin(cr, t, u, k): s1.morning(cr, t, u, k)
def glass_in(cr, t, u, k):
    q = Q(t); cam(cr, 1.0, 960, 560); vg2(cr, -200, -200, 2400, 900, mix(h("EDCBA0"), h("5E4F70"), q * .62), mix(h("D9AE80"), h("4C405E"), q * .6)); glow(cr, 1300, 60, 900, h("FFD08A"), .5); tabletop(cr, q, 620); p = 1 - (1 - cl(u / 1.5)) ** 3; glass(cr, lerp(2100, 960, p), 900, 2.1, t, math.sin(u * 14) * max(0, 1 - u / 2.4))
def glass_zoom(cr, t, u, k): z = lerp(1, 5.2, io(u / 2.4)); cr.translate(960, 720); cr.scale(z, z); cr.translate(-960, -720); glass_in(cr, t, 9, k)
def plate_shot(kind):
    def f(cr, t, u, k): q = Q(t); cam(cr, 1.0 + .06 * k, 960, 540); vg2(cr, -200, -200, 2400, 1500, mix(h("B87C4C"), h("6E4A4C"), q * .6), mix(h("8A5632"), h("452F3C"), q * .6)); [stroke(cr, [(-200, 60 + i * 190), (900, 70 + i * 190), (2200, 56 + i * 190)], h("5E3A24"), 4, .35) for i in range(6)]; glow(cr, 900, 200, 1000, h("FFD08A"), .35); plate(cr, 960, 560, 360, kind); stroke(cr, [(1440, 330), (1440, 800)], h("D8D8DE"), 15); stroke(cr, [(480, 330), (480, 800)], h("D8D8DE"), 13)
    return f
VT = (185.32, 186.22, 187.20, 188.08, 188.98)
def veg(cr, t, u, k):       # greens, cucumbers, garlic, lentils, onions: ordinary baskets, one by one
    s2.cloth(cr, t, k)
    for i, kd in enumerate(("greens", "cucumber", "garlic", "lentils", "onion")):
        q = kk(t, VT[i] - .15, .3)
        if q > 0: s2.food(cr, kd, 270 + i * 345, 880 - 200 * (1 - q) ** 2, 1.35 * (.7 + .3 * q) * (1 + .08 * math.sin(min(1, q) * math.pi)))
def ages(cr, t, u, k): s3.line_t(cr, 357.9 + u, u, k)
def scroll1(cr, t, u, k):   # the pledge, written and held to: the scroll alone, opening
    cam(cr, 1.0 + .07 * k, 960, 560); kit.sky(cr, "B98862", "F0D3A2"); kit.hills(cr, 860, 30, "9A6F4A", 2); glow(cr, 960, 560, 900, h("FFE6B0"), .5); q = io((u + .3) / 1.3); w = lerp(60, 900, q); rr(cr, 960 - w / 2, 420, w, 400, 8); paint(cr, h("F3E4C2"), lw=5, lo=.9); cr.save(); cr.rectangle(960 - w / 2 + 30, 420, max(1, w - 60), 400); cr.clip(); [stroke(cr, [(960 - 380 + (i * 67) % 190 * .5, 476 + i * 52), (960 + 380, 476 + i * 52)], h("B59A6C"), 10) for i in range(6)]; cr.restore()
    for x in (960 - w / 2, 960 + w / 2): rr(cr, x - 34, 380, 68, 480, 30); paint(cr, h("8A5B2E"), lw=5); [(ell(cr, x, y, 26, 18), paint(cr, h("C79A3E"), lw=4)) for y in (372, 868)]
def emptytown(cr, t, u, k): cam(cr, 1.0 + .10 * k, 960, 700); s1.town_wide(cr, t, k, "F1B77C", "FBE4B8"); glow(cr, 960, 640, 700, h("FFF1C4"), .6)
def ways(cr, t, u, k):      # one road, two ways, and Rayyan looking at them
    b = s1.back; s1.back = lambda *a, **kw: None; s1.h9(cr, 33.0 + u, u, k); s1.back = b; boy_back(cr, 960, 1060, .36, t, 0)
def down(cr, t, u, k): s2.downroad(cr, t, u, k)
def win(cr, t, u, k, hill=0.): q = Q(t); z = lerp(1.35, 1.75, k); cr.translate(960, 540); cr.scale(z, z); cr.translate(-390, -390); room(cr, q, t, False)
def lights(cr, t, u, k):    # one land at night: many homes, many small lights, one sky
    cam(cr, 1.10 - .10 * k, 960, 700); vg2(cr, -300, -200, 2520, 1500, h("1E2A55"), h("E9A86E")); kit.stars(cr, .8); glow(cr, 960, 660, 900, h("FFD9A0"), .55 + .3 * k)
    for y, c, n in ((660, "4E4A76", 9), (760, "3B3A63", 12), (880, "292B50", 14)):
        path(cr, [(-300, 1300), (-300, y), (200, y - 46), (700, y + 20), (1200, y - 40), (1700, y + 14), (2220, y - 30), (2220, 1300)]); fill(cr, h(c))
        for i in range(n):
            random.seed(y * 31 + i); x = -60 + i * 2000 / n + random.random() * 60; yy = y + 30 + random.random() * 40; w = 34 + (y - 640) * .10; on = seg(u, .2 + random.random() * 2.2, .9 + random.random() * 2.6); cr.rectangle(x, yy - w * .8, w, w * .8); fill(cr, sh(h(c), .62)); path(cr, [(x - 6, yy - w * .8), (x + w / 2, yy - w * 1.3), (x + w + 6, yy - w * .8)], ten=.01); fill(cr, sh(h(c), .5)); cr.rectangle(x + w * .34, yy - w * .56, w * .32, w * .34); fill(cr, h("FFDF94"), on); glow(cr, x + w / 2, yy - w * .4, w * 1.3, h("FFCB70"), .55 * on)
def net_in(cr, t, u, k):    # the message bubble becomes the net
    a = 1 - io((u - .25) / .8); s3.sea(cr, t, k, 12, 1)
    if a > 0: cr.identity_matrix(); cr.push_group(); rr(cr, lerp(700, 520, 1 - a), lerp(430, 520, 1 - a), lerp(520, 900, 1 - a), lerp(200, 380, 1 - a), 40); fill(cr, h("3F8F8A")); cr.pop_group_to_source(); cr.paint_with_alpha(a)
def sea_fish(cr, t, u, k): s3.sea(cr, t, k, 12)
def sea_still(cr, t, u, k): s3.shtxt(cr, t, u, k)
def empty_chair(cr, t, u, k): q = 1; cam(cr, 1.0 + .05 * k, 800, 700); room(cr, q, t, False); dad(cr, 1170, 430, 1.42, t, tilt=.02, turn=.5, look=(.8, -.1), lid=BL(t), smile=.4, brow=(4, 2)); tabletop(cr, q); lay_phone(cr, 800, 930, .5, True); glass(cr, 900, 960, .72, t); motes(cr, t)
def hall_walk(a, b, z=1.): return ("full", lambda cr, t, u, k: (cam(cr, z + .04 * k, 960, 520), hallview(cr, 0, -40, 1920, 1180, 1, t, lerp(a, b, k), 1.)))
def door_big(cr, t, u, k, kn=True):
    cam(cr, 1.0 + .03 * k, 960, 600); vg2(cr, -200, -200, 2400, 1500, h("5A5078"), h("3E3658")); door(cr, 960, 1010, 640, 960, 1, 1); cr.rectangle(-200, 1010, 2400, 300); fill(cr, h("3F2F46")); glow(cr, 960, 1030, 900, h("FFDB8C"), .5)
    j = sum(math.exp(-(u - x) * 18) * math.sin((u - x) * 60) for x in KN if u > x) * 5 if kn else 0; boy_back(cr, 760 + j * .3, 1230, 1.08, t, 0., 0); 
KN = (.40, .70, 1.00)
def opened(cr, t, u, k):
    q = io(u / 1.0); cam(cr, 1.04 + .05 * k, 960, 560); vg2(cr, -200, -200, 2400, 1500, h("5A5078"), h("3E3658")); x0, w = 560, 800; rr(cr, x0 - 40, -60, w + 80, 1300, 10); fill(cr, h("A897A6")); cr.save(); cr.rectangle(x0, -20, w, 1200); cr.clip(); vg2(cr, x0, -20, w, 1200, h("FFE2AE"), h("F2B97A")); glow(cr, 960, 260, 700, h("FFF3CC"), .9); rr(cr, x0 + 90, 120, 170, 130, 8); fill(cr, h("C98F72")); rr(cr, 1120, 300, 190, 18, 6); fill(cr, h("B07A4E")); ell(cr, 1210, 262, 40, 40); fill(cr, h("FFF6DA"))
    for sd in (-1, 1): limb(cr, (960 + sd * 270, 960), (960 + sd * lerp(330, 470, q), 1040), (960 + sd * lerp(300, 640, q), lerp(1250, 1010, q)), (190, 170, 150), sh(H.GRC, 1.06), open_=.3)
    gran(cr, 960, 470, 1.62, t, tilt=.03 * math.sin(t), pitch=.35, look=(0, .5), lid=lerp(.25, BL(t), q), smile=lerp(.2, .95, q), brow=(8, 2), wet=.5, low=.1)
    cr.restore(); dw = w * (1 - .93 * q); cr.rectangle(x0, -20, dw, 1200); paint(cr, h("7B505A"), lw=4); boy_back(cr, 890, 1870, 1.22, t, 0, 1)
def hug(cr, t, u, k):
    cam(cr, 1.0 + .06 * k, 960, 560); vg2(cr, -200, -200, 2400, 1500, h("FFE2AE"), h("EBA967")); glow(cr, 960, 260, 1100, h("FFF3CC"), .9); r = .02 * math.sin(u * 1.5); cr.translate(960, 1000); cr.rotate(r); cr.translate(-960, -1000); q = spring(u + .3, 1., 4)
    G = dict(tilt=-.14, turn=-.35, lid=1., pitch=.4, smile=.9, brow=(9, 3)); arm = lambda: limb(cr, (1300, 930), (1030, 1140), (640, 1085), (210, 190, 170), sh(H.GRC, 1.05), open_=.4)
    k_ = (C.HIJ, C.MSK, C.DRS); C.HIJ, C.MSK, C.DRS = h("CFC0E2"), h("D6A27C"), H.GRC; mum_body(cr, 1050, 400, 1.7, 0); C.HIJ, C.MSK, C.DRS = k_; arm(); gran(cr, 1050, 400, 1.7, t, nobody=True, **G)
    boy(cr, lerp(640, 745, cl(q, 0, 1.05)), 660, 1.5, t, tilt=.20, turn=.45, lid=1., smile=.7, brow=(9, 3), tear=.5, tt=t); cr.save(); cr.rectangle(-300, 900, 1270, 600); cr.clip(); arm(); cr.restore(); motes(cr, t)
def gatelight(cr, t, u, k): s1.ch1(cr, t, u, k); 
def gate_open(cr, t, u, k): cam(cr, 1.05 + .30 * k, 960, 700); kit.sky(cr, "F1B77C", "FBE4B8"); kit.wall_gate(cr, t, io(u / 2.2)); kit.ground(cr, c="CFA26D"); glow(cr, 960, 700, 800, h("FFF1C4"), .55)
def nxt(cr, t, u, k): s3.nextep(cr, t, u, k)
def outside(cr, t, u, k):   # the same home, from the street
    q = OUTQ[0]; cam(cr, .80 + .05 * k, 960, 1180);  view(cr, -400, -500, 2800, 1500, q, t); cr.rectangle(-400, 860, 2800, 500); fill(cr, mix(h("7AA873"), h("232A48"), q)); wl = mix(h("F3E2C6"), h("6C6488"), q * .8); cr.rectangle(560, 420, 800, 480); paint(cr, wl, lw=0); path(cr, [(500, 430), (960, 190), (1420, 430)], ten=.01); fill(cr, mix(h("B8604A"), h("4B3A58"), q * .8))
    for x, on in ((640, 1), (1090, .95)): rr(cr, x, 520, 190, 180, 10); fill(cr, mix(h("BFE3F2"), h("FFD98A"), q)); glow(cr, x + 95, 610, 260, h("FFD27A"), .6 * q * on); cr.rectangle(x + 90, 520, 10, 180); cr.rectangle(x, 604, 190, 10); fill(cr, wl)
    door(cr, 960, 900, 150, 290, q, q); [(ell(cr, x, 890, 110, 80), fill(cr, mix(h("6E9C68"), h("2A3154"), q))) for x in (480, 1440, 1560)]; path(cr, [(890, 900), (1030, 900), (1250, 1300), (670, 1300)], ten=.01); fill(cr, mix(h("E8D5B0"), h("4A4668"), q))
OUTQ = [.42]
def intro(cr, t, u, k): OUTQ[0] = .42; outside(cr, t, u, k)
def final(cr, t, u, k): OUTQ[0] = 1.; outside(cr, t, u, k)
s_ = stime; P13 = M["p13"][0]; IN0, IN1 = M["INTRO"]; T0 = {}
for nme, fn in (("59c", 0),): pass
SAD = dict(smile=-.5, brow=(-2, 6), look=(0, .7), lid=.35, pitch=.3)
SH = [
 (0, TW(dict(turn=-.6, look=(-.7, .4), smile=-.15, brow=(-6, 2)), dict(turn=.2, look=(.2, .7), smile=-.35, brow=(4, 6), lid=.3), z=1.02)),
 (s_("Go to Grandma")- .05, ("full", o2)), (s_("Rayyan had shouted") - .05, CU("G", smile=-.35, look=(-.2, .8), lid=.38, brow=(7, -2), pitch=.35, turn=-.2, mo=0)), (s_("He knew it") - .05, CU("B", turn=-.2, look=(-.4, .8), smile=-.45, lid=.35, brow=(8, 2))),
 (s_("But her door") - .05, ("full", o4)), (s_("and his phone") - .05, CU("B", turn=0, pitch=.5, look=(0, .9), lid=.42, smile=0, brow=(0, 2), glowp=1)), (s_("So he typed"), ("full", phone_shot(3.2, 4.4, q=.12))),
 (s_("“Done,”") - .05, CU("B", turn=.1, smile=.8, brow=(2, 8), look=(.4, -.2))), (s_("His dad looked") - .02, CU("D", turn=-.1, pitch=.45, look=(-.1, .9), lid=.4, smile=-.35, brow=(-7, 4))), (s_("Then he sat") - .05, TW(dict(tilt=lambda t, u: lerp(.06, -.02, io(u / 1.2)), smile=.15), dict(smile=.1, look=(.6, -.2)), "p")),
 (s_("who were also") , CU("D", smile=.2, brow=(5, 2))), (IN0 - .05, ("logo", None)), (IN0 + 7.76, ("full", intro)),
 (M["p02"][0] - .5, ("full", p2g)), (s_("Enter this town") - .05, past(walkin)), (s_("Go in through") - .05, past(s1.v58a)), (s_("We will forgive") - .05, past(s1.bow)),
 (s_("“In Arabic") - .05, CU("D", smile=.35)), (s_("Rayyan shrugged") - .05, CU("B", tilt=lambda t, u: .08 * math.sin(min(u, 1) * 3.1), y=lambda t, u: 560 - 16 * math.exp(-((u - .45) / .25) ** 2), smile=.35, brow=(6, 9))), (s_("“It was easy") - .05, TW(dict(brow=(6, 3)), dict(smile=.3), "p")),
 (s_("“But those who") - .05, past(s1.h6)), (s_("So We sent") - .05, past(s1.v59b)), (s_("“The Prophet") - .05, past(s1.dusk_gate)), (s_("They dragged") - .05, past(s1.drag)), (s_("and said something") - .05, past(s1.grain)), (s_("Rayyan nearly") - .05, CU("B", smile=.95, low=.25, brow=(5, 9), turn=.15)), (s_("“No,” said his dad.") - .05, CU("D", smile=-.1, brow=(-3, 2), turn=-.3)), (s_("Rayyan turned his phone") - .05, TW(dict(look=(-.6, .3), smile=.1), dict(look=(.3, .8), smile=-.2, pitch=.3, lid=.3, brow=(6, 2)), "pd", 1.22, 800)),
 (M["p04"][0] - .4, CU("B", smile=-.1, brow=(5, 0), look=(.2, .4))), (s_("“Maybe Allah"), CU("B", smile=-.15, brow=(8, 0), look=(.55, -.35), s=2.6)), (s_("His dad slid") - .05, ("full", glass_in)), (s_("Now imagine") - .3, ("full", glass_zoom)), (s_("Now imagine") + 1.55, past(s2.empty)), (s_("Strike the rock") - .05, past(s2.rock_c)), (s_("Twelve springs burst") - .05, past(s2.springs)), (s_("and each group") - .05, past(s2.sp2)), (s_("Eat and drink") - .05, past(s2.pool)), (s_("“Twelve springs,”") - .05, CU("B", smile=.6, brow=(7, 9), es=1.2)), (s_("“And every tribe") - .05, TW(dict(smile=.5), dict(smile=.5, brow=(5, 7)), "gd")),
 (M["p05"][0] - .5, TW({}, dict(smile=.5, brow=(5, 6)), "fg")), (s_("Rayyan looked at it") - .05, ("full", plate_shot("chicken"))), (s_("“Chicken again") - .05, CU("B", smile=-.45, brow=(-4, 2), look=(.5, -.2))), (s_("His dad smiled") - .05, CU("D", smile=.9, brow=(6, 5), low=.12)), (s_("Allah gave them") - .35, ("full", plate_shot("manna"))), (s_("Food they never") - .05, past(s2.camp)), (s_("And listen to what") - .05, CU("D", smile=.1)),
 (s_("“Remember when you said") - .05, past(s2.one_food)), (s_("So ask your Lord") - .05, past(veg)), (s_("He said: Would you") - .05, past(s2.swap)), (s_("Go down to a town") - .05, past(down)), (s_("Disgrace") - .05, past(s2.text1)), (s_("That was because they dis") - .05, past(s2.text2)),
 (M["p07"][0] - .4, CU("B", pitch=.4, look=(0, .9), lid=.35, smile=-.2, brow=(5, 0))), (s_("“No. Nothing") - .05, past(s2.onion1)), (s_("But the verse doesn") - .05, CU("D", smile=.05, brow=(0, 2))), (s_("It was getting dark") - .05, ("full", win)), (s_("When Rayyan spoke") - .05, CU("B", smile=-.35, brow=(9, -1), look=(.2, .3), s=2.1, wet=.4)), (s_("“No,” his dad said") - .05, TW(dict(smile=.4, brow=(6, 2)), dict(smile=-.1, brow=(8, 0)), "fg", 1.12, 960)),
 (s_("“The believers") - .05, past(lights)), (M["p08"][0] - .5, CU("D", smile=.35)), (s_("“It is every") - .05, past(ages)), (s_("And when Allah sent") - .05, past(s3.dawn)), (s_("“So Allah didn") - .05, CU("B", smile=.45, brow=(8, 3), wet=.4)), (s_("“Allah doesn") - .05, TW(dict(smile=.7, brow=(6, 3)), dict(smile=.5, brow=(6, 3)), "g", 1.14, 930)),
 (M["p09"][0] - .6, CU("B", smile=.1, brow=(9, 1), wet=.5, look=(.5, -.4))), (s_("His dad nodded") - .05, CU("D", pitch=lambda t, u: .25 * math.sin(u * 3.2) ** 2, smile=.5, brow=(5, 2))), (s_("“Remember when We took") - .25, past(s3.mt1)), (s_("Hold firmly") - .05, past(scroll1)), (s_("But after that") - .05, past(s3.leave)), (s_("If it were not") - .05, past(s3.dawn)), (s_("“They broke it") - .05, CU("B", smile=-.35, brow=(9, -2), wet=.5)), (s_("“Listen to that last") - .05, CU("D", smile=.35, brow=(6, 1))), (s_("They turned away…") - .05, TW(dict(smile=.6, brow=(7, 2)), dict(smile=.35, brow=(7, 2)), "gd", 1.1, 930)),
 (M["p10"][0] - .6, CU("B", pitch=.2, look=(-.4, .6), lid=.2, smile=0, brow=(2, 3))), (s_("Then he picked") - .05, CU("B", pitch=.45, look=(0, .9), lid=.4, smile=.1, brow=(2, 5), glowp=1)), (s_("“But technically") - .05, CU("B", smile=.35, brow=(2, 9), turn=.3, glowp=.6)), (s_("It’s right there") - .05, ("full", phone_shot(0, None))), (s_("His dad was quiet") - .05, CU("D", smile=0, brow=(3, 0))), (s_("“There were people") - .05, past(s3.sh0)), (s_("And that was the day") - .05, past(sea_fish)), (s_("Ibn Kathir tells") - .05, CU("D", smile=.05, brow=(1, 2))), (s_("They put their nets") - .05, past(net_in)), (s_("The fish swam") - .05, past(s3.netc)), (s_("And they collected") - .05, past(s3.sh_net2)), (s_("Rayyan saw it") - .05, CU("B", smile=-.1, brow=(7, 7), es=1.22, s=2.6)), (s_("“Technically.”") - .15, CU("D", smile=.05, brow=(3, 1), s=2.5)),
 (M["p11"][0] - .5, past(sea_still)), (s_("So We made it") - .05, past(s3.steps)), (s_("For a moment") - .05, TW(dict(smile=0, look=(-.2, .6), lid=.25), dict(smile=-.3, look=(0, .8), lid=.35, brow=(8, 0)), "g", 1.0)), (s_("“They didn’t shout") - .05, CU("D", smile=.05, brow=(4, 0))), (s_("Rayyan looked at his message") - .05, ("full", phone_shot(0, None, 1.0, 1.35))), (s_("And he knew") - .05, CU("B", smile=-.5, brow=(10, -2), look=(0, .85), lid=.38, pitch=.3, s=2.5, wet=.6)),
 (M["p12"][0] - .5, ("full", empty_chair)), (s_("The hall felt") - .05, hall_walk(.95, .72)), (s_("There was a light") - .05, hall_walk(.66, .50, 1.35)), (s_("Two things. That’s all he") - .05, hall_walk(.40, .16, 1.7)), (s_("He knocked") - 1.75, ("full", door_big)), (s_("He lowered his head") - .05, CU("B", turn=-.05, pitch=lambda t, u: .75 * io(u / .9), look=(0, .9), lid=lambda t, u: lerp(.1, .6, io(u / .9)), smile=-.3, brow=(10, -1), dk=1)), (s_("“Sorry, Grandma") - .6, CU("B", turn=0, pitch=.25, look=(0, -.2), lid=.15, smile=-.05, brow=(11, 0), wet=.8, s=2.6, dk=1)), (s_("She had already") - .5, ("full", opened)), (s_("She had already") + 2.0, ("full", hug)),
 (P13 - .6, ("full", gate_open)), (s_("The Prophet ﷺ said that") - .05, ("full", emptytown)), (s_("Astaghfirullah") - .1, ("full", emptytown)), (s_("So when Allah") - .05, ("full", ways)), (s_("Tonight") - .05, ("full", final)), (s_("And if there") - .05, ("full", lambda cr, t, u, k: (cam(cr, 1.0 + .10 * k, 960, 520), hallview(cr, 0, -40, 1920, 1180, 1, t, None, 1.)))), (s_("Next time") - .05, ("full", nxt)), (s_("Share this") - .05, ("full", final)), (9999, None)]
SH.sort(key=lambda x: x[0])
V = s1.V; w61 = V[61].split(" "); i1 = next(i for i, w in enumerate(w61) if w.startswith("قَالَ")); i2 = next(i for i, w in enumerate(w61) if w.startswith("ذَٰلِكَ"))
e_ = lambda a: next(c[5] for c in CAPS if c[3].startswith(a))
RB = [(s_("Enter this town"), e_("and We will give"), "2:58", V[58]), (s_("“But those who"), e_("because they kept"), "2:59", V[59]), (s_("“Remember when Musa"), e_("and do not spread"), "2:60", V[60]), (s_("“Remember when you said"), e_("its greens"), "2:61 (part 1 of 3)", " ".join(w61[:i1])), (s_("He said: Would you"), e_("Disgrace"), "2:61 (part 2 of 3)", " ".join(w61[i1:i2])), (s_("That was because they rej"), e_("That was because they dis"), "2:61 (part 3 of 3)", " ".join(w61[i2:])), (s_("“The believers"), e_("They will have nothing"), "2:62", V[62]), (s_("“Remember when We took"), e_("so that you may"), "2:63", V[63]), (s_("But after that"), e_("you would have been"), "2:64", V[64]), (s_("“You already know"), e_("We said to them"), "2:65", V[65]), (s_("So We made it"), e_("and a lesson"), "2:66", V[66])]
RIB = [(a, b, r, s1.lines(x)) for a, b, r, x in RB]
BADGE = [(.6, 4.2, "Fictional story  ·  Verses and hadith are cited on screen"), (s_("“Hittah"), e_("explained it as"), "Tafsir Ibn Kathir 2:58"), (s_("“The Prophet ﷺ told"), e_("and said something"), "Sahih al-Bukhari 3403"), (s_("“And every tribe"), e_("“And every tribe"), "Tafsir Ibn Kathir 2:60"), (s_("Allah gave them"), e_("Food they"), "Tafsir Ibn Kathir 2:61"), (s_("“Ibn Kathir explains"), e_("believing in him"), "Tafsir Ibn Kathir 2:62, with Quran 3:85"), (s_("And that was the day"), e_("And that was the day"), "Quran 7:163"), (s_("Ibn Kathir tells"), e_("And they collected"), "From Tafsir Ibn Kathir 2:65, not from the verse itself"), (s_("The Prophet ﷺ said that"), e_("for forgiveness more"), "Sahih al-Bukhari 6307")]
def vig():
    yy, xx = np.mgrid[0:1080, 0:1920]; r = np.clip(((xx - 960) / 1180) ** 2 + ((yy - 540) / 760) ** 2 - .55, 0, 1); a = np.zeros((1080, 1920, 4), np.uint8); a[..., 0] = 26; a[..., 1] = 10; a[..., 2] = 20; a[..., 3] = (r * 150).astype(np.uint8); return Image.fromarray(a, "RGBA")
_VG, _BG = [None], {}
def surf(): s = kit.cairo.ImageSurface(kit.cairo.FORMAT_ARGB32, 1920, 1080); return s, kit.cairo.Context(s)
def img(s): s.flush(); return Image.frombuffer("RGBA", (1920, 1080), bytes(s.get_data()), "raw", "BGRa", 0, 1).convert("RGBA")
def soft_bg(t, dk, who="B"):
    key = (round(Q(t), 2), dk, who)
    if key not in _BG:
        if len(_BG) > 4: _BG.clear()
        s, cr = surf()
        if dk: vg2(cr, 0, 0, 1920, 1080, h("5A5078"), h("3E3658")); glow(cr, 1500, 900, 900, h("FFDB8C"), .6)
        else: cr.translate(960, 540); cr.scale(1.5, 1.5); cr.translate(*{"B": (-700, -400), "D": (-1330, -400), "G": (-1010, -400)}[who]); room(cr, Q(t), t, False)
        im = img(s); _BG[key] = im.resize((480, 270), Image.BILINEAR).filter(ImageFilter.GaussianBlur(7)).resize((1920, 1080), Image.BICUBIC)
    return _BG[key]
GP = {}
def draw(i, t):
    t0, (kind, fn) = SH[i][0], SH[i][1][:2]; t1 = min(SH[i + 1][0], END); u = t - t0; k = cl(u / max(.01, t1 - t0)); s, cr = surf()
    if kind == "logo": im = Image.open(f"{kit.LOGO}/{min(194, int(u * 25) + 1):04d}.jpg").convert("RGBA"); return im
    if kind == "cu":
        GP.clear(); im = soft_bg(t, KWS[i].get("dk", 0), KWS[i]["who"]).copy(); fn(cr, t, u, k); g = KWS[i].get("glowp", 0)
        if g: glow(cr, 800, 1120, 900, h("CFE4FF"), .42 * g)
        motes(cr, t, 18); im = Image.alpha_composite(im, img(s))
    else:
        cr.save()
        if kind == "past" and any(a - .5 <= (t0 + t1) / 2 <= b + .5 for a, b, _, _ in RIB): cr.translate(960, 960 if fn in (s2.one_food, veg, s2.swap) else 1080); cr.scale(.80, .80); cr.translate(-960, -1080)
        fn(cr, t, u, k); cr.restore(); im = img(s); im.putalpha(255)
        if kind == "past": im = memory(im)
    z = None
    if fn in CT: z0, z1, f = CT[fn]; f(im, t, u, lerp(z0, z1, k))
    if _VG[0] is None: _VG[0] = vig()
    return Image.alpha_composite(im, _VG[0])
_MEM = [None]
def memory(im):      # soft warm edge: we are inside Dad's story
    if _MEM[0] is None:
        yy, xx = np.mgrid[0:1080, 0:1920]; r = np.clip((np.abs(xx - 960) / 960) ** 5 + (np.abs(yy - 540) / 540) ** 6, 0, 1); a = np.zeros((1080, 1920, 4), np.uint8); a[..., 0] = 246; a[..., 1] = 214; a[..., 2] = 160; a[..., 3] = (r * 95).astype(np.uint8); _MEM[0] = Image.fromarray(a, "RGBA")
    return Image.alpha_composite(im, _MEM[0])
KWS, CT = {}, {}
for i, (a, x) in enumerate(SH):
    if x and x[0] == 'cu': KWS[i] = x[2]
def caption(im, t):
    for a, b, who, txt, p, e in CAPS:
        if a - .04 <= t < e:
            v = who == "V"; f = KF_(PB, 52 if v else 48); d = ImageDraw.Draw(im, "RGBA"); w = nt(txt).split(" "); L = [nt(txt)]
            if mix_w(d, L[0], f) > 1560: m = min(range(1, len(w)), key=lambda i: abs(f.getlength(" ".join(w[:i])) - f.getlength(" ".join(w[i:])))); L = [" ".join(w[:m]), " ".join(w[m:])]
            lh = 70; y = 1000 - (len(L) - 1) * lh; mw = max(mix_w(d, l, f) for l in L); d.rounded_rectangle((960 - mw / 2 - 30, y - 42, 960 + mw / 2 + 30, 1042), 22, fill=(13, 20, 43, 226), outline=(240, 201, 106, 150) if v else None, width=3)
            for l in L: mixed(d, (960, y), l, f, (255, 236, 190) if v else (255, 255, 255)); y += lh
            return
def title(im, t):
    u = t - IN0 - 7.76; 
    if not 0 <= u <= IN1 - IN0 - 7.9: return
    if u < 5.0: big_ar(im, t, IN0 + 8.0, IN0 + 12.6, "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ", 130, 96)
    else: kit.kin(im, t, IN0 + 13.0, IN1 - .3, "They Were Given *One Word*", y=100, size=92, dur=1.2); kit.kin(im, t, IN0 + 14.2, IN1 - .3, "Surah Al-Baqarah 58–66  ·  Episode 8", y=196, size=46, dur=.8)
def frame(t):
    i = max(j for j, x in enumerate(SH) if x[0] <= t + 1e-6); im = draw(i, t); u = t - SH[i][0]; k0 = SH[i - 1][1][0] if i else ""; k1 = SH[i][1][0]; dl = .0 if i == 0 else (.45 if "past" in (k0, k1) and k0 != k1 or "logo" in (k0, k1) else .14 if k1 == "cu" or k0 == "cu" else .35)
    if u < dl: im = Image.blend(draw(i - 1, t), im, io(u / dl))
    for r in RIB: ribbon(im, t, r)
    for a, b, x in BADGE: pill(im, t, a, b, x, y=60)
    if 0 < t - s_("“Hittah") < 2.6: big_ar(im, t, s_("“Hittah"), s_("“Hittah") + 2.2, "حِطَّة", 420, 230, cx=1390)
    if 0 < t - s_("Astaghfirullah") < 5: big_ar(im, t, s_("Astaghfirullah"), e_("Said… and"), "أَسْتَغْفِرُ اللَّهَ", 380, 170)
    if s_("its greens") < t < e_("its greens"): pill(im, t, s_("its greens"), e_("its greens"), "* garlic: other early scholars say wheat", y=430)
    if s_("do you follow it") - .1 < t < e_("do you follow it"): kit.kin(im, t, s_("do you follow it"), e_("do you follow it"), "Follow it… or *change it?*", y=230, size=110, dur=1.5)
    title(im, t); caption(im, t); d = ImageDraw.Draw(im, "RGBA"); d.text((1890, 1062), "QURAN EXPLAINED SIMPLY", font=KF_(PB, 20), fill=GOLD + (190,), anchor="rm")
    if t > END - .6: im = Image.blend(im, Image.new("RGBA", im.size, (8, 10, 20, 255)), cl((t - END + .6) / .6))
    return im.convert("RGB")
for i, (a, x) in enumerate(SH):
    if x and x[0] == "full" and x[1].__name__ == "f" and x[1].__qualname__.startswith("phone_shot"): fr = dict(zip(x[1].__code__.co_freevars, [c.cell_contents for c in x[1].__closure__])); CT[x[1]] = (fr["z0"], fr["z1"], chat_text(fr["typed"], fr["sent"]))
def part(x):
    i0, i1, o = x
    if os.path.exists(o + ".ok"): return o
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "25", "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-g", "50", o], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i / 25).tobytes())
    p.stdin.close(); assert p.wait() == 0; open(o + ".ok", "w").close(); return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = [float(x) for x in sys.argv[3:]] or [a + min(.9, (SH[j + 1][0] - a) * .6) for j, (a, _) in enumerate(SH[:-1])]
        with Pool(2) as P: I = P.map(frame, ts, chunksize=1)
        c = 7; z = (400, 225); o = Image.new("RGB", (z[0] * c, (z[1] + 20) * ((len(I) + c - 1) // c))); d = ImageDraw.Draw(o)
        for j, im in enumerate(I): o.paste(im.resize(z), (z[0] * (j % c), (z[1] + 20) * (j // c) + 20)); d.text((z[0] * (j % c) + 4, (z[1] + 20) * (j // c) + 2), f"{ts[j]:.1f}", font=KF_(PB, 14), fill=(255, 220, 120))
        o.save(sys.argv[2], quality=88)
    else:
        os.makedirs(W + "/seg", exist_ok=True); N = int(END * 25); st = 250
        with Pool(2) as P: S = P.map(part, [(i, min(N, i + st), f"{W}/seg/s{i:06d}.mp4") for i in range(0, N, st)], chunksize=1)
        open(W + "/seg/l.txt", "w").write("".join(f"file '{s}'\n" for s in S)); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", W + "/seg/l.txt", "-i", W + "/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", sys.argv[2]], check=True)
