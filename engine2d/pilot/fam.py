"""'Papa, Don't Go!' in the faceless story style (warm dark room, one wide shot, full-body figures, big captions).
Audio = abi_mix.wav / abi_T.json (Sarah narration + the son's real voice and crying + foley).
python3 fam.py stills out.jpg t... | render out.mp4"""
import sys, subprocess, random, json, math
from multiprocessing import Pool
import cairo
from PIL import Image, ImageDraw, ImageFont
from cast3 import h, lerp, cl, seg, spring, path, paint, stroke, ell, glow, sh, mix
from gentle import surf, img, vg, rr, dust, cam, F, vignette, blur

import os
J = json.load(open(os.environ.get("TJSON", "abi_T.json"))); T = J["T"]; D = J["D"]
FONT = "/home/claude/g13/lib/fonts/"
LORA = lambda s: ImageFont.truetype(FONT + "Lora.ttf", s)
AMI = lambda s: ImageFont.truetype(FONT + "Amiri-Bold.ttf", s)
CREAM, CREAM_D, GOLD = h("F2E3C6"), h("D9C39C"), h("E9B862")
SKIN, HAIR_C, KTEE = h("D9A57A"), h("2B1E18"), h("F3C45A")
FLOOR = 1560

# ---------- figures: faceless, full body ----------
def ik(a, tgt, l1, l2, bend=1):
    dx, dy = tgt[0] - a[0], tgt[1] - a[1]; d = max(1e-3, min(math.hypot(dx, dy), l1 + l2 - 1e-3))
    ang = math.atan2(dy, dx); c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); c = max(-1, min(1, c)); off = math.acos(c) * bend
    return (a[0] + l1 * math.cos(ang - off), a[1] + l1 * math.sin(ang - off))
def limb(cr, pts, col, w):
    stroke(cr, pts, sh(col, .55), w + 7); stroke(cr, pts, col, w)
def head(cr, x, y, r, kid=False, tilt=0.):
    cr.save(); cr.translate(x, y); cr.rotate(tilt)
    ell(cr, 0, 0, r, r * 1.05); paint(cr, SKIN, lw=3, hi=1.12, lo=.82)
    cr.new_path(); cr.arc(0, -r * .05, r * 1.02, math.pi * (1.02 if kid else 1.06), math.pi * (1.98 if kid else 1.94)); cr.close_path(); cr.set_source_rgb(*HAIR_C); cr.fill()
    if kid:
        for q in (-.5, 0, .5): ell(cr, q * r * .7, -r * .55, r * .32, r * .22); cr.set_source_rgb(*HAIR_C); cr.fill()
    cr.restore()
def figure(cr, P, kid=False):
    """P: dict of joints. Draw back limbs, torso, front limbs, head."""
    s = P["s"]; lw = (40 if not kid else 30) * s; aw = (30 if not kid else 24) * s
    top = CREAM if not kid else KTEE; leg = CREAM_D if not kid else h("6F93C9")
    for side in ("b", "f"):
        limb(cr, [P["hip"], P["knee_" + side], P["foot_" + side]], leg, lw)
        ell(cr, P["foot_" + side][0] + P["dir"] * 12 * s, P["foot_" + side][1] + 4 * s, 26 * s, 12 * s); paint(cr, sh(leg, .6), lw=2)
        if side == "b": limb(cr, [P["sh"], P["elb_b"], P["hand_b"]], top if kid else CREAM, aw); ell(cr, *P["hand_b"], 15 * s, 15 * s); paint(cr, SKIN, lw=2)
    hx, hy = P["hip"]; sx, sy = P["sh"]; w1 = (62 if not kid else 52) * s; w0 = (54 if not kid else 50) * s
    path(cr, [(sx - w1, sy + 8 * s), (sx + w1, sy + 8 * s), (hx + w0, hy + 10 * s), (hx - w0, hy + 10 * s)], ten=.35); paint(cr, top, lw=3, hi=1.08, lo=.84)
    if kid:
        cr.save(); path(cr, [(sx - w1, sy + 8 * s), (sx + w1, sy + 8 * s), (hx + w0, hy + 10 * s), (hx - w0, hy + 10 * s)], ten=.35); cr.clip()
        for f in (.35, .65): yy = lerp(sy, hy, f); cr.rectangle(hx - 200 * s, yy, 400 * s, 12 * s); cr.set_source_rgba(*h("E9876B"), .9); cr.fill()
        cr.restore()
    head(cr, P["head"][0], P["head"][1], (54 if not kid else 50) * s, kid, P.get("htilt", 0.))
    limb(cr, [P["sh"], P["elb_f"], P["hand_f"]], top if kid else CREAM, aw); ell(cr, *P["hand_f"], 15 * s, 15 * s); paint(cr, SKIN, lw=2)
