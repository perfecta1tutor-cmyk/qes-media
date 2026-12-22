"""'Papa, Don't Go!' clingy toddler (Nasa'i 1141; Ibn Majah 2825), cinematic 2D, Sarah voice.
python3 abi.py audio | stills out.jpg t... | render out.mp4"""
import sys, subprocess, random, json, math
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cast3 as C
from cast3 import *
from gentle import surf, img, blur, vg, rr, dust, cam, F, vignette
from nappy import living, back, comp, SAW
import durood
from durood import dad_head, boy_head, baju, hall, DSK

W = "abi_lines"; SR = 48000
GAP = [.15, .30, .45, .70, .40, .75, .40, .50, .45, .60, .45, .60]
import os as _os
if _os.environ.get("FRONT"): GAP[0] = 1.6     # his real 'Papa, don't go!' opens the video
if len(sys.argv) > 1 and sys.argv[1] == "audio":
    import soundfile as sf
    from scipy.signal import butter, sosfilt
    t = 0; T = []; L = []
    for i, g in enumerate(GAP):
        x, _ = sf.read(f"{W}/l{i:02d}.wav"); t += g; T.append((round(t, 3), round(t + len(x) / SR, 3))); L.append(x); t += len(x) / SR
    D = t + 1.2; m = np.zeros(int(D * SR))
    for (a, b), x in zip(T, L): i = int(a * SR); m[i:i + len(x)] += x
    rng = np.random.default_rng(5); n = rng.standard_normal(len(m)); tt = np.arange(len(m)) / SR
    m += sosfilt(butter(2, [80, 400], "band", fs=SR, output="sos"), n) * .004
    def add(at, sig):
        i = int(at * SR); j = min(len(m), i + len(sig)); m[i:j] += sig[:j - i]
    def env(n, a_, d_): u = np.arange(n) / SR; return np.clip(u / a_, 0, 1) * np.exp(-u / d_)
    def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)
    def keys(at):      # a bunch of keys: bright metallic tings
        for j in range(9):
            n = int(.25 * SR); u = np.arange(n) / SR; f = rng.uniform(2800, 7500)
            add(at + j * rng.uniform(.03, .07), .035 * np.sin(2 * np.pi * f * u) * env(n, .001, .05) + .02 * bp(rng.standard_normal(n), 3000, 9000) * env(n, .001, .02))
    def latch(at, g=.25):   # door handle clunk + latch click
        n = int(.35 * SR); u = np.arange(n) / SR
        add(at, g * (bp(rng.standard_normal(n), 120, 900) * env(n, .002, .06) + .6 * np.sin(2 * np.pi * 180 * u) * env(n, .002, .05)))
        add(at + .09, g * .7 * bp(rng.standard_normal(int(.05 * SR)), 1500, 6000) * env(int(.05 * SR), .0005, .008))
    def creak(at, dur=.9, g=.06):   # door swinging open
        n = int(dur * SR); u = np.arange(n) / SR; ph = np.cumsum(2 * np.pi * (220 + 160 * np.sin(u * 3.1) + 60 * u) / SR)
        add(at, g * np.sin(ph) * (1 + .6 * np.sin(2 * np.pi * 31 * u)) * np.clip(u / .1, 0, 1) * np.clip((dur - u) / .3, 0, 1))
    def steps(at, k=7, gap=.17, g=.28):   # little feet on a wooden floor
        for j in range(k):
            n = int(.09 * SR); x = sosfilt(butter(2, 700, "low", fs=SR, output="sos"), rng.standard_normal(n)) * env(n, .002, .02); add(at + j * gap + rng.uniform(-.015, .015), g * x)
    def wheels(at, dur=1.4, g=.05):   # toy car rolling on the floor
        n = int(dur * SR); u = np.arange(n) / SR; x = bp(rng.standard_normal(n), 300, 2400) * (1 + .5 * np.sin(2 * np.pi * 26 * u)); add(at, g * x * np.clip(u / .2, 0, 1) * np.clip((dur - u) / .3, 0, 1))
    def tap(at, g=.18): n = int(.12 * SR); add(at, g * bp(rng.standard_normal(n), 200, 3000) * env(n, .001, .02))
    def office(a0, a1, g=.012):   # quiet office room tone + a few keyboard clicks
        n = int((a1 - a0) * SR); u = np.arange(n) / SR; x = sosfilt(butter(1, 600, "low", fs=SR, output="sos"), rng.standard_normal(n)) * g * 3 * np.clip(u / .3, 0, 1) * np.clip((a1 - a0 - u) / .3, 0, 1); add(a0, x)
        for j in range(int((a1 - a0) * 6)): tap(a0 + .3 + j / 6 + rng.uniform(0, .08), .05)
    import os
    FOLEY = not os.environ.get("NOFOLEY")
    if FOLEY: keys(T[1][0] + .9); latch(T[1][0] + 2.2, .18)
    if os.environ.get("FRONT"):
        kd, _ = sf.read("/home/claude/sonvoice/kid_dontgo.wav"); add(.2, kd)
    cb, _ = sf.read(os.environ.get("CRYBED", f"{W}/cry_bed.wav"))     # his real crying (from Nazz's video), starts just before 'Papa, don't go', ducked under it
    a0 = T[1][0] + 3.0; n = len(cb); tt2 = a0 + np.arange(n) / SR; k0, k1 = T[1][0] + 3.7, T[1][1]
    duck = np.where(tt2 < k0, 1.0, np.where(tt2 < k1, .28, .35)); duck = np.convolve(duck, np.ones(2400) / 2400, "same")
    end = T[2][0] + 1.0; duck *= np.clip((end - tt2) / .6, 0, 1)
    add(a0, .55 * cb * duck)
    if FOLEY:
        office(T[2][0] + 2.8, T[3][0] - .2)
        creak(T[3][0] + .25); latch(T[3][0] + .15, .2); steps(T[3][0] + 1.9, 7)
        tap(T[10][0] + .5, .2); wheels(T[10][0] + 1.5, 1.3); wheels(T[11][0] - .2, 1.3)
    sf.write(f"{W}/raw.wav", m, SR); json.dump(dict(T=T, D=D), open(os.environ.get("TOUT", "abi_T.json"), "w"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", os.environ.get("MIXOUT", "abi_mix.wav")]); print(D, T); sys.exit()

J = json.load(open("abi_T.json")); T = J["T"]; D = J["D"]
SHIRT, TODD = h("6F93C9"), h("F2B35B")
HAIRD = h("231A17")
def hair(cr, w, y0, y1, o=0):     # dad: short natural hair following the head, no cap
    path(cr, [(-104 + o * .2, -20), (-110 + o * .3, -72), (-82 + o * .5, -118), (-30 + o * .6, -134), (30 + o * .6, -134), (82 + o * .5, -118), (110 + o * .3, -72), (104 + o * .2, -20), (94 + o * .3, -50), (62 + o * .5, -80), (0 + o * .6, -90), (-62 + o * .5, -80), (-94 + o * .3, -50)], ten=.45)
    paint(cr, HAIRD, lw=2.4, hi=1.5, lo=.8)
durood.songkok = hair
SHIRT, TIE, TEE, STRIPE, SHORTS = h("D7E4F4"), h("2C3E66"), h("F6D36B"), h("E9876B"), h("5B7FB8")
def tuft(cr, w, y0, y1, o=0):     # toddler: soft messy fringe
    path(cr, [(-106 + o * .2, -8), (-114 + o * .3, -62), (-86 + o * .5, -108), (-30 + o * .6, -128), (24 + o * .6, -130), (74 + o * .5, -114), (108 + o * .3, -76), (108 + o * .2, -14), (98 + o * .3, -50), (66 + o * .5, -56), (40 + o * .6, -76), (18 + o * .6, -56), (-16 + o * .6, -72), (-46 + o * .5, -54), (-78 + o * .4, -64), (-98 + o * .3, -36)], ten=.45)
    paint(cr, h("3A2A20"), lw=2.4, hi=1.5, lo=.8)
def shirt(cr, x, y, s, skin, br=0.):     # office shirt and tie, no songkok, no baju
    cr.save(); cr.translate(x, y); cr.scale(s, s); b = -br * 6; w = 1.08
    path(cr, [(-44, 70), (-46, 170), (0, 220), (46, 170), (44, 70)]); paint(cr, sh(skin, .86), lw=3)
    path(cr, [(-50, 150), (-150 * w, 190 + b), (-206 * w, 270 + b), (-214 * w, 560), (-222 * w, 1500), (222 * w, 1500), (214 * w, 560), (206 * w, 270 + b), (150 * w, 190 + b), (50, 150), (0, 230)], ten=.45); paint(cr, SHIRT, lw=3.4, lo=.72)
    path(cr, [(-18, 214), (18, 214), (30, 250), (40, 700 + b), (0, 760 + b), (-40, 700 + b), (-30, 250)], ten=.2); paint(cr, TIE, lw=3, hi=1.2)
    path(cr, [(-20, 196), (20, 196), (16, 236), (-16, 236)], ten=.2); paint(cr, sh(TIE, .9), lw=3)
    for q in (-1, 1): path(cr, [(q * 50, 146), (q * 18, 196), (q * 66, 262), (q * 96, 176)], ten=.15); paint(cr, h("F4F8FC"), lw=3, hi=1.0, lo=.9)
    rr(cr, 92, 330 + b, 78, 86, 10); cr.set_source_rgba(*sh(SHIRT, .78), .9); cr.set_line_width(4); cr.stroke()
    for q in (-1, 1): stroke(cr, [(q * 150 * w, 330 + b), (q * 146 * w, 480), (q * 158 * w, 700)], sh(SHIRT, .74), 5, .6)
    cr.restore()
def car(cr, x, y, s, t=0.):     # little red toy car
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    path(cr, [(-80, 10), (-78, -22), (-40, -30), (-22, -62), (30, -62), (52, -30), (80, -22), (82, 10)], ten=.25); paint(cr, h("E0483C"), lw=3.2, hi=1.2)
    path(cr, [(-14, -54), (24, -54), (40, -32), (-30, -32)], ten=.1); cr.set_source_rgb(*h("BFE6FF")); cr.fill()
    for q in (-1, 1): ell(cr, q * 48, 12, 18, 18); paint(cr, h("2A2C36"), lw=3); ell(cr, q * 48, 12, 7, 7); cr.set_source_rgb(*h("C9CCD6")); cr.fill()
    cr.restore()
def romper(cr, x, y, s, skin, br=0., toy=0.):     # 2-year-old: short round body, striped tee, shorts, chubby legs, socks
    cr.save(); cr.translate(x, y); cr.scale(s, s); b = -br * 4
    for q in (-1, 1):
        rr(cr, q * 52 - 30, 400, 60, 124, 28); paint(cr, skin, lw=3)
        ell(cr, q * 54, 534, 40, 24); paint(cr, h("FFFFFF"), lw=3); ell(cr, q * 58, 552, 46, 20); paint(cr, h("E06A55"), lw=3)
    path(cr, [(-104, 300), (-110, 430), (-14, 440), (0, 412), (14, 440), (110, 430), (104, 300)], ten=.3); paint(cr, SHORTS, lw=3.2)
    path(cr, [(-36, 96), (-40, 140), (0, 160), (40, 140), (36, 96)]); paint(cr, sh(skin, .9), lw=3)
    path(cr, [(-40, 128), (-92, 146 + b), (-112, 200 + b), (-110, 330), (110, 330), (112, 200 + b), (92, 146 + b), (40, 128), (0, 150)], ten=.5); paint(cr, TEE, lw=3.2, lo=.8)
    cr.save(); path(cr, [(-40, 128), (-92, 146 + b), (-112, 200 + b), (-110, 330), (110, 330), (112, 200 + b), (92, 146 + b), (40, 128), (0, 150)], ten=.5); cr.clip()
    for yy in (190, 250, 310): cr.rectangle(-170, yy, 340, 22); cr.set_source_rgba(*STRIPE, .85); cr.fill()
    cr.restore(); ell(cr, 0, 136, 46, 16); cr.set_source_rgba(*sh(TEE, .7), .9); cr.set_line_width(5); cr.stroke()
    cr.restore()
def limb(cr, P, col, w, skin, hand=True, hr=None):
    stroke(cr, P, sh(col, .62), w + 9); stroke(cr, P, col, w)
    if hand: x, y = P[-1]; ell(cr, x, y, hr or w * .62, (hr or w * .62) * 1.05); paint(cr, skin, lw=3)
def papa(cr, x, y, s, t, br=0., arms=True, **f):
    durood.songkok = hair
    if arms:     # arms hang by his sides (drawn first, the shirt overlaps the shoulder)
        for q in (-1, 1): limb(cr, [(x + q * 190 * s, y + 240 * s), (x + q * 226 * s, y + 520 * s), (x + q * 214 * s, y + 790 * s)], SHIRT, 74 * s, DSK, True, 40 * s)
    shirt(cr, x, y, s, DSK, br); dad_head(cr, x, y, s, **f)
def pgeo(x, y, s, q):     # papa's shoulder joint (q=-1 screen-left)
    return (x + q * 180 * s, y + 226 * s)
def tgeo(x, y, s, hop=0.):
    s2 = s * .82; hy = y - 120 - hop; S = s2 * 1.12; by = hy - 18 * s2
    return dict(S=S, hy=hy, by=by, sh=lambda q: (x + q * 92 * S, by + 168 * S), chest=(x, by + 240 * S))
def todd(cr, x, y, s, t, br=0., hop=0., arms="side", reach=None, **f):
    """arms: 'side' | 'none' | list of two hand targets [(x,y) left, (x,y) right] in world coords"""
    g = tgeo(x, y, s, hop); S = g["S"]; durood.songkok = tuft
    romper(cr, x, g["by"], S, CSK, br)
    if arms == "side":
        for q in (-1, 1):
            sx, sy = g["sh"](q); limb(cr, [(sx, sy), (sx + q * 18 * S, sy + 70 * S), (sx + q * 14 * S, sy + 140 * S)], CSK, 34 * S, CSK, True, 22 * S)
            ell(cr, sx, sy + 6 * S, 30 * S, 30 * S); paint(cr, TEE, lw=3)
    f.setdefault("es", 1.25); f.setdefault("blush", .6); boy_head(cr, x, g["hy"], S, **f)
    if isinstance(arms, (list, tuple)):     # arms reaching: drawn over the head line so hugs read clearly
        for q, tgt in zip((-1, 1), arms):
            if tgt is None: continue
            sx, sy = g["sh"](q); mxp = ((sx + tgt[0]) / 2 + q * 20 * S, (sy + tgt[1]) / 2 + 30 * S)
            limb(cr, [(sx, sy), mxp, tgt], CSK, 34 * S, CSK, True, 22 * S); ell(cr, sx, sy + 6 * S, 30 * S, 30 * S); paint(cr, TEE, lw=3)
    return g
def parm(cr, x, y, s, q, tgt, elbow=None):     # one of papa's arms reaching to a point
    sx, sy = pgeo(x, y, s, q); e = elbow or ((sx + tgt[0]) / 2 + q * 60 * s, (sy + tgt[1]) / 2 + 60 * s)
    limb(cr, [(sx, sy), e, tgt], SHIRT, 52 * s, DSK, True, 31 * s)
def morning(cr, t, door=False, floor=1500): living(cr, t, floor, 0, 20, door)
def night(cr, t, door=True, dark=.5, floor=1500):
    living(cr, t, floor, 0, 70, door)
    cr.save(); cr.rectangle(80, 450, 380, 480); cr.clip(); vg(cr, 440, 940, "0E1838", "2A3060"); ell(cr, 330, 560, 40, 40); cr.set_source_rgb(*h("FFF4D0")); cr.fill()
    for i in range(14): random.seed(i + 40); ell(cr, 90 + random.random() * 360, 460 + random.random() * 300, 3, 3); cr.set_source_rgba(1, 1, 1, .5 + .4 * math.sin(t * 2 + i)); cr.fill()
    cr.restore(); cr.set_source_rgb(*h("FFFAF0")); cr.rectangle(262, 445, 14, 490); cr.rectangle(80, 680, 380, 14); cr.fill()
    if door: cr.rectangle(650, 470, 360, floor - 470); cr.set_source_rgb(*h("1A2244")); cr.fill(); glow(cr, 830, 700, 200, h("FFE7A6"), .35)
    cr.set_source_rgba(.07, .09, .22, max(dark, .55)); cr.rectangle(-400, -200, 1900, 2400); cr.fill(); glow(cr, 560, 1000, 700, h("FFC978"), .32)
def bag(cr, x, y, s):
    cr.save(); cr.translate(x, y); cr.scale(s, s); rr(cr, -90, -70, 180, 140, 18); paint(cr, h("3B3F55"), lw=3); stroke(cr, [(-40, -70), (-30, -110), (30, -110), (40, -70)], h("2A2C3A"), 10); cr.restore()
def mat(cr, t):
    vg(cr, -100, 1300, "E9DCC6", "F4EAD8"); glow(cr, 760, 600, 700, h("FFF1C8"), .7); vg(cr, 1300, 2200, "CFB48C", "A88A62")
    cr.save(); cr.translate(540, 1500); cr.scale(1, .42); rr(cr, -300, -560, 600, 1120, 30); paint(cr, h("2F7F7A"), lw=4); rr(cr, -250, -510, 500, 1020, 20); cr.set_source_rgb(*h("3D9A94")); cr.fill()
    cr.new_path(); cr.move_to(-160, -380); cr.line_to(-160, -160); cr.curve_to(-160, -330, 160, -330, 160, -160); cr.line_to(160, -380); cr.set_source_rgba(*h("F0C96A"), .9); cr.set_line_width(10); cr.stroke(); cr.restore()
    cr.set_source_rgba(1, .95, .8, .06 + .04 * math.sin(t)); cr.paint()

# ---------- shots: one character per shot, Papa's point of view (shot / reverse shot) ----------
def floor_room(cr, t, night_=False):
    (night if night_ else morning)(cr, t, True)
def shoes(cr, x, y, s):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for q in (-1, 1): path(cr, [(q * 70 - 70, 0), (q * 70 - 76, -40), (q * 70 - 20, -54), (q * 70 + 60, -30), (q * 70 + 76, 0)], ten=.35); paint(cr, h("3A2A22"), lw=3, hi=1.3)
    cr.restore()
def door_open(cr, t, k):     # evening: the front door swings open, warm light spills in
    vg(cr, -100, 2100, "2A2440", "3A2E38"); cr.rectangle(300, 380, 480, 1180); cr.set_source_rgb(*h("FFE3A8")); cr.fill(); glow(cr, 540, 900, 700, h("FFD98A"), .55 * k)
    cr.save(); cr.translate(300, 380); cr.scale(lerp(1, .18, k), 1); cr.rectangle(0, 0, 480, 1180); cr.set_source_rgb(*h("8A5A3A")); cr.fill(); ell(cr, 420, 600, 18, 18); cr.set_source_rgb(*h("E8C46A")); cr.fill(); cr.restore()
    path(cr, [(300, 1560), (780, 1560), (1100, 2100), (-20, 2100)], ten=.02); cr.set_source_rgba(1, .9, .6, .25 * k); cr.fill()
def s0(t, u, k):     # morning: shoes and the work bag by the door, the clock
    s, cr = surf(); cam(cr, 1.15 - .08 * k, 540, 1300); morning(cr, t, True); shoes(cr, 760, 1620, 1.4); bag(cr, 470, 1580, 1.2); dust(cr, t, 16, .4); return img(s)
def s1(t, u, k):     # Papa at the door, then the reverse shot: he looks up at Papa, arms up, crying
    cry = seg(u, 3.0, 3.4)
    if u < 2.95:
        bg = back(lambda cr: (cam(cr, 1.2, 700, 900), morning(cr, t, True)), 9); s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1000)
        papa(cr, 560, 940, 1.75, t, math.sin(t * 2), arms=False, turn=lerp(-.6, .1, seg(u, 2.6, 3.4)), lid=blink(u, [1.4]), look=(lerp(-.8, 0, seg(u, 2.6, 3.4)), lerp(.2, .9, seg(u, 2.6, 3.4))), smile=.35, brow=(lerp(4, 9, seg(u, 2.6, 3.4)), 3))
        return comp(bg, s)
    bg = back(lambda cr: (cam(cr, 1.25, 400, 1300), morning(cr, t, True)), 10); s, cr = surf(); cam(cr, 1.0 + .04 * seg(u, 2.95, 5.2), 540, 1100)
    tx = 540; g = tgeo(tx, 1200, 1.95); sx1, sy1 = g["sh"](-1); sx2, sy2 = g["sh"](1); wob = 10 * math.sin(t * 10) * cry
    todd(cr, tx, 1200 + 5 * math.sin(t * 9) * cry, 1.95, t, 0, arms=[(sx1 - 70 + wob, sy1 - 260), (sx2 + 70 - wob, sy2 - 260)], tilt=-.03 * cry, turn=0, pitch=-.35, lid=blink(u, [4.6]), look=(0, -.95), smile=lerp(-.2, -.8, cry), mo=.6 * cry, low=.1, brow=(14, -6), tear=.4 + .5 * cry)
    return comp(bg, s)
def office_bg(cr, t):
    vg(cr, -100, 1400, "DDE6EE", "C9D5E0"); cr.rectangle(120, 300, 840, 620); cr.set_source_rgb(*h("9FC4E8")); cr.fill()
    for i in range(7): cr.rectangle(150 + i * 120, 520 + (i * 53) % 160, 90, 400); cr.set_source_rgb(*h("7F9DBE")); cr.fill()
    cr.set_source_rgb(*h("F4F7FA")); cr.rectangle(120, 600, 840, 14); cr.rectangle(532, 300, 14, 620); cr.fill()
    vg(cr, 1400, 2200, "8E9AA8", "6E7A88")
def s2b(t, u, k):    # at work: Papa looks at a photo of him on his phone
    bg = back(lambda cr: (cam(cr, 1.15, 540, 900), office_bg(cr, t)), 7); s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1000)
    papa(cr, 540, 960, 1.7, t, math.sin(t * 1.5), arms=False, turn=0, pitch=.45, lid=blink(u, [1.8]), look=(0, .95), smile=lerp(.1, .6, seg(u, .6, 1.8)), brow=(9, 3))
    cr.save(); cr.translate(540, 1560); rr(cr, -150, -230, 300, 460, 34); paint(cr, h("2A2C36"), lw=4); rr(cr, -130, -205, 260, 410, 22); cr.set_source_rgb(*h("FFE7B8")); cr.fill(); glow(cr, 0, 0, 300, h("FFF1D0"), .35)
    ell(cr, 0, -40, 80, 84); cr.set_source_rgb(*CSK); cr.fill(); path(cr, [(-82, -60), (-70, -120), (0, -140), (70, -120), (82, -60), (40, -95), (-40, -95)]); cr.set_source_rgb(*h("3A2A20")); cr.fill()
    for q in (-1, 1): ell(cr, q * 28, -40, 10, 12); cr.set_source_rgb(*h("2B1A16")); cr.fill()
    cr.new_path(); cr.arc(0, -10, 26, .3, 2.84); cr.set_source_rgb(*h("8A3B2E")); cr.set_line_width(6); cr.stroke(); rr(cr, -90, 50, 180, 130, 30); cr.set_source_rgb(*TEE); cr.fill(); cr.restore()
    return comp(bg, s)
