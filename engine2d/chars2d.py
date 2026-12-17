"""QES 2D story engine (cairo): front-facing characters + vertical scenes. 1080x1920.
Characters are drawn waist-up (or full) with expressive faces, blinking, lip-flap while talking, breathing."""
import math, random
import cairo

VW, VH = 1080, 1920

def h(c): c = c.lstrip("#"); return tuple(int(c[i:i+2], 16) / 255 for i in (0, 2, 4))
def lerp(a, b, k): return a + (b - a) * k
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3
def inout(t): t = clamp(t); return t * t * (3 - 2 * t)
def col(cr, c, a=1): cr.set_source_rgba(*c, a)
def shade(c, k): return tuple(clamp(v * k) for v in c)

def rrect(cr, x, y, w, hh, r, c, a=1, fill=True, lw=3):
    r = min(r, w / 2, hh / 2); cr.new_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + hh - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + hh - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()
    col(cr, c, a)
    if fill: cr.fill()
    else: cr.set_line_width(lw); cr.stroke()
def rect(cr, x, y, w, hh, c, a=1): cr.rectangle(x, y, w, hh); col(cr, c, a); cr.fill()
def ellipse(cr, x, y, rx, ry, c, a=1, fill=True, lw=3):
    cr.save(); cr.translate(x, y); cr.scale(rx, ry); cr.new_path(); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
    col(cr, c, a)
    if fill: cr.fill()
    else: cr.set_line_width(lw); cr.stroke()
def glow(cr, x, y, r, c, a=0.5):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *c, a); g.add_color_stop_rgba(1, *c, 0)
    cr.set_source(g); cr.arc(x, y, r, 0, 2 * math.pi); cr.fill()
def vgrad(cr, x, y, w, hh, c1, c2):
    g = cairo.LinearGradient(0, y, 0, y + hh); g.add_color_stop_rgb(0, *c1); g.add_color_stop_rgb(1, *c2)
    cr.rectangle(x, y, w, hh); cr.set_source(g); cr.fill()
def line(cr, pts, c, lw, a=1):
    cr.new_path(); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    col(cr, c, a); cr.stroke()
def outline(cr, c=(0.16, 0.12, 0.10), lw=5, a=0.9):
    col(cr, c, a); cr.set_line_width(lw); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()

INK = h("2A1F1A")
SKINS = dict(light=h("E9B996"), medium=h("C99572"), tan=h("B07A55"))

# ---------- expressions ----------
# brow: (inner_raise, outer_raise) in px; mouth: (curve, width, open)
EXPR = {
    "neutral": dict(brow=(0, 0), mouth=(4, 1.0, 0), lid=0.0),
    "calm": dict(brow=(-2, 2), mouth=(10, 1.0, 0), lid=0.25),
    "smile": dict(brow=(-3, 4), mouth=(18, 1.15, 0), lid=0.15),
    "worried": dict(brow=(14, -6), mouth=(-8, 0.85, 0), lid=0.05),
    "sad": dict(brow=(18, -8), mouth=(-14, 0.8, 0), lid=0.35),
    "crying": dict(brow=(20, -10), mouth=(-16, 0.9, 10), lid=0.45),
    "stressed": dict(brow=(10, -12), mouth=(-6, 0.7, 0), lid=0.1),
    "angry": dict(brow=(-12, 8), mouth=(-10, 0.9, 4), lid=0.1),
    "surprised": dict(brow=(10, 10), mouth=(0, 0.6, 14), lid=0.0),
    "peaceful": dict(brow=(-2, 2), mouth=(8, 0.9, 0), lid=1.0),   # eyes closed, gentle smile
}

def mix_expr(a, b, k):
    A, B = EXPR[a], EXPR[b]
    return dict(brow=tuple(lerp(x, y, k) for x, y in zip(A["brow"], B["brow"])),
                mouth=tuple(lerp(x, y, k) for x, y in zip(A["mouth"], B["mouth"])), lid=lerp(A["lid"], B["lid"], k))

def blink(t, seed=0):
    """0..1 lid closure from automatic blinking."""
    period = 3.2 + (seed % 5) * 0.37
    ph = (t + seed * 0.71) % period
    return max(0.0, 1 - abs(ph - 0.09) / 0.09) if ph < 0.18 else 0.0

