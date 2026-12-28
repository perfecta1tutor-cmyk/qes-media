"""QES 'chibi' cast (28 Dec 2026): flat vector, big heads (~1:2.5), thick brown outlines, clean expressive faces,
pill hands. Matches the reference standard Nazz set (YouTube Short 0rJpmWLINes). Drawn in cairo, 1080x1920.
Person.draw(cr, x, y_feet, s, t, expr=..., look=(dx,dy), talk=0..1, arms=dict(L=..., R=...), blinkseed)
All coordinates at s=1: feet at y=0, top of head ~ -720."""
import math
import cairo

VW, VH = 1080, 1920
def h(c): c = c.lstrip("#"); return tuple(int(c[i:i+2], 16) / 255 for i in (0, 2, 4))
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, k): return a + (b - a) * k
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3
def inout(t): t = clamp(t); return t * t * (3 - 2 * t)
INK = h("3B2A22"); LW = 7

def col(cr, c, a=1.0): cr.set_source_rgba(*c, a)
def fill_ink(cr, c, a=1.0, lw=LW):
    col(cr, c, a); cr.fill_preserve(); col(cr, INK, a); cr.set_line_width(lw); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
def ell(cr, x, y, rx, ry):
    cr.save(); cr.translate(x, y); cr.scale(rx, ry); cr.new_path(); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
def rr(cr, x, y, w, hh, r):
    r = min(r, w / 2, hh / 2); cr.new_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + hh - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + hh - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()
def pill(cr, p0, p1, w, c, a=1.0):
    cr.new_path(); cr.move_to(*p0); cr.line_to(*p1); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    col(cr, INK, a); cr.set_line_width(w + 2 * LW); cr.stroke()
    cr.move_to(*p0); cr.line_to(*p1); col(cr, c, a); cr.set_line_width(w); cr.stroke()
def stroke(cr, pts, c=INK, lw=LW, a=1.0, curve=False):
    cr.new_path(); cr.move_to(*pts[0])
    if curve and len(pts) == 3: cr.curve_to(pts[1][0], pts[1][1], pts[1][0], pts[1][1], *pts[2])
    else:
        for p in pts[1:]: cr.line_to(*p)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); col(cr, c, a); cr.set_line_width(lw); cr.stroke()

SKIN = h("F2C9A5"); SKIN2 = h("D9A57E"); BLUSH = h("F08A7E")

# expressions: brows (inner raise, outer raise, angle), lid (0 open..1 closed), mouth kind
EXPR = {
    "neutral": dict(brow=(0, 0), lid=0.0, mouth="flat"),
    "smile": dict(brow=(5, 5), lid=0.1, mouth="smile"),
    "happy": dict(brow=(9, 9), lid=0.0, mouth="open_smile"),
    "talk": dict(brow=(0, 2), lid=0.0, mouth="flat"),
    "annoyed": dict(brow=(-14, 10), lid=0.35, mouth="frown"),
    "angry": dict(brow=(-18, 12), lid=0.2, mouth="shout"),
    "sad": dict(brow=(14, -8), lid=0.3, mouth="frown"),
    "worried": dict(brow=(16, -6), lid=0.05, mouth="wobble"),
    "shocked": dict(brow=(14, 14), lid=0.0, mouth="o"),
    "guilty": dict(brow=(14, -10), lid=0.45, mouth="wobble"),
    "soft": dict(brow=(6, 0), lid=0.3, mouth="smile"),
    "peace": dict(brow=(5, 4), lid=1.0, mouth="smile"),
}

def blink(t, seed):
    p = 3.4 + (seed % 5) * 0.41; ph = (t + seed * 0.77) % p
    return max(0.0, 1 - abs(ph - 0.08) / 0.08) if ph < 0.16 else 0.0