def body(x, y, s, kid=False, d=1, pose="stand", k=0., ph=0., hands=None, lift=None, htilt=0.):
    """joint positions. y = ground (feet). kid has a bigger head, shorter body."""
    L = dict(thigh=190, shin=190, up=150, fore=140, hipy=400, shy=640, heady=735) if not kid else dict(thigh=78, shin=72, up=62, fore=58, hipy=160, shy=252, heady=320)
    for kk in ("thigh", "shin", "up", "fore", "hipy", "shy", "heady"): L[kk] *= s
    P = dict(s=s, dir=d, htilt=htilt)
    hip = (x, y - L["hipy"]); shl = (x, y - L["shy"]); hd = (x, y - L["heady"])
    if pose == "walk":
        bob = abs(math.sin(ph)) * 6 * s; hip = (x, hip[1] - bob); shl = (x, shl[1] - bob); hd = (x, hd[1] - bob)
        for side, q in (("f", 1), ("b", -1)):
            a = math.sin(ph) * .45 * q; ft = (x + d * math.sin(a) * (L["thigh"] + L["shin"]) * .9, y - max(0, math.cos(ph * 1 + (0 if q > 0 else math.pi))) * 18 * s)
            P["foot_" + side] = ft; P["knee_" + side] = ik(hip, ft, L["thigh"], L["shin"], -d)
    elif pose == "kneel":     # k: 0 standing -> 1 kneeling on one knee
        drop = (L["hipy"] - L["thigh"] * .75) * k; hip = (x, hip[1] + drop); shl = (x - d * 10 * s * k, shl[1] + drop); hd = (x - d * 8 * s * k, hd[1] + drop)
        for side, fx, kx in (("f", 40, 150), ("b", -50, 110)):     # a compact crouch: feet under him, knees forward
            ft = (x + d * fx * s, y); kn = (x + d * kx * s * k + (ft[0] - x) * (1 - k), lerp((hip[1] + ft[1]) / 2, hip[1] + 20 * s, k))
            P["foot_" + side] = ft; P["knee_" + side] = kn
    elif pose == "sit":       # sitting on the floor, legs forward
        hip = (x, y - 40 * s * (2.6 if kid else 1)); shl = (x - d * 10 * s, hip[1] - (L["shy"] - L["hipy"])); hd = (shl[0] - d * 4 * s, hip[1] - (L["heady"] - L["hipy"]))
        P["knee_f"] = (x + d * L["thigh"] * .9, hip[1] - 50 * s); P["foot_f"] = (P["knee_f"][0] + d * L["shin"] * .8, y)
        P["knee_b"] = (x + d * L["thigh"] * .8, hip[1] - 30 * s); P["foot_b"] = (P["knee_b"][0] + d * L["shin"] * .85, y)
    elif pose == "sitdown":   # kid sitting on the floor by the door, knees up
        hip = (x, y - 26 * s); shl = (x + d * 6 * s, hip[1] - (L["shy"] - L["hipy"])); hd = (shl[0], hip[1] - (L["heady"] - L["hipy"]))
        P["knee_f"] = (x + d * 50 * s, hip[1] - 70 * s); P["foot_f"] = (x + d * 90 * s, y); P["knee_b"] = (x + d * 40 * s, hip[1] - 60 * s); P["foot_b"] = (x + d * 80 * s, y)
    if lift is not None:      # kid carried: whole body placed at `lift` (hip position), legs hanging
        hx, hy_ = lift; dx, dy = hx - hip[0], hy_ - hip[1]; hip = (hx, hy_); shl = (shl[0] + dx, shl[1] + dy); hd = (hd[0] + dx, hd[1] + dy)
        P["knee_f"] = (hx + d * 40 * s, hy_ + 50 * s); P["foot_f"] = (hx + d * 30 * s, hy_ + 120 * s); P["knee_b"] = (hx + d * 20 * s, hy_ + 55 * s); P["foot_b"] = (hx + d * 5 * s, hy_ + 125 * s)
    if "foot_f" not in P:
        for side, q in (("f", 1), ("b", -1)):
            ft = (x + q * 26 * s * d, y); P["foot_" + side] = ft; P["knee_" + side] = ik(hip, ft, L["thigh"], L["shin"], -d)
    P.update(hip=hip, sh=shl, head=hd)
    def clampv(a, b, ln):
        vx, vy = b[0] - a[0], b[1] - a[1]; n = max(1e-3, math.hypot(vx, vy)); f = min(1., ln / n); return (a[0] + vx * f, a[1] + vy * f)
    for side in ("f", "b"):     # legs keep their real length too
        P["knee_" + side] = clampv(hip, P["knee_" + side], L["thigh"]); P["foot_" + side] = clampv(P["knee_" + side], P["foot_" + side], L["shin"])
    hands = hands or {}
    for side, q in (("f", 1), ("b", -1)):
        tgt = hands.get(side) or (shl[0] + q * 22 * s * d + d * 10 * s, shl[1] + (L["up"] + L["fore"]) * .97)
        e = ik(shl, tgt, L["up"], L["fore"], d); vx, vy = tgt[0] - e[0], tgt[1] - e[1]; n = max(1e-3, math.hypot(vx, vy))
        f = min(1., L["fore"] / n)      # the hand never reaches past the forearm: no stretchy arms
        P["elb_" + side] = e; P["hand_" + side] = (e[0] + vx * f, e[1] + vy * f)
    return P

