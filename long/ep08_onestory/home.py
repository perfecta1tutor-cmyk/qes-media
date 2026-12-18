"""One home, one evening: room, hallway, door, phone, table things, and the three people. Cinematic look (engine2d/pilot/cast3.py), 1920x1080."""
import sys, random
sys.path[:0] = ["/home/claude/qes-media/long/ep08_story", "/home/claude/qes-media/engine2d/pilot"]
import cast3 as C
from cast3 import *
DSK, BSK = h("C68E66"), h("E0AA80"); DADC, BOYC, GRC = h("4A6F96"), h("E2A23B"), h("8C6BA0"); HAIRD, HAIRB = h("2A1E1A"), h("2E201A"); GOLDC = h("F0C96A")
def mc(a, b, k): return mix(h(a), h(b), cl(k))
def vg2(cr, x, y, w, hh, a, b): g = cairo.LinearGradient(0, y, 0, y + hh); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); cr.set_source(g); cr.rectangle(x, y, w, hh); cr.fill()
def rr(cr, x, y, w, hh, r): cr.new_path(); cr.arc(x + w - r, y + r, r, -1.571, 0); cr.arc(x + w - r, y + hh - r, r, 0, 1.571); cr.arc(x + r, y + hh - r, r, 1.571, 3.1416); cr.arc(x + r, y + r, r, 3.1416, 4.712); cr.close_path()
def fill(cr, c, a=1): cr.set_source_rgba(*c, a); cr.fill()
def cam(cr, k=1., cx=960, cy=540, dx=0, dy=0): cr.translate(cx + dx, cy + dy); cr.scale(k, k); cr.translate(-cx, -cy)
# ---------- the view outside, following the evening (q 0 afternoon .. 1 night) ----------
def view(cr, x, y, w, hh, q, t, hill=0.):
    cr.save(); cr.rectangle(x, y, w, hh); cr.clip()
    a = mix(mc("8FCBEE", "F0A15E", q * 2), h("1C2650"), cl(q * 2 - 1)); b = mix(mc("FDF0CF", "F9CF8E", q * 2), h("4A4A7C"), cl(q * 2 - 1)); vg2(cr, x, y, w, hh, a, b)
    sy = y + hh * (.28 + .62 * cl(q * 1.7)); glow(cr, x + w * .42, sy, w * .75, h("FFE7A8"), .85 * cl(1.6 - q * 2)); 
    if q < .75: ell(cr, x + w * .42, sy, w * .085, w * .085); fill(cr, h("FFF3CC"))
    if q > .7:
        for i in range(26): random.seed(i); ell(cr, x + random.random() * w, y + random.random() * hh * .6, 2.2, 2.2); fill(cr, (1, 1, 1), (q - .7) * 3 * (.6 + .4 * math.sin(t * 2 + i)))
        ell(cr, x + w * .74, y + hh * .24, w * .07, w * .07); fill(cr, h("FFF6DC"), cl((q - .7) * 4))
    dk = cl(q * 1.25); 
    path(cr, [(x - 60, y + hh + 40), (x - 60, y + hh * .72), (x + w * .25, y + hh * (.60 - hill)), (x + w * .5, y + hh * (.70 - hill * .6)), (x + w * .8, y + hh * .58), (x + w + 60, y + hh * .7), (x + w + 60, y + hh + 40)]); fill(cr, mix(h("9DBF93"), h("2C3358"), dk))
    path(cr, [(x - 60, y + hh + 40), (x - 60, y + hh * .84), (x + w * .3, y + hh * .78), (x + w * .7, y + hh * .86), (x + w + 60, y + hh * .8), (x + w + 60, y + hh + 40)]); fill(cr, mix(h("7AA873"), h("20264A"), dk))
    if q > .45:
        for i in range(7): random.seed(40 + i); xx = x + w * (.06 + i * .145); yy = y + hh * (.86 + .05 * random.random()); cr.rectangle(xx, yy, w * .02, w * .02); fill(cr, h("FFD98A"), cl((q - .45) * 4))
    cr.restore()
