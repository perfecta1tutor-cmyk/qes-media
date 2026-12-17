"""Ep 8 story-verse kit: 1920x1080 scenes, kinetic phrases timed to the voice, static Arabic ribbon."""
import sys, os, math, random, json, subprocess
sys.path.insert(0, "/home/claude/qes-media/engine2d")
from dua_short import *
from shotkit import draw_palms, dua_arms, open_palm, ptext
from multiprocessing import Pool
W_, H_ = 1920, 1080
TAU = 2 * math.pi
def cam(cr, k=1.0, cx=960, cy=540, dx=0, dy=0): cr.translate(dx + cx, dy + cy); cr.scale(k, k); cr.translate(-cx, -cy)
def sky(cr, a, b): vgrad(cr, -400, -300, W_ + 800, H_ + 600, h(a), h(b))
def poly(cr, pts, c, a=1, ol=0):
    cr.new_path(); cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.close_path(); col(cr, c if isinstance(c, tuple) else h(c), a)
    if ol: cr.fill_preserve(); outline(cr, lw=ol)
    else: cr.fill()
def hills(cr, y, amp, c, seed, dx=0):
    cr.new_path(); cr.move_to(-400, H_ + 300)
    for i in range(0, 62): x = -400 + i * 46; cr.line_to(x, y + amp * math.sin((x + dx) * .0062 + seed) + amp * .45 * math.sin((x + dx) * .0141 + seed * 2))
    cr.line_to(W_ + 500, H_ + 300); cr.close_path(); col(cr, h(c)); cr.fill()
def sun(cr, x, y, r=70, a=.8, c="FFE3A0"): glow(cr, x, y, r * 7, h(c), a); ellipse(cr, x, y, r, r, h("FFF6DC"))
def clouds(cr, t, y=170, c="FFFFFF", a=.7, n=4):
    for i in range(n):
        x = (i * 560 + t * 12) % 2600 - 300; yy = y + 60 * (i % 3)
        for dx, r in ((-90, 46), (-30, 66), (45, 58), (105, 40)): ellipse(cr, x + dx, yy, r * 1.5, r * .62, h(c), a)
def stars(cr, a=1, n=70):
    for j in range(n): ellipse(cr, (j * 397) % 1900 + 10, (j * 173) % 560 + 8, 2.4 + (j % 3) * .7, 2.4 + (j % 3) * .7, (1, 1, 1), a * (.5 + .5 * ((j * 7) % 5) / 5))
def palm(cr, x, y, s, t=0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); sw = math.sin(t * .9 + x) * 6
    cr.new_path(); cr.move_to(-13, 0); cr.curve_to(-6, -110, 2, -200, 12 + sw, -290); cr.line_to(26 + sw, -286); cr.curve_to(20, -190, 14, -110, 16, 0); cr.close_path(); col(cr, h("8A6238")); cr.fill()
    for i, a in enumerate((-2.9, -2.45, -2.0, -1.2, -.7, -.25)):
        L = 150; ex, ey = 19 + sw + L * math.cos(a), -290 + L * .55 * math.sin(a) + 40
        cr.new_path(); cr.move_to(19 + sw, -292); cr.curve_to(19 + sw + L * .4 * math.cos(a), -292 + L * .9 * math.sin(a), ex, ey - 60, ex, ey); cr.curve_to(ex - 20 * math.cos(a), ey - 40, 19 + sw + L * .3 * math.cos(a), -270 + L * .5 * math.sin(a), 19 + sw, -280); cr.close_path(); col(cr, h("5C8A4A" if i % 2 else "4B7A40")); cr.fill()
    cr.restore()