def s10a(t, u, k):   # evening: Papa's phone goes face down on the table
    s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1100); vg(cr, -100, 2100, "2D2433", "3A2A2A"); glow(cr, 540, 900, 900, h("FFC978"), .45)
    cr.rectangle(-400, 1100, 1900, 1200); cr.set_source_rgb(*h("A9714A")); cr.fill()
    for i in range(9): cr.rectangle(-400, 1140 + i * 90, 1900, 3); cr.set_source_rgba(*h("7A4E31"), .5); cr.fill()
    f = seg(u, .1, .55); cr.save(); cr.translate(540, lerp(1050, 1380, f)); cr.scale(1, lerp(1, .55, f))
    rr(cr, -110, -200, 220, 400, 30); paint(cr, h("2A2C36"), lw=3)
    if f < .5: rr(cr, -94, -182, 188, 364, 22); cr.set_source_rgb(*h("9FD3F2")); cr.fill(); glow(cr, 0, 0, 260, h("BFE6FF"), .6 * (1 - 2 * f))
    cr.restore(); return img(s)
def s2(t, u, k):     # at the window, alone, watching the road
    bg = back(lambda cr: (cam(cr, 1.0, 400, 950), morning(cr, t, False)), 3); s, cr = surf(); cam(cr, 1.0 + .06 * k, 300, 1200)
    todd(cr, 300, 1330, 1.25, t, math.sin(t * 1.6), tilt=.06, turn=-.45, pitch=-.2, lid=blink(u, [1.5, 4.0]), look=(-.6, -.8), smile=-.25, low=.1, brow=(12, 0)); return comp(bg, s)