class Person:
    """kind: wife | husband | boy. Front view, slight 3/4 via look."""
    def __init__(self, kind, seed=1, **c):
        self.kind, self.seed = kind, seed
        d = dict(skin=SKIN, hijab=h("6E8F5E"), hijab2=h("5C7B4E"), dress=h("F1E7D6"), vest=h("7A4E7E"),
                 hair=h("5A3A26"), beard=h("4A2F20"), shirt=h("B5473A"), plaid=h("7A2A22"), trousers=h("2F3F66"),
                 shoes=h("6B4430"), tee=h("F2A33A"), shorts=h("3E6FA8"))
        d.update(c); self.c = d

    # ---------- parts ----------
    def _face(self, cr, hx, hy, t, E, look, talk, scale_eye=1.0):
        lx, ly = look[0] * 10, look[1] * 8
        lid = max(E["lid"], blink(t, self.seed))
        eyes = ((-44, 0), (44, 0)) if self.kind != "boy" else ((-40, 4), (40, 4))
        for ex, ey in eyes:
            x, y = hx + ex + lx * 0.4, hy + ey
            rx, ry = 22 * scale_eye, 27 * scale_eye
            ell(cr, x, y, rx, ry); fill_ink(cr, (1, 1, 1), lw=5)
            cr.save(); ell(cr, x, y, rx - 2, ry - 2); cr.clip()
            ell(cr, x + lx, y + ly + 3, 14 * scale_eye, 16 * scale_eye); col(cr, h("3A2618")); cr.fill()
            ell(cr, x + lx + 5, y + ly - 3, 5, 5); col(cr, (1, 1, 1)); cr.fill()
            if lid > 0.02:   # upper lid in skin colour
                cr.rectangle(x - rx - 3, y - ry - 3, 2 * rx + 6, (2 * ry + 6) * lid); col(cr, self.c["skin"]); cr.fill()
                if lid < 0.95: stroke(cr, [(x - rx, y - ry + 2 * ry * lid), (x + rx, y - ry + 2 * ry * lid)], lw=5)
            cr.restore()
            if lid >= 0.95: stroke(cr, [(x - rx, y + 2), (x, y + 9), (x + rx, y + 2)], lw=6)
            # brow
            bi, bo = E["brow"]; side = -1 if ex < 0 else 1
            inner = (x - side * 4, y - ry - 18 - bi); outer = (x + side * 26, y - ry - 14 - bo)
            stroke(cr, [inner, outer], c=self.c["hair"] if self.kind != "wife" else h("4A3224"), lw=9)
        # nose + blush
        stroke(cr, [(hx + lx * 0.3 - 4, hy + 30), (hx + lx * 0.3 + 4, hy + 40)], lw=5)
        for bx in (-66, 66):
            ell(cr, hx + bx, hy + 44, 22, 12); col(cr, BLUSH, 0.45); cr.fill()
        # mouth
        mx, my = hx + lx * 0.3, hy + 72
        m = E["mouth"]; op = clamp(talk)
        if op > 0.12 and m in ("flat", "smile", "frown", "wobble"):
            ell(cr, mx, my + 4, 20, 8 + 16 * op); fill_ink(cr, h("7A2E2E"), lw=5)
            ell(cr, mx, my + 10 + 10 * op, 11, 5 * op + 2); col(cr, h("E87A7A")); cr.fill()
        elif m == "smile": stroke(cr, [(mx - 26, my - 4), (mx, my + 14), (mx + 26, my - 4)], lw=6, curve=True)
        elif m == "open_smile":
            cr.new_path(); cr.move_to(mx - 30, my - 6); cr.curve_to(mx - 20, my + 30, mx + 20, my + 30, mx + 30, my - 6); cr.close_path(); fill_ink(cr, h("7A2E2E"), lw=5)
        elif m == "frown": stroke(cr, [(mx - 22, my + 8), (mx, my - 6), (mx + 22, my + 8)], lw=6, curve=True)
        elif m == "wobble": stroke(cr, [(mx - 20, my + 4), (mx - 8, my - 2), (mx + 6, my + 4), (mx + 20, my - 2)], lw=6)
        elif m == "o": ell(cr, mx, my + 4, 14, 18); fill_ink(cr, h("7A2E2E"), lw=5)
        elif m == "yell":   # angry shouting: corners pulled down, teeth showing
            cr.new_path(); cr.move_to(mx - 34, my + 10); cr.curve_to(mx - 20, my - 12, mx + 20, my - 12, mx + 34, my + 10)
            cr.curve_to(mx + 26, my + 44, mx - 26, my + 44, mx - 34, my + 10); cr.close_path(); fill_ink(cr, h("6A2222"), lw=5)
            cr.save(); cr.new_path(); cr.move_to(mx - 34, my + 10); cr.curve_to(mx - 20, my - 12, mx + 20, my - 12, mx + 34, my + 10)
            cr.curve_to(mx + 26, my + 44, mx - 26, my + 44, mx - 34, my + 10); cr.close_path(); cr.clip()
            cr.rectangle(mx - 40, my - 14, 80, 16); col(cr, (1, 1, 1)); cr.fill(); ell(cr, mx, my + 34, 16, 8); col(cr, h("E87A7A")); cr.fill(); cr.restore()
        elif m == "shout":
            cr.new_path(); cr.move_to(mx - 26, my - 6); cr.line_to(mx + 26, my - 6); cr.curve_to(mx + 20, my + 26 + 8 * op, mx - 20, my + 26 + 8 * op, mx - 26, my - 6); fill_ink(cr, h("7A2E2E"), lw=5)
        else: stroke(cr, [(mx - 18, my + 2), (mx + 18, my + 2)], lw=6)

    def _hand(self, cr, p):
        ell(cr, p[0], p[1], 24, 26); fill_ink(cr, self.c["skin"], lw=6)

    def _arm(self, cr, sh, el, hd, sleeve, w=44):
        pill(cr, sh, el, w, sleeve); pill(cr, el, hd, w - 4, sleeve); self._hand(cr, hd)

    def draw(self, cr, x, y, s, t, expr="neutral", look=(0, 0), talk=0.0, arms=None, tilt=0.0, bob=True, extra=None):
        E = EXPR[expr]; arms = arms or {}
        br = math.sin(t * 2.2 + self.seed) * 3 if bob else 0
        cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tilt)
        # ground shadow
        ell(cr, 0, 4, 150 if self.kind != "boy" else 105, 18); col(cr, (0, 0, 0), 0.16); cr.fill()
        k = self.kind
        if k == "boy":
            hx, hy, hr = 0, -400 + br, (112, 118); sh_y = -262 + br; hipy = -130; sw = 70
        else:
            hx, hy, hr = 0, -610 + br, (118, 126); sh_y = -455 + br; hipy = -210; sw = 92
        # legs / skirt
        if k == "wife":
            cr.new_path(); cr.move_to(-sw - 4, sh_y + 30); cr.line_to(sw + 4, sh_y + 30); cr.line_to(sw + 34, -26); cr.line_to(-sw - 34, -26); cr.close_path(); fill_ink(cr, self.c["dress"])
            for sx in (-1, 1): ell(cr, sx * 36, -14, 34, 16); fill_ink(cr, h("6B4430"), lw=6)
        else:
            lc = self.c["trousers"] if k == "husband" else self.c["shorts"]
            for sx in (-1, 1):
                pill(cr, (sx * (sw * 0.45), hipy - 10), (sx * (sw * 0.45), -34), 54 if k == "husband" else 44, lc)
                if k == "boy":   # shorts end at knee: skin below
                    pill(cr, (sx * (sw * 0.45), hipy + 60), (sx * (sw * 0.45), -34), 32, self.c["skin"])
                    pill(cr, (sx * (sw * 0.45), hipy - 10), (sx * (sw * 0.45), hipy + 50), 46, lc)
                rr(cr, sx * (sw * 0.45) - 38 + sx * 8, -42, 76, 36, 16); fill_ink(cr, self.c["shoes"] if k == "husband" else h("F4F4F4"), lw=6)
        # torso
        top = {"wife": self.c["dress"], "husband": self.c["shirt"], "boy": self.c["tee"]}[k]
        bh = (hipy + 20) - sh_y if k != "wife" else 260
        rr(cr, -sw, sh_y - 6, 2 * sw, bh, 40); fill_ink(cr, top)
        if k == "husband":   # plaid
            cr.save(); rr(cr, -sw + 4, sh_y - 2, 2 * sw - 8, bh - 8, 36); cr.clip()
            for i in range(-6, 7):
                cr.rectangle(i * 34 - 6, sh_y - 20, 12, bh + 40); col(cr, self.c["plaid"], 0.45); cr.fill()
                cr.rectangle(-sw, sh_y + i * 34 + 120, 2 * sw, 10); col(cr, self.c["plaid"], 0.45); cr.fill()
            cr.restore()
            stroke(cr, [(0, sh_y + 30), (0, hipy + 10)], lw=4)
            for i in range(3): ell(cr, 0, sh_y + 70 + i * 60, 5, 5); col(cr, INK); cr.fill()
        if k == "wife":   # vest
            for sx in (-1, 1):
                cr.new_path(); cr.move_to(sx * sw, sh_y + 10); cr.line_to(sx * 30, sh_y + 60); cr.line_to(sx * 40, -60); cr.line_to(sx * (sw + 30), -60); cr.close_path(); fill_ink(cr, self.c["vest"])
        # arms
        sleeve = top if k != "wife" else self.c["dress"]
        for side, sx in (("L", -1), ("R", 1)):
            sh = (sx * (sw - 6), sh_y + 26)
            pts = arms.get(side) or [(sx * 22, 120), (sx * 18, 230)] if k != "boy" else arms.get(side) or [(sx * 16, 90), (sx * 14, 170)]
            if callable(pts): pts = pts(t)
            el = (sh[0] + pts[0][0], sh[1] + pts[0][1]); hd = (sh[0] + pts[1][0], sh[1] + pts[1][1])
            self._arm(cr, sh, el, hd, sleeve, 44 if k != "boy" else 36)
        # neck
        if k != "wife": rr(cr, -26, hy + hr[1] - 30, 52, 50, 10); fill_ink(cr, self.c["skin"], lw=6)
        # head
        if k == "wife":
            hj, hj2 = self.c["hijab"], self.c["hijab2"]
            # hijab drape: hood + wrap over left shoulder
            cr.new_path(); cr.move_to(-hr[0] - 34, hy - 10)
            cr.curve_to(-hr[0] - 40, hy - hr[1] - 70, hr[0] + 40, hy - hr[1] - 70, hr[0] + 34, hy - 10)
            cr.curve_to(hr[0] + 46, hy + 120, hr[0] + 30, sh_y + 60, sw + 20, sh_y + 150)
            cr.line_to(-sw - 20, sh_y + 150); cr.curve_to(-hr[0] - 30, sh_y + 60, -hr[0] - 46, hy + 120, -hr[0] - 34, hy - 10)
            cr.close_path(); fill_ink(cr, hj)
            ell(cr, hx, hy + 6, hr[0] - 16, hr[1] - 10); fill_ink(cr, self.c["skin"])
            # inner cap band + wrap fold crossing under the chin to the shoulder
            cr.new_path(); cr.arc(hx, hy + 6, hr[0] - 16, math.pi * 1.08, math.pi * 1.92); col(cr, hj2); cr.set_line_width(18); cr.stroke()
            cr.new_path(); cr.move_to(-hr[0] + 6, hy + 60); cr.curve_to(-40, hy + hr[1] + 40, 60, hy + hr[1] + 30, hr[0] + 20, hy + 40)
            cr.curve_to(hr[0] + 30, hy + 150, 60, sh_y + 120, -30, sh_y + 160); cr.curve_to(-60, sh_y + 60, -hr[0] - 10, hy + 160, -hr[0] + 6, hy + 60)
            cr.close_path(); fill_ink(cr, hj2)
            stroke(cr, [(-20, sh_y + 40), (40, hy + hr[1] + 30)], c=h("4C6A40"), lw=4)
            self._face(cr, hx, hy, t, E, look, talk)
        else:
            ell(cr, hx, hy, *hr); fill_ink(cr, self.c["skin"])
            for ex in (-hr[0], hr[0]):   # ears
                ell(cr, hx + ex, hy + 10, 18, 26); fill_ink(cr, self.c["skin"], lw=6)
            ell(cr, hx, hy, hr[0] - 4, hr[1] - 4); col(cr, self.c["skin"]); cr.fill()
            # hair
            cr.new_path(); cr.move_to(hx - hr[0] - 4, hy - 6)
            cr.curve_to(hx - hr[0] - 10, hy - hr[1] - 50, hx + hr[0] + 20, hy - hr[1] - 60, hx + hr[0] + 6, hy - 10)
            cr.curve_to(hx + hr[0] - 10, hy - 60, hx + 40, hy - hr[1] + 10, hx - 10, hy - hr[1] + 30)   # swept fringe
            cr.curve_to(hx - 50, hy - hr[1] + 40, hx - hr[0] + 6, hy - 70, hx - hr[0] - 4, hy - 6)
            cr.close_path(); fill_ink(cr, self.c["hair"])
            if k == "husband":   # full trimmed beard: sideburns down the jaw, round the chin, joined moustache; mouth stays clear
                cr.new_path(); cr.move_to(hx - hr[0] + 4, hy - 4)
                cr.curve_to(hx - hr[0] + 4, hy + 100, hx - 70, hy + hr[1] + 22, hx, hy + hr[1] + 24)
                cr.curve_to(hx + 70, hy + hr[1] + 22, hx + hr[0] - 4, hy + 100, hx + hr[0] - 4, hy - 4)
                cr.line_to(hx + hr[0] - 20, hy - 2)
                cr.curve_to(hx + hr[0] - 14, hy + 80, hx + 76, hy + 74, hx + 34, hy + 56)
                cr.curve_to(hx + 14, hy + 50, hx - 14, hy + 50, hx - 34, hy + 56)
                cr.curve_to(hx - 76, hy + 74, hx - hr[0] + 14, hy + 80, hx - hr[0] + 20, hy - 2)
                cr.close_path(); fill_ink(cr, self.c["beard"], lw=6)
                ell(cr, hx, hy + 72, 30, 14); col(cr, h("C98E6A")); cr.fill()   # lips area, slightly darker than skin
            self._face(cr, hx, hy - 8 if k == "husband" else hy, t, E, look, talk, 1.08 if k == "boy" else 1.0)
        if extra: extra(cr, hx, hy, hr)
        cr.restore()