def lampglow(q): return .12 + .75 * cl(q * 1.4 - .25)
def room(cr, q, t, table=True, items=None):
    """dining corner: window left, shelf and picture, hall opening right"""
    w1, w2 = mix(h("F4DDBA"), h("7C6A86"), q * .62), mix(h("EDCBA0"), h("5E4F70"), q * .62); vg2(cr, -300, -200, 2520, 1300, w1, w2)
    lg = lampglow(q); glow(cr, 1010, 120, 980, h("FFD08A"), .75 * lg)
    rr(cr, 110, 130, 560, 520, 14); fill(cr, mix(h("FFFAF0"), h("B9A9B4"), q * .5)); view(cr, 134, 154, 512, 472, q, t); cr.rectangle(382, 154, 16, 472); cr.rectangle(134, 380, 512, 14); fill(cr, mix(h("FFFAF0"), h("B9A9B4"), q * .5)); rr(cr, 90, 640, 600, 30, 8); fill(cr, mix(h("FFF6E4"), h("AD9CA9"), q * .5))
    for sx, d in ((60, 1), (720, -1)): path(cr, [(sx - 50, 90), (sx + 60, 90), (sx + 46 + 6 * math.sin(t * .8), 400), (sx + 62, 720), (sx - 60, 720), (sx - 40, 400)], ten=.4); paint(cr, mix(h("D98F72"), h("6E4C68"), q * .6), lw=0)
    for i, (x, w, hh, c) in enumerate(((1120, 26, 120, "8C4A3F"), (1150, 22, 104, "3F6F7A"), (1176, 30, 128, "C79A4B"), (1210, 22, 110, "5A7A55"), (1300, 70, 60, "E8D9BE"))): rr(cr, x, 392 - hh, w, hh, 5); fill(cr, mix(h(c), h("4A3F5E"), q * .5))
    rr(cr, 1080, 392, 330, 20, 6); fill(cr, mix(h("A9744A"), h("4E3A4A"), q * .5))
    rr(cr, 1130, 120, 220, 130, 8); paint(cr, mix(h("3D7A74"), h("33405E"), q * .5), lw=6); [(ell(cr, 1240 + math.cos(a) * 34, 185 + math.sin(a) * 34, 7, 7), fill(cr, GOLDC, .85)) for a in [i * math.pi / 4 for i in range(8)]]
    x0 = 1520; cr.rectangle(x0 - 26, 60, 402, 1100); fill(cr, mix(h("FFF6E4"), h("A897A6"), q * .5)); hallview(cr, x0, 86, 350, 900, q, t)
    cr.rectangle(1010 - 3, -200, 6, 190); fill(cr, h("5B4636")); path(cr, [(930, 70), (960, -12), (1060, -12), (1090, 70)], ten=.2); paint(cr, h("C9683F"), lw=3); ell(cr, 1010, 72, 78, 14); fill(cr, mix(h("FFE9B8"), h("FFF6D8"), q)); glow(cr, 1010, 110, 320, h("FFE2A0"), lg)
    if table: tabletop(cr, q)
    if items: items(cr)
def tabletop(cr, q, y=850):
    vg2(cr, -300, y, 2520, 400, mix(h("B87C4C"), h("6E4A4C"), q * .55), mix(h("8A5632"), h("452F3C"), q * .55)); cr.rectangle(-300, y, 2520, 10); fill(cr, mix(h("DCA46E"), h("A6795F"), q * .5))
    for i in range(5): stroke(cr, [(-300, y + 40 + i * 44), (900, y + 46 + i * 46), (2200, y + 40 + i * 44)], mix(h("8A5632"), h("3E2A36"), q * .5), 3, .4)
    soft(cr, 1010, y + 70, 760, 90, h("FFE0A0"), .55 * lampglow(q))