def s3(t, u, k):     # evening: the door opens... reverse shot: he runs at Papa (camera), holding up his car: "Papa!"
    if u < 1.9:
        s, cr = surf(); cam(cr, 1.0 + .06 * u, 540, 1000); door_open(cr, t, seg(u, .2, 1.4)); dust(cr, t, 20, .5); return img(s)
    bg = back(lambda cr: (cam(cr, 1.2, 540, 1100), night(cr, t, False, .4)), 10); s, cr = surf(); run = seg(u, 1.9, 3.2); cam(cr, lerp(.82, 1.08, run), 540, 1150)
    tx = 540; hop = abs(math.sin(u * 8)) * 50 * (1 - seg(u, 3.0, 3.3)); g = tgeo(tx, 1250, 1.85, hop); up = seg(u, 3.1, 3.5); cy = g["by"] + lerp(270, 205, up) * g["S"] / 1.03
    todd(cr, tx, 1250, 1.85, t, 0, hop=hop, arms=[(tx - 70 * g["S"], cy + 10), (tx + 70 * g["S"], cy + 10)], tilt=.04 * math.sin(u * 8), turn=0, lid=blink(u, [3.9]), look=(0, -.7), smile=1.0, mo=.55 * up, low=.18, brow=(8, 10))
    car(cr, tx, cy - 8, 1.1 * g["S"]); dust(cr, t, 20, .5); return comp(bg, s)
