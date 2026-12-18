"""P-052 'Nappy Leak All Over You?' (Sahih al-Bukhari 222), cinematic 2D. python3 nappy.py stills out.jpg t... | render out.mp4"""
import sys, subprocess, random
from multiprocessing import Pool
import cast3 as C
from cast3 import *
from gentle import surf, img, blur, vg, rr, dust, cam, F, vignette, VW, VH
from PIL import Image, ImageDraw, ImageFont
TOP1, TOP2, HJ = h("7C9CCB"), h("D98F9A"), h("F3E6D6"); ONE = h("F6C85F"); BHAIR = h("6B4630"); C.HIJ = HJ; C.DRS = TOP1
Tl = [0.1, 4.141, 7.816, 11.183, 16.367, 19.282, 23.719, 28.661, 32.321, 38.301, 43.71, 47.355, 49.372, 53.841]; D = 57.67
# ---------- rooms ----------
def clock(cr, x, y, r, mins):
    ell(cr, x, y, r, r); paint(cr, h("FFF8EA"), lw=r * .10, ink=.35)
    for i in range(12): a = i * math.pi / 6; stroke(cr, [(x + r * .80 * math.sin(a), y - r * .80 * math.cos(a)), (x + r * .68 * math.sin(a), y - r * .68 * math.cos(a))], h("6B5A50"), r * (.06 if i % 3 == 0 else .03))
    hh = (8 + mins / 60) * math.pi / 6; mm = mins * math.pi / 30
    stroke(cr, [(x, y), (x + r * .42 * math.sin(hh), y - r * .42 * math.cos(hh))], h("3A2E2A"), r * .08); stroke(cr, [(x, y), (x + r * .64 * math.sin(mm), y - r * .64 * math.cos(mm))], h("3A2E2A"), r * .055); ell(cr, x, y, r * .06, r * .06); cr.set_source_rgb(*h("D9614C")); cr.fill()
def living(cr, t, floor=1420, dx=0, mins=24, door=False):
    """bright morning room"""
    vg(cr, -100, floor, "F6DDBB", "F1CFA6"); vg(cr, floor, 2200, "C48F62", "9A6642")
    for i in range(-8, 9): cr.move_to(540 + i * 120 + dx, floor); cr.line_to(540 + i * 320 + dx, 2200); cr.set_source_rgba(.4, .2, .1, .18); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-400, floor - 30, 1900, 34); cr.set_source_rgb(*h("FFF6E8")); cr.fill(); x = 80 + dx
    rr(cr, x - 20, 430, 420, 520, 16); cr.set_source_rgb(*h("FFFAF0")); cr.fill(); cr.save(); cr.rectangle(x, 450, 380, 480); cr.clip(); vg(cr, 440, 940, "8FD0F2", "FDEFC9"); glow(cr, x + 110, 590, 260, h("FFF3B8"), .95); ell(cr, x + 110, 590, 54, 54); cr.set_source_rgb(*h("FFF6C9")); cr.fill()
    for i in range(3): cx = (x + i * 190 + t * 9) % 620 + x - 160; [(ell(cr, cx + q * 34, 690 + i * 46 - abs(q) * -8, 34, 22), cr.set_source_rgba(1, 1, 1, .8), cr.fill()) for q in (-1, 0, 1)]
    for i in range(5): ell(cr, x + i * 100, 944, 84, 70 + 12 * math.sin(i * 2 + t * .6)); cr.set_source_rgb(*h("7DB57A")); cr.fill()
    cr.restore(); cr.set_source_rgb(*h("FFFAF0")); cr.rectangle(x + 182, 445, 14, 490); cr.rectangle(x, 680, 380, 14); cr.fill()
    if door:
        rr(cr, 620 + dx, 440, 420, floor - 440, 14); cr.set_source_rgb(*h("FFF6E8")); cr.fill(); cr.rectangle(650 + dx, 470, 360, floor - 470); cr.save(); cr.clip(); vg(cr, 470, floor, "A9DCF5", "FFF1CF"); glow(cr, 830 + dx, 700, 460, h("FFF6C9"), .9); [(ell(cr, 660 + dx + i * 120, floor - 20, 110, 130), cr.set_source_rgb(*h("8CC187")), cr.fill()) for i in range(4)]; cr.restore()
    else: clock(cr, 830 + dx, 620, 104, mins)
    rr(cr, 560 + dx, 1010, 620, 330, 60); paint(cr, h("8FB8A8"), lw=0); rr(cr, 540 + dx, 1180, 660, 240, 50); paint(cr, h("A5CBBB"), lw=0); rr(cr, 640 + dx, 1070, 170, 150, 34); paint(cr, h("F2A879"), lw=0)
    rr(cr, 16 + dx, 1250, 130, 170, 20); paint(cr, h("D98258"), lw=0)
    for i in range(7): a = -1.2 + i * .4 + .03 * math.sin(t * 1.3 + i); path(cr, [(80 + dx, 1260), (80 + dx + 120 * math.sin(a) - 22, 1260 - 170 * math.cos(a * .7)), (80 + dx + 190 * math.sin(a), 1260 - 270 * math.cos(a * .7)), (80 + dx + 120 * math.sin(a) + 26, 1260 - 150 * math.cos(a * .7))]); paint(cr, h("5F9E6E"), lw=0)
def old_room(cr, t, light=0.):
    """plain clay room: wall, one small window, warm light. nobody, ever."""
    vg(cr, -100, 1360, "C79A6C", "DDB387"); vg(cr, 1360, 2200, "B07F52", "7A5233")
    for i in range(34): random.seed(i); ell(cr, random.random() * 1200 - 60, random.random() * 1300, 60 + 90 * random.random(), 10 + 14 * random.random()); cr.set_source_rgba(.55, .36, .2, .07); cr.fill()
    x = 610; cr.new_path(); cr.move_to(x - 24, 1010); cr.line_to(x - 24, 700); cr.arc(x + 130, 700, 154, math.pi, 2 * math.pi); cr.line_to(x + 284, 1010); cr.close_path(); cr.set_source_rgb(*h("9A6C45")); cr.fill()
    cr.new_path(); cr.move_to(x, 990); cr.line_to(x, 700); cr.arc(x + 130, 700, 130, math.pi, 2 * math.pi); cr.line_to(x + 260, 990); cr.close_path(); cr.save(); cr.clip(); vg(cr, 540, 1000, "9AD3F0", "FFF0CC"); glow(cr, x + 130, 760, 240, h("FFF6C9"), .8)
    cr.save(); cr.translate(x + 200, 1000); cr.rotate(.02 * math.sin(t)); stroke(cr, [(0, 0), (-6, -120), (4, -220)], h("7A5A3A"), 20); [stroke(cr, [(4, -220), (4 + 74 * math.sin(a), -262 + 34 * abs(a)), (4 + 120 * math.sin(a), -214 + 62 * abs(a))], h("5F8F55"), 13) for a in (-1.5, -.9, -.3, .3, .9, 1.5)]; cr.restore(); cr.restore()
    path(cr, [(x, 1000), (x + 260, 1000), (330, 2100), (-420, 2100)], ten=.02); cr.set_source_rgba(1, .93, .70, .16 + .10 * light); cr.fill()
    rr(cr, -60, 1330, 1200, 70, 10); paint(cr, h("8A5C38"), lw=4); rr(cr, -60, 1396, 1200, 30, 4); cr.set_source_rgb(*h("5E3C24")); cr.fill()