def wall_gate(cr, t, op=1.0, inner="day", y0=330, gx=960, gw=330, gh=470, base=880, c="C79E6B"):
    """town wall with an arched gate; op = how far the two doors are open; ordinary daylight behind"""
    b = h(c); rect(cr, -500, y0, 2920, base - y0, b)
    for i in range(24): rect(cr, -500 + i * 124, y0 - 52, 76, 54, b)
    for r in range(int((base - y0) / 62)):
        for q in range(24):
            if (r * 7 + q * 5) % 4 < 2: rect(cr, -490 + q * 124 + (r % 2) * 62, y0 + 12 + r * 62, 112, 52, shade(b, .95 + .04 * ((r + q) % 3)), .8)
    for tx in (gx - gw / 2 - 250, gx + gw / 2 + 60):
        rect(cr, tx, y0 - 110, 190, base - y0 + 110, shade(b, .9))
        for i in range(3): rect(cr, tx + i * 70, y0 - 160, 48, 54, shade(b, .9))
        rrect(cr, tx + 76, y0 + 20, 38, 92, 19, h("5B3F2A"))
    top = base - gh + gw / 2
    def arch(g=0): cr.new_path(); cr.arc(gx, top, gw / 2 + g, math.pi, 0); cr.line_to(gx + gw / 2 + g, base); cr.line_to(gx - gw / 2 - g, base); cr.close_path()
    arch(34); col(cr, h("7B5738")); cr.fill(); cr.save(); arch(); cr.clip()
    day = inner == "day"; vgrad(cr, gx - gw, base - gh - 40, gw * 2, gh + 60, h("BFE3F2" if day else "2B3350"), h("FBE9BE" if day else "6B5468"))
    for i, (dx, w, hh) in enumerate(((-150, 90, 150), (-70, 80, 210), (0, 90, 170), (80, 84, 230))): rect(cr, gx + dx, base - 60 - hh, w, hh, shade(h("D9B27C" if day else "6A5560"), .9 + .05 * (i % 2))); rrect(cr, gx + dx + 30, base - 30 - hh, 22, 34, 11, h("6B4A30" if day else "FFD98A"))
    rect(cr, gx - gw, base - 62, gw * 2, 80, h("E4C48F" if day else "57475A"))
    for sx in (-1, 1):
        w = gw / 2 * (1 - .86 * op); x0 = gx - gw / 2 if sx < 0 else gx + gw / 2 - w
        rect(cr, x0, base - gh - 20, w, gh + 20, h("7A4D2C"))
        for i in range(5): rect(cr, x0 + w * i / 5, base - gh - 20, max(2, w * .02), gh + 20, h("54331C"))
        for yy in (.3, .6, .88): rect(cr, x0, base - gh + gh * yy, w, 16, h("3A2E28"))
    cr.restore()
def ground(cr, y=880, c="D8B27E", c2="C79A62"): vgrad(cr, -500, y, 2920, 700, h(c), h(c2))
ROBES = ["8C5A4A", "5E7288", "A67C45", "6E7F5C", "7D5C7A", "B0764F", "4F6F73", "97705A"]
def back(cr, x, y, s, i=0, bow=0.0, t=0, pack=False, walk=0.0):
    """an ordinary person seen from behind (no face). y = feet"""
    c = h(ROBES[i % 8]); sc = h(["E9DFC9", "D8C3A0", "C9B7A2", "E3D2C2"][i % 4]); cr.save(); cr.translate(x, y); cr.scale(s, s); b = math.sin(t * (6 if walk else 1.8) + i) * (4 if walk else 2)
    ellipse(cr, 0, 2, 92, 14, (0, 0, 0), .16); cr.translate(0, b)
    cr.new_path(); cr.move_to(-62, -300); cr.curve_to(-92, -280, -96, -120, -84, -4); cr.line_to(84, -4); cr.curve_to(96, -120, 92, -280, 62, -300); cr.curve_to(40, -318, -40, -318, -62, -300); cr.close_path(); col(cr, c); cr.fill_preserve(); outline(cr, lw=4, a=.55)
    for fx in (-34, 6, 44): line(cr, [(fx, -230), (fx + 5, -20)], shade(c, .82), 5)
    rect(cr, -76, -196, 152, 18, shade(c, .66))
    hx, hy = 0, -352 + 46 * bow
    cr.new_path(); cr.move_to(hx - 50, hy + 4); cr.curve_to(hx - 54, hy - 66, hx + 54, hy - 66, hx + 50, hy + 4); cr.curve_to(hx + 52, hy + 50, hx + 66, -282, hx + 56, -252); cr.line_to(hx - 56, -252); cr.curve_to(hx - 66, -282, hx - 52, hy + 50, hx - 50, hy + 4); cr.close_path(); col(cr, sc); cr.fill_preserve(); outline(cr, lw=4, a=.55)
    rect(cr, hx - 50, hy - 22, 100, 11, shade(h(ROBES[(i + 3) % 8]), .8))
    if pack: rrect(cr, -66, -296, 132, 120, 34, h("B08A5E")); rrect(cr, -66, -296, 132, 120, 34, INK, .5, False, 4); line(cr, [(-66, -240), (66, -240)], h("7A5A3C"), 7)
    cr.restore()
