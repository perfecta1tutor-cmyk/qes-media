"""Durood on Friday (Abu Dawud 1047, Muslim 408), cinematic 2D. python3 durood.py stills out.jpg t... | render out.mp4"""
import sys, subprocess, random
from multiprocessing import Pool
import cast3 as C
from cast3 import *
from gentle import surf, img, blur, vg, rr, dust, cam, F, vignette, VW, VH
from nappy import living, back, comp, pill_, SAW
from PIL import Image, ImageDraw, ImageFont
T = [(0.1, 4.055), (4.175, 7.939), (8.139, 16.782), (16.932, 17.853), (18.033, 22.634), (22.854, 28.295), (28.575, 38.002), (38.252, 40.028), (40.108, 41.82), (41.9, 43.797), (44.017, 46.092), (46.292, 50.892), (51.192, 53.786)]; D = 54.68
DSK, BAJU, SONG, GOLD = h("C68E66"), h("2F8F8B"), h("23232E"), h("F0C96A")
AM = lambda s: ImageFont.truetype("/home/claude/qes-media/lib/fonts/Amiri-Bold.ttf", s)
# ---------- people: dad and son, matching baju and songkok ----------
def songkok(cr, w, y0, y1, o=0):
    path(cr, [(-w + o * .3, y0), (-w * .93 + o, (y0 + y1) / 2), (-w * .84 + o, y1 + 6), (-w * .4 + o, y1 - 7), (w * .4 + o, y1 - 7), (w * .84 + o, y1 + 6), (w * .93 + o, (y0 + y1) / 2), (w + o * .3, y0), (w * .5 + o * .6, y0 + 15), (o * .6, y0 + 20), (-w * .5 + o * .6, y0 + 15)], ten=.42); paint(cr, SONG, lw=3.2, hi=1.9, lo=.7)
    stroke(cr, [(w * .25 + o, y1 + 6), (w * .62 + o, y1 + 12), (w * .70 + o, (y0 + y1) / 2)], h("6A6A80"), 6, .5)
def ears(cr, sk, turn, y=22):
    near = -1 if turn > 0 else 1
    for q, k in ((near, 1), (-near, 1 - abs(turn) * 1.4)):
        if k > .2: ell(cr, q * 106 - turn * 12, y, 18 * k, 27); paint(cr, sk, lw=3); stroke(cr, [(q * 109 - turn * 12, y - 12), (q * 101 - turn * 12, y), (q * 108 - turn * 12, y + 11)], sh(sk, .72), 3.4)
def dad_head(cr, x, y, s, tilt=0., turn=0., **f):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt); ears(cr, DSK, turn); o = turn * 14
    path(cr, [(0, -116), (74, -98), (104, -30), (102, 46), (78, 108), (36, 140), (-36, 140), (-78, 108), (-102, 46), (-104, -30), (-74, -98)]); paint(cr, DSK, lw=3.2, lo=.84)
    path(cr, [(-104, 6), (-92 + o * .3, 44), (-66 + o, 74), (-34 + o * 1.5, 60), (o * 2, 55), (34 + o * 1.5, 60), (66 + o, 74), (92 + o * .3, 44), (104, 6), (106, 60), (84, 116), (42, 150), (0, 158), (-42, 150), (-84, 116), (-106, 60)], ten=.46); paint(cr, h("2E211D"), lw=2.5, hi=1.5, lo=.8)
    f.setdefault("es", 1.02); face(cr, DSK, turn, lashes=False, browc="2A1C18", **f)
    for q in (-1, 1): path(cr, [(q * 105, -44), (q * 90, -60), (q * 92, -20), (q * 101, 10)]); cr.set_source_rgb(*h("2E211D")); cr.fill()
    songkok(cr, 109, -52, -150, o * .6); cr.restore()
