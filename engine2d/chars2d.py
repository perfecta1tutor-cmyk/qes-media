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
                 cap=False, seed=1, age="adult", scarf_trim="#D9C7A8"):
        self.kind, self.skin, self.top, self.hijab, self.hair = kind, SKINS[skin], h(top), h(hijab), h(hair)
        self.beard, self.cap, self.seed, self.age, self.trim = beard, cap, seed, age, h(scarf_trim)

    def draw(self, cr, x, y, s, t, expr="neutral", expr2=None, ek=0.0, talk=0.0, look=(0, 0),
             arms=None, tilt=0.0, tears=0.0):
        """x,y = centre of the chin line; s = scale (1 ~ head 240px tall). talk 0..1 = mouth open amount.
        arms: dict L/R -> list of points (elbow, hand) in local units relative to shoulder, or None for down."""
        E = mix_expr(expr, expr2, ek) if expr2 else EXPR[expr]
        child = self.age == "child"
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
        if self.kind == "woman":   # hijab drape over shoulders/chest
            cr.new_path(); cr.move_to(-105, -40); cr.curve_to(-150, 60, -130, body_y + 120, -60, body_y + 175)
            cr.line_to(60, body_y + 175); cr.curve_to(130, body_y + 120, 150, 60, 105, -40); cr.close_path()
            col(cr, self.hijab); cr.fill_preserve(); outline(cr)
            line(cr, [(-60, body_y + 172), (60, body_y + 172)], self.trim, 6)
        else:
            # collar
            cr.new_path(); cr.move_to(-38, body_y - 8); cr.line_to(0, body_y + 40); cr.line_to(38, body_y - 8)
            col(cr, shade(top, 0.8)); cr.set_line_width(7); cr.stroke()
        # ---- arms ----
        arms = arms or {}
        for side, sx in (("L", -1), ("R", 1)):
            shx, shy = sx * (sw - 22), body_y + 35
            pts = arms.get(side)
            if pts is None:
                pts = [(sx * 25, 160), (sx * 30, 330)]
            p = [(shx, shy)] + [(shx + px, shy + py) for px, py in pts]
            line(cr, p, INK, 66, 0.9); line(cr, p, shade(top, 0.95) if self.kind != "woman" else self.top, 56)
            hx, hy = p[-1]
            ellipse(cr, hx, hy, 30, 34, self.skin); ellipse(cr, hx, hy, 30, 34, INK, 0.9, False, 5)
        # ---- neck ----
        if self.kind != "woman":
            rect(cr, -28, -30, 56, 70, shade(self.skin, 0.88))
        # ---- head ----
        hw, hh = (108, 125) if not child else (100, 112)
        hy = -140
        if self.kind == "woman":   # hijab back/frame
            ellipse(cr, 0, hy - 8, hw + 34, hh + 40, self.hijab); ellipse(cr, 0, hy - 8, hw + 34, hh + 40, INK, 0.9, False, 5)
        elif self.kind in ("man", "boy"):
            ellipse(cr, -hw + 4, hy + 5, 20, 28, self.skin); ellipse(cr, hw - 4, hy + 5, 20, 28, self.skin)
            ellipse(cr, -hw + 4, hy + 5, 20, 28, INK, 0.9, False, 4); ellipse(cr, hw - 4, hy + 5, 20, 28, INK, 0.9, False, 4)
        elif self.kind == "girl":
            ellipse(cr, 0, hy - 10, hw + 22, hh + 20, self.hair)
        ellipse(cr, 0, hy, hw, hh, self.skin); ellipse(cr, 0, hy, hw, hh, INK, 0.9, False, 5)
        # hair / cap / hijab front band
        if self.kind == "woman":
            # one continuous hijab: everything above the hairline is fabric (no forehead/hair gap)
            def edge():
                cr.move_to(-hw - 1, hy - 4); cr.curve_to(-hw + 6, hy - 52, -62, hy - 80, 0, hy - 80)
                cr.curve_to(62, hy - 80, hw - 6, hy - 52, hw + 1, hy - 4)
            cr.new_path(); edge(); cr.line_to(hw + 8, hy - 8)
            cr.curve_to(hw + 8, hy - 100, 66, hy - hh - 10, 0, hy - hh - 10)
            cr.curve_to(-66, hy - hh - 10, -hw - 8, hy - 100, -hw - 8, hy - 8); cr.close_path()
            col(cr, self.hijab); cr.fill()
            cr.new_path(); edge(); outline(cr, lw=5)
            cr.new_path(); cr.move_to(-70, hy - 92); cr.curve_to(-30, hy - 118, 40, hy - 116, 84, hy - 78)
            col(cr, shade(self.hijab, 0.82), 0.8); cr.set_line_width(4); cr.stroke()   # soft fabric fold
        elif self.kind in ("man", "boy"):
            cr.new_path(); cr.arc(0, hy - 8, hw + 2, math.pi * 1.0, math.pi * 2.0)
            cr.curve_to(hw, hy - 40, 60, hy - 85, 0, hy - 70); cr.curve_to(-60, hy - 85, -hw, hy - 40, -hw - 2, hy - 8)
            col(cr, self.hair); cr.fill()
            if self.cap:
                cr.new_path(); cr.move_to(-hw + 6, hy - 60); cr.curve_to(-hw + 10, hy - 140, hw - 10, hy - 140, hw - 6, hy - 60)
                cr.close_path(); col(cr, h("FFFFFF")); cr.fill_preserve(); outline(cr, lw=4)
        elif self.kind == "girl":
            cr.new_path(); cr.arc(0, hy - 6, hw + 4, math.pi, 2 * math.pi); cr.close_path(); col(cr, self.hair); cr.fill()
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
            # brows: inner raise / outer raise
            ir, orr = E["brow"]; sxn = -1 if ex < 0 else 1
            inner = (ex - sxn * 16, ey - 40 - ir); outer = (ex + sxn * 22, ey - 38 - orr)
            line(cr, [inner, ((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - 4), outer], self.hair if self.kind != "woman" else INK, 8)
        # tears
        if tears > 0:
            for ex in (-42, 42):
                ty = hy + 22 + (t * 60 % 60)
                ellipse(cr, ex + (-14 if ex < 0 else 14), ty, 7, 11, h("9FD6FF"), 0.85 * tears)
        # nose
        line(cr, [(0, hy + 10), (-6, hy + 34), (4, hy + 38)], shade(self.skin, 0.7), 4)
        # beard
        if self.kind == "man" and self.beard:
            bc = self.hair
            cr.new_path(); cr.move_to(-hw - 2, hy - 8)
            cr.curve_to(-hw + 2, hy + 70, -70, hy + hh + 40, 0, hy + hh + 34)
            cr.curve_to(70, hy + hh + 40, hw - 2, hy + 70, hw + 2, hy - 8)
            cr.line_to(hw - 16, hy - 6); cr.curve_to(hw - 22, hy + 46, 60, hy + 40, 34, hy + 50)
            cr.curve_to(14, hy + 44, -14, hy + 44, -34, hy + 50)
            cr.curve_to(-60, hy + 40, -hw + 22, hy + 46, -hw + 16, hy - 6); cr.close_path()
            col(cr, bc); cr.fill_preserve(); outline(cr, lw=5)
            for k in range(5):
                xx = -50 + k * 25; line(cr, [(xx, hy + 92), (xx + 4, hy + 112)], shade(bc, 1.9), 3, 0.5)
        # mouth
        curve, mw, mopen = E["mouth"]
        mo = mopen + talk * 16
        my = hy + 68; w2 = 26 * mw
        if mo > 2:
            cr.new_path(); cr.move_to(-w2, my); cr.curve_to(-w2 / 2, my + curve * 0.6 - 2, w2 / 2, my + curve * 0.6 - 2, w2, my)
            cr.curve_to(w2 / 2, my + mo + curve * 0.3, -w2 / 2, my + mo + curve * 0.3, -w2, my); cr.close_path()
            col(cr, h("7A2E2E")); cr.fill_preserve()
            if self.kind == "man" and self.beard: col(cr, h("D98A78")); cr.set_line_width(7); cr.stroke()
            else: outline(cr, lw=4)
        else:
            bearded = self.kind == "man" and self.beard
            if bearded:   # lips stay visible on top of the beard
                line(cr, [(-w2, my), (0, my + curve), (w2, my)], h("D98A78"), 9)
            else:
                line(cr, [(-w2, my), (0, my + curve), (w2, my)], INK, 5)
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