def crowd(cr, y, xs, s=.6, bow=0, t=0, walk=0, off=0):
    for i, x in enumerate(xs): back(cr, x, y + (i % 3) * 12, s * (1 - .05 * (i % 2)), i + off, bow, t, walk=walk)
father = Person("man", skin="tan", top="#8C5A4A", seed=21); mother = Person("woman", skin="tan", top="#5E7288", hijab="#E3D2C2", seed=22); son = Person("boy", skin="tan", top="#A67C45", seed=23, age="child")
L1 = Person("man", skin="medium", top="#6E7F5C", seed=3); L2 = Person("man", skin="tan", top="#7D5C7A", seed=5, hair="#3A2A20"); L3 = Person("man", skin="light", top="#B0764F", beard=False, seed=8)
def desert_day(cr, t, c1="8FC7E0", c2="FBE7BD", dx=0): sky(cr, c1, c2); clouds(cr, t); hills(cr, 640, 70, "E0BC85", 1.2, dx * .3); hills(cr, 740, 46, "D3A86C", 3.1, dx * .6); hills(cr, 850, 26, "C5955A", .4, dx)
def hand(cr, x, y, s, skin, sleeve, flip=1, curl=0):
    cr.save(); cr.translate(x, y); cr.scale(s * flip, s); line(cr, [(0, 60), (-70, 420)], INK, 150); line(cr, [(0, 60), (-70, 420)], sleeve, 136)
    for i in range(4): a = (-46 + i * 30, -20); b = (-52 + i * 34, -118 + (12 if i in (0, 3) else 0) + curl * 60); line(cr, [a, b], INK, 38)
    ellipse(cr, 0, 20, 74, 70, INK)
    for i in range(4): a = (-46 + i * 30, -20); b = (-52 + i * 34, -118 + (12 if i in (0, 3) else 0) + curl * 60); line(cr, [a, b], skin, 28)
    line(cr, [(56, 10), (96, -40)], INK, 38); line(cr, [(56, 10), (96, -40)], skin, 28); ellipse(cr, 0, 20, 68, 64, skin); cr.restore()

# ---------- text ----------
def nt(s): return s.replace(" ﷺ", "\u00a0ﷺ").replace(" ﷻ", "\u00a0ﷻ")
def mix_w(d, s, f): 
    big = F(AM, int(f.size * 1.4)); return sum(d.textlength(c, font=big) if c in "ﷺﷻ" else 0 for c in s) + d.textlength("".join(c for c in s if c not in "ﷺﷻ"), font=f)