def boy_head(cr, x, y, s, tilt=0., turn=0., **f):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt); ears(cr, CSK, turn, 26); o = turn * 14
    path(cr, [(0, -112), (74, -94), (106, -26), (104, 40), (70, 98), (0, 116), (-70, 98), (-104, 40), (-106, -26), (-74, -94)]); paint(cr, CSK, lw=3.2, lo=.84)
    f.setdefault("es", 1.12); face(cr, CSK, turn, child=True, lashes=False, browc="4A2E20", **f)
    for q in (-1, 1): path(cr, [(q * 107, -44), (q * 88, -62), (q * 88, -30), (q * 102, 4)]); cr.set_source_rgb(*HAIR); cr.fill()
    songkok(cr, 111, -56, -146, o * .6); cr.restore()
def baju(cr, x, y, s, skin, c=BAJU, br=0., w=1.):
    cr.save(); cr.translate(x, y); cr.scale(s, s); b = -br * 6
    path(cr, [(-44, 70), (-46, 170), (0, 220), (46, 170), (44, 70)]); paint(cr, sh(skin, .86), lw=3)
    path(cr, [(-50, 150), (-150 * w, 190 + b), (-206 * w, 270 + b), (-214 * w, 560), (-222 * w, 1500), (222 * w, 1500), (214 * w, 560), (206 * w, 270 + b), (150 * w, 190 + b), (50, 150), (24, 186), (0, 196), (-24, 186)], ten=.45); paint(cr, c, lw=3.4, lo=.66)
    stroke(cr, [(-50, 152), (-26, 188), (0, 198), (26, 188), (50, 152)], sh(c, .62), 15); stroke(cr, [(-50, 149), (-26, 184), (0, 194), (26, 184), (50, 149)], sh(c, 1.22), 8)
    stroke(cr, [(0, 200), (0, 400 + b)], sh(c, .62), 4.5)
    for i in range(3): ell(cr, 0, 236 + i * 62 + b, 8, 8); cr.set_source_rgb(*GOLD); cr.fill()
    for q in (-1, 1): stroke(cr, [(q * 150 * w, 330 + b), (q * 146 * w, 480), (q * 158 * w, 700)], sh(c, .70), 5, .7)
    cr.restore()
def dad(cr, x, y, s, t, br=0., **f): baju(cr, x, y, s, DSK, BAJU, br, 1.08); dad_head(cr, x, y, s, **f)
def boy(cr, x, y, s, t, br=0., **f): baju(cr, x, y, s * .86, CSK, h("3FA39E"), br, .86); boy_head(cr, x, y, s, **f)
# ---------- places ----------
def palm(cr, x, y, s, t):
    cr.save(); cr.translate(x, y); cr.scale(s, s); stroke(cr, [(0, 0), (-14, -190), (8, -400)], h("8A6645"), 30)
    for a in (-1.9, -1.35, -.8, -.25, .3, .85, 1.4, 1.95): a += .04 * math.sin(t * 1.4 + a); stroke(cr, [(8, -400), (8 + 130 * math.sin(a), -440 - 60 * math.cos(a)), (8 + 230 * math.sin(a), -380 - 60 * math.cos(a) + 40)], h("5C9A63"), 26)
    cr.restore()
def dome(cr, x, y, r, c, g=True):
    path(cr, [(x - r, y), (x - r * 1.04, y - r * .45), (x - r * .62, y - r * .98), (x - r * .12, y - r * 1.30), (x, y - r * 1.46), (x + r * .12, y - r * 1.30), (x + r * .62, y - r * .98), (x + r * 1.04, y - r * .45), (x + r, y)], ten=.5); paint(cr, c, lw=0, hi=1.2, lo=.72)
    stroke(cr, [(x, y - r * 1.42), (x, y - r * 1.80)], GOLD, r * .05); k = r * .16; yy = y - r * 1.96; cr.new_path(); cr.arc(x, yy, k, .62, 2 * math.pi - .62); cr.curve_to(x + k * .1, yy - k * .62, x + k * .1, yy + k * .62, x + k * math.cos(.62), yy + k * math.sin(.62)); cr.close_path(); cr.set_source_rgb(*GOLD); cr.fill()
