"""Pilot sample, 9.7 s: 'So I breathed. I cleaned it up. I sat with him... and we'll try again later.' (same Sarah recording as the published Short)"""
import sys, os, subprocess, random
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from cast3 import *
VW, VH, FPS, DUR, T0 = 1080, 1920, 30, 9.7, 29.9
F = lambda s, b="Poppins-Bold": ImageFont.truetype(f"/home/claude/qes-media/lib/fonts/{b}.ttf", s)
def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def img(s): s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRa", 0, 1).convert("RGBA")
def blur(im, r): k = 3; return im.resize((VW // k, VH // k), Image.BILINEAR).filter(ImageFilter.GaussianBlur(r / k)).resize((VW, VH), Image.BILINEAR)
def vg(cr, y0, y1, a, b): g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *h(a)); g.add_color_stop_rgb(1, *h(b)); cr.set_source(g); cr.rectangle(-400, y0, 1900, y1 - y0); cr.fill()
def rr(cr, x, y, w, hh, r): cr.new_path(); cr.arc(x + w - r, y + r, r, -1.571, 0); cr.arc(x + w - r, y + hh - r, r, 0, 1.571); cr.arc(x + r, y + hh - r, r, 1.571, 3.1416); cr.arc(x + r, y + r, r, 3.1416, 4.712); cr.close_path()
def kitchen(cr, t, floor=1400, dx=0, warm=1.):
    """warm evening kitchen: wall, window with moon, shelf, hanging lamp, floorboards"""
    vg(cr, -100, floor, "8A5A48", "C08A62"); vg(cr, floor, 2100, "7A4A34", "4A2A20")
    for i in range(-8, 9): cr.move_to(540 + i * 110 + dx, floor); cr.line_to(540 + i * 300 + dx, 2100); cr.set_source_rgba(.2, .09, .06, .35); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-400, floor - 26, 1900, 30); cr.set_source_rgb(*h("5E3828")); cr.fill()
    x = 640 + dx; rr(cr, x - 18, 420, 396, 500, 14); cr.set_source_rgb(*h("E2C096")); cr.fill(); cr.save(); cr.rectangle(x, 438, 360, 464); cr.clip(); vg(cr, 438, 902, "1E2A5A", "5A5C96")
    for i in range(16): random.seed(i); ell(cr, x + random.random() * 360, 440 + random.random() * 330, 2.6, 2.6); cr.set_source_rgba(1, 1, .9, .5 + .5 * math.sin(t * 2 + i)); cr.fill()
    glow(cr, x + 250, 560, 150, h("FFF2C4"), .5); ell(cr, x + 250, 560, 42, 42); cr.set_source_rgb(*h("FFF2C8")); cr.fill(); ell(cr, x + 232, 550, 38, 38); cr.set_source_rgb(*h("2B3668")); cr.fill()
    for i in range(6): cr.rectangle(x + i * 66 - 8, 800 - (i * 37) % 70, 58, 200); cr.set_source_rgb(*h("20274C")); cr.fill(); cr.rectangle(x + i * 66 + 10, 826 - (i * 37) % 70, 12, 14); cr.set_source_rgb(*h("FFD27A")); cr.fill()
    cr.restore(); cr.set_source_rgb(*h("E2C096")); cr.rectangle(x + 172, 430, 14, 480); cr.rectangle(x, 655, 360, 14); cr.fill()
    for q, c in ((-1, "C96A55"), (1, "C96A55")): path(cr, [(x + 180 + q * 250, 400), (x + 180 + q * 120, 400), (x + 180 + q * (150 + 8 * math.sin(t * 1.1)), 640), (x + 180 + q * (205 + 10 * math.sin(t * 1.1 + .4)), 930), (x + 180 + q * 262, 930)]); paint(cr, h(c), lw=3)
    cr.rectangle(40 + dx, 700, 400, 20); cr.set_source_rgb(*h("6E4330")); cr.fill()
    for i, (c, w, k) in enumerate((("D98F4E", 60, 92), ("6FA38F", 52, 120), ("E7C9A0", 66, 80), ("B85C4A", 48, 104))): rr(cr, 70 + i * 90 + dx, 700 - k, w, k, 14); paint(cr, h(c), lw=3)
    a = .045 * math.sin(t * 1.5); cr.save(); cr.translate(330 + dx, -60); cr.rotate(a); cr.rectangle(-3, 0, 6, 420); cr.set_source_rgb(*h("3A231A")); cr.fill(); path(cr, [(-30, 400), (30, 400), (112, 500), (-112, 500)], ten=.25); paint(cr, h("E9B45A"), lw=3); glow(cr, 0, 510, 560, h("FFD890"), .55 * warm); ell(cr, 0, 504, 34, 16); cr.set_source_rgb(1, .97, .82); cr.fill(); cr.restore()