def jug(cr, x, y, s, rot=0.):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s); cl_ = h("C66F45"); path(cr, [(70, -190), (160, -170), (150, -30), (76, 20)], False); cr.set_source_rgb(*sh(cl_, .45)); cr.set_line_width(40); cr.stroke(); path(cr, [(70, -190), (160, -170), (150, -30), (76, 20)], False); cr.set_source_rgb(*sh(cl_, .9)); cr.set_line_width(31); cr.stroke()
    path(cr, [(-52, -250), (52, -250), (46, -190), (112, -90), (124, 20), (84, 130), (0, 150), (-84, 130), (-124, 20), (-112, -90), (-46, -190)]); paint(cr, cl_, lw=4, hi=1.15, lo=.66); ell(cr, 0, -250, 56, 15); cr.set_source_rgb(*sh(cl_, .42)); cr.fill()
    for yy in (-70, -44): stroke(cr, [(-108, yy), (0, yy + 20), (108, yy)], h("F3DDB8"), 7, .8)
    cr.restore()
def basin(cr, x, y, s, level, t, rip=0.):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cl_ = h("B9875A"); ell(cr, 0, 0, 190, 46); cr.set_source_rgb(*sh(cl_, .55)); cr.fill()
    if level > 0:
        ell(cr, 0, 14 - 8 * level, 150 + 28 * level, 30 + 8 * level); g = cairo.LinearGradient(-170, 0, 170, 0); g.add_color_stop_rgb(0, *h("5FB4D9")); g.add_color_stop_rgb(.6, *h("BFE8F5")); g.add_color_stop_rgb(1, *h("6FBEDF")); cr.set_source(g); cr.fill()
        for k in range(3): u = (t * .9 + k / 3) % 1; ell(cr, 0, 14 - 8 * level, 150 * u, 30 * u); cr.set_source_rgba(1, 1, 1, .7 * (1 - u) * rip); cr.set_line_width(4); cr.stroke()
    path(cr, [(-192, 0), (-150, 100), (-70, 150), (70, 150), (150, 100), (192, 0), (120, 34), (0, 46), (-120, 34)]); paint(cr, cl_, lw=4, lo=.62); cr.restore()
# ---------- mum + baby ----------
def stain(cr, P, k):
    if k <= 0: return
    cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P); path(cr, [(lerp(cx, p[0], k), lerp(cy, p[1], k)) for p in P]); cr.set_source_rgba(.10, .16, .30, .34); cr.fill_preserve(); cr.set_source_rgba(.05, .1, .25, .25); cr.set_line_width(4); cr.stroke()
KNIT, KDK = h("7FCBB8"), h("FFF6E4")     # mint wool with cream cuffs
def chubby(cr, x, y, s, ang, flip=1, open_=1.):
    """knitted mitten: one rounded hand part, a clear thumb, a ribbed cream cuff. ang = direction the fingers point"""
    cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(s * 1.08, s * 1.08 * flip)
    path(cr, [(-14, -13), (-4, -32), (10, -43), (23, -39), (23, -27), (12, -15), (2, -6)]); paint(cr, KNIT, lw=3.2, lo=.86)
    path(cr, [(-18, -18), (6, -23), (34, -20), (49, -6), (48, 10), (33, 22), (6, 24), (-18, 18)]); paint(cr, KNIT, lw=3.2, lo=.82)
    path(cr, [(-10, -12), (2, -20), (12, -17), (6, -6), (-8, -2)]); cr.set_source_rgb(*sh(KNIT, 1.02)); cr.fill()      # thumb joins the hand softly
    cr.save(); cr.translate(24, 1); cr.rotate(1.571); path(cr, [(0, 10), (-11, -1), (-8, -9), (0, -5), (8, -9), (11, -1)], ten=.45); cr.set_source_rgb(*KDK); cr.fill(); cr.restore()
    rr(cr, -33, -22, 19, 45, 8); paint(cr, KDK, lw=3.2, lo=.86); [stroke(cr, [(-31, yy), (-16, yy)], sh(KDK, .78), 2.6, .8) for yy in (-12, -3, 6, 15)]; cr.restore()
def foot(cr, x, y, s, q):
    """knitted sock: cuff, rounded heel, foot pointing outwards, cream toe"""
    cr.save(); cr.translate(x, y); cr.rotate(q * .10); cr.scale(s * q * 1.08, s * 1.08); body = [(-21, -16), (17, -16), (20, 0), (42, 8), (51, 20), (44, 33), (10, 36), (-16, 32), (-25, 14)]
    path(cr, body); paint(cr, KNIT, lw=3.2, lo=.82); cr.save(); path(cr, body); cr.clip(); ell(cr, 50, 20, 20, 24); cr.set_source_rgb(*KDK); cr.fill(); ell(cr, -22, 24, 15, 15); cr.fill(); cr.restore(); path(cr, body); cr.set_source_rgba(*sh(KNIT, .42), .9); cr.set_line_width(3.2); cr.stroke()
    rr(cr, -25, -29, 46, 18, 8); paint(cr, KDK, lw=3.2, lo=.88); [stroke(cr, [(xx, -26), (xx, -14)], sh(KDK, .78), 2.6, .8) for xx in (-14, -4, 6)]; cr.restore()