def arch(cr, x, y, w, hh): cr.new_path(); cr.move_to(x - w / 2, y); cr.line_to(x - w / 2, y - hh + w * .5); cr.curve_to(x - w / 2, y - hh + w * .12, x - w * .2, y - hh, x, y - hh - w * .12); cr.curve_to(x + w * .2, y - hh, x + w / 2, y - hh + w * .12, x + w / 2, y - hh + w * .5); cr.line_to(x + w / 2, y); cr.close_path()
def mosque(cr, t, gy=1480, dx=0.):
    vg(cr, -100, gy, "7FC4EA", "FFF2D2"); glow(cr, 850, 620, 700, h("FFF1B8"), .95)
    for i in range(5): cx = (i * 330 + t * 14) % 1500 - 200; [(ell(cr, cx + q * 52, 520 + (i * 97) % 260 + abs(q) * 14, 54, 30), cr.set_source_rgba(1, 1, 1, .75), cr.fill()) for q in (-1, 0, 1)]
    for i in range(9): ell(cr, -60 + i * 150 + dx * .4, gy + 6, 120, 110 + 24 * math.sin(i * 2.3)); cr.set_source_rgb(*h("9CCB94")); cr.fill()
    x = 540 + dx; W_ = h("FBF1DE")
    for mx in (x - 350, x + 350):
        cr.rectangle(mx - 34, gy - 700, 68, 700); paint(cr, W_, lw=0, lo=.84); cr.rectangle(mx - 50, gy - 560, 100, 24); paint(cr, h("E8D3A8"), lw=0); cr.rectangle(mx - 46, gy - 712, 92, 22); paint(cr, h("E8D3A8"), lw=0); dome(cr, mx, gy - 710, 42, h("3D9A94"))
    cr.rectangle(x - 270, gy - 330, 540, 340); paint(cr, W_, lw=0, lo=.86); cr.rectangle(x - 180, gy - 400, 360, 76); paint(cr, sh(W_, .97), lw=0, lo=.86); dome(cr, x, gy - 398, 172, h("3D9A94"))
    cr.rectangle(x - 286, gy - 346, 572, 22); paint(cr, h("E8D3A8"), lw=0)
    for i in (-2, -1, 0, 1, 2): arch(cr, x + i * 104, gy, 76 if i else 92, 190 if i else 250); cr.set_source_rgb(*h("C9A878")); cr.fill(); arch(cr, x + i * 104, gy, 58 if i else 72, 172 if i else 232); cr.set_source_rgb(*h("5B4A52")); cr.fill_preserve(); glow(cr, x + i * 104, gy - 60, 120, h("FFC870"), .55); cr.new_path()
    vg(cr, gy, 2200, "B9D79A", "7FAE6C"); path(cr, [(x - 60, gy), (x + 60, gy), (x + 420, 2200), (x - 420, 2200)], ten=.02); cr.set_source_rgb(*h("F0DDBB")); cr.fill()
    palm(cr, 70 + dx * 1.3, gy + 90, .95, t); palm(cr, 1020 + dx * 1.3, gy + 130, 1.05, t + 2)