def chair(cr, x, y, s, tray=True, front=False):
    cr.save(); cr.translate(x, y); cr.scale(s, s); W = h("C98A50")
    if not front:
        for P in ([(-96, 250), (-150, 900)], [(96, 250), (160, 900)], [(-66, 250), (-92, 880)], [(70, 250), (104, 880)]): stroke(cr, P, sh(W, .42), 34); stroke(cr, P, W, 27)
        for yy in (520, 690): stroke(cr, [(-118, yy), (124, yy)], sh(W, .42), 26); stroke(cr, [(-118, yy), (124, yy)], sh(W, .92), 19)
        rr(cr, -118, -50, 236, 320, 40); paint(cr, sh(W, .9), lw=3.5)
    elif tray: rr(cr, -206, 186, 400, 44, 22); paint(cr, h("F7E7CC"), lw=3.5, lo=.8); rr(cr, -196, 224, 380, 18, 9); cr.set_source_rgb(*sh(h("F7E7CC"), .66)); cr.fill()
    cr.restore()
def bowl(cr, x, y, s, rot=0, rice=0.):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    if rice > 0: ell(cr, 0, -6, 74 * (.6 + .4 * rice), 26 * rice + 4); cr.set_source_rgb(*h("FFF6E4")); cr.fill()
    path(cr, [(-92, 0), (92, 0), (66, 62), (0, 78), (-66, 62)], ten=.4); paint(cr, h("E9785F"), lw=3.5); stroke(cr, [(-90, 0), (90, 0)], sh(h("E9785F"), 1.2), 10); cr.restore()
def dust(cr, t, n=26, a=.5):
    for i in range(n):
        random.seed(i * 7); x = (random.random() * 1080 + 14 * math.sin(t * .7 + i)); y = (random.random() * 1500 - t * (10 + 16 * random.random())) % 1500 + 200; ell(cr, x, y, 2 + 2.5 * random.random(), 2 + 2.5 * random.random()); cr.set_source_rgba(1, .9, .65, a * (.35 + .65 * abs(math.sin(t * .9 + i)))); cr.fill()