def s4(t, u, k):     # reverse shot: Papa, looking down at him, melting
    bg = back(lambda cr: (cam(cr, 1.2, 540, 900), night(cr, t, False, .35)), 10); s, cr = surf(); cam(cr, 1.02 + .06 * k, 540, 1000)
    papa(cr, 540, 980, 1.8, t, math.sin(t * 1.8), arms=False, tilt=-.06, turn=0, pitch=.4, lid=max(.25, blink(u, [2.2])), look=(0, .95), smile=1.0, brow=(7, 6))
    return comp(bg, s)
def s5(t, u, k):     # hadith: an empty prayer mat, nobody shown
    s, cr = surf(); cam(cr, 1.0 + .12 * k, 540, 1300); mat(cr, t); dust(cr, t, 26, .5); return img(s)
def s6(t, u, k):     # Papa comes down to his height (camera lowers with him), then he looks back, calmer
    if u < 4.2:
        bg = back(lambda cr: (cam(cr, 1.2, 700, 900), morning(cr, t, True)), 9); s, cr = surf(); dn = seg(u, .3, 2.0); cam(cr, 1.0 + .04 * k, 540, lerp(900, 1150, dn))
        papa(cr, 540, lerp(900, 1180, dn), 1.75, t, math.sin(t * 2), arms=False, turn=0, pitch=lerp(.4, 0, dn), lid=blink(u, [3.0]), look=(0, lerp(.9, 0, dn)), smile=.85, brow=(6, 5)); return comp(bg, s)
    bg = back(lambda cr: (cam(cr, 1.25, 400, 1300), morning(cr, t, True)), 10); s, cr = surf(); cam(cr, 1.02 + .03 * k, 540, 1100)
    todd(cr, 540, 1200, 1.95, t, math.sin(t * 2), turn=0, lid=blink(u, [5.5]), look=(0, -.1), smile=.55, low=.12, brow=(9, 7), tear=.2); return comp(bg, s)