# ---------- character ----------
class Person:
    def __init__(self, kind="man", skin="medium", top="#5E8FC9", hijab="#F1E6D2", hair="#2B211C", beard=True,
                 cap=False, seed=1, age="adult", scarf_trim="#D9C7A8", glasses=False):
        self.glasses = glasses
        self.kind, self.skin, self.top, self.hijab, self.hair = kind, SKINS[skin], h(top), h(hijab), h(hair)
        self.beard, self.cap, self.seed, self.age, self.trim = beard, cap, seed, age, h(scarf_trim)

    def _hijab(self, cr, sw, by, hy, hw, hh):
        """one piece of cloth: over the head, close round the face, falling over the shoulders and chest"""
        c = self.hijab; a, sh = hw + 24, sw + 12
        cr.new_path(); cr.move_to(0, hy - hh - 24)
        cr.curve_to(a * .72, hy - hh - 24, a, hy - 70, a, hy + 6); cr.curve_to(a, hy + 78, a - 24, hy + 104, a - 10, by - 12)
        cr.curve_to(a + 14, by - 4, sh + 10, by - 2, sh + 12, by + 100); cr.curve_to(sh - 40, by + 150, 60, by + 182, 0, by + 182)
        cr.curve_to(-60, by + 182, -sh + 40, by + 150, -sh - 12, by + 100); cr.curve_to(-sh - 10, by - 2, -a - 14, by - 4, -a + 10, by - 12)
        cr.curve_to(-a + 24, hy + 104, -a, hy + 78, -a, hy + 6); cr.curve_to(-a, hy - 70, -a * .72, hy - hh - 24, 0, hy - hh - 24); cr.close_path()
        col(cr, c); cr.fill_preserve(); outline(cr)
        ellipse(cr, 0, hy + 6, hw, hh - 3, shade(c, .87))                       # soft inner edge round the face
        cr.set_line_cap(cairo.LINE_CAP_ROUND); d = shade(c, .78)
        for p in (((-a + 26, hy + 96), (-60, by + 40), (40, by + 70), (sh - 34, by + 84)), ((-a + 34, hy + 128), (-50, by + 80), (20, by + 118), (sh - 76, by + 124)),
                  ((a - 24, hy + 104), (70, by + 24), (40, by + 36), (6, by + 46)), ((-hw * .55, hy - hh + 2), (-30, hy - hh - 10), (30, hy - hh - 10), (hw * .5, hy - hh + 6))):
            cr.new_path(); cr.move_to(*p[0]); cr.curve_to(*p[1], *p[2], *p[3]); col(cr, d); cr.set_line_width(5); cr.stroke()

    def draw(self, cr, x, y, s, t, expr="neutral", expr2=None, ek=0.0, talk=0.0, look=(0, 0),
             arms=None, tilt=0.0, tears=0.0):
        """x,y = centre of the chin line; s = scale (1 ~ head 240px tall). talk 0..1 = mouth open amount.
        arms: dict L/R -> list of points (elbow, hand) in local units relative to shoulder, or None for down."""
        E = mix_expr(expr, expr2, ek) if expr2 else EXPR[expr]
        child = self.age == "child"
        if self.kind == "woman": E = dict(E, brow=tuple(v * .6 for v in E["brow"]))   # brows stay inside the hijab opening
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        br = math.sin(t * 2.1 + self.seed) * 3  # breathing
        cr.rotate(tilt)
        # ---- body (waist up) ----
        sw = 150 if not child else 105        # half shoulder width
        top = self.top if self.kind != "woman" else self.top
        body_y = 40 + br
        cr.new_path()
        cr.move_to(-sw, body_y + 70); cr.curve_to(-sw, body_y + 10, -60, body_y - 5, -40, body_y - 10)
        cr.line_to(40, body_y - 10); cr.curve_to(60, body_y - 5, sw, body_y + 10, sw, body_y + 70)
        cr.line_to(sw + 25, body_y + 600); cr.line_to(-sw - 25, body_y + 600); cr.close_path()
        col(cr, top); cr.fill_preserve(); outline(cr)
        if self.kind != "woman":
            # collar
            cr.new_path(); cr.move_to(-38, body_y - 8); cr.line_to(0, body_y + 40); cr.line_to(38, body_y - 8)
            col(cr, shade(top, 0.8)); cr.set_line_width(7); cr.stroke()
        # ---- arms ----
        arms = arms or {}
        hands = []
        for side, sx in (("L", -1), ("R", 1)):
            shx, shy = sx * (sw - 22), body_y + 35
            pts = arms.get(side)
            if pts is None:
                pts = [(sx * 25, 160), (sx * 30, 330)]
            p = [(shx, shy)] + [(shx + px, shy + py) for px, py in pts]
            line(cr, p, INK, 66, 0.9); line(cr, p, shade(top, 0.95) if self.kind != "woman" else self.top, 56)
            hands.append(p[-1])
        hw, hh = (108, 125) if not child else (100, 112)
        if self.kind == "woman": self._hijab(cr, sw, body_y, -140, hw, hh)
        for hx, hy in hands:
            ellipse(cr, hx, hy, 30, 34, self.skin); ellipse(cr, hx, hy, 30, 34, INK, 0.9, False, 5)
        # ---- neck ----
        if self.kind != "woman":
            rect(cr, -28, -30, 56, 70, shade(self.skin, 0.88))
        # ---- head ----
        hw, hh = (108, 125) if not child else (100, 112)
        hy = -140
        if self.kind == "woman":
            pass
        elif self.kind in ("man", "boy"):
            ellipse(cr, -hw + 4, hy + 5, 20, 28, self.skin); ellipse(cr, hw - 4, hy + 5, 20, 28, self.skin)
            ellipse(cr, -hw + 4, hy + 5, 20, 28, INK, 0.9, False, 4); ellipse(cr, hw - 4, hy + 5, 20, 28, INK, 0.9, False, 4)
        elif self.kind == "girl":
            ellipse(cr, 0, hy - 10, hw + 22, hh + 20, self.hair)
        if self.kind == "woman":   # the face sits inside the hijab opening, chin softly covered
            ellipse(cr, 0, hy + 8, hw - 11, hh - 14, self.skin); ellipse(cr, 0, hy + 8, hw - 11, hh - 14, INK, 0.9, False, 5)
        else:
            ellipse(cr, 0, hy, hw, hh, self.skin); ellipse(cr, 0, hy, hw, hh, INK, 0.9, False, 5)
        # hair / cap / hijab front band
        if self.kind == "woman":
            pass
        elif self.kind in ("man", "boy"):
            cr.save(); cr.translate(0, hy - 8); cr.scale(hw + 2, hh - 4); cr.new_path(); cr.arc(0, 0, 1, math.pi, 2 * math.pi); cr.restore()
            cr.curve_to(hw, hy - 40, 60, hy - 85, 0, hy - 70); cr.curve_to(-60, hy - 85, -hw, hy - 40, -hw - 2, hy - 8)
            col(cr, self.hair); cr.fill()
            if self.cap:
                cr.new_path(); cr.move_to(-hw + 6, hy - 60); cr.curve_to(-hw + 10, hy - 140, hw - 10, hy - 140, hw - 6, hy - 60)
                cr.close_path(); col(cr, h("FFFFFF")); cr.fill_preserve(); outline(cr, lw=4)
        elif self.kind == "girl":
            cr.new_path(); cr.arc(0, hy - 6, hw + 4, math.pi, 2 * math.pi)   # fringe ends above the brows so eyes stay clear
            cr.curve_to(hw - 8, hy - 44, 60, hy - 62, 0, hy - 58); cr.curve_to(-60, hy - 62, -hw + 8, hy - 44, -hw - 4, hy - 6); cr.close_path(); col(cr, self.hair); cr.fill()
        # cheeks
        ellipse(cr, -62, hy + 38, 20, 12, h("E58F80"), 0.35); ellipse(cr, 62, hy + 38, 20, 12, h("E58F80"), 0.35)
        # eyes
        lx, ly = look
        lid = clamp(max(E["lid"], blink(t, self.seed)))
        for ex in (-42, 42):
            ey = hy - 8
            if lid > 0.85:   # closed: soft lash curve only
                line(cr, [(ex - 18, ey + 2), (ex, ey + 9), (ex + 18, ey + 2)], INK, 5)
                ir, orr = E["brow"]; sxn = -1 if ex < 0 else 1
                inner = (ex - sxn * 16, ey - 40 - ir); outer = (ex + sxn * 22, ey - 38 - orr)
                line(cr, [inner, ((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - 4), outer], self.hair if self.kind != "woman" else INK, 8)
                continue
            ellipse(cr, ex, ey, 21, 25, h("FFFFFF"))
            ellipse(cr, ex + lx * 6, ey + 3 + ly * 5, 12, 14, INK)
            ellipse(cr, ex + lx * 6 + 4, ey - 3 + ly * 5, 4, 4, h("FFFFFF"))
            if lid > 0.02:   # upper lid
                cr.save(); cr.translate(ex, ey); cr.scale(21, 25); cr.new_path(); cr.arc(0, 0, 1.02, 0, 2 * math.pi); cr.restore(); cr.clip()
                rect(cr, ex - 24, ey - 28, 48, 56 * lid + 1, self.skin)
                if lid > 0.6:
                    line(cr, [(ex - 18, ey - 28 + 56 * lid - 2), (ex, ey - 28 + 56 * lid + 4), (ex + 18, ey - 28 + 56 * lid - 2)], INK, 4)
                cr.reset_clip()
            ellipse(cr, ex, ey, 21, 25, INK, 0.9, False, 4)
            if self.kind in ("woman", "girl"):
                q = -1 if ex < 0 else 1; line(cr, [(ex + q * 18, ey - 14), (ex + q * 29, ey - 22)], INK, 5)
            # brows: inner raise / outer raise
            ir, orr = E["brow"]; sxn = -1 if ex < 0 else 1
            inner = (ex - sxn * 16, ey - 40 - ir); outer = (ex + sxn * 22, ey - 38 - orr)
            line(cr, [inner, ((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - 4), outer], self.hair if self.kind != "woman" else INK, 8)
        # tears
        if tears > 0:
            for ex in (-42, 42):
                ty = hy + 22 + (t * 60 % 60)
                ellipse(cr, ex + (-14 if ex < 0 else 14), ty, 7, 11, h("9FD6FF"), 0.85 * tears)
        if self.glasses:
            for ex in (-42, 42): ellipse(cr, ex, hy - 6, 33, 33, h("5B4A3F"), 1, False, 6)
            line(cr, [(-9, hy - 8), (9, hy - 8)], h("5B4A3F"), 6)
        # nose
        cr.new_path(); cr.move_to(-9, hy + 30); cr.curve_to(-7, hy + 40, 8, hy + 40, 10, hy + 30)
        col(cr, shade(self.skin, 0.68)); cr.set_line_width(5); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        # beard: one full shape that follows the jaw and joins the moustache (never a band across the mouth)
        bearded = self.kind == "man" and self.beard
        if bearded:
            cr.new_path(); cr.move_to(-hw - 1, hy + 2)
            cr.curve_to(-hw + 2, hy + 80, -66, hy + hh + 14, 0, hy + hh + 14); cr.curve_to(66, hy + hh + 14, hw - 2, hy + 80, hw + 1, hy + 2)
            cr.curve_to(hw - 12, hy + 34, hw - 22, hy + 54, 58, hy + 56); cr.curve_to(40, hy + 57, 26, hy + 45, 0, hy + 48)
            cr.curve_to(-26, hy + 45, -40, hy + 57, -58, hy + 56); cr.curve_to(-hw + 22, hy + 54, -hw + 12, hy + 34, -hw - 1, hy + 2); cr.close_path()
            col(cr, self.hair); cr.fill()
        # mouth: a soft curve, lips lighter than the beard so the mouth stays clear
        curve, mw, mopen = E["mouth"]
        mo = mopen + talk * 16
        my = hy + (76 if bearded else 66); w2 = 27 * mw
        lip = h("D98A78") if bearded else tuple(a * .55 + b * .45 for a, b in zip(h("9C3F3A"), self.skin))
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.new_path()
        if mo > 2:
            cr.move_to(-w2, my); cr.curve_to(-w2 * .5, my + curve * .5 - 3, w2 * .5, my + curve * .5 - 3, w2, my)
            cr.curve_to(w2 * .7, my + mo * 1.35 + curve * .5, -w2 * .7, my + mo * 1.35 + curve * .5, -w2, my); cr.close_path()
            col(cr, h("6E2328")); cr.fill_preserve(); col(cr, lip); cr.set_line_width(7); cr.stroke()
        else:
            cr.move_to(-w2, my); cr.curve_to(-w2 * .5, my + curve * 1.2, w2 * .5, my + curve * 1.2, w2, my); col(cr, lip); cr.set_line_width(8); cr.stroke()
        cr.restore()

def arm_phone_ear(side="R"):   # hand at the side of the head
    sx = 1 if side == "R" else -1
    return [(sx * 40, 120), (sx * -10, -175)]
def arm_hold_front(side="R", h_=0):
    sx = 1 if side == "R" else -1
    return [(sx * 20, 170), (sx * -60, 120 + h_)]
def arm_raise_dua(side="R"):   # hands raised in front, palms up (du'a)
    sx = 1 if side == "R" else -1
    return [(sx * 30, 150), (sx * -70, 60)]
def arm_point(side="R"):
    sx = 1 if side == "R" else -1
    return [(sx * 90, 60), (sx * 190, -20)]
def arm_wash(t, side="R"):
    sx = 1 if side == "R" else -1
    w = math.sin(t * 9) * 14 * sx
    return [(sx * 20, 170), (sx * -45 + w, 250)]

def phone(cr, x, y, s=1.0, rot=0.0, lit=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rrect(cr, -32, -60, 64, 120, 12, h("111318")); rrect(cr, -26, -52, 52, 100, 8, h("9FD6FF"), 0.5 + 0.5 * lit)
    cr.restore()
    glow(cr, x, y, 90 * s, h("9FD6FF"), 0.18 * lit)

def arm_fold(side="R"):   # hands folded on the chest (qiyam)
    sx = 1 if side == "R" else -1
    return [(sx * 20, 150), (sx * -110, 100)]

def envelope(wav, fps=25):
    import numpy as np, subprocess
    x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', wav, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'],
                                     capture_output=True).stdout, np.float32)
    n = 16000 // fps; m = len(x) // n
    e = np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)); e = e / (e.max() + 1e-6)
    return np.clip((e - 0.08) * 1.6, 0, 1)
