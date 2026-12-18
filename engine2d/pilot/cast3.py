"""Cinematic 2D cast (pilot): 3/4-view heads with real eyes, lids, brows and mouths, soft shading, two-bone arms, breathing and follow-through."""
import math, cairo
def h(c): c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
def lerp(a, b, k): return a + (b - a) * k
def cl(x, a=0., b=1.): return max(a, min(b, x))
def io(t): t = cl(t); return t * t * (3 - 2 * t)
def seg(t, a, b): return io((t - a) / (b - a))
def spring(t, f=2.2, d=5.0): return 0 if t <= 0 else 1 - math.exp(-d * t) * math.cos(2 * math.pi * f * t)      # overshoot, then settle
def sh(c, k): return tuple(cl(v * k) for v in c)
def mix(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))
def blink(t, ts, w=.10):
    return max([0] + [1 - abs(t - x) / w for x in ts if abs(t - x) < w])
def path(cr, P, closed=True, ten=.5):
    n = len(P); g = (lambda i: P[i % n]) if closed else (lambda i: P[max(0, min(n - 1, i))]); cr.new_path(); cr.move_to(*P[0])
    for i in range(n if closed else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); k = ten / 3 * 2 / 1.0 * .5
        cr.curve_to(b[0] + (c[0] - a[0]) * k, b[1] + (c[1] - a[1]) * k, c[0] - (d[0] - b[0]) * k, c[1] - (d[1] - b[1]) * k, c[0], c[1])
    if closed: cr.close_path()
def ell(cr, x, y, rx, ry, rot=0): cr.new_path(); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(max(rx, .01), max(ry, .01)); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
def paint(cr, c, box=None, lw=3.2, hi=1.07, lo=.80, a=1, ink=.42):
    """fill the current path with a light-from-upper-right gradient and a thin coloured line"""
    x0, y0, x1, y1 = box or cr.path_extents(); g = cairo.LinearGradient(x1, y0, x0 + (x1 - x0) * .15, y1)
    g.add_color_stop_rgba(0, *sh(c, hi), a); g.add_color_stop_rgba(.45, *c, a); g.add_color_stop_rgba(1, *sh(c, lo), a); cr.set_source(g); cr.fill_preserve()
    if lw: cr.set_source_rgba(*sh(c, ink), .9 * a); cr.set_line_width(lw); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    else: cr.new_path()
def stroke(cr, P, c, lw, a=1):
    path(cr, P, False); cr.set_source_rgba(*c, a); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
def glow(cr, x, y, r, c, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *c, a); g.add_color_stop_rgba(.5, *c, a * .35); g.add_color_stop_rgba(1, *c, 0); cr.set_source(g); cr.arc(x, y, r, 0, 7); cr.fill()
def soft(cr, x, y, rx, ry, c=(0, 0, 0), a=.3):
    cr.save(); cr.translate(x, y); cr.scale(1, ry / rx); glow(cr, 0, 0, rx, c, a); cr.restore()
def elbow(a, b, l1, l2, bend=1):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = max(1, min(l1 + l2 - 2, math.hypot(dx, dy))); k = (l1 * l1 - l2 * l2 + d * d) / (2 * d); hh = math.sqrt(max(0, l1 * l1 - k * k)); ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy)
    return (a[0] + ux * k - uy * hh * bend, a[1] + uy * k + ux * hh * bend)
def limb(cr, a, e, b, w, c, lw=3.2, open_=.16):
    """smooth tapered sleeve a-e-b, built from discs so it can never pinch; the shoulder end has no line, so it melts into the body"""
    N = 200; P = []
    for i in range(N + 1):
        u = i / N; q = 1 - u; ex = (1.6 * e[0] - .3 * (a[0] + b[0]), 1.6 * e[1] - .3 * (a[1] + b[1])); ww = (lerp(w[0], w[1], io(u * 2)) if u < .5 else lerp(w[1], w[2], io(u * 2 - 1))) / 2
        P.append((q * q * a[0] + 2 * q * u * ex[0] + u * u * b[0], q * q * a[1] + 2 * q * u * ex[1] + u * u * b[1], ww))
    cr.set_source_rgb(*sh(c, .46))
    for i, (x, y, r) in enumerate(P):
        if i > N * open_: cr.new_path(); cr.arc(x, y, r + lw * .55, 0, 7); cr.fill()
    xs = [p[0] for p in P]; ys = [p[1] for p in P]; r = max(w) / 2; g = cairo.LinearGradient(max(xs) + r, min(ys) - r, min(xs) - r, max(ys) + r); g.add_color_stop_rgb(0, *sh(c, 1.08)); g.add_color_stop_rgb(.5, *c); g.add_color_stop_rgb(1, *sh(c, .80)); cr.set_source(g)
    for x, y, r in P: cr.new_path(); cr.arc(x, y, r - lw * .45, 0, 7); cr.fill()
    i = int(N * .5); x, y, r = P[i]; n = P[i + 8]; dx, dy = n[0] - x, n[1] - y; d = math.hypot(dx, dy) or 1; stroke(cr, [(x - dy / d * r * .55, y + dx / d * r * .55), (x + dx / d * 8, y + dy / d * 8), (x + dy / d * r * .15, y - dx / d * r * .15)], sh(c, .70), lw * 1.2, .7)
    i = N - 10; x, y, r = P[i]; n = P[N]; dx, dy = n[0] - x, n[1] - y; d = math.hypot(dx, dy) or 1; stroke(cr, [(x - dy / d * r * .85, y + dx / d * r * .85), (x + dy / d * r * .85, y - dx / d * r * .85)], sh(c, .62), lw * 1.2, .8)