def cam(cr, k, cx=540, cy=960, dx=0, dy=0): cr.translate(cx + dx, cy + dy); cr.scale(k, k); cr.translate(-cx, -cy)
# ---------------- shots ----------------
def shotA(t):     # 0 - 2.35  she breathes; the anger drains away
    k = io(t / 2.35); inh = seg(t, .12, .95) * (1 - seg(t, 1.12, 2.1)); calm = seg(t, 1.0, 1.95); s, cr = surf(); cr.save(); cam(cr, 1.10 + .05 * k, 540, 900, dx=-24 * k); kitchen(cr, t, 1500, -40, .6 + .5 * calm); cry = 1 - .45 * seg(t, 1.2, 2.2)
    chair(cr, 880, 1130, .72); kid_body(cr, 880, 1130, .72); hy = math.sin(t * 13) * 5; kid_head(cr, 872, 1120 + hy, .72, tilt=.07 * math.sin(t * 6), turn=-.4, brow=(16, -6), lid=.5, smile=-.8, mo=.9 * cry, mw=1.25, tear=1, tt=t, bounce=math.sin(t * 13), wob=1); chair(cr, 880, 1130, .72, front=True); cr.restore()
    bg = blur(img(s), 15); s, cr = surf(); cr.save(); cam(cr, 1 + .085 * k, 470, 900); x, y = 440, 930 - 20 * inh + 12 * calm; sc = 2.05; tl = -.05 + .10 * inh - .02 * calm; tense = 1 - calm
    shk = math.sin(t * 38) * 2.2 * (1 - seg(t, .1, .9)); mum_body(cr, x + shk, y, sc, br=inh * 1.3 - calm * .3); mum_wrap(cr, x + shk, y, sc, tl, lag=.5 * math.sin(t * 2.2 - .5) * inh, br=inh * 1.3)
    cl_ = seg(t, .30, .62) * (1 - seg(t, 1.72, 2.0))
    # mouth: pressed, then a small 'o' as the air leaves, then at rest
    o = seg(t, 1.05, 1.25) * (1 - seg(t, 1.7, 2.0)); mum_head(cr, x + shk, y, sc, tl, turn=.42 - .1 * inh + .12 * calm, brow=(lerp(-15, 7, calm), lerp(5, 1, calm)), lid=max(cl_, .12 + .06 * calm), low=.12 * calm, look=(.55, .15), smile=lerp(-.55, .22, calm), mo=.22 * o, mw=lerp(1, .62, o), flare=inh, blush=.55 - .3 * calm)
    if o > .05: 
        for i in range(3): u = cl((t - 1.1 - i * .12) / .8); (glow(cr, x + 150 + u * 190, y + 168 + i * 12 - u * 34, 60 + 70 * u, (1, .96, .9), .30 * (1 - u) * (u > 0)))
    # hand on the chest, rises with the breath
    q = seg(t, .22, .85); b = (x + 6, y + lerp(760, 498, q) - 14 * inh); a = (x + 400, y + 560 - 14 * inh); limb(cr, a, (x + 430, y + lerp(1000, 860, q)), (b[0] + 74, b[1] + 20), (170, 150, 104), sh(DRS, 1.04), 6); hand(cr, b[0] + 46, b[1] + 8, 1.75, math.pi + .20, MSK, -1, .18); cr.restore()
    im = Image.alpha_composite(bg, img(s)); red = Image.new("RGBA", im.size, (190, 30, 16, int(74 * tense))); return Image.alpha_composite(im, red), None