def baby(cr, x, y, s, t, kick=.4, lean=0., arms=None, legs=True, spread=0., tilt=0., hs=.92, leak=0., **f):
    """x,y = head centre; round baby in a yellow onesie, always lively"""
    cr.save(); cr.translate(x, y); cr.scale(s, s); kc = [math.sin(t * 7.5) * kick, math.sin(t * 7.5 + 2.2) * kick]
    if legs:             # short chubby legs, tall socks
        for i, q in enumerate((-1, 1)):
            a = (q * 48 + lean, 276); f_ = (q * (78 + 24 * spread) + lean + kc[i] * 20, 372 - abs(kc[i]) * 46); limb(cr, a, (q * (76 + 14 * spread) + lean, 322 - kc[i] * 20), f_, (80, 70, 50), CSK, 3.2); foot(cr, f_[0] + q * 4, f_[1] + 22, 1.0, q)
    # white nappy: waistband, two tabs, gathered leg edges; it sags a little when it leaks
    W_N = h("FDFBF6"); sg = 9 * leak; nap = [(-92 + lean * .5, 226), (0 + lean, 220), (92 + lean * .5, 226), (90 + lean, 262), (60 + lean, 290 + sg * .4), (34 + lean, 320 + sg), (0 + lean, 327 + sg), (-34 + lean, 320 + sg), (-60 + lean, 290 + sg * .4), (-90 + lean, 262)]
    path(cr, nap); paint(cr, W_N, lw=3.4, hi=1.0, lo=.88, ink=.50)
    if leak > 0: cr.save(); path(cr, nap); cr.clip(); path(cr, [(lean - 40 * leak, 336 + sg), (lean - 46 * leak, 300), (lean - 18 * leak, 330 - 60 * leak), (lean + 22 * leak, 330 - 56 * leak), (lean + 46 * leak, 302), (lean + 40 * leak, 336 + sg)]); cr.set_source_rgba(.62, .70, .80, .30); cr.fill(); cr.restore()
    for q in (-1, 1): stroke(cr, [(q * 84 + lean, 268), (q * 60 + lean, 286 + sg * .4), (q * 40 + lean, 312 + sg)], sh(W_N, .74), 3.2, .9); [stroke(cr, [(q * (76 - j * 13) + lean, 272 + j * 11 + sg * .4), (q * (68 - j * 13) + lean, 266 + j * 11 + sg * .4)], sh(W_N, .74), 2.6, .8) for j in range(3)]
    for q in (-1, 1): rr(cr, q * 58 - 17 + lean, 240, 34, 19, 8); paint(cr, KNIT, lw=2.8)
    # yellow T-shirt on top
    path(cr, [(-40, 82), (-84, 116), (-97, 190), (-92 + lean * .5, 232), (-40 + lean * .5, 244), (40 + lean * .5, 244), (92 + lean * .5, 232), (97, 190), (84, 116), (40, 82)]); paint(cr, ONE, lw=3.2, lo=.82); stroke(cr, [(-38, 100), (0, 116), (38, 100)], sh(ONE, .74), 6); stroke(cr, [(-86 + lean * .5, 222), (0 + lean * .5, 234), (86 + lean * .5, 222)], sh(ONE, .76), 3.4, .8)
    path(cr, [(0 + 22 * math.sin(i * math.pi / 5) * (1 if i % 2 == 0 else .48) * 1.5, 176 - 22 * math.cos(i * math.pi / 5) * (1 if i % 2 == 0 else .48) * 1.5) for i in range(10)], ten=.12); cr.set_source_rgb(1, .98, .9); cr.fill()
    cr.restore(); old = C.HAIR; C.HAIR = BHAIR; kid_head(cr, x, y, s * hs, tilt=tilt, es=1.18, **f); C.HAIR = old
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for q, (hx, hy) in zip((-1, 1), arms or ((-118, 250), (118, 250))): ex_ = lerp(34, 14, cl((abs(hx) - 58) / 60)); limb(cr, (q * 78, 138), drop((q * 78, 138), (hx, hy), .5, q * ex_, 12), (hx, hy), (66, 56, 42), sh(ONE, 1.02), 3.2); el = drop((q * 78, 138), (hx, hy), .5, q * ex_, 12); ang = math.atan2(hy - el[1], hx - el[0]); up = hy < 120; chubby(cr, hx + 12 * math.cos(ang), hy + 12 * math.sin(ang), 1.0, (ang * .35 + (-1.571) * .65) if up and q > 0 else (ang * .35 + (-1.571 if ang < 0 else -1.571 + 0) * .65 if up else ang), -1 if q > 0 or not up else 1, 1. if up else .75)
    cr.restore()
def holding(cr, t, x, y, sc, mum, kid, c=1., sq=0., wet=0., bag=False, kx=250, ky=330, ks=1.0, pat=0., kick=.4, tilt=.10, ktilt=-.12, karms=None, br=None, lag=0., arm_y=0., leak=None):
    """mum carries the baby on her chest; c = how close he is (0 at arm's length .. 1 cheek to cheek)"""
    br = .5 + .5 * math.sin(t * 2) if br is None else br; mum_body(cr, x, y, sc, br)
    if bag: stroke(cr, [(x - 150 * sc, y + 230 * sc), (x - 120 * sc, y + 420 * sc), (x - 150 * sc, y + 720 * sc)], sh(h("8A5A3C"), .6), 34); stroke(cr, [(x - 150 * sc, y + 230 * sc), (x - 120 * sc, y + 420 * sc), (x - 150 * sc, y + 720 * sc)], h("8A5A3C"), 26)
    P = lambda L: [(x + a * sc, y + b * sc) for a, b in L]
    sd_ = ky - 330 if arm_y else 0; stain(cr, P([(a_, b_ + sd_) for a_, b_ in ((150, 560), (226, 610), (232, 740), (204, 860), (120, 880), (66, 800), (78, 660))]), wet)      # her top, directly under his bottom
    mum_wrap(cr, x, y, sc, tilt, lag=lag, br=br); X, Y = x + kx * sc * lerp(1.35, 1, c), y + ky * sc * lerp(.96, 1, c) + 8 * sq
    far = (x + 170 * sc, y + 300 * sc); mum_head(cr, x + 20 * c, y + 8 * c, sc, tilt, **mum)
    cr.save(); cr.translate(X, Y + 300 * sc); cr.scale(1 + .05 * sq, 1 - .04 * sq); cr.translate(-X, -Y - 300 * sc); baby(cr, X, Y, ks * sc, t, kick, tilt=ktilt, leak=wet if leak is None else leak, arms=karms or ((-128, 168), (58, 186)), **kid); cr.restore()
    hx, hy = X + 92 * sc + pat * .6, Y + (250 + arm_y) * sc - pat; limb(cr, (x - 196 * sc, y + 400 * sc), (x - 70 * sc, y + (655 + arm_y + (sd_ * .8 if arm_y else 0)) * sc), (hx - 34 * sc, hy + 14 * sc), (116 * sc, 104 * sc, 68 * sc), sh(C.DRS, 1.06), 4.5)
    (stain(cr, P([(150, 600), (230, 575), (290, 572), (286, 622), (220, 650), (150, 668)]), wet * .9) if not arm_y else None); hand(cr, hx - 8 * sc, hy + 4 * sc, 1.02 * sc, -.25, MSK, 1, .25)
def back(fn, r): s, cr = surf(); fn(cr); return blur(img(s), r)
def comp(bg, s): return Image.alpha_composite(bg, img(s))
JOY = dict(brow=(4, 5), smile=.95, low=.32, blush=.5)
# ---------- shots (u = seconds into the shot, k = 0..1) ----------
def s1(t, u, k):     # one last cuddle before work
    bg = back(lambda cr: (cam(cr, 1.08 + .05 * k, 540, 900, dx=20 - 30 * k), living(cr, t, 1480)), 10); s, cr = surf(); cam(cr, 1 + .06 * k, 540, 1000)
    q = math.sin(t * 2.6); look = seg(u, 1.35, 1.6) * (1 - seg(u, 2.45, 2.7)); c = .25 + .75 * spring(u - 2.65, 1.1, 5)
    holding(cr, t, 420, 900 + 4 * q, 1.45, dict(turn=lerp(.55, .85, look), pitch=-.1 * look, brow=(lerp(4, 10, look), 4), lid=max(.1, blink(u, [1.35, 2.6]), seg(u, 2.95, 3.2)), low=.2, look=(lerp(.6, .9, look), lerp(.5, -.9, look)), smile=lerp(.8, .25, look)), dict(turn=-.5, look=(-.6, -.3), lid=max(.04, blink(u, [.7, 2.2])), bounce=q * .6, mo=.28 * max(0, math.sin(u * 5)) * (u > 2.7), **JOY), c=cl(c, 0, 1.06), sq=math.exp(-((u - 3.0) / .14) ** 2), bag=False, kick=.5, tilt=.05 + .08 * seg(u, 2.7, 3.1), karms=((-130, 168 + 10 * q), (58, 184)), lag=q * .3); dust(cr, t, 20, .45); return comp(bg, s)
