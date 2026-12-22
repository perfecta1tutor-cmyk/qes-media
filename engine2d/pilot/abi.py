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
    def knock(at, g=.10):   # door latch click (morning leave, evening return)
        i = int(at * SR); u = np.arange(int(.09 * SR)) / SR; m[i:i + len(u)] += g * np.sin(2 * np.pi * 420 * u) * np.exp(-u * 60) + g * .6 * rng.standard_normal(len(u)) * np.exp(-u * 90)
    knock(T[1][0] + 1.6); knock(T[3][0] + .1, .12)
    sf.write(f"{W}/raw.wav", m, SR); json.dump(dict(T=T, D=D), open("abi_T.json", "w"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", "abi_mix.wav"]); print(D, T); sys.exit()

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

# ---------- shots ----------
def s0(t, u, k):     # morning: Papa ready by the door, the little one watching
    bg = back(lambda cr: (cam(cr, 1.05, 700, 950), morning(cr, t, True)), 7); s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1100)
    papa(cr, 770, 900, 1.30, t, math.sin(t * 2), turn=-.55, lid=blink(u, [1.4]), look=(-.6, .3), smile=.5, brow=(4, 3)); bag(cr, 1010, 1760, .9)
    todd(cr, 270, 1370, .95, t, math.sin(t * 2.4), turn=.6, lid=blink(u, [.8, 2.2]), look=(.9, -.7), smile=.4, low=.1, brow=(7, 6)); dust(cr, t, 16, .4); return comp(bg, s)
def s1(t, u, k):     # he runs to Papa and holds on: "Papa, don't go!" Papa looks down, hand on his head
    bg = back(lambda cr: (cam(cr, 1.10, 700, 950), morning(cr, t, True)), 7); s, cr = surf(); cam(cr, 1.0 + .05 * k, 560, 1200)
    look = seg(u, 2.0, 2.8); px, py, ps = 820, 860, 1.30
    papa(cr, px, py, ps, t, 0, arms=False, turn=lerp(-.85, .35, look), lid=blink(u, [2.4, 4.4]), look=(lerp(-.9, -.4, look), lerp(.4, .95, look)), smile=lerp(.1, .45, look), brow=(lerp(4, 10, look), 2))
    limb(cr, [(px + 180 * ps, py + 226 * ps), (px + 226 * ps, py + 520 * ps), (px + 214 * ps, py + 790 * ps)], SHIRT, 74 * ps, DSK, True, 40 * ps); bag(cr, px + 214 * ps, py + 860 * ps, .9)
    run = seg(u, 0, 1.3); tx = lerp(140, 560, run); hop = abs(math.sin(u * 9)) * 40 * (1 - run); cry = seg(u, 3.75, 4.1)
    hug = seg(u, 1.1, 1.6); g = tgeo(tx, 1300, 1.12, hop)
    todd(cr, tx, 1300 + 5 * math.sin(t * 9) * cry, 1.12, t, 0, hop=hop, arms=[(lerp(tx - 60, 668, hug), lerp(g["by"] + 330, g["by"] + 250, hug)), (lerp(tx + 80, 720, hug), lerp(g["by"] + 330, g["by"] + 200, hug))],
         tilt=lerp(0, .10, hug) - .04 * cry, turn=.45, lid=blink(u, [1.0]), look=(.8, -.95), smile=lerp(.4, -.7, cry), mo=.55 * cry, low=.1, brow=(lerp(7, 14, cry), lerp(5, -6, cry)), tear=cry * .6)
    return comp(bg, s)
def s2(t, u, k):     # at the window, alone, watching the door
    bg = back(lambda cr: (cam(cr, 1.0, 400, 950), morning(cr, t, False)), 3); s, cr = surf(); cam(cr, 1.0 + .06 * k, 300, 1200)
    todd(cr, 300, 1330, 1.10, t, math.sin(t * 1.6), tilt=.06, turn=-.35, pitch=-.2, lid=blink(u, [1.5, 4.0]), look=(-.4, -.8), smile=-.2, low=.1, brow=(12, 0)); return comp(bg, s)
def s3(t, u, k):     # evening: Papa comes in, crouches; he runs over with his car, Papa takes it: "Papa!"
    bg = back(lambda cr: (cam(cr, 1.05, 700, 950), night(cr, t, True, .45)), 6); s, cr = surf(); cam(cr, 1.0 + .04 * k, 560, 1150)
    cr_ = seg(u, 1.0, 1.9); px, py, ps = 800, lerp(880, 1120, cr_), 1.30
    papa(cr, px, py, ps, t, math.sin(t * 2), arms=False, turn=-.4, lid=blink(u, [1.2]), look=(-.7, lerp(.6, .3, cr_)), smile=.95, brow=(6, 5))
    limb(cr, [(px + 180 * ps, py + 226 * ps), (px + 226 * ps, py + 520 * ps), (px + 214 * ps, py + 790 * ps)], SHIRT, 74 * ps, DSK, True, 40 * ps)
    run = seg(u, .3, 2.0); tx = lerp(120, 450, run); hop = abs(math.sin(u * 8)) * 45 * (1 - seg(u, 1.8, 2.1)); up = seg(u, 3.1, 3.5); g = tgeo(tx, 1330, 1.12, hop)
    cy = g["by"] + lerp(250, 150, up); cxp = tx + lerp(10, 90, seg(u, 2.0, 2.8))
    todd(cr, tx, 1330, 1.12, t, 0, hop=hop, arms=[(cxp - 62, cy + 10), (cxp + 62, cy + 10)], tilt=.05 * math.sin(u * 7), turn=.45, lid=blink(u, [2.6]), look=(.9, -.8), smile=1.0, mo=.5 * up, low=.15, brow=(8, 9))
    car(cr, cxp, cy - 4, 1.05 * g["S"] / 1.03)
    take = seg(u, 2.4, 3.1); parm(cr, px, py, ps, -1, (lerp(560, cxp + 70, take), lerp(py + 700, cy - 10, take)))
    dust(cr, t, 20, .5); return comp(bg, s)
def s4(t, u, k):     # a big hug: his arms round Papa's neck, Papa's arm round him
    bg = back(lambda cr: (cam(cr, 1.15, 540, 900), night(cr, t, False, .35)), 9); s, cr = surf(); cam(cr, 1.04 + .05 * k, 540, 1150); sw = .03 * math.sin(t * 1.4)
    px, py, ps = 650, 1080, 1.36
    papa(cr, px, py, ps, t, math.sin(t * 1.8), arms=False, tilt=-.14 + sw, turn=-.40, lid=max(.75, blink(u, [9])), look=(-.6, .6), smile=.95, brow=(6, 5))
    tx = 420; g = tgeo(tx, 1310, 1.10)
    parm(cr, px, py, ps, -1, (tx - 100 * g["S"], g["by"] + 250 * g["S"]), (px - 120 * ps, py + 560 * ps))
    todd(cr, tx, 1310, 1.10, t, math.sin(t * 2), arms=[None, (px - 40, py + 150)], tilt=.16 + sw, turn=.35, lid=.8, look=(.6, -.5), smile=1.0, low=.2, brow=(8, 8))
    ell(cr, tx - 112 * g["S"], g["by"] + 250 * g["S"], 31 * ps, 33 * ps); paint(cr, DSK, lw=3)
    return comp(bg, s)
def s5(t, u, k):     # hadith: an empty prayer mat, nobody shown
    s, cr = surf(); cam(cr, 1.0 + .12 * k, 540, 1300); mat(cr, t); dust(cr, t, 26, .5); return img(s)
def s6(t, u, k):     # Papa kneels to his height, hand on his shoulder
    bg = back(lambda cr: (cam(cr, 1.08, 700, 950), morning(cr, t, True)), 8); s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1200); dn = seg(u, .4, 2.0)
    px, py, ps = 720, lerp(900, 1160, dn), 1.30
    papa(cr, px, py, ps, t, math.sin(t * 2), arms=False, tilt=-.05 * dn, turn=-.5, lid=blink(u, [3.0]), look=(-.7, lerp(.3, .1, dn)), smile=.8, brow=(6, 5))
    limb(cr, [(px + 180 * ps, py + 226 * ps), (px + 226 * ps, py + 520 * ps), (px + 214 * ps, py + 790 * ps)], SHIRT, 74 * ps, DSK, True, 40 * ps)
    tx = 340; g = tgeo(tx, 1330, 1.12)
    todd(cr, tx, 1330, 1.12, t, math.sin(t * 2.2), turn=.45, lid=blink(u, [1.4, 4.6]), look=(.8, lerp(-.8, -.3, dn)), smile=lerp(.3, .75, seg(u, 2.2, 3)), low=.1, brow=(8, 6))
    hand = seg(u, 1.8, 2.6); sx, sy = g["sh"](1); parm(cr, px, py, ps, -1, (lerp(560, sx + 10, hand), lerp(py + 700, sy - 4, hand)))
    return comp(bg, s)