def kin(im, t, s0, e0, txt, y=300, size=78, x=960, maxw=1660, serif=False, dur=None):
    """words rise in one by one while spoken; *word* = gold key word. Stays until e0."""
    if not (s0 - .1 <= t <= e0 + .35): return
    f = F(PB, size) if not serif else F(GF + "Lora-Variable.ttf", size); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    ws = []; g = False
    for w in nt(txt).split(" "):
        st = w.startswith("*"); g = g or st; en = w.rstrip(".,!?…”\":;").endswith("*"); ws.append((w.replace("*", ""), g)); g = g and not en
    sp = size * .27; lines, cur, cw = [], [], 0
    for w, gg in ws:
        wd = mix_w(d, w, f)
        if cur and cw + sp + wd > maxw: lines.append((cur, cw)); cur, cw = [], 0
        cur.append((w, gg, wd)); cw += wd + (sp if len(cur) > 1 else 0)
    lines.append((cur, cw)); tot = sum(len(w) + 1 for w, _ in ws); span = dur or max(.4, (e0 - s0) * .82); acc = 0; out = 1 - kk(t, e0, .3)
    yy = y - (len(lines) - 1) * size * .62
    for ln, lw in lines:
        xx = x - lw / 2
        for w, gg, wd in ln:
            q = kk(t, s0 + span * acc / tot - .08, .28); acc += len(w) + 1
            if q > 0:
                a = int(255 * q * out); c = (GOLD if gg else WHITE) + (a,); dy = (1 - q) * size * .45
                cx = xx
                for ch in ([w] if not any(c_ in "ﷺﷻ" for c_ in w) else [w[:-1] if w[-1] in "ﷺﷻ" else w, w[-1] if w[-1] in "ﷺﷻ" else ""]):
                    if not ch: continue
                    ff = F(AM, int(size * 1.4)) if ch in "ﷺﷻ" else f
                    d.text((cx, yy + dy - (size * .3 if ch in "ﷺﷻ" else 0)), ch, font=ff, fill=c, anchor="lm", stroke_width=max(3, size // 16), stroke_fill=(20, 18, 30, int(a * .82))); cx += d.textlength(ch, font=ff)
            xx += wd + sp
        yy += size * 1.24
    im.alpha_composite(ov)
_rib = {}
KF = {"\u0657": "\u08F0", "\u065E": "\u08F1", "\u0656": "\u08F2"}   # KFGQPC open tanween -> Unicode, or Amiri shows boxes
def fixar(x):
    for a, b in KF.items(): x = x.replace(a, b)
    return x
def ribbon(im, t, r):
    s0, e0, ref, ar = r; a = kk(t, s0 - .2, .5) * (1 - kk(t, e0 + .2, .4))
    if a <= 0: return
    key = (ref, tuple(ar))
    if key not in _rib:
        R = Image.new("RGBA", (W_, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(R); n = 2 if len(ar) > 1 else 1; hh = 26 + 104 * n + 40
        d.rectangle((0, 0, W_, hh), fill=NAVY + (222,)); d.rectangle((0, hh, W_, hh + 4), fill=GOLD + (200,))
        for i, l in enumerate(map(fixar, ar)):
            sz = 50
            while F(AQ, sz).getlength(l, direction="rtl", language="ar") > 1800: sz -= 1
            d.text((960, 62 + i * 104), l, font=F(AQ, sz), fill=GOLD + (255,), anchor="mm", direction="rtl", language="ar")
        d.text((960, hh - 24), f"Al-Baqarah {ref}  ·  Meaning, in our own words", font=F(PM, 28), fill=MINT + (255,), anchor="mm"); _rib[key] = R
    R = _rib[key]
    if a < 1: R = R.copy(); R.putalpha(R.getchannel("A").point(lambda v: int(v * a)))
    im.alpha_composite(R)
def cap(d, t, caps):
    for s0, e0, txt in caps:
        if s0 - .05 <= t < e0:
            f = F(PB, 42); ls = wrap(d, nt(txt), f, 1500) if False else [nt(txt)]
            if f.getlength(txt) > 1560:
                w = nt(txt).split(" "); m = min(range(1, len(w)), key=lambda i: abs(f.getlength(" ".join(w[:i])) - f.getlength(" ".join(w[i:])))); ls = [" ".join(w[:m]), " ".join(w[m:])]
            y = 1008 - (len(ls) - 1) * 60
            for l in ls: w = mix_w(d, l, f); d.rounded_rectangle((960 - w / 2 - 22, y - 32, 960 + w / 2 + 22, y + 32), 18, fill=(10, 15, 28, 214)); mixed(d, (960, y), l, f, CREAM); y += 66
def pill(im, t, s0, e0, txt, y=60, c=MINT):
    a = kk(t, s0, .3) * (1 - kk(t, e0, .3))
    if a <= 0: return
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = F(PM, 30); w = mix_w(d, nt(txt), f); al = int(255 * a)
    for j, l in enumerate(nt(txt).split("|")):
        w = mix_w(d, l, f); yy = y + j * 62; d.rounded_rectangle((960 - w / 2 - 26, yy - 30, 960 + w / 2 + 26, yy + 30), 28, fill=NAVY + (int(225 * a),)); mixed(d, (960, yy), l, f, c + (al,))
    im.alpha_composite(ov)
def big_ar(im, t, s0, e0, txt, y, size, sub=None):
    a = kk(t, s0, .5) * (1 - kk(t, e0, .35))
    if a <= 0: return
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); al = int(255 * a)
    d.text((960, y), txt, font=F(AB, size), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar", stroke_width=5, stroke_fill=(20, 18, 30, int(al * .8)))
    if sub: d.text((960, y + size * .95), sub, font=F(PM, 40), fill=CREAM + (al,), anchor="mm", stroke_width=3, stroke_fill=(20, 18, 30, int(al * .8)))
    im.alpha_composite(ov)
# ---------- frame / build ----------
SH, KIN, RIB, CAP, PIL_, AR_ = [], [], [], [], [], []
END = [560]
def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); cr = cairo.Context(s)
    i = max(j for j, x in enumerate(SH) if x[0] <= t); cur = SH[i]; nx = SH[i + 1][0] if i + 1 < len(SH) else END[0]
    cr.save(); cur[1](cr, t, t - cur[0], min(1, (t - cur[0]) / max(.01, nx - cur[0]))); cr.restore(); s.flush()
    im = Image.frombuffer("RGBA", (W_, H_), bytes(s.get_data()), "raw", "BGRA", 0, 1).copy(); im.putalpha(255)
    if i and t - cur[0] < .24:      # short dissolve between shots
        s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); c2 = cairo.Context(s2); p = SH[i - 1]; p[1](c2, t, t - p[0], 1.0); s2.flush()
        pi = Image.frombuffer("RGBA", (W_, H_), bytes(s2.get_data()), "raw", "BGRA", 0, 1).copy(); pi.putalpha(255); im = Image.blend(pi, im, (t - cur[0]) / .24)
    for r in RIB: ribbon(im, t, r)
    for k_ in KIN: kin(im, t, *k_[0], **k_[1])
    for a_ in AR_: big_ar(im, t, *a_)
    for p_ in PIL_: pill(im, t, *p_)
    d = ImageDraw.Draw(im, "RGBA"); cap(d, t, CAP); d.text((1890, 1058), "QURAN EXPLAINED SIMPLY", font=F(PB, 20), fill=GOLD + (190,), anchor="rm")
    return im.convert("RGB")
def K(s0, e0, txt, **k): KIN.append(((s0, e0, txt), k))
def S(t0, fn): SH.append((t0, fn))
def C(s0, e0, txt): CAP.append((s0, e0, txt))
def sheet(ts, out, cols=4, w=640):
    with Pool(2) as P: ims = P.map(frame, ts)
    hh = w * 9 // 16; o = Image.new("RGB", (cols * w, ((len(ts) + cols - 1) // cols) * (hh + 26)), (15, 18, 30)); d = ImageDraw.Draw(o)
    for i, im in enumerate(ims): x, y = (i % cols) * w, (i // cols) * (hh + 26); o.paste(im.resize((w, hh)), (x, y + 26)); d.text((x + 8, y + 3), f"{int(ts[i] // 60)}:{ts[i] % 60:04.1f}", font=F(PB, 18), fill=GOLD)
    o.save(out, quality=88)