def s2(t, u, k):     # warm ... the smile freezes
    sh_ = seg(u, 1.30, 1.50); bg = back(lambda cr: (cam(cr, 1.3 + .1 * k, 560, 820), living(cr, t, 1480)), 15); s, cr = surf(); cam(cr, 1.0 + .10 * sh_ + .05 * k, 560, 900, dx=-10); dn = seg(u, 1.75, 2.0); j = 12 * spring(u - 1.32, 3.2, 7) * (u > 1.32) - 12 * sh_
    holding(cr, t, 430, 880 + j, 1.72, dict(turn=lerp(.45, .65, dn), pitch=.75 * dn, brow=(lerp(3, 14, sh_), lerp(3, 12, sh_)), lid=max((1 - sh_) * .92, blink(u, [1.62]) * .9), low=.28 * (1 - sh_), look=(lerp(0, .6, dn), lerp(0, .95, dn)), smile=lerp(.8, -.25, sh_), mo=.10 * sh_, mw=lerp(1, .7, sh_)), dict(turn=-.35, look=(-.2, -.2), lid=.05, bounce=math.sin(u * 8) * .5, mo=.35 * seg(u, 1.7, 1.9), **JOY), wet=0, kick=.3 + .6 * sh_, tilt=.10 - .10 * sh_)
    return comp(bg, s)
def s2b(t, u, k):    # the nappy leaked: look at his bottom, not his hands
    bg = back(lambda cr: (cam(cr, 1.5 + .05 * k, 560, 1100), living(cr, t, 1400)), 16); s, cr = surf(); cam(cr, 1.0 + .07 * k, 700, 1250); w = seg(u, .05, .9); x, y, sc = 330, -190, 1.62; X, Y = x + 250 * sc, y + 560 * sc; bot = Y + 318 * sc
    holding(cr, t, x, y, sc, dict(turn=.6, pitch=.9, brow=(14, 10), look=(.6, .95), smile=-.3), dict(turn=-.3, look=(-.2, -.2), lid=.04 + blink(u, [.7]), bounce=math.sin(u * 8) * .5, mo=.35, **JOY), wet=w, kick=.45, tilt=.0, arm_y=-82, ky=560, karms=((-140, 60 + 14 * math.sin(t * 9)), (140, 50 - 14 * math.sin(t * 9))))
    return comp(bg, s)
def s3(t, u, k):     # arm's length!
    bg = back(lambda cr: (cam(cr, 1.12 + .08 * k, 540, 900), living(cr, t, 1560, -60)), 11); s, cr = surf(); sh_ = math.sin(t * 34) * 2.4; cam(cr, 1.02 + .05 * k, 560, 1000); o = spring(u, 1.6, 6)
    x, y, sc = 250 + sh_, 860, 1.16; no = math.sin(cl((u - 1.0) / 1.1) * math.pi * 4) * (1 if 1.0 < u < 2.1 else 0); mum_body(cr, x, y, sc, .8); stain(cr, [(x + a * sc, y + b * sc) for a, b in ((30, 560), (130, 570), (190, 660), (180, 820), (90, 880), (10, 760))], 1); bx, by = lerp(560, 770, o), 900 + 12 * math.sin(t * 5); limb(cr, (x + 150, y + 400), (560, 1175), (bx + 70, by + 214), (110, 92, 66), sh(C.DRS, .9), 4); mum_wrap(cr, x, y, sc, -.10, lag=-.8 + no * .5); mo = .55 * max(seg(u, .05, .2) * (1 - seg(u, .6, .8)), abs(math.sin((u - 1.05) * 7)) * (1.0 < u < 2.0), seg(u, 2.2, 2.35) * (1 - seg(u, 2.8, 3.1)))
    mum_head(cr, x - 10, y - 6, sc, -.13 + .06 * no, turn=.75 - .35 * no, brow=(17, 4), lid=.0 + blink(u, [.95, 2.1]), look=(.8, .5), smile=-.7, mo=mo, mw=1.1, es=None) if False else mum_head(cr, x - 10, y - 6, sc, -.13 + .06 * no, turn=.75 - .35 * no, brow=(17, 4), lid=blink(u, [.95, 2.1]), look=(.8, .5), smile=-.7, mo=mo, mw=1.1)
    bx, by = lerp(560, 770, o), 900 + 12 * math.sin(t * 5); far = (x + 120, y + 330)
    baby(cr, bx, by, 1.22, t, 1.0, spread=1, leak=1, tilt=.06 * math.sin(t * 6), turn=-.25, look=(-.5, -.1), lid=.04 + blink(u, [1.4]), mo=.55 + .25 * math.sin(t * 11), bounce=math.sin(t * 6), arms=((-150, 80 + 34 * math.sin(t * 11)), (150, 70 - 34 * math.sin(t * 11))), **JOY)
    hand(cr, bx + 132, by + 222, 1.12, math.pi - .08, MSK, -1, .55); limb(cr, (x - 130, y + 440), (330, 1440), (bx - 150, by + 262), (124, 104, 70), sh(C.DRS, 1.07), 4.4); hand(cr, bx - 132, by + 226, 1.18, -.12, MSK, 1, .55); return comp(bg, s)
def s4a(t, u, k):    # he's laughing
    bg = back(lambda cr: (cam(cr, 1.5, 600, 800), living(cr, t, 1560, -40)), 18); s, cr = surf(); cam(cr, 1.05 + .06 * k, 540, 950); b = math.sin(t * 13); baby(cr, 540, 960 + 14 * b, 2.15, t, .8, spread=.6, leak=1, tilt=.10 * math.sin(t * 5), turn=-.15, lid=2, mo=.62 + .2 * b, mw=1.3, bounce=b, arms=((-150, 110 + 24 * b), (150, 110 - 24 * b)), brow=(6, 8), smile=1, low=.4, blush=.7)
    for q in (-1, 1): limb(cr, (540 + q * 640, 2080), (540 + q * 470, 1730), (540 + q * 284, 1476), (250, 200, 132), sh(C.DRS, 1.04), 5.5); hand(cr, 540 + q * 240, 1436, 2.0, .05 - .28 if q < 0 else math.pi + .23, MSK, -q, .6)
    return comp(bg, s)      # seen through mum's eyes: her own sleeves come in from below
def s4b(t, u, k):    # soaked ... the shout is coming
    r = seg(u, 1.5, 3.4); dn = seg(u, .05, .3) * (1 - seg(u, 1.15, 1.45)); bg = back(lambda cr: (cam(cr, 1.25 + .1 * k, 500, 850), living(cr, t, 1500)), 14); s, cr = surf(); cam(cr, 1.0 + .24 * io(k), 450, 640); jx = math.sin(t * 40) * 3.2 * r
    holding(cr, t, 430 + jx, 770, 1.42, dict(turn=.45, pitch=.7 * dn - .05, brow=(lerp(12, -16, r), lerp(2, 5, r)), lid=max(.1 + .06 * r, blink(u, [1.2])), look=(lerp(.5, .55, r), lerp(.9, .1, 1 - dn)), smile=lerp(-.35, -.8, r), mw=lerp(.9, .75, r), flare=r, blush=.3 + .4 * r), dict(turn=-.45, look=(-.5, -.4), lid=.05 + blink(u, [2.2]), bounce=math.sin(t * 8) * .5 * (1 - r), mo=.3 * (1 - r) * abs(math.sin(u * 7)), brow=(lerp(4, 9, r), 5), smile=lerp(.95, .2, r), blush=.5), wet=1, kick=.6 * (1 - r), tilt=.04, br=.5 + .5 * r)
    im = comp(bg, s); return Image.alpha_composite(im, Image.new("RGBA", im.size, (196, 30, 14, int(88 * r))))