# ---------- the room (one wide shot) ----------
def vgc(cr, y0, y1, a, b): g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); cr.set_source(g); cr.rectangle(-400, y0, 1900, y1 - y0); cr.fill()
def room(cr, t, ev=0., door=0.):
    """ev 0 morning .. 1 evening. door 0 shut .. 1 open"""
    vgc(cr, -100, FLOOR, mix(h("5A2E26"), h("2E1A22"), ev), mix(h("6E3A2C"), h("3A2026"), ev))
    for i in range(10): cr.rectangle(-60 + i * 130, 0, 3, FLOOR); cr.set_source_rgba(1, .85, .6, .04); cr.fill()
    # window (left)
    rr(cr, 60, 560, 300, 400, 14); cr.set_source_rgb(*mix(h("F4C77A"), h("1A2244"), ev)); cr.fill()
    if ev > .5:
        ell(cr, 270, 650, 26, 26); cr.set_source_rgb(*h("FFF4D0")); cr.fill()
        for i in range(8): random.seed(i); ell(cr, 80 + random.random() * 260, 590 + random.random() * 200, 2.5, 2.5); cr.set_source_rgba(1, 1, 1, .6 + .3 * math.sin(t * 2 + i)); cr.fill()
    else: glow(cr, 200, 700, 260, h("FFE0A0"), .5)
    cr.set_source_rgb(*h("3A2018")); cr.rectangle(203, 560, 12, 400); cr.rectangle(60, 752, 300, 12); cr.fill(); rr(cr, 60, 560, 300, 400, 14); cr.set_source_rgb(*h("8A5A3A")); cr.set_line_width(10); cr.stroke()
    # wall clock
    ell(cr, 560, 520, 58, 58); paint(cr, h("F4E6C8"), lw=5, ink=.5)
    hh = (7.5 if ev < .5 else 6.75) * math.pi / 6; mm = (30 if ev < .5 else 45) * math.pi / 30
    stroke(cr, [(560, 520), (560 + 26 * math.sin(hh), 520 - 26 * math.cos(hh))], h("3A2E2A"), 6); stroke(cr, [(560, 520), (560 + 40 * math.sin(mm), 520 - 40 * math.cos(mm))], h("3A2E2A"), 4)
    # framed calligraphy-free picture (plain arch motif) and lamp
    rr(cr, 420, 760, 120, 150, 10); cr.set_source_rgb(*h("C99A55")); cr.set_line_width(8); cr.stroke(); cr.new_path(); cr.move_to(445, 890); cr.line_to(445, 820); cr.curve_to(445, 780, 515, 780, 515, 820); cr.line_to(515, 890); cr.set_source_rgba(*GOLD, .8); cr.set_line_width(5); cr.stroke()
    glow(cr, 640, 980, 300 + 120 * ev, h("FFC978"), .35 + .3 * ev)
    # front door (right) with light behind
    x0, x1, y0 = 760, 1010, 880
    cr.rectangle(x0 - 16, y0 - 16, x1 - x0 + 32, FLOOR - y0 + 16); cr.set_source_rgb(*h("2A160F")); cr.fill()
    cr.rectangle(x0, y0, x1 - x0, FLOOR - y0); cr.set_source_rgb(*mix(h("FFE7B0"), h("FFD48A"), ev)); cr.fill(); glow(cr, (x0 + x1) / 2, 1200, 300, h("FFE7B0"), .5 * door)
    w = (x1 - x0) * (1 - .82 * door); cr.rectangle(x0, y0, w, FLOOR - y0); cr.set_source_rgb(*h("7A4A2E")); cr.fill_preserve(); cr.set_source_rgb(*h("4A2A18")); cr.set_line_width(4); cr.stroke()
    if door < .6: ell(cr, x0 + w - 30, 1230, 11, 11); cr.set_source_rgb(*GOLD); cr.fill()
    if door > 0: path(cr, [(x0, FLOOR), (x1, FLOOR), (x1 + 260, 2100), (x0 - 200, 2100)], ten=.02); cr.set_source_rgba(1, .85, .55, .18 * door); cr.fill()
    # floor + rug + shoe rack
    vg(cr, FLOOR, 2200, "4A2A1E", "2A1812")
    for i in range(6): cr.rectangle(-60, FLOOR + 20 + i * 70, 1200, 2); cr.set_source_rgba(0, 0, 0, .25); cr.fill()
    cr.save(); cr.translate(470, FLOOR + 90); cr.scale(1, .22); rr(cr, -330, -300, 660, 600, 40); cr.set_source_rgb(*h("8E2E2A")); cr.fill(); rr(cr, -290, -260, 580, 520, 30); cr.set_source_rgba(*GOLD, .55); cr.set_line_width(10); cr.stroke(); cr.restore()
    rr(cr, 640, FLOOR - 70, 100, 70, 6); cr.set_source_rgb(*h("5A3622")); cr.fill()