# ---------- comic emoticons (drawn in local head space via extra=) ----------
def sweat(cr, hx, hy, hr, t=0):
    x, y = hx + hr[0] - 10, hy - hr[1] + 30 + (t * 30 % 20)
    cr.new_path(); cr.move_to(x, y - 26); cr.curve_to(x + 22, y + 4, x + 14, y + 24, x, y + 24); cr.curve_to(x - 14, y + 24, x - 22, y + 4, x, y - 26)
    fill_ink(cr, h("9FD6FF"), lw=5)
def anger(cr, hx, hy, hr, t=0):
    x, y = hx - hr[0] - 10, hy - hr[1] + 10; sc = 1 + 0.12 * math.sin(t * 14)
    for a in range(4):
        cr.save(); cr.translate(x, y); cr.rotate(a * math.pi / 2); cr.scale(sc, sc)
        stroke(cr, [(8, -26), (8, -8), (26, -8)], c=h("E0453A"), lw=9); cr.restore()
def sparkle(cr, x, y, r, a=1.0):
    cr.new_path()
    for i in range(8):
        ang = i * math.pi / 4; rad = r if i % 2 == 0 else r * 0.35
        (cr.move_to if i == 0 else cr.line_to)(x + rad * math.cos(ang), y + rad * math.sin(ang))
    cr.close_path(); col(cr, h("FFD54A"), a); cr.fill_preserve(); col(cr, INK, a); cr.set_line_width(4); cr.stroke()