def drop(a, b, k=.5, dx=0, dy=110): return (lerp(a[0], b[0], k) + dx, lerp(a[1], b[1], k) + dy)
def hand(cr, x, y, s, rot, skin, flip=1, curl=.2):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s * flip)
    for i, (oy, ln) in enumerate(((-15, 40), (-5, 47), (6, 44), (16, 34))):
        e = (22 + ln * (1 - curl * .5), oy + curl * 16); 
        for w, c in ((17, sh(skin, .45)), (12.5, skin)): stroke(cr, [(12, oy), (22 + ln * .5, oy + curl * 2), e], c, w)
    path(cr, [(-22, -17), (10, -23), (27, -12), (27, 15), (8, 24), (-22, 17)]); paint(cr, skin, lw=3, lo=.9)
    for w, c in ((18, sh(skin, .45)), (13, skin)): stroke(cr, [(-2, -16), (14, -32), (32, -36)], c, w)
    cr.restore()
# ---------- face ----------
def eye(cr, x, y, rx, ry, look, lid, low, iris, skin, lash, q, wet=0):
    if lid > 1.5: stroke(cr, [(x - rx * 1.1, y + ry * .34), (x - rx * .6, y - ry * .20), (x, y - ry * .40), (x + rx * .6, y - ry * .20), (x + rx * 1.1, y + ry * .34)], sh(lash, .8), max(5, rx * .30)); return      # laughing eyes
    cr.save(); ell(cr, x, y, rx, ry if lid <= .93 else .01); cr.clip(); cr.set_source_rgb(1, .985, .965); cr.paint(); cr.set_source_rgba(.35, .25, .3, .22); cr.rectangle(x - rx, y - ry, 2 * rx, ry * .5); cr.fill()
    ix, iy = x + look[0] * rx * .34, y + look[1] * ry * .30 + 1; ir = ry * .66
    g = cairo.RadialGradient(ix, iy + ir * .4, 1, ix, iy, ir); g.add_color_stop_rgb(0, *sh(iris, 1.75)); g.add_color_stop_rgb(.65, *iris); g.add_color_stop_rgb(1, *sh(iris, .42)); ell(cr, ix, iy, ir * .88, ir); cr.set_source(g); cr.fill()
    ell(cr, ix, iy, ir * .42, ir * .48); cr.set_source_rgb(.07, .05, .05); cr.fill(); ell(cr, ix + ir * .34, iy - ir * .38, ir * .25, ir * .27); cr.set_source_rgb(1, 1, 1); cr.fill(); ell(cr, ix - ir * .34, iy + ir * .36, ir * .13, ir * .13); cr.fill()
    if wet: ell(cr, x, y + ry * .86, rx * .85, ry * .28); cr.set_source_rgba(.75, .9, 1, .75 * wet); cr.fill()
    if lid > 0: cr.set_source_rgb(*skin); ell(cr, x, y - 2 * ry + 2 * ry * lid * 1.0 - ry * .15, rx * 1.7, ry * 1.12); cr.fill()
    if low > 0: cr.set_source_rgb(*skin); ell(cr, x, y + 2 * ry - 1.05 * ry * low, rx * 1.5, ry * 1.05); cr.fill()
    cr.restore()
    ly = lerp(y - ry, y + ry * .42, cl(lid)); sag = lerp(-ry * .34, ry * .34, cl((lid - .55) / .45)); e = rx * 1.06
    yy = lambda u: ly + (ry * .62 - 0) * (u * u) * (1 - cl(lid)) - sag * 0 + (sag if lid > .55 else 0) * (1 - u * u)
    P = [(x + e * u, yy(u)) for u in (-1, -.5, 0, .5, 1)]; stroke(cr, P, sh(lash, .8), max(4.2, rx * .24))
    if q: o = P[-1] if q > 0 else P[0]; stroke(cr, [o, (o[0] + q * rx * .34, o[1] - ry * .20)], sh(lash, .8), rx * .17); o2 = (x + q * e * .72, yy(.72)); stroke(cr, [o2, (o2[0] + q * rx * .25, o2[1] - ry * .28)], sh(lash, .8), rx * .13)