def hall(cr, t, gy=1380, warm=.25):
    """inside a mosque: arches, hanging lamps, minbar steps, carpet. nobody in it"""
    vg(cr, -100, gy, "F3E4C8", "FBF2DE")
    for x in (120, 540, 960):
        arch(cr, x, gy, 330, 830); cr.set_source_rgb(*h("DDBF8C")); cr.fill(); arch(cr, x, gy, 286, 790); cr.save(); cr.clip()
        if x == 540: vg(cr, 400, gy, "2F8F8B", "1F6A70"); [(ell(cr, x + math.cos(a) * 92, 800 + math.sin(a) * 92, 15, 15), cr.set_source_rgba(*GOLD, .8), cr.fill()) for a in [i * math.pi / 6 for i in range(12)]]; glow(cr, x, 800, 330, h("FFE3A0"), .55)
        else: vg(cr, 400, gy, "BFE4F5", "FFF3D2"); glow(cr, x, 820, 340, h("FFF6C9"), .8); [(cr.rectangle(x - 150, yy, 300, 7), cr.set_source_rgba(.78, .62, .38, .75), cr.fill()) for yy in range(660, gy, 130)]; cr.rectangle(x - 4, 400, 8, gy); cr.fill()
        cr.restore()
    for x in (330, 750): cr.rectangle(x - 34, 300, 68, gy - 300); paint(cr, h("FFF8EA"), lw=0, lo=.84); cr.rectangle(x - 48, gy - 60, 96, 60); paint(cr, h("DDBF8C"), lw=0); cr.rectangle(x - 48, 700, 96, 26); paint(cr, h("DDBF8C"), lw=0)
    for x, y in ((330, 560), (750, 560)):
        r = .03 * math.sin(t * 1.1 + x); cr.save(); cr.translate(x, -20); cr.rotate(r); stroke(cr, [(0, 0), (0, y - 60)], h("B68D45"), 5); glow(cr, 0, y, 230, h("FFD98A"), .75); path(cr, [(-26, y - 62), (26, y - 62), (46, y), (24, y + 46), (-24, y + 46), (-46, y)]); paint(cr, h("FFE9B0"), lw=4, lo=.9); cr.restore()
    vg(cr, gy, 2200, "B0483F", "7C2F2E")
    for i in range(1, 5): y = gy + 34 * i * i * .9; cr.rectangle(-400, y, 1900, 5 + 4 * i); cr.set_source_rgba(*GOLD, .55); cr.fill()
    for x in (120, 960): path(cr, [(x - 120, gy), (x + 120, gy), (540 + (x - 540) * .5 + 160, 2100), (540 + (x - 540) * .5 - 300, 2100)], ten=.02); cr.set_source_rgba(1, .93, .7, .16 + .04 * math.sin(t)); cr.fill()
def minbar(cr, x, y, s):
    cr.save(); cr.translate(x, y); cr.scale(s, s); w = h("9A6440")
    for i in range(5): cr.rectangle(-190 + i * 62, -62 * (i + 1), 310 - i * 62 + 60, 62); paint(cr, sh(w, 1 + .05 * i), lw=3, lo=.85)
    cr.rectangle(60, -620, 24, 560); paint(cr, w, lw=3); cr.rectangle(160, -620, 24, 560); paint(cr, w, lw=3); dome(cr, 122, -610, 74, h("3D9A94")); stroke(cr, [(-200, -80), (62, -400)], sh(w, .8), 14); cr.restore()
# ---------- shots ----------
def s1(t, u, k):      # hook: the boy, bright, right at you
    bg = back(lambda cr: (cam(cr, 1.35, 300, 800), living(cr, t, 1500, 0, 255)), 12); s, cr = surf(); cam(cr, 1.02 + .07 * k, 540, 1000); q = spring(u + .25, 1.2, 4)
    glow(cr, 540, 900, 620, h("FFF0B8"), .7); boy(cr, 540, lerp(1120, 1040, cl(q, 0, 1.1)) + 4 * math.sin(t * 2), 2.05, t, math.sin(t * 2), tilt=.06 * math.sin(t * 1.3), turn=.12 * math.sin(t * .9), lid=blink(u, [1.3, 3.1]), low=.12, smile=.95, brow=(6, 8), look=(0, 0)); dust(cr, t, 26, .6); return comp(bg, s)
def s2(t, u, k):      # Friday: the mosque in the morning
    s, cr = surf(); cam(cr, 1.0 + .10 * k, 540, 1200); mosque(cr, t); dust(cr, t, 20, .5); return img(s)
def s3(t, u, k):      # the hadith: an empty, quiet prayer hall, slow push in
    s, cr = surf(); cam(cr, 1.0 + .16 * k, 540, 900); hall(cr, t); dust(cr, t, 34, .6); return img(s)
_H = [None]
def s4(t, u, k):      # the words themselves, large
    if _H[0] is None: _H[0] = back(lambda cr: (cam(cr, 1.16, 540, 900), hall(cr, 17.)), 18)
    s, cr = surf(); cr.set_source_rgba(.05, .12, .16, .58); cr.paint(); glow(cr, 540, 950, 760, h("FFD98A"), .22 + .05 * math.sin(t * 1.6))
    for i in range(26): random.seed(i); x = random.random() * 1080; y = (random.random() * 1900 - t * (18 + 26 * random.random())) % 1900; glow(cr, x, y, 10 + 12 * random.random(), h("FFE3A0"), .5 + .4 * math.sin(t * 2 + i))
    return comp(_H[0].copy(), s)