def hallview(cr, x, y, w, hh, q, t, boyz=None, light=1.):
    """a hall in perspective, Grandma's door at the far end with light under it"""
    cr.save(); cr.rectangle(x, y, w, hh); cr.clip(); vg2(cr, x, y, w, hh, mix(h("C9A98A"), h("4A4266"), q * .75), mix(h("B08C70"), h("3A3454"), q * .75)); cx = x + w / 2; dw = min(w * .30, hh * .17); dh = min(hh * .42, dw * 1.75); dy = y + hh * .56 - dh
    path(cr, [(x, y + hh), (cx - dw * .8, dy + dh), (cx + dw * .8, dy + dh), (x + w, y + hh)], ten=.01); fill(cr, mix(h("9A6B48"), h("3F2F46"), q * .7)); path(cr, [(x, y), (cx - dw * .8, dy - hh * .04), (cx - dw * .8, dy + dh), (x, y + hh)], ten=.01); fill(cr, mix(h("D9BC9B"), h("544A70"), q * .75)); path(cr, [(x + w, y), (cx + dw * .8, dy - hh * .04), (cx + dw * .8, dy + dh), (x + w, y + hh)], ten=.01); fill(cr, mix(h("CDAE8D"), h("4C4368"), q * .75))
    door(cr, cx, dy + dh, dw, dh, q, light); path(cr, [(cx - dw * .46, dy + dh), (cx + dw * .46, dy + dh), (cx + dw * .95, y + hh), (cx - dw * .95, y + hh)], ten=.01); g = cairo.LinearGradient(0, dy + dh, 0, y + hh); g.add_color_stop_rgba(0, 1, .84, .5, .62 * light); g.add_color_stop_rgba(1, 1, .8, .4, 0); cr.set_source(g); cr.fill()
    if boyz is not None: s = lerp(hh * .00036, hh * .00092, boyz); boy_back(cr, cx, lerp(dy + dh + hh * .02, y + hh * 1.10, boyz), s, t)
    cr.restore()
def door(cr, cx, yb, w, hh, q, light=1., open_=0.):
    rr(cr, cx - w * .56, yb - hh - w * .06, w * 1.12, hh + w * .06, w * .03); fill(cr, mix(h("FFF2DC"), h("9C8CA2"), q * .6)); d = mix(h("A86E45"), h("6B4650"), q * .55); cr.rectangle(cx - w / 2, yb - hh, w, hh); paint(cr, d, lw=w * .012)
    for k in (.08, .54): rr(cr, cx - w * .36, yb - hh * (1 - k), w * .72, hh * .36, w * .04); cr.set_source_rgba(*sh(d, .72), 1); cr.set_line_width(w * .03); cr.stroke()
    ell(cr, cx + w * .37, yb - hh * .47, w * .045, w * .045); fill(cr, GOLDC); cr.rectangle(cx - w / 2, yb - hh * .012, w, hh * .016); fill(cr, h("FFE7A6"), light); glow(cr, cx, yb, w * .9, h("FFDB8C"), .75 * light)
# ---------- people ----------
def ears(cr, sk, turn, y=22):
    near = -1 if turn > 0 else 1
    for q, k in ((near, 1), (-near, 1 - abs(turn) * 1.4)):
        if k > .2: ell(cr, q * 106 - turn * 12, y, 18 * k, 27); paint(cr, sk, lw=3); stroke(cr, [(q * 109 - turn * 12, y - 12), (q * 101 - turn * 12, y), (q * 108 - turn * 12, y + 11)], sh(sk, .72), 3.4)
def top(cr, x, y, s, skin, c, br=0., w=1., collar=True):
    cr.save(); cr.translate(x, y); cr.scale(s, s); b = -br * 6; path(cr, [(-44, 70), (-46, 170), (0, 214), (46, 170), (44, 70)]); paint(cr, sh(skin, .86), lw=3)
    path(cr, [(-52, 150), (-150 * w, 190 + b), (-206 * w, 270 + b), (-216 * w, 560), (-226 * w, 1500), (226 * w, 1500), (216 * w, 560), (206 * w, 270 + b), (150 * w, 190 + b), (52, 150), (30, 188), (0, 200), (-30, 188)], ten=.45); paint(cr, c, lw=3.4, lo=.66)
    stroke(cr, [(-53, 150), (-31, 189), (0, 202), (31, 189), (53, 150)], sh(c, .72), 15); stroke(cr, [(-53, 148), (-31, 186), (0, 198), (31, 186), (53, 148)], sh(c, 1.16), 7)
    for q in (-1, 1): stroke(cr, [(q * 150 * w, 330 + b), (q * 146 * w, 480), (q * 158 * w, 700)], sh(c, .70), 5, .7)
    cr.restore()
