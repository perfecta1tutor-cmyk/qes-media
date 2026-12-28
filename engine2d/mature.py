"""Mature (adult-proportion) variant of the approved chibi cast for couples topics: head ~1:4, longer torso/legs, same outlines, faces, beard and hijab."""
from chibi import *

class MaturePerson(Person):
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
            hx, hy, hr = 0, (-735 if k == "wife" else -705) + br, (118, 126); sh_y = -585 + br; hipy = -280; sw = 88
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
        bh = (hipy + 20) - sh_y if k != "wife" else 330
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
            pts = arms.get(side) or [(sx * 22, 150), (sx * 18, 290)] if k != "boy" else arms.get(side) or [(sx * 16, 90), (sx * 14, 170)]
            if callable(pts): pts = pts(t)
            el = (sh[0] + pts[0][0], sh[1] + pts[0][1]); hd = (sh[0] + pts[1][0], sh[1] + pts[1][1])
            self._arm(cr, sh, el, hd, sleeve, 44 if k != "boy" else 36)
        HS = 0.74; cr.save(); cr.translate(hx, hy + 40); cr.scale(HS, HS); cr.translate(-hx, -(hy + 40))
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
        cr.restore()