def lamp(cr, x, y, s, on, t, ph=0):
    r = .05 * math.sin(t * 1.2 + ph); cr.save(); cr.translate(x, y - 900 * s); cr.rotate(r * .3); cr.translate(0, 900 * s); cr.scale(s, s); stroke(cr, [(0, -900), (0, -120)], h("C9A054"), 5)
    if on > 0: glow(cr, 0, 0, 300, h("FFD27A"), .85 * on)
    path(cr, [(-30, -100), (30, -100), (66, -30), (58, 40), (28, 92), (-28, 92), (-58, 40), (-66, -30)]); paint(cr, mix(h("4B5470"), h("FFE7A6"), cl(on)), lw=5, hi=1.15, lo=.85); rr(cr, -36, -124, 72, 26, 8); paint(cr, h("C9A054"), lw=4); rr(cr, -32, 88, 64, 18, 8); paint(cr, h("C9A054"), lw=4)
    for q in (-1, 1): stroke(cr, [(q * 12, -98), (q * 28, -20), (q * 12, 90)], h("C9A054"), 4, .8)
    if on > 0: ell(cr, 0, 14, 15, 26 + 2 * math.sin(t * 9 + ph)); cr.set_source_rgba(1, 1, .92, on); cr.fill()
    cr.restore()
LP = [(140, 1010), (540, 900), (940, 1010), (340, 1080), (740, 1080), (140, 1330), (940, 1330), (340, 1400), (740, 1400), (540, 1240)]
def s6(t, u, k):      # once -> ten: one lamp, then ten
    s, cr = surf(); vg(cr, -100, 2000, "1B2848", "3B3F6E"); glow(cr, 540, 1100, 900, h("F2B661"), .10 + .25 * seg(t, 36.1, 37.6))
    for i in range(60): random.seed(i); ell(cr, random.random() * 1080, random.random() * 1900, 2.4, 2.4); cr.set_source_rgba(1, 1, 1, .35 + .3 * math.sin(t * 2 + i)); cr.fill()
    cam(cr, lerp(1.0, 1.03, k), 540, 1100); one = seg(t, 33.9, 34.5) * (1 - seg(t, 34.75, 35.05))
    if t < 35.05:
        cr.push_group(); lamp(cr, 540, 1130, 2.0, seg(t, 33.9, 34.5), t); cr.pop_group_to_source(); cr.paint_with_alpha(seg(u, 0, .5) * (1 - seg(t, 34.75, 35.05)))
    else:
        cr.push_group(); [lamp(cr, x, y, .74, spring(t - (35.25 + i * .165), 1.6, 6), t, i) for i, (x, y) in enumerate(LP)]; cr.pop_group_to_source(); cr.paint_with_alpha(seg(t, 34.9, 35.2))
    return img(s)
def s7(t, u, k):      # dad sets his son's songkok straight
    bg = back(lambda cr: (cam(cr, 1.15 + .04 * k, 420, 900), living(cr, t, 1520, 0, 255)), 9); s, cr = surf(); cam(cr, 1.0 + .05 * k, 480, 1050); fix = seg(u, .25, .8); w = math.sin(u * 7) * .03 * (1 - seg(u, 1.0, 1.3))
    dad(cr, 755, 840, 1.42, t, math.sin(t * 2), tilt=-.07, turn=-.75, pitch=.35, lid=.22, look=(-.5, .6), smile=.8, brow=(6, 4)); bx, by = 330, 1120
    boy(cr, bx, by, 1.30, t, math.sin(t * 2 + 1), tilt=lerp(.10, 0, fix) + w, turn=.55, lid=blink(u, [.9]), look=(.6, -.6), smile=.9, low=.12, brow=(8, 8))
    a, b = (560, 1262), (lerp(520, 482, fix), by - 165 - 10 * math.sin(u * 7)); limb(cr, a, elbow(a, b, 172, 172, 1), b, (118, 92, 62), sh(BAJU, 1.20), open_=.36); hand(cr, b[0] - 8, b[1] + 2, 1.05, math.pi + .12, DSK, -1, .35); dust(cr, t, 20, .5); return comp(bg, s)