def shoes_bag(cr, show_shoes=True, bag_on=True):
    if show_shoes:
        for q in (0, 1): path(cr, [(650 + q * 46, FLOOR - 72), (648 + q * 46, FLOOR - 92), (676 + q * 46, FLOOR - 98), (692 + q * 46, FLOOR - 76)], ten=.3); cr.set_source_rgb(*h("1E1410")); cr.fill()
def bag(cr, x, y, s=1.):
    cr.save(); cr.translate(x, y); cr.scale(s, s); rr(cr, -48, 0, 96, 70, 10); paint(cr, h("3B3F55"), lw=3); stroke(cr, [(-20, 0), (-14, -22), (14, -22), (20, 0)], h("2A2C3A"), 7); cr.restore()
def car(cr, x, y, s):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    path(cr, [(-60, 6), (-58, -16), (-30, -22), (-16, -46), (22, -46), (38, -22), (60, -16), (62, 6)], ten=.25); paint(cr, h("E0483C"), lw=3, hi=1.2)
    for q in (-1, 1): ell(cr, q * 36, 8, 13, 13); paint(cr, h("2A2C36"), lw=2)
    cr.restore()
def phone_down(cr, x, y): rr(cr, x - 40, y - 8, 80, 16, 5); cr.set_source_rgb(*h("1E1E26")); cr.fill()