def face(cr, skin, turn=0., pitch=0., brow=(0, 0), lid=0., low=0., look=(0, 0), smile=.2, mo=0., mw=1., iris="5B3A22", lashes=True, es=1., tear=0., tt=0., wet=0., blush=.3, child=False, browc="3A2720", flare=0., wob=0.):
    """features only, head radius about 100. turn -1..1, pitch + = down. brow=(inner raise, outer raise). smile -1..1. mo = mouth open 0..1"""
    iris = h(iris); fx = turn * 30; fy = pitch * 16; gap = 43 if not child else 46; near = -1 if turn > 0 else 1
    for s_ in (-1, 1):
        far = (s_ != near) * abs(turn); x = fx + s_ * gap * (1 - .20 * abs(turn) * (s_ != near)); ew = (19 if not child else 21) * es * (1 - .26 * far); eh = (24 if not child else 26) * es; y = 2 + fy + (12 if child else 0)
        soft(cr, x + s_ * 10, y + 46, 30 * (1 - .3 * far), 22, h("E8685A"), blush)
        eye(cr, x, y, ew, eh, (look[0], look[1]), lid, low, iris, skin, h("2B1A16"), s_ if lashes else 0, wet)
        bi, bo = brow; yb = y - eh - 17; inn = (x - s_ * ew * .72, yb - bi); out = (x + s_ * ew * 1.28, yb + 5 - bo); md = ((inn[0] + out[0]) / 2, (inn[1] + out[1]) / 2 - 7)
        stroke(cr, [inn, md, out], h(browc), 8.5 if not child else 7.5)
        if bi < -6: stroke(cr, [(fx - s_ * -9, y - eh - 2), (fx + s_ * 7, y - eh + 12)], sh(skin, .7), 3.5, cl(-bi / 16 - .3))
        if tear > 0:
            for j in range(2):
                u = (tt * .9 + j * .5 + (.23 if s_ > 0 else 0)) % 1; ty = y + eh * .8 + u * 62; ell(cr, x + s_ * 7 + u * s_ * 5, ty, 6.5, 10); cr.set_source_rgba(.62, .85, 1, .9 * tear * min(1, 3 * (1 - u))); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, .6 * tear); cr.set_line_width(1.6); cr.stroke()
            stroke(cr, [(x + s_ * 5, y + eh * .8), (x + s_ * 11, y + eh * .8 + 56)], (.75, .9, 1), 7, .38 * tear)
    nx = fx * 1.42; ny = 44 + fy * 1.25 + (7 if child else 0); d = 1 if turn >= 0 else -1
    if child: stroke(cr, [(nx - 8, ny), (nx, ny + 5), (nx + 8, ny)], sh(skin, .66), 4.5)
    else: stroke(cr, [(nx - d * 1, ny - 22), (nx + d * 8, ny - 2), (nx + d * 3, ny + 5), (nx - d * 8, ny + 2)], sh(skin, .66), 4.2); 
    if flare: stroke(cr, [(nx - d * 13, ny - 4), (nx - d * 10, ny + 3)], sh(skin, .62), 3.4, flare)
    mx = fx * 1.22; my = 76 + fy * 1.1 + (-1 if child else 0); w = 25 * mw; c = smile * 11; jw = wob * math.sin(tt * 31) * 1.8
    lip = mix(h("B4433F"), skin, .35 if not child else .55)
    if mo > .06:
        H = 46 * mo; P = [(mx - w, my - c * .6 + jw), (mx - w * .45, my - 6 * mo - c * .1), (mx + w * .45, my - 6 * mo - c * .1), (mx + w, my - c * .6 - jw), (mx + w * .72, my + H * .72), (mx, my + H + jw), (mx - w * .72, my + H * .72)]
        path(cr, P); cr.set_source_rgb(.40, .10, .13); cr.fill_preserve(); cr.save(); cr.clip(); ell(cr, mx, my + H * 1.02, w * .66, H * .46); cr.set_source_rgb(.90, .45, .45); cr.fill()
        if mo > .3: cr.rectangle(mx - w * .62, my - 9, w * 1.24, 15); cr.set_source_rgb(1, .98, .95); cr.fill()
        cr.restore(); path(cr, P); cr.set_source_rgb(*lip); cr.set_line_width(5.5); cr.stroke()
    else:
        stroke(cr, [(mx - w, my - c * .75 + jw), (mx - w * .4, my + c * .55), (mx + w * .4, my + c * .55), (mx + w, my - c * .75 - jw)], sh(lip, .78), 5.2); stroke(cr, [(mx - 9, my + 13 + c * .5), (mx + 9, my + 13 + c * .5)], sh(skin, .80), 4, .7)
        if smile > .4: [stroke(cr, [(mx + q * (w + 4), my - c * .75 - 6), (mx + q * (w + 7), my - c * .75 + 2)], sh(skin, .68), 3.4, (smile - .3)) for q in (-1, 1)]