def shotB(t):     # 2.35 - 3.75  she kneels and cleans up; he peeks over the edge
    u = t - 2.35; k = io(u / 1.4); s, cr = surf(); cr.save(); cam(cr, 1.06 + .04 * k, 540, 1300, dx=14 - 28 * k, dy=-130); kitchen(cr, t, 1240, 30); cr.restore(); bg = blur(img(s), 9); s, cr = surf(); cr.save(); cam(cr, 1.0 + .05 * k, 560, 1300, dx=20 - 46 * k, dy=-150)
    cx, cy = 800, 820; chair(cr, cx, cy, .98); sw = math.sin(t * 3.4) * 16
    peek = seg(u, .25, .8); kid_body(cr, cx, cy - 10, .9)
    kid_head(cr, cx - 30 - 46 * peek, cy - 22 + 34 * peek, .92, tilt=-.10 - .20 * peek, turn=-.7, pitch=.8 * peek, brow=(15, 0), lid=max(.12, blink(u, [.95])), look=(-.7, .9), smile=-.35, mo=.10 * (1 - peek), wet=1, tear=.6, tt=t * .5); chair(cr, cx, cy, .98, front=True)
    for q in (-1, 1): hx = cx - 100 + q * 62 + 10; hand(cr, hx, cy + 186, .62, math.pi / 2, CSK, 1, 1.4)
    for i, q in enumerate((-1, 1)):      # dangling feet
        a = (cx + q * 44, cy + 250); f = (a[0] - 18 + sw * (1 if i else -.8), a[1] + 178); limb(cr, a, (a[0] - 14, a[1] + 96), f, (78, 66, 48), h("38507E"), 3.4); path(cr, [(f[0] - 48, f[1] + 24), (f[0] - 30, f[1] - 4), (f[0] + 16, f[1] - 12), (f[0] + 26, f[1] + 18), (f[0] - 10, f[1] + 34)]); paint(cr, CSK, lw=3.2)
    soft(cr, 360, 1640, 470, 60, a=.5); soft(cr, 840, 1690, 260, 34, a=.4)
    wipe = u * 1.9; px = 620 + 100 * math.sin(wipe * math.pi * 1.25 - .5) ; bend = 8 * math.sin(wipe * math.pi * 1.25 - .9); X, Y = 300 + bend, 1010 + 6 * abs(bend) / 8
    # kneeling body: one dress shape, back foot, then folds
    path(cr, [(30, 1600), (70, 1556), (140, 1590), (150, 1640), (40, 1646)]); paint(cr, h("8C5A44"), lw=3.2)
    path(cr, [(X - 104, Y + 160), (X + 60, Y + 130), (X + 176, Y + 220), (X + 150, Y + 380), (430, 1440), (560, 1500), (592, 1590), (520, 1650), (300, 1656), (120, 1640), (70, 1560), (110, 1400), (X - 170, Y + 300)]); paint(cr, DRS, lw=3.4, lo=.6)
    for P in ([(X - 60, Y + 360), (170, 1480), (230, 1600)], [(X + 60, Y + 400), (330, 1470), (470, 1520)], [(250, 1420), (310, 1560), (420, 1630)]): stroke(cr, P, sh(DRS, .70), 5, .75)
    g = cl(u / 1.15)
    for i in range(46):                    # spilled rice disappears where the cloth has been
        random.seed(i + 3); gx = 560 + random.random() * 300; gy = 1636 + random.random() * 66; gone = cl((g * 1.25 - (gx - 560) / 300) * 6) if i % 7 else cl((u - .8) * 3)
        if gone < 1: cr.save(); cr.translate(gx, gy); cr.rotate(random.random() * 3); ell(cr, 0, 0, 10 * (1 - gone), 4.6 * (1 - gone)); cr.set_source_rgb(*h("FFF6E4")); cr.fill(); cr.restore()
    fa = (X - 40, Y + 226); bx, by = 356, 1600 + 4 * math.sin(t * 5); bowl(cr, bx + 70, by + 18, .95, -.06, .35 + .65 * g)
    mum_wrap(cr, X + 50, Y - 6, 1.08, .24, lag=.9 + .5 * math.sin(wipe * 3.9 - 1.2)); mum_head(cr, X + 78 + bend * .6, Y - 14, 1.08, .20 + .012 * bend, turn=.7, pitch=.9 * (1 - .9 * seg(u, .92, 1.25)), brow=(7, 1), lid=max(lerp(.42, .10, seg(u, .92, 1.25)), blink(u, [.5, .98])), look=(lerp(.2, .9, seg(u, .9, 1.2)), lerp(.8, -.5, seg(u, .9, 1.2))), smile=lerp(.12, .5, seg(u, .95, 1.3)))
    limb(cr, (X - 70, Y + 250), (X - 60, 1480), (bx + 4, by + 34), (124, 104, 74), sh(DRS, .92), 3.6); hand(cr, bx + 8, by + 36, 1.08, .25, MSK, 1, .5)
    sh_ = (X + 118, Y + 250); w_ = (px, 1634); e = drop(sh_, w_, .5, 46, -10); path(cr, [(px - 76, 1640), (px - 30, 1612), (px + 60, 1616), (px + 104, 1650), (px + 40, 1684), (px - 60, 1680)]); paint(cr, h("F3C95F"), lw=3.2); limb(cr, sh_, e, (w_[0] - 14, w_[1] - 30), (128, 108, 74), sh(DRS, 1.06), 3.6); hand(cr, w_[0] + 6, w_[1] - 14, 1.15, .62, MSK, 1, .35); dust(cr, t, 14, .4); cr.restore()
    return Image.alpha_composite(bg, img(s)), None