# ---------- the scene, driven by time ----------
PS, KS = 1.05, 1.35
def scene(t):
    s, cr = surf(); i = max([j for j, (a, b) in enumerate(T) if a - .1 <= t] or [0]); a = T[i][0]
    if i <= 2:      # morning
        u = t - T[1][0]; door = seg(t, T[1][0] + 4.6, T[1][0] + 5.0) * (1 - seg(t, T[2][0] + .8, T[2][0] + 1.3)) if i >= 1 else 0
        cam(cr, 1.02 + .02 * math.sin(t * .3), 540, 1150); room(cr, t, 0, door); shoes_bag(cr, show_shoes=t < T[1][0] + .8)
        if i == 0:      # Papa bends at the shoe rack (shoes on)
            P = body(640, FLOOR, PS, d=1, pose="kneel", k=.35 + .1 * math.sin(t * 3), hands={"f": (690, FLOOR - 70), "b": (660, FLOOR - 80)}); figure(cr, P); bag(cr, 470, FLOOR - 70)
        elif i == 1:
            walk = seg(u, .2, 2.6); px = lerp(560, 700, walk)
            grab = seg(u, 3.0, 3.6); kx = lerp(-80, px - 70, seg(u, 1.6, 3.1))
            if u < 3.1:
                P = body(px, FLOOR, PS, d=1, pose="walk", ph=u * 6 * (1 - grab), hands={"f": (px + 60, FLOOR - 330)}); figure(cr, P); bag(cr, px + 60, FLOOR - 330, .9)
                K = body(kx, FLOOR, KS, kid=True, d=1, pose="walk", ph=u * 11); figure(cr, K, True)
            else:       # he grabs Papa's leg and holds on; Papa stops, looks down
                P = body(px, FLOOR, PS, d=1, pose="stand", hands={"f": (px + 60, FLOOR - 330)}, htilt=.18 * seg(u, 3.4, 4.0)); figure(cr, P); bag(cr, px + 60, FLOOR - 330, .9)
                sob = math.sin(t * 14) * 3 * seg(u, 3.0, 3.4)
                K = body(px - 58, FLOOR, KS, kid=True, d=1, pose="stand", hands={"f": (px - 8, FLOOR - 250), "b": (px + 18, FLOOR - 200)}, htilt=-.25 + sob * .02); figure(cr, K, True)
        else:           # door shuts; he sits by the door
            u2 = t - T[2][0]; sitk = seg(u2, .6, 1.6)
            K = body(lerp(700, 730, sitk), FLOOR, KS, kid=True, d=1, pose="sitdown" if sitk > .5 else "stand", htilt=-.15, hands={"f": (770, FLOOR - 230)} if sitk <= .5 else None); figure(cr, K, True)
    elif i <= 4:    # evening: door opens, he runs, Papa lifts him
        u = t - T[3][0]; door = seg(u, .1, .9); cam(cr, 1.02, 540, 1150); room(cr, t, 1, door * (1 - seg(u, 2.4, 3.0)))
        px = lerp(900, 760, seg(u, .4, 1.4)); kneel = seg(u, 1.4, 2.0)
        if i == 3 and u < 3.2:
            kx = lerp(-60, px - 150, seg(u, .9, 2.6)); run = u < 2.6
            P = body(px, FLOOR, PS, d=-1, pose="kneel", k=kneel, hands={"f": (px - 140 * kneel - 40, FLOOR - lerp(330, 320, kneel)), "b": (px - 100 * kneel - 20, FLOOR - lerp(340, 300, kneel))}); figure(cr, P); bag(cr, px + 40, FLOOR - 70, .9)
            K = body(kx, FLOOR, KS, kid=True, d=1, pose="walk" if run else "stand", ph=u * 12, hands={"f": (kx + 60, FLOOR - 300 * seg(u, 2.2, 2.6) - 200 * (1 - seg(u, 2.2, 2.6))), "b": (kx + 40, FLOOR - 290 * seg(u, 2.2, 2.6) - 190 * (1 - seg(u, 2.2, 2.6)))}); figure(cr, K, True)
            car(cr, K["hand_f"][0] + 10, K["hand_f"][1] - 6, .9)
        else:           # Papa holds him up, swaying ("that's love")
            u3 = t - (T[3][0] + 3.2); up = seg(u3, 0, .8); sw = math.sin(t * 1.6) * 8
            P = body(px, FLOOR, PS, d=-1, pose="kneel", k=1 - up, hands={"f": (px - 70 + sw, FLOOR - lerp(330, 560, up)), "b": (px - 40 + sw, FLOOR - lerp(300, 480, up))}, htilt=-.15 * up); figure(cr, P)
            K = body(px - 150, FLOOR, KS, kid=True, d=1, pose="stand", lift=(lerp(px - 150, px - 70 + sw, up), lerp(FLOOR - 160 * KS, FLOOR - 520, up)), htilt=.3 * up, hands={"f": (px - 10 + sw, FLOOR - 640 * up - 260 * (1 - up)), "b": (px + 10 + sw, FLOOR - 620 * up - 250 * (1 - up))}); figure(cr, K, True)
            car(cr, px + 60, FLOOR - 20, .9)
    elif i in (5, 7, 8):     # hadith / du'a cards over a dark warm field
        vg(cr, -100, 2100, "3A1418", "200A10"); glow(cr, 540, 1250, 420, h("E9B862"), .35 + .08 * math.sin(t * 2))
        cr.new_path(); cr.move_to(470, 1360); cr.line_to(470, 1230); cr.curve_to(470, 1150, 610, 1150, 610, 1230); cr.line_to(610, 1360); cr.close_path(); cr.set_source_rgba(*GOLD, .85); cr.set_line_width(6); cr.stroke()
        for j in range(40): random.seed(j); ell(cr, random.random() * 1080, random.random() * 1900, 2, 2); cr.set_source_rgba(1, .9, .7, .25 + .2 * math.sin(t + j)); cr.fill()
    elif i == 6 or i == 9:   # next morning: Papa kneels, hands on his shoulders, says the du'a; then leaves, he waves
        cam(cr, 1.02, 540, 1150)
        if i == 6:
            u = t - T[6][0]; room(cr, t, 0, 0); kn = seg(u, .3, 1.8)
            P = body(700, FLOOR, PS, d=-1, pose="kneel", k=kn, hands={"f": (lerp(640, 545, kn), lerp(FLOOR - 330, FLOOR - 255, kn)), "b": (lerp(660, 600, kn), lerp(FLOOR - 320, FLOOR - 250, kn))}, htilt=-.12 * kn); figure(cr, P); bag(cr, 860, FLOOR - 70, .9)
            K = body(490, FLOOR, KS, kid=True, d=1, pose="stand", htilt=.12, hands={"f": (560, FLOOR - 260 * seg(u, 2.5, 3.2) - 170 * (1 - seg(u, 2.5, 3.2)))}); figure(cr, K, True)
        else:
            u = t - T[9][0]; door = seg(u, .2, .7) * (1 - seg(u, 2.2, 2.7)); room(cr, t, 0, door); px = lerp(760, 920, seg(u, 0, 1.8))
            if u < 2.2: P = body(px, FLOOR, PS, d=1, pose="walk", ph=u * 6, hands={"f": (px + 60, FLOOR - 330)}); figure(cr, P); bag(cr, px + 60, FLOOR - 330, .9)
            wv = math.sin(t * 9) * 40
            K = body(560, FLOOR, KS, kid=True, d=1, pose="stand", hands={"f": (640 + wv * .4, FLOOR - 430 + abs(wv) * .2)}); figure(cr, K, True)
    else:           # evening: phone face down, both on the floor rolling the car
        u = t - T[10][0] if i == 10 else t - T[10][0]; cam(cr, 1.0 + .03 * seg(t, T[10][0], D), 540, 1150); room(cr, t, 1, 0)
        phone_down(cr, 690, FLOOR - 72)
        ph = math.sin(t * 2.0); cx = 520 + 120 * ph
        P = body(760, FLOOR, PS, d=-1, pose="sit", hands={"f": (max(cx + 60, 560), FLOOR - 30), "b": (760, FLOOR - 120)}); figure(cr, P)
        K = body(300, FLOOR, KS, kid=True, d=1, pose="sit", hands={"f": (min(cx - 60, 460), FLOOR - 30), "b": (300, FLOOR - 70)}, htilt=.1 * math.sin(t * 3)); figure(cr, K, True)
        car(cr, cx, FLOOR - 16, 1.0)
    dust(cr, t, 18, .35); return img(s)