def heart(cr, x, y, r, a=1.0):
    cr.new_path(); cr.move_to(x, y + r * 0.9)
    cr.curve_to(x - r * 1.4, y - r * 0.1, x - r * 0.6, y - r * 1.2, x, y - r * 0.4)
    cr.curve_to(x + r * 0.6, y - r * 1.2, x + r * 1.4, y - r * 0.1, x, y + r * 0.9); cr.close_path()
    col(cr, h("F07A8A"), a); cr.fill_preserve(); col(cr, INK, a); cr.set_line_width(5); cr.stroke()
def mark(cr, x, y, s="!", a=1.0):
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(90)
    cr.move_to(x, y); cr.text_path(s); col(cr, INK, a); cr.set_line_width(10); cr.stroke_preserve(); col(cr, h("FFD54A"), a); cr.fill()

# ---------- living room (matches the reference's cosy set) ----------
def living_room(cr, t, day=True, rug=True):
    wall = h("EBD9C1") if day else h("B9A48C")
    cr.rectangle(-600, -800, VW + 1200, 2000); col(cr, wall); cr.fill()
    cr.rectangle(-600, 1180, VW + 1200, 2200); col(cr, h("B98559") if day else h("8C6444")); cr.fill()
    for i in range(22):
        stroke(cr, [(-600, 1180 + i * 90), (VW + 600, 1180 + i * 90)], c=h("A07048") if day else h("74533A"), lw=3)
    stroke(cr, [(-600, 1180), (VW + 600, 1180)], lw=6)
    # window + curtains
    wx, wy, ww, wh = 330, 230, 420, 560
    rr(cr, wx, wy, ww, wh, 10); fill_ink(cr, h("F7C98B") if day else h("2E3A5E"))
    if not day:
        for i in range(12):
            ell(cr, wx + 30 + (i * 67) % 380, wy + 40 + (i * 131) % 300, 3, 3); col(cr, (1, 1, 0.85), 0.8); cr.fill()
    stroke(cr, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], lw=8); stroke(cr, [(wx, wy + wh * 0.45), (wx + ww, wy + wh * 0.45)], lw=8)
    stroke(cr, [(wx - 90, wy - 30), (wx + ww + 90, wy - 30)], c=h("8A5A3A"), lw=16)
    for sx, x0 in ((-1, wx - 80), (1, wx + ww - 40)):
        rr(cr, x0, wy - 30, 120, wh + 120, 30); fill_ink(cr, h("D9755A") if day else h("9E5544"))
    # bookshelf left
    rr(cr, 30, 420, 230, 640, 8); fill_ink(cr, h("8A5A3A"))
    for j in range(4):
        stroke(cr, [(30, 560 + j * 130), (260, 560 + j * 130)], lw=6)
        for b in range(5):
            bh_ = 80 + (b * 17 + j * 11) % 30
            rr(cr, 48 + b * 40, 560 + j * 130 - bh_ - 4, 30, bh_, 4); fill_ink(cr, (h("5E8FC9"), h("E0B04A"), h("6E8F5E"), h("C0574A"), h("EDE3D0"))[(b + j) % 5], lw=4)
    # lamp right + plant
    stroke(cr, [(930, 640), (930, 1160)], lw=8)
    cr.new_path(); cr.move_to(860, 640); cr.line_to(1000, 640); cr.line_to(960, 540); cr.line_to(900, 540); cr.close_path(); fill_ink(cr, h("F2D58A"))
    if not day:
        g = cairo.RadialGradient(930, 640, 0, 930, 640, 380); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.35); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        cr.set_source(g); cr.arc(930, 640, 380, 0, 2 * math.pi); cr.fill()
    rr(cr, 800, 1070, 90, 100, 12); fill_ink(cr, h("C8643C"))
    for k_ in range(5):
        a = -1.2 + k_ * 0.6; sw_ = math.sin(t * 1.4 + k_) * 3
        ell(cr, 845 + math.sin(a) * 60 + sw_, 1030 - math.cos(a) * 50, 26, 54); fill_ink(cr, h("5FA06A"), lw=5)
    # framed art
    rr(cr, 800, 300, 170, 140, 6); fill_ink(cr, h("FFFFFF"))
    cr.new_path(); cr.move_to(815, 425); cr.line_to(870, 350); cr.line_to(910, 395); cr.line_to(955, 340); cr.line_to(955, 425); cr.close_path(); col(cr, h("8FB59A")); cr.fill()
    if rug:
        ell(cr, 540, 1560, 470, 150); fill_ink(cr, h("C9584A") if day else h("9E4A3E"))
        ell(cr, 540, 1560, 400, 115); col(cr, h("E2A23C") if day else h("B48236"), 0.6); cr.set_line_width(8); cr.stroke()
    if not day:
        cr.rectangle(-600, -800, VW + 1200, 4200); col(cr, h("1B2240"), 0.16); cr.fill()