def shotC(t):     # 3.75 - 7.6  eye level; she wipes the tear, he calms, takes her finger
    u = t - 3.75; k = io(u / 3.85); s, cr = surf(); cr.save(); cam(cr, 1.14 + .06 * k, 560, 900, dx=20 - 50 * k); kitchen(cr, t, 1560, 10); cr.restore(); bg = blur(img(s), 13); s, cr = surf(); cr.save(); cam(cr, 1.0 + .11 * k, 560, 980, dx=-8 * k)
    br = .5 + .5 * math.sin(t * 2.0); wipe = seg(u, .25, .8) * (1 - seg(u, 1.75, 2.35)); hold = seg(u, 2.2, 2.75); snf = max(0, math.sin((u - .5) * 9)) * (1 if .5 < u < .85 or 1.55 < u < 1.9 else 0); nod = math.sin(cl((u - 2.75) / .8) * math.pi * 2) * .07 * (1 if u > 2.75 else 0); hap = seg(u, 2.0, 2.9)
    kx, ky, ks = 790, 1010, 1.34; lean = 20 * hap; chair(cr, kx + 6, ky + 60, 1.3); kid_body(cr, kx - lean * .4, ky, ks * .93, br + snf); tear = (1 - seg(u, 1.0, 1.5))
    kid_head(cr, kx - 20 - lean + 10 * wipe * .4, ky - 18 - 10 * snf + 60 * nod, ks, tilt=-.05 + .09 * wipe + nod * .5 + .05 * hap, turn=-.55, pitch=.35 * (1 - seg(u, .2, .9)) + nod * 4, brow=(lerp(15, 5, hap), lerp(-3, 4, hap)), lid=max(lerp(.30, .06, seg(u, .3, .9)), .5 * snf, blink(u, [1.15, 2.05, 3.3])), low=.34 * hap, look=(-.8, lerp(.5, -.25, seg(u, .25, .8))), smile=lerp(-.55, .85, hap), mo=.16 * snf + .30 * seg(u, 2.85, 3.1) * (1 - seg(u, 3.5, 3.8)), mw=lerp(.8, 1.15, hap), wet=1 - .6 * hap, tear=.9 * tear, tt=t * .45, bounce=math.sin(u * 9) * .3 * snf + nod * 3, wob=1 - hap, blush=.45)
    x, y, sc = 285, 990, 1.42; ht = .05 + .07 * seg(u, .1, .9) - nod * .2 + .03 * math.sin(t * 1.3); mum_body(cr, x, y, sc, br); mum_wrap(cr, x, y, sc, ht, lag=.6 * math.sin(t * 1.6) + .8 * wipe, br=br)
    mum_head(cr, x + 8 * wipe, y - 4 * br, sc, ht, turn=.82, pitch=.1, brow=(lerp(11, 6, hap), 3), lid=max(.16, blink(u, [.35, 1.95, 3.05])), low=.22 + .16 * hap, look=(.85, .05), smile=lerp(.35, .95, hap))
    chair(cr, kx + 6, ky + 60, 1.3, front=True); bowl(cr, kx + 160, ky + 272, .62, 0, .9)
    ch = (kx - 138 - lean * .5, ky + 292); hx = lerp(lerp(kx - 220, kx - 140, wipe), ch[0] - 22, hold if u > 1.9 else 0); hy_ = lerp(lerp(ky + 330, ky + 112 + 9 * math.sin(u * 8) * (u < 1.7), wipe), ch[1] - 6 + 4 * math.sin(u * 4.4) * hold, hold if u > 1.9 else 0)
    sd = (x + 70, y + 530); limb(cr, sd, drop(sd, (hx - 60, hy_ + 18), .5, 26, lerp(52, 70, wipe)), (hx - 48, hy_ + 10), (166, 138, 92), sh(DRS, 1.05), 4); kh = hold
    limb(cr, (kx - 106, ky + 190), (kx - 150, ky + 290), (ch[0] - 2, ch[1]), (92, 78, 56), SHIRT, 3.6)
    if kh < .5: hand(cr, ch[0], ch[1] + 4, .8, math.pi - .2, CSK, -1, .5); hand(cr, hx - 16, hy_ + 4, 1.28, lerp(-.45, .05, hold), MSK, 1, lerp(.25, .5, hold))
    else: hand(cr, hx - 16, hy_ + 4, 1.28, .05, MSK, 1, .55); hand(cr, ch[0] - 4, ch[1] - 18, .8, math.pi - .15 + .1 * math.sin(u * 4.4), CSK, -1, .9)
    dust(cr, t, 24, .5); cr.restore(); return Image.alpha_composite(bg, img(s)), None