MSK, CSK, HIJ, DRS = h("DDA47C"), h("F2C19B"), h("F0DCC8"), h("2F8F8B"); SHIRT, HAIR = h("5AA2E6"), h("4B2E20")
HB = (-215, -150, 215, 430)      # one light for the whole scarf, so head and drape read as the same cloth
_WR = [None]
def mum_wrap(cr, x, y, s, tilt=0., lag=0., br=0.): _WR[0] = (x, y, s, tilt, lag, br)      # remembered; mum_head lays the drape over the neck
def _drape(cr, x, y, s, tilt, lag, br):
    """the cloth gathers right under the chin, one end goes across and over the far shoulder"""
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt * .45); b = -br * 7; w = lag * 7
    path(cr, [(-112, 62), (-124, 112), (-158, 158 + b), (-204, 214 + b), (-208, 284 + b), (-140, 338 + b), (-36 + w, 372 + b), (70 + w, 364 + b), (164, 318 + b), (208, 258 + b), (194, 200 + b), (152, 152 + b), (124, 110), (112, 62), (84, 100), (44, 122), (0, 128), (-44, 122), (-84, 100)]); paint(cr, HIJ, box=HB, lw=3.2, lo=.80, ink=.46)
    for P in ([(150, 186 + b), (118, 258 + b), (56 + w, 316 + b)], [(182, 226 + b), (148, 290 + b), (96 + w, 338 + b)], [(36, 272 + b), (6 + w, 318 + b), (-34 + w, 356 + b)]): stroke(cr, P, sh(HIJ, .79), 3.8, .7)
    path(cr, [(112, 64), (124, 108), (104, 160 + b), (34, 212 + b), (-62, 250 + b), (-150, 270 + b), (-206, 262 + b), (-200, 212 + b), (-156, 160 + b), (-108, 128), (-46, 136), (10, 134), (66, 114)]); paint(cr, sh(HIJ, 1.02), box=HB, lw=3.2, lo=.83, ink=.46)
    for P in ([(104, 98), (50, 148), (-40, 172 + b), (-140, 192 + b)], [(108, 130), (46, 182 + b), (-56, 216 + b), (-172, 236 + b)], [(-84, 118), (-120, 144 + b), (-156, 182 + b)]): stroke(cr, P, sh(HIJ, .80), 3.8, .7)
    cr.restore()