_B = [None]
def s7(t, u, k):     # du'a card over a soft blurred room
    if _B[0] is None: _B[0] = back(lambda cr: (cam(cr, 1.1, 540, 1100), morning(cr, 3., True)), 16)
    s, cr = surf(); cr.set_source_rgba(.05, .10, .16, .55); cr.paint()
    for i in range(22): random.seed(i); x = random.random() * 1080; y = (random.random() * 1900 - t * (14 + 20 * random.random())) % 1900; glow(cr, x, y, 9 + 10 * random.random(), h("FFE3A0"), .45 + .35 * math.sin(t * 2 + i))
    return comp(_B[0].copy(), s)
def s9(t, u, k):     # then go: he waves bye-bye from the window
    bg = back(lambda cr: (cam(cr, 1.0, 400, 950), morning(cr, t, False)), 3); s, cr = surf(); cam(cr, 1.0 + .05 * k, 300, 1200)
    tx = 300; g = tgeo(tx, 1330, 1.10); sx, sy = g["sh"](1); a = -1.2 + .35 * math.sin(u * 9)
    todd(cr, tx, 1330, 1.10, t, math.sin(t * 1.6), arms=[(g["sh"](-1)[0] - 14, g["sh"](-1)[1] + 140 * g["S"]), (sx + 150 * g["S"] * math.cos(a), sy + 150 * g["S"] * math.sin(a))],
         tilt=.05 * math.sin(t * 3), turn=-.25, lid=blink(u, [1.1]), look=(-.3, -.6), smile=.85, mo=.25, low=.15, brow=(7, 7)); return comp(bg, s)