def dad(cr, x, y, s, t, tilt=0., turn=0., **f):
    top(cr, x, y, s, DSK, DADC, math.sin(t * 1.9), 1.08); cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt); ears(cr, DSK, turn); o = turn * 14
    path(cr, [(0, -116), (74, -98), (104, -30), (102, 46), (78, 108), (36, 140), (-36, 140), (-78, 108), (-102, 46), (-104, -30), (-74, -98)]); paint(cr, DSK, lw=3.2, lo=.84)
    path(cr, [(-104, 6), (-92 + o * .3, 44), (-66 + o, 74), (-34 + o * 1.5, 60), (o * 2, 55), (34 + o * 1.5, 60), (66 + o, 74), (92 + o * .3, 44), (104, 6), (106, 60), (84, 116), (42, 150), (0, 158), (-42, 150), (-84, 116), (-106, 60)], ten=.46); paint(cr, HAIRD, lw=2.5, hi=1.5, lo=.8)
    f.setdefault("es", 1.02); face(cr, DSK, turn, lashes=False, browc="2A1C18", **f)
    path(cr, [(-106, 14), (-118, -50), (-96, -122), (-30, -156), (44, -154), (102, -116), (118, -46), (106, 14), (97, -20), (88 + o, -60), (40 + o, -78), (-24 + o, -74), (-78 + o, -58), (-96, -22)], ten=.45); paint(cr, HAIRD, lw=3, hi=1.7, lo=.8); stroke(cr, [(-60, -118), (-6, -134), (52, -126)], sh(HAIRD, 2.1), 6, .45); cr.restore()
def boy(cr, x, y, s, t, tilt=0., turn=0., **f):
    top(cr, x, y, s * .86, BSK, BOYC, math.sin(t * 2.1 + 1), .86); cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt); ears(cr, BSK, turn, 26); o = turn * 16
    path(cr, [(0, -112), (74, -94), (106, -26), (104, 40), (70, 98), (0, 116), (-70, 98), (-104, 40), (-106, -26), (-74, -94)]); paint(cr, BSK, lw=3.2, lo=.84)
    f.setdefault("es", 1.12); face(cr, BSK, turn, child=True, lashes=False, browc="3A261C", **f)
    path(cr, [(-110, 10), (-120, -50), (-96, -118), (-36, -152), (40, -152), (100, -118), (120, -50), (110, 10), (98, -20), (84 + o, -62), (54 + o, -40), (22 + o, -70), (-12 + o, -44), (-46 + o, -72), (-82 + o * .6, -44), (-98, -18)], ten=.46); paint(cr, HAIRB, lw=3, hi=1.8, lo=.8); stroke(cr, [(-58, -112), (-8, -130), (46, -122)], sh(HAIRB, 2.1), 6, .5); cr.restore()
def gran(cr, x, y, s, t, tilt=0., turn=0., nobody=False, **f):
    k = (C.HIJ, C.MSK, C.DRS); C.HIJ, C.MSK, C.DRS = h("CFC0E2"), h("D6A27C"), GRC; br = math.sin(t * 1.7); None if nobody else mum_body(cr, x, y, s, br); mum_wrap(cr, x, y, s, tilt, 0, br); f.setdefault("smile", .3); mum_head(cr, x, y, s, tilt, turn, **f)
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt); o = turn * 30; y0 = 2 + f.get("pitch", 0) * 16      # glasses and soft lines
    for q in (-1, 1): rr(cr, o + q * 44 - 32, y0 - 30, 64, 62, 24); cr.set_source_rgba(*h("5A4A5E"), .95); cr.set_line_width(4.5); cr.stroke(); stroke(cr, [(o * 1.1 + q * 34, 52 + y0), (o * 1.1 + q * 42, 64 + y0), (o * 1.1 + q * 42, 78 + y0)], sh(C.MSK, .72), 3, .8)
    stroke(cr, [(o - 12, y0 - 4), (o, y0 - 8), (o + 12, y0 - 4)], h("5A4A5E"), 4.5); cr.restore(); C.HIJ, C.MSK, C.DRS = k