HB = (-215, -150, 215, 400)      # one light for the whole scarf
def mum_head(cr, x, y, s, tilt=0., turn=0., lag=0., **f):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt); o = -turn * 10
    path(cr, [(o, -147), (o + 78, -126), (o + 121, -58), (o + 124, 20), (110, 88), (60, 132), (0, 142), (-60, 132), (-110, 88), (o - 124, 20), (o - 121, -58), (o - 78, -126)]); paint(cr, HIJ, box=HB, lw=3.2, lo=.80, ink=.46)
    cx = turn * 20; rx = 91 - 7 * abs(turn); ry = 103
    ell(cr, cx, 6, rx + 5, ry + 5); cr.set_source_rgba(*sh(HIJ, .80), 1); cr.fill()
    for P in ([(o - 92, -84), (o - 108, -20), (o - 100, 46)], [(o - 50, -124), (o - 6, -134), (o + 40, -126)], [(o + 98, -66), (o + 109, 0), (o + 104, 50)]): stroke(cr, P, sh(HIJ, .80), 3.6, .7)
    cr.restore()
    if _WR[0]: _drape(cr, *_WR[0]); _WR[0] = None
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt)
    cr.save(); ell(cr, cx, 6, rx, ry); cr.clip_preserve(); g = cairo.LinearGradient(cx + 90, -80, cx - 70, 110); g.add_color_stop_rgb(0, *sh(MSK, 1.10)); g.add_color_stop_rgb(.55, *MSK); g.add_color_stop_rgb(1, *sh(MSK, .80)); cr.set_source(g); cr.fill()
    ell(cr, cx, -140, rx + 26, 62); cr.set_source_rgba(.35, .15, .1, .18); cr.fill(); ell(cr, cx, -146, rx + 26, 62); cr.set_source_rgb(*sh(HIJ, .86)); cr.fill()
    face(cr, MSK, turn, es=1.2, **f); cr.restore(); ell(cr, cx, 6, rx, ry); cr.set_source_rgba(*sh(MSK, .45), .8); cr.set_line_width(2.8); cr.stroke(); cr.restore()
def mum_body(cr, x, y, s, br=0., lean=0.):
    cr.save(); cr.translate(x, y); cr.scale(s, s); b = -br * 8; w = 1 + br * .02
    path(cr, [(-70, 150), (-190 * w, 214 + b), (-236 * w, 330 + b), (-232 + lean, 620), (-262 + lean, 1600), (262 + lean, 1600), (232 + lean, 620), (236 * w, 330 + b), (190 * w, 214 + b), (70, 150)]); paint(cr, DRS, lw=3.4, lo=.62)
    for P in ([(-120, 420 + b), (-100, 560), (-130, 760)], [(130, 430 + b), (118, 600), (140, 800)], [(10, 480 + b), (0, 640), (14, 840)]): stroke(cr, P, sh(DRS, .72), 5, .7)
    cr.restore()
def kid_head(cr, x, y, s, tilt=0., turn=0., bounce=0., **f):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt); near = -1 if turn > 0 else 1; ex = near * 108 - turn * 10
    for q, k in ((near, 1), (-near, 1 - abs(turn) * 1.4)):
        if k > .2: ell(cr, q * 108 - turn * 12, 26, 20 * k, 27); paint(cr, CSK, lw=3); stroke(cr, [(q * 110 - turn * 12, 14), (q * 102 - turn * 12, 26), (q * 109 - turn * 12, 36)], sh(CSK, .72), 3.5)
    path(cr, [(0, -112), (74, -94), (108, -26), (106, 40), (70, 98), (0, 116), (-70, 98), (-106, 40), (-108, -26), (-74, -94)]); paint(cr, CSK, lw=3.2, lo=.84)
    f.setdefault("es", 1.12); face(cr, CSK, turn, child=True, lashes=False, browc="5A3928", **f)
    o = turn * 16; b = bounce * 10
    path(cr, [(-112, 10), (-118, -50), (-84, -116), (-10, -138 - b * .3), (70, -124), (114, -62), (112, 8), (96, -26), (80 + o * .5, -54), (48 + o, -34), (30 + o, -62), (2 + o, -36), (-20 + o, -62), (-50 + o, -34), (-80 + o * .5, -56), (-98, -22)], ten=.46); paint(cr, HAIR, lw=3, hi=1.35, lo=.8)
    path(cr, [(-26, -128), (-18 + b, -166 - b), (8 + b * 1.6, -176 - b), (2 + b, -150), (30 + b * 1.4, -158 - b * .5), (18, -126)]); paint(cr, HAIR, lw=3, hi=1.3); stroke(cr, [(-64, -104), (-20, -120), (34, -116)], sh(HAIR, 1.8), 7, .5); cr.restore()
def kid_body(cr, x, y, s, br=0., lean=0.):
    cr.save(); cr.translate(x, y); cr.scale(s, s); path(cr, [(-44, 96), (-98, 128 - br * 5), (-112, 220), (-104 + lean, 380), (104 + lean, 380), (112, 220), (98, 128 - br * 5), (44, 96)]); paint(cr, SHIRT, lw=3.2, lo=.72); stroke(cr, [(-42, 110), (0, 130), (42, 110)], sh(SHIRT, .68), 7)
    [stroke(cr, [(-104, 200 + i * 62), (0, 210 + i * 62), (104, 200 + i * 62)], h("FFFFFF"), 9, .55) for i in range(3)]; cr.restore()