def s5(t, u, k):     # breath, memory
    inh = seg(u, .05, .75) * (1 - seg(u, 1.0, 2.0)); calm = seg(u, .75, 1.9); bg = back(lambda cr: (cam(cr, 1.42 + .05 * k, 500, 850), living(cr, t, 1500)), 17); s, cr = surf(); cam(cr, 1.2 + .06 * k, 450, 820)
    holding(cr, t, 430, 900 - 14 * inh, 1.5, dict(turn=lerp(.45, .25, calm), pitch=-.25 * calm, brow=(lerp(-16, 9, calm), lerp(5, 5, calm)), lid=max(seg(u, .15, .4) * (1 - seg(u, 1.45, 1.75)), .08), look=(lerp(.5, .55, calm), lerp(.1, -.8, calm)), smile=lerp(-.8, .25, calm), mo=.2 * seg(u, .85, 1.0) * (1 - seg(u, 1.4, 1.6)), mw=.8, flare=inh, blush=.6 - .3 * calm), dict(turn=-.45, look=(-.6, -.5), lid=.05 + blink(u, [1.1]), brow=(8, 5), smile=.3 + .4 * calm, blush=.5), wet=1, kick=.12, tilt=.04 + .05 * inh, br=inh * 1.2)
    im = comp(bg, s); im = Image.alpha_composite(im, Image.new("RGBA", im.size, (196, 30, 14, int(88 * (1 - calm))))); w = seg(u, 2.35, 2.9); return Image.alpha_composite(im, Image.new("RGBA", im.size, (255, 240, 205, int(230 * w))))
def village(cr, t, u):     # outside: mud-brick houses and palms in the morning. nobody
    vg(cr, -100, 1200, "8FCBEA", "FDE9C4"); glow(cr, 250, 640, 420, h("FFF4C4"), .9); ell(cr, 250, 640, 58, 58); cr.set_source_rgb(*h("FFF8D6")); cr.fill()
    for i in range(3): cx = 200 + i * 380 + u * 14; [(ell(cr, cx + q * 46, 520 + i * 60, 52, 26), cr.set_source_rgba(1, 1, 1, .75), cr.fill()) for q in (-1, 0, 1)]
    path(cr, [(-300, 1130), (100, 1040), (460, 1100), (820, 1010), (1400, 1120), (1400, 1300), (-300, 1300)]); cr.set_source_rgb(*h("D9B183")); cr.fill(); vg(cr, 1190, 2200, "E6C391", "B98A58")
    def palm_(x, y, s):
        cr.save(); cr.translate(x, y); cr.scale(s, s); a = .03 * math.sin(t * 1.2 + x); cr.rotate(a); stroke(cr, [(0, 0), (-10, -180), (8, -380)], h("7E5C3C"), 30); [stroke(cr, [(8, -380), (8 + 110 * math.sin(q), -440 + 60 * abs(q)), (8 + 190 * math.sin(q) + 8 * math.sin(t * 1.7 + q), -350 + 96 * abs(q))], h("5E9156" if j % 2 else "71A566"), 22) for j, q in enumerate((-1.6, -1.1, -.5, 0, .5, 1.1, 1.6))]; cr.restore()
    palm_(930, 1230, 1.0); palm_(120, 1230, .86)
    for x, w, hh, c in ((250, 300, 330, "C99B69"), (500, 360, 430, "D6AA78"), (820, 330, 300, "C2935F")):
        rr(cr, x, 1250 - hh, w, hh, 14); paint(cr, h(c), lw=4, lo=.80); [(cr.rectangle(x + 20 + i * (w - 60) / 4, 1250 - hh + 34, 16, 14), cr.set_source_rgba(.35, .2, .1, .7), cr.fill()) for i in range(5)]
    cr.new_path(); cr.move_to(612, 1250); cr.line_to(612, 1030); cr.arc(680, 1030, 68, math.pi, 2 * math.pi); cr.line_to(748, 1250); cr.close_path(); cr.set_source_rgb(*h("5A3A24")); cr.fill_preserve(); cr.set_source_rgb(*h("8C5E3A")); cr.set_line_width(12); cr.stroke()
    for x in (330, 930): rr(cr, x, 1030, 60, 70, 8); cr.set_source_rgb(*h("5A3A24")); cr.fill()
    cr.save(); cr.translate(470, 1262); cr.scale(.46, .46); jug(cr, 0, -150, 1.0); cr.restore()
    for i in range(5): x = (u * 70 + i * 60) % 1400 - 100; y = 640 - i * 18 + 10 * math.sin(u * 2 + i); w = 15 * math.sin(t * 11 + i); stroke(cr, [(x - 20, y - w), (x, y), (x + 20, y - w)], h("4A3A34"), 5)
def still(t, u, k):  # line 6: the place
    s, cr = surf(); cam(cr, 1.06 + .34 * io(k), 660, 1120, dx=-70 * io(k)); village(cr, t, u); dust(cr, t, 30, .5); im = img(s); w = 1 - seg(u, 0, .5); return Image.alpha_composite(im, Image.new("RGBA", im.size, (255, 240, 205, int(230 * w)))) if w > 0 else im
def water_top(cr, t, u):   # looking straight down into the bowl
    vg(cr, -100, 2100, "B98A5C", "8F6238"); ell(cr, 540, 1000, 560, 560); paint(cr, h("A97448"), lw=8); ell(cr, 540, 1000, 500, 500); cr.save(); cr.clip(); g = cairo.RadialGradient(440, 860, 40, 540, 1000, 520); g.add_color_stop_rgb(0, *h("E2F6FB")); g.add_color_stop_rgb(.5, *h("9AD6EA")); g.add_color_stop_rgb(1, *h("4E9FC2")); cr.set_source(g); cr.paint()
    for i in range(4): v = (u * .42 + i / 4) % 1; ell(cr, 540, 1000, 480 * v + 5, 480 * v + 5); cr.set_source_rgba(1, 1, 1, .75 * (1 - v)); cr.set_line_width(7); cr.stroke()
    cr.restore()
def still_old(t, u, k):  # lines 6-7: a window, a jug, light
    s, cr = surf(); cam(cr, 1.0 + .20 * k, 560, 1000, dx=-20 + 40 * k); old_room(cr, t, .5 + .5 * math.sin(t * .8)); soft(cr, 330, 1342, 230, 26, a=.45); jug(cr, 330, 1200, 1.0); soft(cr, 700, 1346, 240, 22, a=.4); basin(cr, 700, 1226, .80, 0, t); birds(cr, t, u * 1.1); fronds(cr, t); dust(cr, t, 46, .75); im = img(s); w = 1 - seg(u, 0, .5); return Image.alpha_composite(im, Image.new("RGBA", im.size, (255, 240, 205, int(230 * w)))) if w > 0 else im