def boy_back(cr, x, yb, s, t, walk=1., nod=0.):
    """whole boy from behind; yb = feet. arms bent forward, so no hands from here"""
    cr.save(); cr.translate(x, yb); cr.scale(s, s); w = math.sin(t * 5.4) * walk; bob = -abs(math.cos(t * 5.4)) * 8 * walk; soft(cr, 0, 2, 150, 26, (0, 0, 0), .4)
    for q in (-1, 1): l = max(0, q * w) * 26; path(cr, [(q * 16, -330), (q * 84, -330), (q * 78, -60 - l), (q * 70, -30 - l), (q * 22, -30 - l), (q * 18, -60 - l)], ten=.3); paint(cr, h("4B5570"), lw=3); rr(cr, q * 46 - 34, -42 - l, 68, 42, 18); paint(cr, h("E9E2D6"), lw=3)
    cr.translate(0, bob); path(cr, [(-50, -640), (-108, -606), (-122, -520), (-104, -300), (104, -300), (122, -520), (108, -606), (50, -640)], ten=.4); paint(cr, BOYC, lw=3.4, lo=.66)
    for q in (-1, 1): path(cr, [(q * 96, -612), (q * 140, -560), (q * 148, -470), (q * 120, -436), (q * 100, -470), (q * 104, -540)], ten=.4); paint(cr, sh(BOYC, .95), lw=3.2, lo=.66)
    cr.translate(0, 26 * nod); ell(cr, 0, -640, 34, 40); paint(cr, sh(BSK, .86), lw=0); [(ell(cr, q * 104, -726, 16, 25), paint(cr, BSK, lw=3)) for q in (-1, 1)]
    path(cr, [(0, -650), (-60, -660), (-100, -700), (-112, -770), (-90, -846), (-30, -880), (36, -878), (92, -842), (112, -768), (100, -698), (60, -660)]); paint(cr, HAIRB, lw=3, hi=1.8, lo=.75); stroke(cr, [(-46, -842), (0, -856), (48, -842)], sh(HAIRB, 2.1), 6, .5); cr.restore()
# ---------- things ----------
def emoji(cr, x, y, r):
    ell(cr, x, y, r, r); paint(cr, h("FFD04A"), lw=r * .05); [stroke(cr, [(x + q * r * .36 - r * .17, y - r * .08), (x + q * r * .36, y - r * .26), (x + q * r * .36 + r * .17, y - r * .08)], h("6A3E1C"), r * .10) for q in (-1, 1)]
    path(cr, [(x - r * .52, y + r * .14), (x, y + r * .20), (x + r * .52, y + r * .14), (x + r * .30, y + r * .60), (x - r * .30, y + r * .60)]); fill(cr, h("6A2A1C")); [(ell(cr, x + q * r * .74, y + r * .12, r * .13, r * .20, q * .5), fill(cr, h("6FC3F0"))) for q in (-1, 1)]
PX, PY, PW, PH = 740, 36, 440, 862
def phone(cr, t, x=PX, y=PY, w=PW, hh=PH, lit=1.):
    soft(cr, x + w / 2, y + hh + 6, w * .75, 40, (0, 0, 0), .45); rr(cr, x, y, w, hh, 56); paint(cr, h("1B1D27"), lw=4, hi=1.8); rr(cr, x + 16, y + 16, w - 32, hh - 32, 42); fill(cr, mix(h("07080C"), h("F3EEE6"), lit)); glow(cr, x + w / 2, y + hh / 2, w * 1.5, h("DDEBFF"), .20 * lit)