def s10(t, u, k):    # evening, the first five minutes: on the floor, rolling the car back and forth
    bg = back(lambda cr: (cam(cr, 1.05, 540, 1100), night(cr, t, False, .4)), 6); s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1150)
    px, py, ps = 720, 1220, 1.30; ph = math.sin(u * 2.2); cx = 540 + 120 * ph; cy = 1690
    papa(cr, px, py, ps, t, math.sin(t * 1.6), arms=False, tilt=-.08, turn=-.35, lid=blink(u, [1.3, 3.1]), look=(-.5, .9), smile=.95, mo=.15 * abs(math.sin(t * 6)), brow=(6, 5))
    tx = 330; g = tgeo(tx, 1380, 1.08)
    todd(cr, tx, 1380, 1.08, t, math.sin(t * 2), arms=[(tx - 40, g["by"] + 330 * g["S"]), (lerp(tx + 120, cx - 60, cl(-ph + .3)), lerp(g["by"] + 330 * g["S"], cy, cl(-ph + .3)))],
         tilt=.08 * math.sin(t * 2.5), turn=.35, lid=blink(u, [2.2]), look=(.5, .7), smile=1.0, mo=.3 * abs(math.sin(t * 4)), low=.18, brow=(8, 9))
    car(cr, cx, cy, 1.3); parm(cr, px, py, ps, -1, (lerp(px - 120, cx + 70, cl(ph + .3)), lerp(py + 640, cy - 6, cl(ph + .3))))
    dust(cr, t, 20, .5); return comp(bg, s)
s_ = lambda i: T[i][0] - .08
SH = [(0, s0), (s_(1), s1), (s_(2), s2), (s_(3), s3), (s_(4), s4), (s_(5), s5), (s_(6), s6), (s_(7), s7), (s_(9), s9), (s_(10), s10), (99, None)]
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
    bubble(d, t, T[1][0] + 3.72, T[2][0] - .1, "Papa, don't go!", 330, 880)
    bubble(d, t, T[3][0] + 3.28, T[4][0] - .1, "Papa!", 330, 860)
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