def fronds(cr, t, a=.16):     # palm shadow swaying across the wall
    cr.save(); cr.translate(60, 640); cr.rotate(.35 + .05 * math.sin(t * 1.3)); [stroke(cr, [(0, 0), (190 * math.cos(q), 190 * math.sin(q) - 40), (380 * math.cos(q), 380 * math.sin(q) + 30)], h("5B3A20"), 30, a) for q in (-.9, -.45, 0, .45, .9)]; cr.restore()
def birds(cr, t, u):
    for i in range(3): x = 560 + u * 105 - i * 46; y = 650 - i * 22 + 8 * math.sin(u * 3 + i); w = 13 * math.sin(t * 13 + i); (stroke(cr, [(x - 17, y - w), (x, y), (x + 17, y - w)], h("4A3A34"), 5) if 618 < x < 862 else None)
def still2(t, u, k):     # closer: window light, then down to the jug
    s, cr = surf(); q = io(u / 4.6); cam(cr, 1.75 - .25 * q, lerp(760, 300, q), lerp(820, 1230, q), dx=lerp(-210, 190, q), dy=lerp(190, -110, q)); old_room(cr, t, .5 + .5 * math.sin(t * .8)); birds(cr, t, u); fronds(cr, t); soft(cr, 330, 1342, 230, 26, a=.45); jug(cr, 330, 1200, 1.0); soft(cr, 700, 1346, 240, 22, a=.4); basin(cr, 700, 1226, .80, 0, t)
    for i in range(5): v = (t * .16 + i * .21) % 1; ell(cr, 270 + i * 30, 1120 + 170 * v, 5, 8); cr.set_source_rgba(.86, .97, 1, .8 * math.sin(v * math.pi)); cr.fill()
    dust(cr, t, 46, .75); return img(s)
def pour(t, u, k):   # water, from above the frame's edge into the bowl: no hand, nobody
    s, cr = surf(); cam(cr, 1.30 + .08 * k, 600, 1180); old_room(cr, t, 1); p = seg(u, .85, 1.1) * (1 - seg(u, 3.35, 3.6)); lv = cl((u - 1.0) / 2.4); soft(cr, 620, 1350, 300, 26, a=.4); jug(cr, 620 - 20, 800, .92, lerp(0, -1.30, seg(u, .2, .95)) * (1 - 0)) if False else None
    basin(cr, 620, 1216, 1.0, lv, t, p)
    if p > 0:
        top, bot = 60, 1222 - 8 * lv; w = 17 * p; path(cr, [(620 - w + 3 * math.sin(t * 30 + i) + i * .0, top + (bot - top) * i / 8) for i in range(9)] + [(620 + w * .9 + 3 * math.sin(t * 27 + i * 2), top + (bot - top) * i / 8) for i in range(8, -1, -1)], ten=.4); g = cairo.LinearGradient(600, 0, 640, 0); g.add_color_stop_rgba(0, *h("6FC0E2"), .9); g.add_color_stop_rgba(.5, *h("E8FAFF"), .95); g.add_color_stop_rgba(1, *h("6FC0E2"), .9); cr.set_source(g); cr.fill()
        for i in range(12): v = (t * 2.2 + i / 12) % 1; a = -1.2 + 2.4 * ((i * 7) % 12) / 11; ell(cr, 620 + 110 * math.sin(a) * v, bot - 90 * v + 150 * v * v, 6 * (1 - v) + 2, 7 * (1 - v) + 2); cr.set_source_rgba(.85, .97, 1, .9 * p); cr.fill()
    dust(cr, t, 40, .7); return img(s)
def icons(t, u, k):
    s, cr = surf(); cam(cr, 1.16 - .14 * io(u / 2.6), 540, 1000); water_top(cr, t, u); im = img(s); bl = seg(u, 1.7, 2.1); im = im if bl <= 0 else Image.blend(im, blur(im, 13), bl); s, cr = surf()
    for i, (at, x) in enumerate(((2.15, 210), (3.5, 540), (4.75, 870))):
        a = spring(u - at, 1.8, 6)
        if a <= .01: continue
        cr.save(); cr.translate(x, 860 + 8 * math.sin(t * 2 + i)); cr.scale(a, a); ell(cr, 0, 0, 146, 146); cr.set_source_rgba(1, .97, .89, .96); cr.fill_preserve(); cr.set_source_rgb(*h("F0C96A")); cr.set_line_width(8); cr.stroke()
        if i == 0: cr.rotate(.35 + .10 * math.sin(t * 7)); stroke(cr, [(0, 20), (0, 92)], h("C98A50"), 18); ell(cr, 0, -22, 56, 52); paint(cr, h("F08E6C"), lw=4); ell(cr, 0, -22, 30, 28); cr.set_source_rgb(1, .95, .85); cr.fill(); ell(cr, 0, 98, 20, 16); paint(cr, h("F6C85F"), lw=3)
        elif i == 1: path(cr, [(-84, -34), (84, -34), (92, 48), (-92, 48)], ten=.12); paint(cr, h("EADBC3"), lw=4); [stroke(cr, [(-86, y), (86, y)], h("B99F7E"), 4) for y in (-8, 20)]; ell(cr, 34, 8, 34, 25); cr.set_source_rgba(.25, .5, .7, .5); cr.fill()
        else: path(cr, [(0, -86), (34, -24), (56, 24), (34, 66), (0, 78), (-34, 66), (-56, 24), (-34, -24)]); paint(cr, h("58B4DE"), lw=4, hi=1.3); stroke(cr, [(-28, 18), (-22, 44)], (1, 1, 1), 10, .8)
        cr.restore()
    return Image.alpha_composite(im, img(s))
def s9(t, u, k):     # I looked at my son again
    bg = back(lambda cr: (cam(cr, 1.2 + .06 * k, 560, 860, dx=-14 * k), living(cr, t, 1520)), 14); s, cr = surf(); cam(cr, 1.0 + .10 * k, 590, 960); soft_ = seg(u, .5, 1.6); boop = seg(u, 2.9, 3.3) * (1 - seg(u, 4.5, 4.9)); g = math.sin(u * 8) * .4 * (u > 3.0)
    holding(cr, t, 390, 880, 1.55, dict(turn=.72, pitch=.35, brow=(lerp(5, 8, soft_), 3), lid=max(.14, blink(u, [.45, 2.35]), 1.0 * seg(u, 3.3, 3.45) * (1 - seg(u, 3.7, 3.9))), low=.16 + .2 * soft_, look=(.75, .75), smile=lerp(.1, .9, soft_), mo=0), dict(turn=-.7, look=(-.8, -.55), lid=.03 + blink(u, [1.5, 4.2]), mo=.3 * boop, bounce=g, **JOY), wet=.9, kick=.35, tilt=.10, c=.8, karms=((lerp(-128, -176, boop), lerp(176, 10, boop) + 8 * math.sin(u * 9) * boop), (58, 186))); dust(cr, t, 24, .5); return comp(bg, s)