def s8(t, u, k):      # walking there together
    bg = back(lambda cr: (cam(cr, 1.16 + .10 * k, 540, 1150), mosque(cr, t, 1400)), 5); s, cr = surf(); st = abs(math.sin(t * 5.2)) * 13; st2 = abs(math.sin(t * 5.2 + .9)) * 15
    dad(cr, 735, 900 - st, 1.36, t, 0, tilt=.02 * math.sin(t * 5.2), turn=-.35, lid=blink(u, [.5]), look=(-.6, .4), smile=.85, brow=(5, 4)); boy(cr, 335, 1150 - st2, 1.24, t, 0, tilt=.04 * math.sin(t * 5.2 + 1), turn=.35, look=(.5, -.5), smile=.95, mo=.22, low=.12, brow=(8, 8)); dust(cr, t, 20, .5); return comp(bg, s)
def s9(t, u, k):      # seated, waiting; the minbar is still empty
    bg = back(lambda cr: (cam(cr, 1.12 + .04 * k, 560, 950), hall(cr, t), minbar(cr, 585, 1400, 1.02)), 5); s, cr = surf(); cam(cr, 1.0 + .04 * k, 540, 1100); br = math.sin(t * 1.8); mu = .05 + .10 * abs(math.sin(t * 8))
    dad(cr, 790, 1170, 1.30, t, br, tilt=-.02, turn=-.35, lid=blink(u, [.8]), look=(-.5, -.2), smile=.6, mo=mu, mw=.7, brow=(5, 4)); boy(cr, 300, 1330, 1.18, t, br, turn=.35, lid=blink(u, [1.2]), look=(.5, -.4), smile=.7, low=.12, mo=mu * .9, mw=.7, brow=(8, 8)); dust(cr, t, 24, .5); return comp(bg, s)
def s10(t, u, k):     # with me: the boy again
    bg = back(lambda cr: (cam(cr, 1.35, 300, 800), living(cr, t, 1500, 0, 255)), 12); s, cr = surf(); cam(cr, 1.04 + .05 * k, 540, 1000); glow(cr, 540, 900, 620, h("FFF0B8"), .7)
    boy(cr, 540, 1060 + 4 * math.sin(t * 2), 2.0, t, math.sin(t * 2), tilt=.05 * math.sin(t * 1.2) + .05, turn=.1, lid=blink(u, [.9, 1.8]), low=.12, smile=.95, brow=(8, 9)); dust(cr, t, 26, .6); return comp(bg, s)
def s12(t, u, k):     # both, waving goodbye
    bg = back(lambda cr: (cam(cr, 1.1, 540, 1150), mosque(cr, t, 1400)), 6); s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1100); b = math.sin(t * 10); wv = seg(u, .15, .6)
    dad(cr, 745, 900, 1.38, t, math.sin(t * 2), tilt=-.03, turn=-.12, lid=blink(u, [1.1, 2.9]), smile=.9, brow=(6, 5)); a, e = (215, 1475), (112, lerp(1500, 1190, wv)); limb(cr, a, (78, 1452), e, (92, 72, 54), h("3FA39E")); hand(cr, e[0], e[1] - 12, .86, -1.62 + .22 * b * wv, CSK, 1, .05); boy(cr, 345, 1150, 1.26, t, math.sin(t * 2 + 1), tilt=.05 + .02 * b, turn=.05, lid=blink(u, [1.6]), low=.14, smile=.95, mo=.2, brow=(8, 8))
    dust(cr, t, 22, .5); return comp(bg, s)