def shotD(t):     # 7.6 - 9.7  the hug: lean in, soft squash, then a slow rock with a hand on his back
    u = t - 7.6; k = io(u / 2.1); s, cr = surf(); cr.save(); cam(cr, 1.22 - .07 * k, 560, 900); kitchen(cr, t, 1640, 60, 1.25); cr.restore(); bg = blur(img(s), 17); s, cr = surf(); rock = .024 * math.sin(u * 2.5 - .6) * seg(u, .5, 1.0); cr.save(); cam(cr, 1.12 - .07 * k, 540, 1000); cr.translate(540, 1900); cr.rotate(rock); cr.translate(-540, -1900)
    c = spring(u - .02, 1.15, 5.2); sq = math.exp(-((u - .42) / .13) ** 2); br = .5 + .5 * math.sin(t * 1.9); cls = seg(u, .28, .6)
    x, y, sc = 430, 860 + 10 * sq, 1.62; mum_body(cr, x, y, sc, br); mum_wrap(cr, x, y, sc, .10, lag=1.2 * (1 - c) + .3 * math.sin(t * 1.5), br=br)
    kx, ky = lerp(860, 668, c), lerp(1130, 1196, c) + 8 * sq; cr.save(); cr.translate(kx, ky + 500); cr.scale(1 + .05 * sq, 1 - .04 * sq); cr.translate(-kx, -ky - 500)
    kid_body(cr, kx + 22, ky + 30, 1.62, br * .6, lean=20)
    cr.restore()
    mum_head(cr, x + 34 * c, y + 16 * c, sc, .06 + .15 * c, turn=.7, pitch=.5 * c, brow=(8, 2), lid=max(seg(u, .26, .46), .12), low=0, look=(.7, .5), smile=.75)
    kid_head(cr, kx - 6, ky - 6, 1.42, tilt=-.14 - .12 * c, turn=-.62, pitch=.1, brow=(5, 4), lid=max(seg(u, .30, .48), .05), low=0, look=(-.7, -.2), smile=.85, blush=.55, bounce=(1 - c) * .8 + math.sin(u * 5) * .15 * math.exp(-u))
    pat = 12 * max(0, math.sin(u * 5.2)) * seg(u, .9, 1.2); hx, hy_ = lerp(980, 800, c) + pat * .8, lerp(1560, 1500, c) - pat; sd = (x - 250, y + 560)
    limb(cr, (kx - 110, ky + 300), (kx - 210, ky + 330), (lerp(kx - 200, 372, c), lerp(ky + 250, 1330, c)), (112, 96, 70), SHIRT, 4); hand(cr, lerp(kx - 220, 350, c), lerp(ky + 240, 1318, c), 1.0, math.pi + .55, CSK, -1, 1.0)
    limb(cr, sd, (lerp(470, 420, c), 1750), (hx - 52, hy_ + 26), (186, 168, 108), sh(DRS, 1.07), 5); hand(cr, hx - 12, hy_ + 8, 1.6, -.22, MSK, 1, .22); cr.restore()
    s2, c2 = surf(); glow(c2, 330, 380, 1150, h("FFD890"), .30 * seg(u, 0, 1)); dust(c2, t, 34, .7); return Image.alpha_composite(Image.alpha_composite(bg, img(s)), img(s2)), None