def s10a(t, u, k):   # I laughed
    b = math.sin(t * 12); bg = back(lambda cr: (cam(cr, 1.15, 540, 860), living(cr, t, 1500)), 12); s, cr = surf(); cam(cr, 1.04 + .05 * k, 540, 960); holding(cr, t, 400, 880 + 7 * b, 1.5, dict(turn=.5, pitch=-.25, brow=(8, 8), lid=1.0 * seg(u, .05, .2), low=.2, smile=1, mo=.42 + .16 * b, mw=1.15, blush=.6), dict(turn=-.3, lid=2, mo=.5 - .18 * b, bounce=b, **JOY), wet=.9, kick=.8, tilt=.02 + .03 * b, ktilt=-.05 + .05 * b); return comp(bg, s)
def s10b(t, u, k):   # some water
    s, cr = surf(); vg(cr, -100, 1500, "CFE6E4", "E9F3EE"); [(cr.rectangle(-60 + i * 170, -60 + j * 170, 158, 158), cr.set_source_rgba(1, 1, 1, .55), cr.fill()) for i in range(8) for j in range(9)]; bg = blur(img(s), 8); s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1100); rr(cr, -60, 1330, 1200, 900, 20); paint(cr, h("F4E4CC"), lw=4); rr(cr, 170, 1290, 740, 120, 56); paint(cr, h("FFFFFF"), lw=5, lo=.86); ell(cr, 540, 1318, 320, 34); cr.set_source_rgb(*h("8CCBE4")); cr.fill()
    path(cr, [(820, 1300), (826, 960), (740, 820), (600, 830), (556, 940)], False); cr.set_source_rgb(*h("7C8C98")); cr.set_line_width(62); cr.stroke(); path(cr, [(820, 1300), (826, 960), (740, 820), (600, 830), (556, 940)], False); cr.set_source_rgb(*h("C9D6DE")); cr.set_line_width(48); cr.stroke()
    w = 20; path(cr, [(556 - w + 2 * math.sin(t * 30 + i), 960 + 44 * i) for i in range(9)] + [(556 + w + 2 * math.sin(t * 26 + i), 960 + 44 * i) for i in range(8, -1, -1)]); cr.set_source_rgba(.72, .91, .98, .92); cr.fill()
    m = math.sin(u * 9) * 16; path(cr, [(330 + m, 1110), (470, 1080 + m * .4), (640 + m, 1110), (660, 1230), (520 + m, 1290), (350, 1250)]); paint(cr, h("F6C85F"), lw=4); stain(cr, [(430 + m, 1130), (560, 1120), (600 + m, 1190), (520, 1250), (420, 1220)], 1); limb(cr, (-60, 1720), (90, 1430), (310 + m, 1210), (210, 180, 120), TOP1, 5); hand(cr, 350 + m, 1190, 1.8, -.25, MSK, 1, .5); limb(cr, (1140, 1720), (960, 1450), (720 - m, 1220), (210, 180, 120), TOP1, 5); hand(cr, 682 - m, 1196, 1.8, math.pi + .25, MSK, -1, .5); return comp(bg, s)
def s10c(t, u, k):   # a clean top
    C.DRS = TOP2; bg = back(lambda cr: (cam(cr, 1.2, 540, 860), living(cr, t, 1500, 40, 33)), 12); s, cr = surf(); p = spring(u, 1.8, 6); cam(cr, .98 + .05 * p, 540, 1000); q = seg(u, .1, .5); x, y, sc = 540, 900, 1.6; mum_body(cr, x, y, sc, .5 + .5 * p); mum_wrap(cr, x, y, sc, .03, lag=1 - p); mum_head(cr, x, y, sc, -.04 + .07 * p, turn=-.1, pitch=.1, brow=(6, 6), lid=max(.06, blink(u, [.55])), low=.25, look=(0, .05), smile=1)
    for q_ in (-1, 1): limb(cr, (x + q_ * 300, y + 520), (x + q_ * 380, y + 780), (x + q_ * 150, y + lerp(820, 640, q)), (190, 160, 108), sh(TOP2, 1.05), 5); hand(cr, x + q_ * 110, y + lerp(800, 622, q), 1.6, 0 if q_ < 0 else math.pi, MSK, -q_, .4)
    C.DRS = TOP1; return comp(bg, s)
def s11(t, u, k):    # that cuddle again
    C.DRS = TOP2; bg = back(lambda cr: (cam(cr, 1.3 - .06 * k, 540, 860), living(cr, t, 1520, 0, 33)), 16); s, cr = surf(); r = .022 * math.sin(u * 2.6); cr.translate(540, 1900); cr.rotate(r); cr.translate(-540, -1900); cam(cr, 1.10 - .05 * k, 540, 1000); c = spring(u, 1.2, 5.5); holding(cr, t, 410, 880, 1.58, dict(turn=.7, pitch=.45, brow=(8, 3), lid=seg(u, .2, .42), smile=.85), dict(turn=-.6, lid=seg(u, .3, .55), **{**JOY, "low": 0}), c=cl(c, 0, 1.05), sq=math.exp(-((u - .42) / .13) ** 2), kx=225, ky=305, kick=.1, tilt=.06 + .13 * c, pat=14 * max(0, math.sin(u * 5.2)) * seg(u, .8, 1.1)); s2, c2 = surf(); glow(c2, 240, 560, 1100, h("FFF0C0"), .45); im = comp(bg, s); C.DRS = TOP1; return Image.alpha_composite(im, img(s2))
def s12(t, u, k):    # at the door; he waves to you
    C.DRS = TOP2; bg = back(lambda cr: (cam(cr, 1.04 + .05 * k, 700, 900, dx=10 - 20 * k), living(cr, t, 1520, 0, 35, True)), 7); s, cr = surf(); cam(cr, 1.0 + .07 * k, 520, 1000); toV = seg(u, 4.2, 4.75); kiss = seg(u, 2.5, 2.9) * (1 - seg(u, 3.6, 4.0)); wv = seg(u, 4.55, 4.9); q = math.sin(t * 2.2); b = math.sin(t * 11) * wv
    holding(cr, t, 345, 890 + 4 * q, 1.42, dict(turn=lerp(.72, .12, toV), pitch=.35 * (1 - toV) + .25 * kiss, brow=(7, 4), lid=max(.12, blink(u, [.9, 4.3, 6.4]), kiss), low=.26, look=(lerp(.7, 0, toV), lerp(.6, 0, toV)), smile=lerp(.65, .95, toV) - .4 * kiss, mw=lerp(1, .7, kiss)), dict(turn=lerp(-.6, .0, toV), look=(lerp(-.6, 0, toV), lerp(-.4, 0, toV)), lid=max(.04, blink(u, [1.7, 3.4, 5.4])), mo=.34 * wv * (.7 + .3 * b), bounce=q * .4 + b * .5, **JOY), c=.8 + .25 * kiss, bag=False, kick=.35, tilt=.08 + .06 * kiss - .05 * toV, ktilt=-.08 + .05 * toV, karms=((-126, 172), (lerp(58, 150, wv), lerp(186, 22, wv) + 18 * b))); dust(cr, t, 26, .5); C.DRS = TOP1; return comp(bg, s)