def sofa(cr, x, y, day=True):
    c = h("4E7EA0") if day else h("3E6480")
    rr(cr, x - 330, y - 260, 660, 200, 40); fill_ink(cr, c)
    rr(cr, x - 360, y - 120, 720, 150, 36); fill_ink(cr, c)
    for sx in (-1, 1): rr(cr, x + sx * 330 - 45, y - 170, 90, 210, 36); fill_ink(cr, c)
    rr(cr, x - 250, y - 230, 120, 90, 24); fill_ink(cr, h("F2D58A"))

def toy_car(cr, x, y, s=1.0, t=0.0, spin=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rr(cr, -60, -40, 120, 46, 14); fill_ink(cr, h("E0453A"), lw=5)
    rr(cr, -32, -68, 64, 34, 10); fill_ink(cr, h("BFE3F5"), lw=5)
    for wx in (-34, 34):
        ell(cr, wx, 8, 16, 16); fill_ink(cr, h("2A2A2A"), lw=4)
        ell(cr, wx + 4 * math.cos(spin), 8 + 4 * math.sin(spin), 4, 4); col(cr, (0.8, 0.8, 0.8)); cr.fill()
    cr.restore()

def basket(cr, x, y, full=0.0):
    rr(cr, x - 110, y - 90, 220, 110, 18); fill_ink(cr, h("C99A5A"))
    for i in range(5): stroke(cr, [(x - 100 + i * 50, y - 88), (x - 100 + i * 50, y + 16)], c=h("A07840"), lw=4)
    if full > 0.5:
        ell(cr, x - 40, y - 96, 26, 22); fill_ink(cr, h("5FA06A"), lw=5); rr(cr, x + 10, y - 124, 50, 44, 8); fill_ink(cr, h("4A7FD0"), lw=5)