_B = [None]
def s7(t, u, k):     # du'a card over a soft blurred room
    if _B[0] is None: _B[0] = back(lambda cr: (cam(cr, 1.1, 540, 1100), morning(cr, 3., True)), 16)
    s, cr = surf(); cr.set_source_rgba(.05, .10, .16, .55); cr.paint()
    for i in range(22): random.seed(i); x = random.random() * 1080; y = (random.random() * 1900 - t * (14 + 20 * random.random())) % 1900; glow(cr, x, y, 9 + 10 * random.random(), h("FFE3A0"), .45 + .35 * math.sin(t * 2 + i))
    return comp(_B[0].copy(), s)
def s9(t, u, k):     # then go: he waves bye-bye at the window
    bg = back(lambda cr: (cam(cr, 1.0, 400, 950), morning(cr, t, False)), 3); s, cr = surf(); cam(cr, 1.0 + .05 * k, 300, 1200)
    tx = 300; g = tgeo(tx, 1330, 1.25); sx, sy = g["sh"](1); a = -1.25 + .35 * math.sin(u * 9)
    todd(cr, tx, 1330, 1.25, t, math.sin(t * 1.6), arms=[(g["sh"](-1)[0] - 14, g["sh"](-1)[1] + 140 * g["S"]), (sx + 150 * g["S"] * math.cos(a), sy + 150 * g["S"] * math.sin(a))],
         tilt=.05 * math.sin(t * 3), turn=-.2, lid=blink(u, [1.1]), look=(-.2, -.5), smile=.9, mo=.25, low=.15, brow=(7, 7)); return comp(bg, s)