# ---------- text: reference style (no boxes, big serif, gold emphasis) ----------
CAP = [("Every morning,", "the same thing."), ("Shoes on. Bag in hand.", "And a little voice…"), ("He’s two. Safe at home,", "well looked after."), ("And every evening,", "he’s the first one there."),
       ("If he clings to you like this,", "that’s not a problem. That’s love."), ("The Prophet ﷺ stayed in sujood", "so long that people worried."), ("So before you leave,", "kneel down to his height."),
       ("", ""), ("", ""), ("Then go.", "He’s in the best hands."), ("And when you come home,", "give him the first five minutes."), ("Send this to a parent", "whose little one does this.")]
MARK = [(0, T[1][0] + 3.0, "7:30 AM"), (T[2][0] + .5, T[2][0] + 2.9, "WEEK 1"), (T[2][0] + 2.9, T[3][0], "WEEK 3"), (T[3][0], T[5][0], "6:45 PM"), (T[6][0], T[7][0], "THE NEXT MORNING"), (T[10][0], D, "EVENING")]
SAW = ImageFont.truetype(FONT + "Amiri-Regular.ttf", 70)
def txt(d, xy, s, f, fill, anchor="mm"):
    sz = f.size
    def width(ff): return d.textlength(s.replace("ﷺ", ""), font=ff) + (d.textlength("ﷺ", font=SAW) if "ﷺ" in s else 0)
    while width(f) > 1000 and sz > 40: sz -= 2; f = LORA(sz)
    st = dict(stroke_width=4, stroke_fill=(28, 14, 8, fill[3] if len(fill) > 3 else 255))
    if "ﷺ" in s:
        a, b = s.split("ﷺ"); wa = d.textlength(a, font=f); ws = d.textlength("ﷺ", font=SAW); wb = d.textlength(b, font=f); x = xy[0] - (wa + ws + wb) / 2
        d.text((x, xy[1]), a, font=f, fill=fill, anchor="lm", **st); d.text((x + wa, xy[1] - 6), "ﷺ", font=SAW, fill=fill, anchor="lm", **st); d.text((x + wa + ws, xy[1]), b, font=f, fill=fill, anchor="lm", **st)
    else: d.text(xy, s, font=f, fill=fill, anchor=anchor, **st)