L9 = Tl[8]
SH = [(0, s1), (Tl[1] - .03, s2), (6.46, s2b), (Tl[2] - .03, s3), (Tl[3] - .03, s4a), (12.56, s4b), (Tl[4] - .03, s5), (Tl[5] - .10, still), (Tl[6] - .05, still2), (Tl[7] - .06, pour), (Tl[8] - .05, icons), (Tl[9] - .10, s9), (Tl[10] - .03, s10a), (44.80, s10b), (46.10, s10c), (Tl[11] - .02, s11), (Tl[12] - .05, s12), (99, None)]
CAP = [(0.0, "Clean top.", [.1, .46]), (1.40, "Late for work.", [1.46, 1.68, 1.9]), (2.75, "One last cuddle.", [2.8, 3.08, 3.44]), (4.17, "And then… warm.", [4.2, 4.4, 5.7]), (6.48, "The nappy leaked.", [6.5, 6.74, 7.06]), (7.80, "Oh no.", [7.84, 8.1]), (8.80, "No, no, no…", [8.86, 9.2, 9.45]), (9.92, "Not now!", [9.96, 10.3]), (11.15, "He’s laughing.", [11.18, 11.48]), (12.56, "I’m soaked.", [12.6, 12.98]), (14.05, "And I can feel the shout coming.", [14.1, 14.28, 14.4, 14.52, 14.9, 15.2, 15.54]), (16.35, "Then…", [16.4]), (16.98, "I remembered something.", [17.2, 17.72, 18.16]), (19.22, "A child was once brought to the Prophet ﷺ", [19.24, 19.42, 19.74, 20.0, 20.34, 20.58, 20.78, 20.94, 21.6]), (23.65, "And the little one wet the Prophet’s clothes ﷺ", [23.68, 23.9, 24.04, 24.26, 24.58, 24.9, 25.18, 25.66, 26.6]), (28.65, "He asked for water.", [28.7, 28.82, 29.14, 29.46]), (30.22, "And he poured it over the spot.", [30.3, 30.52, 30.7, 30.96, 31.2, 31.44, 31.62]), (32.34, "That’s what the hadith tells us.", [32.4, 32.68, 32.78, 32.94, 33.24, 33.54]), (34.42, "A little child.", [34.48, 34.62, 34.8]), (35.80, "Wet clothes.", [35.86, 36.08]), (37.08, "And some water.", [37.12, 37.3, 37.48]), (38.27, "So I looked at my son again.", [38.32, 38.64, 39.0, 39.14, 39.32, 39.52, 39.72]), (40.55, "He wasn’t being naughty.", [40.6, 40.8, 41.2, 41.42]), (42.30, "He’s just a baby.", [42.36, 42.62, 42.8, 42.96]), (43.70, "I laughed.", [43.74, 43.94]), (44.80, "I got some water.", [44.84, 45.06, 45.2, 45.4]), (46.10, "I changed my top.", [46.16, 46.34, 46.58, 46.84]), (47.34, "And I took that cuddle again.", [47.38, 47.5, 47.68, 47.88, 48.18, 48.48]), (49.36, "I was five minutes late.", [49.4, 49.54, 49.68, 50.04, 50.36]), (51.35, "But he won’t be this small for long.", [51.4, 51.68, 52.04, 52.32, 52.44, 52.66, 52.94, 53.14]), (53.80, "Send this to a tired parent who needs it.", [53.86, 54.12, 54.36, 54.6, 54.76, 55.18, 55.64, 55.92, 56.22]), (99, "", [])]
SAW = ImageFont.truetype("/home/claude/qes-media/lib/fonts/Amiri-Regular.ttf", 78)
def pill_(d, y, txt, size=34, a=255, c=(127, 224, 200), cx=540): f = F(size, "Poppins-SemiBold"); w = d.textlength(txt, font=f); d.rounded_rectangle((cx - w / 2 - 28, y - 32, cx + w / 2 + 28, y + 32), 30, fill=(13, 20, 43, int(225 * a / 255))); d.text((cx, y), txt, font=f, fill=c + (a,), anchor="mm")
def overlay(im, t):
    d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle((42, 92, 1038, 306), 34, fill=(13, 20, 43, 238), outline=(240, 201, 106, 255), width=4)
    for y, s, c, z in ((160, "NAPPY LEAK ALL OVER YOU?", (255, 255, 255), 60), (244, "REMEMBER THIS BEFORE YOU SHOUT", (240, 201, 106), 44)): d.text((540, y), s, font=F(z), fill=c, anchor="mm")
    i = max(j for j, x in enumerate(CAP) if x[0] <= t); a, tx, ts = CAP[i]; f = F(62); w = tx.split(" "); fo = lambda q: SAW if "ﷺ" in q else f; wd = lambda q: d.textlength(q, font=fo(q)); sp = d.textlength(" ", font=f); lines, cur, cw = [], [], 0
    for j, q in enumerate(w):
        if cur and cw + sp + wd(q) > 850: lines.append((cur, cw)); cur, cw = [], 0
        cw += wd(q) + (sp if cur else 0); cur.append(j)
    lines.append((cur, cw)); y = 392
    for L, W in lines:
        d.rounded_rectangle((540 - W / 2 - 34, y - 46, 540 + W / 2 + 34, y + 46), 26, fill=(13, 20, 43, 228)); x = 540 - W / 2
        for j in L: on = t >= ts[j] - .05; now = on and (j + 1 >= len(ts) or t < ts[j + 1] - .05); d.text((x, y - (6 if "ﷺ" in w[j] else 0)), w[j], font=fo(w[j]), fill=(250, 208, 110) if now else (255, 255, 255, 255 if on else 110), anchor="lm"); x += wd(w[j]) + sp
        y += 92
    if Tl[5] + .2 < t < Tl[9] - .1:
        a = int(255 * seg(t, Tl[5] + .2, Tl[5] + .6)); d.rounded_rectangle((230, 1462, 850, 1596), 28, fill=(13, 20, 43, int(a * .9)), outline=(240, 201, 106, a), width=3); d.text((540, 1506), "Sahih al-Bukhari 222", font=F(42), fill=(240, 201, 106, a), anchor="mm"); d.text((540, 1558), "Narrated by Aisha, radiyallahu anha", font=F(28, "Poppins-SemiBold"), fill=(255, 255, 255, a), anchor="mm")
    if Tl[9] + .1 < t < Tl[12]: pill_(d, 1480, "Our reflection", 32, int(255 * seg(t, Tl[9] + .1, Tl[9] + .5)), cx=214)
    d.text((540, 1810), "QURAN EXPLAINED SIMPLY", font=F(30), fill=(255, 236, 190, 190), anchor="mm", stroke_width=2, stroke_fill=(60, 30, 20, 120)); return im
def frame(t):
    i = max(j for j, x in enumerate(SH) if x[0] <= t + 1e-6); a, fn = SH[i]; b = min(SH[i + 1][0], D); u = t - a
    if fn is still and t > Tl[6]: pass
    im = fn(t, u, cl(u / (b - a))); im.putalpha(255); return overlay(Image.alpha_composite(im, vignette()), t).convert("RGB")
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = list(map(float, sys.argv[3:]))
        with Pool(2) as P: I = P.map(frame, ts)
        c = 8; r = (len(I) + c - 1) // c; o = Image.new("RGB", (324 * c, 576 * r)); [o.paste(i.resize((324, 576)), (324 * (j % c), 576 * (j // c))) for j, i in enumerate(I)]; o.save(sys.argv[2], quality=90)
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", "nappy_mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        with Pool(2) as P:
            for im in P.imap(frame, [i / 30 for i in range(int(D * 30))], chunksize=6): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()