def s10(t, u, k):    # the first five minutes: on the floor, he pushes the car to Papa (camera), giggling
    bg = back(lambda cr: (cam(cr, 1.2, 540, 1200), night(cr, t, False, .4)), 9); s, cr = surf(); cam(cr, 1.02 + .04 * k, 540, 1150)
    ph = math.sin(u * 2.4); tx = 540; g = tgeo(tx, 1120, 1.7); cy = 1700; cx = 540 + 20 * ph; cs = lerp(1.6, 2.6, (ph + 1) / 2)
    todd(cr, tx, 1120, 1.7, t, math.sin(t * 2), arms=[(tx - 80 * g["S"], g["by"] + lerp(330, 300, cl(ph)) * g["S"]), (tx + 80 * g["S"], g["by"] + lerp(330, 300, cl(ph)) * g["S"])],
         tilt=.06 * math.sin(t * 2.5), turn=0, lid=blink(u, [2.2]), look=(0, .5 - .6 * cl(ph)), smile=1.0, mo=.25 + .25 * abs(math.sin(t * 5)), low=.2, brow=(8, 10))
    car(cr, cx, lerp(1540, 1700, (ph + 1) / 2), cs); dust(cr, t, 20, .5); return comp(bg, s)
def s11(t, u, k):    # last: Papa, sitting with him, happy
    bg = back(lambda cr: (cam(cr, 1.2, 540, 900), night(cr, t, False, .35)), 10); s, cr = surf(); cam(cr, 1.02 + .04 * k, 540, 1000)
    papa(cr, 540, 1000, 1.75, t, math.sin(t * 1.8), arms=False, turn=0, pitch=.25, lid=blink(u, [1.4]), look=(0, .6), smile=1.0, mo=.2 * abs(math.sin(t * 5)), brow=(6, 6)); return comp(bg, s)