def bubble(d, t, a0, b0, s, x, y):
    if a0 < t < b0:
        k = seg(t, a0, a0 + .2) * (1 - seg(t, b0 - .2, b0)); f = F(46); w = d.textlength(s, font=f)
        d.rounded_rectangle((x - w / 2 - 28, y - 42, x + w / 2 + 28, y + 42), 40, fill=(255, 255, 255, int(240 * k))); d.polygon([(x - 10, y + 40), (x + 22, y + 40), (x - 6, y + 82)], fill=(255, 255, 255, int(240 * k)))
        d.text((x, y), s, font=f, fill=(30, 18, 14, int(255 * k)), anchor="mm")
def overlay(im, t):
    d = ImageDraw.Draw(im, "RGBA"); i = max([j for j, (a, b) in enumerate(T) if a - .1 <= t] or [0])
    l1, l2 = CAP[i]; a = T[i][0]; k1 = seg(t, a - .05, a + .35); k2 = seg(t, a + (T[i][1] - a) * .45, a + (T[i][1] - a) * .45 + .35)
    if l1: txt(d, (540, 250), l1, LORA(76), (255, 250, 238, int(255 * k1)))
    if l2: txt(d, (540, 350), l2, LORA(72), (233, 184, 98, int(255 * k2)))
    for a0, b0, s in MARK:
        if a0 <= t < b0: k = seg(t, a0, a0 + .3) * (1 - seg(t, b0 - .3, b0)); f = F(30); w = d.textlength(s, font=f); d.text((540, 1700), s, font=f, fill=(233, 184, 98, int(220 * k)), anchor="mm")
    bubble(d, t, T[1][0] + 3.72, T[2][0] - .05, "Papa, don’t go!", 470, 980); bubble(d, t, T[3][0] + 3.25, T[4][0], "Papa!", 360, 1060)
    if i == 5:      # hadith card
        k = seg(t, T[5][0], T[5][0] + .5); g = (233, 184, 98, int(255 * k)); w_ = (255, 250, 238, int(255 * k))
        d.text((540, 620), "ابْنِي ارْتَحَلَنِي", font=AMI(96), fill=g, anchor="mm", direction="rtl", language="ar")
        d.text((540, 760), "فَكَرِهْتُ أَنْ أُعَجِّلَهُ", font=AMI(96), fill=g, anchor="mm", direction="rtl", language="ar")
        k2 = seg(t, T[5][0] + 6.5, T[5][0] + 7.0)
        for j, s_ in enumerate(["“My son climbed onto my back,", "and I didn’t want to rush him.”"]): d.text((540, 900 + j * 70), s_, font=LORA(52), fill=(255, 250, 238, int(255 * k2)), anchor="mm")
        d.text((540, 1050), "(his grandson, al-Hasan or al-Husayn)", font=LORA(36), fill=(255, 236, 200, int(210 * k2)), anchor="mm")
        d.text((540, 1130), "SUNAN AN-NASA’I 1141 · SAHIH", font=F(28), fill=(233, 184, 98, int(200 * k)), anchor="mm")
    if i in (7, 8):  # du'a card
        k = seg(t, T[7][0] - .1, T[7][0] + .4); g = (233, 184, 98, int(255 * k))
        d.text((540, 600), "أَسْتَوْدِعُكَ اللَّهَ", font=AMI(104), fill=g, anchor="mm", direction="rtl", language="ar")
        d.text((540, 750), "الَّذِي لَا تَضِيعُ وَدَائِعُهُ", font=AMI(96), fill=g, anchor="mm", direction="rtl", language="ar")
        d.text((540, 480), "A FAREWELL DU’A YOU CAN SAY", font=F(30), fill=(233, 184, 98, int(220 * k)), anchor="mm")
        d.text((540, 880), "Astawdi‘uka-llāha alladhī lā taḍī‘u wadā’i‘uh", font=LORA(40), fill=(255, 236, 200, int(230 * k)), anchor="mm")
        e = seg(t, T[8][0] - .1, T[8][0] + .4)
        for j, s_ in enumerate(["“I leave you in the care of Allah,", "whose trusts are never lost.”"]): d.text((540, 1000 + j * 70), s_, font=LORA(52), fill=(255, 250, 238, int(255 * e)), anchor="mm")
        d.text((540, 1160), "SUNAN IBN MAJAH 2825 · SAHIH", font=F(28), fill=(233, 184, 98, int(200 * k)), anchor="mm")
    d.text((540, 1810), "QURAN EXPLAINED SIMPLY", font=F(28), fill=(255, 236, 190, 150), anchor="mm"); return im
def frame(t):
    im = scene(t); im.putalpha(255); return overlay(Image.alpha_composite(im, vignette()), t).convert("RGB")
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