SH = [(0, s1), (T[1][0] - .05, s2), (T[2][0] - .06, s3), (T[3][0] - .05, s4), (T[6][0] - .10, s6), (T[7][0] - .08, s7), (T[8][0] - .05, s8), (T[9][0] - .05, s9), (T[10][0] - .08, s10), (T[11][0] - .05, s4), (T[12][0] - .10, s12), (99, None)]
CAP = [(0, "Say one sentence,", [0, .38, .74]), (1.20, "and Allah blesses you ten times.", [1.22, 1.74, 2.12, 2.74, 2.96, 3.26]), (4.14, "And today, Friday,", [4.2, 4.5, 5.24]), (5.92, "is the day to say it the most.", [5.94, 6.12, 6.32, 6.54, 6.74, 6.96, 7.12, 7.26]), (8.10, "The Prophet ﷺ told us", [8.2, 8.3, 8.6, 10.54, 10.88]), (11.14, "that Friday is among the best of our days,", [11.16, 11.36, 11.78, 12.22, 12.46, 12.68, 13.06, 13.28, 13.46]), (13.74, "and to send many blessings upon him on it.", [13.76, 14.34, 14.48, 14.7, 15.18, 15.56, 15.98, 16.16, 16.42]), (16.95, "Just say:", [17.0, 17.2]), (17.95, "", []), (28.5, "He ﷺ said:", [28.6, 29.1, 31.32]), (32.25, "Whoever sends blessings upon me once,", [32.32, 32.58, 33.08, 33.52, 33.9, 34.12]), (34.98, "Allah sends blessings upon him ten times.", [35.08, 35.18, 35.7, 36.12, 36.5, 36.84, 37.22]), (38.2, "So say it while you get ready.", [38.28, 38.5, 38.82, 38.98, 39.16, 39.34, 39.5]), (40.05, "On the way to the masjid.", [40.5, 40.64, 40.78, 40.92, 41.08, 41.2]), (41.85, "While you wait for the khutbah.", [42.36, 42.54, 42.74, 42.92, 43.12, 43.22]), (43.95, "Say it with me, right now.", [44.1, 44.28, 44.44, 44.58, 45.04, 45.52]), (46.24, "", []), (51.1, "Now send this to someone", [51.2, 51.36, 51.64, 51.86, 52.04]), (52.44, "before Jumu’ah.", [52.46, 53.0]), (99, "", [])]
AR = ["اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ", "وَعَلَى آلِ مُحَمَّدٍ"]; TL = ["Allahumma salli ‘ala Muhammad,", "wa ‘ala ali Muhammad"]; EN = ["O Allah, send Your blessings", "upon Muhammad, and upon", "the family of Muhammad."]
def mx(a, b, k): return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))
def card(d, t, t0, split, en):      # the salawat: lit as it is said; the meaning below from `en`
    DK = (16, 30, 46); G_, W_, M_ = (246, 208, 112), (255, 252, 240), (127, 224, 200)
    d.rounded_rectangle((50, 560, 1030, 1500), 44, fill=DK + (236,), outline=(240, 201, 106, 255), width=4)
    for i in (0, 1):
        on = seg(t, (t0, split)[i] - .05, (t0, split)[i] + .25) if en is None or t < en else 1; now = (t < split) == (i == 0) if t < t0 + 4.8 else True; c = mx(mx(DK, W_, .42), G_ if now else W_, on)
        d.text((540, 690 + i * 178), AR[i], font=AM(112 if i == 0 else 112), fill=c, anchor="mm", direction="rtl", language="ar"); d.text((540, 1010 + i * 62), TL[i], font=F(46, "Poppins-SemiBold"), fill=mx(mx(DK, M_, .45), M_, on), anchor="mm")
    d.line((330, 1150, 750, 1150), fill=(240, 201, 106, 130), width=3); on = 1 if en is None else seg(t, en - .1, en + .3)
    for i, s in enumerate(EN): d.text((540, 1216 + i * 66), s, font=F(48, "Poppins-SemiBold"), fill=mx(mx(DK, W_, .35), W_, on), anchor="mm")
    d.text((540, 1448), "Wording: Sunan an-Nasa’i 1292", font=F(28, "Poppins-SemiBold"), fill=mx(DK, G_, .85), anchor="mm")