s_ = lambda i: T[i][0] - .08
SH = [(0, s0), (s_(1), s1), (s_(2), s2), (T[2][0] + 2.8, s2b), (s_(3), s3), (s_(4), s4), (s_(5), s5), (s_(6), s6), (s_(7), s7), (s_(9), s9), (s_(10), s10a), (T[10][0] + 1.3, s10), (s_(11), s11), (99, None)]
CAP = ["Every morning, the same thing.", "Shoes on. Bag in hand. And a little voice: “Papa, don’t go!”", "He’s two. He’s safe at home, well looked after. But he still runs to the door.",
       "And every evening, he’s the first one there. “Papa!”", "If your little one clings to you like this, that’s not a problem. That’s love.",
       "Once, the Prophet ﷺ stayed in sujood so long that people worried. He said: “My son climbed onto my back, and I didn’t want to rush him.”",
       "So before you leave, kneel down to his height, and say what the Prophet ﷺ said when he said goodbye:", "", "", "Then go. He’s in the best hands.",
       "And when you come home, give him the first five minutes.", "Send this to a parent whose little one does this."]
GOLDW = {5, 6, 11}
AM = lambda s: ImageFont.truetype("/home/claude/g13/lib/fonts/Amiri-Bold.ttf", s)
def caption(d, t):
    i = max([j for j, (a, b) in enumerate(T) if a - .05 <= t] or [0]); a, b = T[i]
    if not CAP[i]: return
    if t > b + (.9 if i + 1 >= len(T) else T[i + 1][0] - b): return
    f = F(56 if len(CAP[i]) > 90 else 60); ws = CAP[i].split(" "); fo = lambda q: SAW if "ﷺ" in q else f; wd = lambda q: d.textlength(q, font=fo(q)); sp = d.textlength(" ", font=f)
    lines, cur, cw = [], [], 0
    for q in ws:
        if cur and cw + sp + wd(q) > 880: lines.append((cur, cw)); cur, cw = [], 0
        cw += wd(q) + (sp if cur else 0); cur.append(q)
    lines.append((cur, cw)); y = 392
    for L, Wd in lines:
        d.rounded_rectangle((540 - Wd / 2 - 32, y - 42, 540 + Wd / 2 + 32, y + 42), 24, fill=(13, 20, 43, 226)); x = 540 - Wd / 2
        for q in L: d.text((x, y - (6 if "ﷺ" in q else 0)), q, font=fo(q), fill=(250, 208, 110) if i in GOLDW else (255, 255, 255), anchor="lm"); x += wd(q) + sp
        y += 84