SH = [(0, shotA), (2.35, shotB), (3.75, shotC), (7.6, shotD)]
CAP = [(.05, 2.3, "So I breathed.", [.1, .58, 1.16]), (2.4, 3.7, "I cleaned it up.", None), (3.78, 5.0, "I sat with him…", None), (5.06, 7.5, "and we’ll try again later.", None), (7.74, 9.6, "And then I remembered something else.", None)]
WT = [30.0, 30.48, 31.06, 32.32, 32.38, 32.58, 32.74, 33.68, 33.74, 33.96, 34.16, 34.96, 35.42, 35.92, 36.18, 36.44, 37.64, 37.8, 38.02, 38.16, 38.54, 38.94]
def overlay(im, t):
    d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle((42, 92, 1038, 306), 34, fill=(13, 20, 43, 238), outline=(240, 201, 106, 255), width=4)
    for y, s, c, z in ((160, "TODDLER TANTRUM AT DINNER?", (255, 255, 255), 56), (244, "REMEMBER THIS BEFORE YOU SHOUT", (240, 201, 106), 44)): d.text((540, y), s, font=F(z), fill=c, anchor="mm")
    n = 0
    for a, b, tx, _ in CAP:
        w = tx.split(" "); ts = [x - T0 for x in WT[n:n + len(w)]]; n += len(w)
        if a <= t < b:
            f = F(62); lines, cur = [], []
            for i, q in enumerate(w):
                if cur and d.textlength(" ".join(w[j] for j in cur + [i]), font=f) > 820: lines.append(cur); cur = []
                cur.append(i)
            lines.append(cur); y = 392
            for L in lines:
                s = " ".join(w[j] for j in L); W = d.textlength(s, font=f); d.rounded_rectangle((540 - W / 2 - 34, y - 46, 540 + W / 2 + 34, y + 46), 26, fill=(13, 20, 43, 225)); x = 540 - W / 2
                for j in L: on = t >= ts[j] - .04; now = on and (j + 1 >= len(ts) or t < ts[j + 1] - .04); d.text((x, y), w[j], font=f, fill=(250, 208, 110) if now else (255, 255, 255, 255 if on else 110), anchor="lm"); x += d.textlength(w[j] + " ", font=f)
                y += 92
    return im
_v = None
def vignette():
    global _v
    if _v is None: yy, xx = np.mgrid[0:VH, 0:VW]; r = np.clip(((xx - 540) / 760) ** 2 + ((yy - 960) / 1250) ** 2 - .42, 0, 1); a = np.zeros((VH, VW, 4), np.uint8); a[..., 0] = 24; a[..., 1] = 8; a[..., 2] = 12; a[..., 3] = (r * 190).astype(np.uint8); _v = Image.fromarray(a, "RGBA")
    return _v
def frame(t):
    f = [x for x in SH if x[0] <= t + 1e-6][-1][1]; im, _ = f(t); im.putalpha(255); im = Image.alpha_composite(im, vignette()); return overlay(im, t).convert("RGB")
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = list(map(float, sys.argv[3:]))
        with Pool(2) as P: I = P.map(frame, ts)
        o = Image.new("RGB", (432 * len(I), 768)); [o.paste(i.resize((432, 768)), (432 * j, 0)) for j, i in enumerate(I)]; o.save(sys.argv[2], quality=90)
    else:
        out, src = sys.argv[2], sys.argv[3]; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-ss", str(T0), "-t", str(DUR), "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
        with Pool(2) as P:
            for im in P.imap(lambda_frame := frame, [i / FPS for i in range(int(DUR * FPS))], chunksize=4): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()