def ref(d, t, a0, b0, l1, l2, y=1520):
    if a0 < t < b0: a = int(255 * seg(t, a0, a0 + .4)); d.rounded_rectangle((190, y, 890, y + 134), 28, fill=(13, 20, 43, int(a * .92)), outline=(240, 201, 106, a), width=3); d.text((540, y + 46), l1, font=F(40), fill=(240, 201, 106, a), anchor="mm"); d.text((540, y + 98), l2, font=F(28, "Poppins-SemiBold"), fill=(255, 255, 255, a), anchor="mm")
def overlay(im, t):
    d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle((42, 92, 1038, 306), 34, fill=(13, 20, 43, 238), outline=(240, 201, 106, 255), width=4)
    for y, s, c, z in ((160, "FRIDAY? SAY THIS SENTENCE", (255, 255, 255), 58), (244, "BEFORE YOU LEAVE FOR JUMU’AH", (240, 201, 106), 46)): d.text((540, y), s, font=F(z), fill=c, anchor="mm")
    if T[3][0] - .05 <= t < T[6][0] - .1: card(d, t, 18.03, 20.45, 22.85)
    if T[11][0] - .05 <= t < T[12][0] - .1: card(d, t, 46.29, 48.71, None)
    i = max(j for j, x in enumerate(CAP) if x[0] <= t); a, tx, ts = CAP[i]
    if tx:
        f = F(64); w = tx.split(" "); fo = lambda q: SAW if "ﷺ" in q else f; wd = lambda q: d.textlength(q, font=fo(q)); sp = d.textlength(" ", font=f); lines, cur, cw = [], [], 0
        for j, q in enumerate(w):
            if cur and cw + sp + wd(q) > 850: lines.append((cur, cw)); cur, cw = [], 0
            cw += wd(q) + (sp if cur else 0); cur.append(j)
        lines.append((cur, cw)); y = 392
        for L, W in lines:
            d.rounded_rectangle((540 - W / 2 - 34, y - 46, 540 + W / 2 + 34, y + 46), 26, fill=(13, 20, 43, 228)); x = 540 - W / 2
            for j in L: on = t >= ts[j] - .05; now = on and (j + 1 >= len(ts) or t < ts[j + 1] - .05); d.text((x, y - (6 if "ﷺ" in w[j] else 0)), w[j], font=fo(w[j]), fill=(250, 208, 110) if now else (255, 255, 255, 255 if on else 110), anchor="lm"); x += wd(w[j]) + sp
            y += 92
    ref(d, t, T[2][0] + .3, T[3][0] - .05, "Sunan Abi Dawud 1047", "Graded sahih by al-Albani"); ref(d, t, T[6][0] + .4, T[7][0] - .08, "Sahih Muslim 408", "Narrated by Abu Hurayrah, radiyallahu anhu", 1540)
    d.text((540, 1810), "QURAN EXPLAINED SIMPLY", font=F(30), fill=(255, 236, 190, 190), anchor="mm", stroke_width=2, stroke_fill=(60, 30, 20, 120)); return im
def frame(t):
    i = max(j for j, x in enumerate(SH) if x[0] <= t + 1e-6); a, fn = SH[i]; b = min(SH[i + 1][0], D); im = fn(t, t - a, cl((t - a) / (b - a))); im.putalpha(255); return overlay(Image.alpha_composite(im, vignette()), t).convert("RGB")
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = list(map(float, sys.argv[3:]))
        with Pool(2) as P: I = P.map(frame, ts)
        c = 7; r = (len(I) + c - 1) // c; z = (360, 640); o = Image.new("RGB", (z[0] * c, z[1] * r)); [o.paste(i.resize(z), (z[0] * (j % c), z[1] * (j // c))) for j, i in enumerate(I)]; o.save(sys.argv[2], quality=90)
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", "durood_mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        with Pool(2) as P:
            for im in P.imap(frame, [i / 30 for i in range(int(D * 30))], chunksize=6): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()