def mx(a, b, k): return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))
def card(d, t):
    DK = (16, 30, 46); G_, W_, M_ = (246, 208, 112), (255, 252, 240), (127, 224, 200)
    d.rounded_rectangle((50, 560, 1030, 1500), 44, fill=DK + (236,), outline=(240, 201, 106, 255), width=4)
    on = seg(t, T[7][0] - .1, T[7][0] + .4); d.text((540, 720), "أَسْتَوْدِعُكَ اللَّهَ", font=AM(104), fill=mx(DK, G_, on), anchor="mm", direction="rtl", language="ar")
    d.text((540, 880), "الَّذِي لَا تَضِيعُ وَدَائِعُهُ", font=AM(96), fill=mx(DK, G_, on), anchor="mm", direction="rtl", language="ar")
    d.text((540, 1010), "Astawdi‘ukallāh, alladhī lā tadī‘u wadā’i‘uh", font=F(38, "Poppins-SemiBold"), fill=mx(DK, M_, on), anchor="mm")
    d.line((330, 1080, 750, 1080), fill=(240, 201, 106, 130), width=3); e = seg(t, T[8][0] - .1, T[8][0] + .4)
    for j, s_t in enumerate(["I leave you in the care of Allah,", "whose trusts are never lost."]): d.text((540, 1160 + j * 70), s_t, font=F(50, "Poppins-SemiBold"), fill=mx(mx(DK, W_, .3), W_, e), anchor="mm")
    d.text((540, 1430), "Sunan Ibn Majah 2825 · Sahih (Darussalam)", font=F(30, "Poppins-SemiBold"), fill=mx(DK, G_, .85), anchor="mm")
def ref(d, t, a0, b0, l1, l2, y=1500):
    if a0 < t < b0:
        a = int(255 * seg(t, a0, a0 + .4)); d.rounded_rectangle((150, y, 930, y + 134), 28, fill=(13, 20, 43, int(a * .92)), outline=(240, 201, 106, a), width=3)
        d.text((540, y + 46), l1, font=F(40), fill=(240, 201, 106, a), anchor="mm"); d.text((540, y + 98), l2, font=F(28, "Poppins-SemiBold"), fill=(255, 255, 255, a), anchor="mm")
def bubble(d, t, a0, b0, txt, x, y):
    if a0 < t < b0:
        k = seg(t, a0, a0 + .25) * (1 - seg(t, b0 - .25, b0)); f = F(int(54 * (0.85 + .15 * k))); w = d.textlength(txt, font=f)
        d.rounded_rectangle((x - w / 2 - 34, y - 50, x + w / 2 + 34, y + 50), 46, fill=(255, 255, 255, int(245 * k)), outline=(13, 20, 43, int(255 * k)), width=5)
        d.polygon([(x - 60, y + 44), (x - 20, y + 44), (x - 70, y + 100)], fill=(255, 255, 255, int(245 * k)))
        d.text((x, y), txt, font=f, fill=(13, 20, 43, int(255 * k)), anchor="mm")
def overlay(im, t):
    d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle((42, 92, 1038, 306), 34, fill=(13, 20, 43, 238), outline=(240, 201, 106, 255), width=4)
    for y, s_t, c, z in ((160, "CLINGY TODDLER?", (255, 255, 255), 60), (244, "SAY THIS BEFORE YOU LEAVE", (240, 201, 106), 46)): d.text((540, y), s_t, font=F(z), fill=c, anchor="mm")
    bubble(d, t, T[1][0] + 3.72, T[2][0] - .1, "Papa, don't go!", 540, 760)
    bubble(d, t, T[3][0] + 3.28, T[4][0] - .1, "Papa!", 540, 740)
    if s_(7) <= t < s_(9): card(d, t)
    else: caption(d, t)
    ref(d, t, T[5][0] + .4, T[6][0] - .1, "Sunan an-Nasa’i 1141 · Sahih", "Narrated by Shaddad ibn al-Had, radiyallahu anhu", 1640)
    d.text((540, 1810), "QURAN EXPLAINED SIMPLY", font=F(30), fill=(255, 236, 190, 190), anchor="mm", stroke_width=2, stroke_fill=(60, 30, 20, 120)); return im
def frame(t):
    i = max(j for j, x in enumerate(SH) if x[0] <= t + 1e-6); a, fn = SH[i]; b = min(SH[i + 1][0], D); im = fn(t, t - a, cl((t - a) / max(b - a, .01))); im.putalpha(255)
    return overlay(Image.alpha_composite(im, vignette()), t).convert("RGB")
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = list(map(float, sys.argv[3:]))
        with Pool(4) as P: I = P.map(frame, ts)
        c = 6; r = (len(I) + c - 1) // c; z = (360, 640); o = Image.new("RGB", (z[0] * c, z[1] * r)); [o.paste(i.resize(z), (z[0] * (j % c), z[1] * (j // c))) for j, i in enumerate(I)]; o.save(sys.argv[2], quality=90)
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", "abi_mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", sys.argv[2]], stdin=subprocess.PIPE)
        with Pool(4) as P:
            for im in P.imap(frame, [i / 30 for i in range(int(D * 30))], chunksize=6): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()