def plate(cr, x, y, r, kind, t=0):
    """seen from above"""
    soft(cr, x, y + r * .10, r * 1.15, r * 1.1, (0, 0, 0), .35); ell(cr, x, y, r, r); paint(cr, h("F7F1E6"), lw=4, lo=.86); ell(cr, x, y, r * .74, r * .74); paint(cr, h("EFE6D6"), lw=2, lo=.94)
    if kind == "chicken":
        for i in range(60): random.seed(i); a, d = random.random() * 6.28, random.random() ** .5 * r * .42; ell(cr, x - r * .20 + math.cos(a) * d, y + r * .12 + math.sin(a) * d * .9, r * .045, r * .022, a); fill(cr, h("FFFDF6") if i % 3 else h("EFE3C8"))
        for dx, dy, a in ((.22, -.22, .6), (.30, .16, 1.2)): cr.save(); cr.translate(x + dx * r, y + dy * r); cr.rotate(a); path(cr, [(-r * .24, 0), (-r * .12, -r * .17), (r * .10, -r * .15), (r * .22, -r * .05), (r * .22, r * .05), (r * .10, r * .15), (-r * .12, r * .17)]); paint(cr, h("B9682F"), lw=4, hi=1.35); stroke(cr, [(r * .2, 0), (r * .36, 0)], h("F4E8D2"), r * .07); cr.restore()
        for i in range(4): ell(cr, x - r * .34 + i * r * .13, y - r * .40 + (i % 2) * r * .06, r * .085, r * .085); paint(cr, h("A9CF7A"), lw=3); ell(cr, x - r * .34 + i * r * .13, y - r * .40 + (i % 2) * r * .06, r * .04, r * .04); fill(cr, h("DDEEBE"))
    elif kind == "manna":
        for i in range(46): random.seed(i); a, d = random.random() * 6.28, random.random() ** .5 * r * .34; ell(cr, x - r * .26 + math.cos(a) * d, y + math.sin(a) * d, r * .055, r * .05); paint(cr, h("FFF7E2"), lw=2, lo=.85)
        for dx, dy, a in ((.28, -.24, -.4), (.38, .06, .1), (.22, .32, .6)): cr.save(); cr.translate(x + dx * r, y + dy * r); cr.rotate(a); path(cr, [(-r * .19, 0), (-r * .08, -r * .13), (r * .10, -r * .11), (r * .19, 0), (r * .10, r * .11), (-r * .08, r * .13)]); paint(cr, h("A8683A"), lw=4, hi=1.35); stroke(cr, [(-r * .06, -r * .05), (r * .08, -r * .04)], h("7C4724"), 4, .7); cr.restore()
def glass(cr, x, y, s, t, slosh=0.):
    """tall glass of water, y = base"""
    cr.save(); cr.translate(x, y); cr.scale(s, s); soft(cr, 0, 4, 120, 22, (0, 0, 0), .35); P = [(-70, -230), (70, -230), (58, 0), (-58, 0)]; path(cr, [(-66, -176), (0, -176 + 4 * slosh), (66, -176 - 10 * slosh), (56, -6), (-56, -6)], ten=.1); g = cairo.LinearGradient(-60, 0, 60, 0); g.add_color_stop_rgba(0, *h("6FC0E6"), .85); g.add_color_stop_rgba(.5, *h("CFEFFB"), .85); g.add_color_stop_rgba(1, *h("7CC9EA"), .85); cr.set_source(g); cr.fill()
    ell(cr, 0, -176, 65, 12); fill(cr, h("E8F8FF"), .9); cr.move_to(*P[0]); [cr.line_to(*p) for p in P[1:]]; cr.close_path(); cr.set_source_rgba(1, 1, 1, .20); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, .85); cr.set_line_width(5); cr.stroke(); ell(cr, 0, -230, 70, 13); cr.set_source_rgba(1, 1, 1, .9); cr.set_line_width(4.5); cr.stroke(); stroke(cr, [(-44, -206), (-38, -30)], (1, 1, 1), 8, .55); cr.restore()
def motes(cr, t, n=26, a=.45):
    for i in range(n): random.seed(i * 7); x = (random.random() * 1920 + t * (5 + 9 * random.random())) % 1920; y = (random.random() * 1080 - t * (4 + 7 * random.random())) % 1080; ell(cr, x, y, 2.6, 2.6); fill(cr, h("FFE9BE"), a * (.5 + .5 * math.sin(t * 1.3 + i)))
