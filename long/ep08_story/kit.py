import os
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
# Ordinary people. Dress follows the best picture evidence for Semitic people of the ancient Near East (Beni Hasan, c. 1892 BC):
# patterned red / white / blue / undyed wool, fringed hems, men's tunics to below the knee, women's robes to the ankle, sandals, water skins.
# Women and girls are drawn with a long head cloth and covered shoulders (our modesty rule).
FOLK = [dict(h=1.0, w=1.0, sk="B07A55", hair="band", hc="3B2A20", c="9C4A3A", c2="F1E4C8", c3="3F5F86", pat="bands", trim="3F5F86", belt="6B4A30"),                      # 0 father
        dict(h=.93, w=.92, sk="B07A55", hair="veil", hc="EADFC8", c="47668C", c2="E9D9B4", c3="9C4A3A", pat="zigzag", trim="E9D9B4", long=1, belt="9C4A3A"),                # 1 mother
        dict(h=.64, w=.78, sk="B07A55", hair="curly", hc="2B211C", c="DCC79C", c2="9C4A3A", c3="47668C", pat="panel", trim="9C4A3A", belt="6B4A30"),                          # 2 son
        dict(h=.95, w=1.04, sk="A06C48", hair="cloth", hc="E7DCC6", c="E5D8BB", c2="47668C", c3="7F8FA6", pat="stripes", trim="47668C", cloak="7A5A40", long=1),             # 3 old man, cloak
        dict(h=.90, w=.95, sk="C99572", hair="veil", hc="B5653F", c="D2A24A", c2="8E3F31", c3="F1E4C8", pat="bands", trim="8E3F31", long=1, basket=1),                        # 4 woman, basket
        dict(h=1.07, w=1.12, sk="8F5F40", hair="curly", hc="1E1712", c="E9DEC6", c2="9C4A3A", c3="3F5F86", pat="zigzag", trim="9C4A3A", belt="4B3323", skin=1),             # 5 young man, water skin
        dict(h=1.10, w=.86, sk="C99572", hair="long", hc="4A3323", c="6F7F57", c2="E5D8BB", c3="4B5A3A", pat="plain", trim="E5D8BB", belt="8A5B2E", bag=1),                   # 6 tall, thin, bag
        dict(h=.88, w=1.10, sk="9A6846", hair="veil", hc="5C4A44", c="B98E6A", c2="5C4A44", c3="F1E4C8", pat="dots", trim="5C4A44", long=1),                                   # 7 older woman
        dict(h=.97, w=1.22, sk="B07A55", hair="bald", hc="8D857C", c="7C5A41", c2="D8B98A", c3="D8B98A", pat="plain", trim="D8B98A", belt="3A2A20", bundle=1),                # 8 stocky man
        dict(h=.80, w=.84, sk="C08A62", hair="band", hc="3A2A20", c="C9765A", c2="F1E4C8", c3="F1E4C8", pat="stripes", trim="F1E4C8", belt="6B4A30"),                          # 9 teenager
        dict(h=.84, w=.82, sk="B98460", hair="veil", hc="E9D9B4", c="A8483A", c2="E9D9B4", c3="47668C", pat="panel", trim="E9D9B4", long=1)]                                   # 10 young woman
def back(cr, x, y, s, i=0, bow=0.0, t=0, pack=False, walk=0.0):
    """an ordinary person seen from behind (no face). y = feet"""
    p = FOLK[i % len(FOLK)]; sk = h(p["sk"]); c = h(p["c"]); w = p["w"]; H = p["h"]; cr.save(); cr.translate(x, y); cr.scale(s * H, s * H); b = math.sin(t * (6 if walk else 1.8) + i) * (4 if walk else 2)
    ellipse(cr, 0, 2, 88 * w, 14, (0, 0, 0), .16); st = math.sin(t * 6 + i * 1.7) * (12 if walk else 0); hem = -18 if p.get("long") else -92
    for q in (-1, 1):                 # legs and sandals
        fx = q * 30 * w; up = max(0, q * st); line(cr, [(fx, hem - 20), (fx, -14 - up)], INK, 36, .7); line(cr, [(fx, hem - 20), (fx, -14 - up)], sk, 29); ellipse(cr, fx, -6 - up, 27, 11, h("5A3B24")); ellipse(cr, fx, -11 - up, 21, 9, sk); line(cr, [(fx - 17, -26 - up), (fx + 17, -26 - up)], h("5A3B24"), 6)
    cr.translate(0, b)
    def body(): cr.new_path(); cr.move_to(-56 * w, -300); cr.curve_to(-84 * w, -284, -80 * w, -180, -78 * w, hem); cr.line_to(78 * w, hem); cr.curve_to(80 * w, -180, 84 * w, -284, 56 * w, -300); cr.curve_to(36 * w, -316, -36 * w, -316, -56 * w, -300); cr.close_path()
    for q in (-1, 1):                 # arms: short sleeves (men), long (women)
        a1, a2, a3 = (q * 66 * w, -276), (q * 94 * w, -212), (q * 90 * w, -138); line(cr, [a1, a2, a3], INK, 40, .7); line(cr, [a2, a3], c if p.get("long") else sk, 31); line(cr, [a1, a2], c, 33); ellipse(cr, a3[0], a3[1] + 12, 15, 17, sk); line(cr, [(a2[0] - 14, a2[1] + 8), (a2[0] + 14, a2[1] + 8)], h(p["trim"]), 7)
    body(); col(cr, c); cr.fill(); cr.save(); body(); cr.clip(); pattern(cr, p["pat"], -90 * w, -306, 180 * w, 300, p["c2"], p["c3"], 1, .62); rect(cr, -100 * w, hem - 22, 200 * w, 12, h(p["trim"]))
    if p.get("cloak"): cr.new_path(); cr.move_to(-100 * w, -320); cr.line_to(70 * w, -320); cr.curve_to(60 * w, -200, 20 * w, -90, -20 * w, -50); cr.line_to(-100 * w, -50); cr.close_path(); col(cr, h(p["cloak"])); cr.fill_preserve(); outline(cr, lw=4, a=.6)
    if p.get("belt"): rect(cr, -100 * w, -196, 200 * w, 17, h(p["belt"]))
    cr.restore(); body(); outline(cr, lw=4, a=.6)
    for q in range(int(150 * w / 10)): line(cr, [(-74 * w + q * 10, hem), (-74 * w + q * 10, hem + 13)], h(p["trim"]), 4)
    hy = -352 + 40 * bow; hc = h(p["hc"]); k = p["hair"]
    rect(cr, -18, -322, 36, 26, sk)
    if k == "veil": cr.new_path(); cr.move_to(-46, hy + 6); cr.curve_to(-52, hy - 66, 52, hy - 66, 46, hy + 6); cr.curve_to(54, -290, 74 * w, -270, 66 * w, -176); cr.curve_to(30, -160, -30, -160, -66 * w, -176); cr.curve_to(-74 * w, -270, -54, -290, -46, hy + 6); cr.close_path(); col(cr, hc); cr.fill_preserve(); outline(cr, lw=4, a=.6); [line(cr, [(fx, hy + 40), (fx * 1.5, -188)], shade(hc, .82), 4) for fx in (-22, 2, 24)]
    elif k == "cloth": cr.new_path(); cr.move_to(-46, hy + 2); cr.curve_to(-52, hy - 64, 52, hy - 64, 46, hy + 2); cr.curve_to(56, hy + 50, 50, -288, 40, -268); cr.line_to(-40, -268); cr.curve_to(-50, -288, -56, hy + 50, -46, hy + 2); cr.close_path(); col(cr, hc); cr.fill_preserve(); outline(cr, lw=4, a=.6); line(cr, [(-47, hy - 14), (47, hy - 14)], h("9C4A3A"), 8)
    else:
        for q in (-1, 1): ellipse(cr, q * 44, hy + 6, 9, 13, sk)
        ellipse(cr, 0, hy, 44, 50, sk); ellipse(cr, 0, hy, 44, 50, INK, .7, False, 4)
        if k == "bald": cr.new_path(); cr.move_to(-43, hy - 2); cr.curve_to(-44, hy + 34, -24, hy + 46, 0, hy + 46); cr.curve_to(24, hy + 46, 44, hy + 34, 43, hy - 2); cr.curve_to(20, hy + 10, -20, hy + 10, -43, hy - 2); cr.close_path(); col(cr, hc); cr.fill()
        elif k == "long": cr.new_path(); cr.move_to(-46, hy); cr.curve_to(-50, hy - 62, 50, hy - 62, 46, hy); cr.curve_to(58, hy + 50, 52, hy + 70, 46, hy + 90); cr.line_to(-46, hy + 90); cr.curve_to(-52, hy + 70, -58, hy + 50, -46, hy); cr.close_path(); col(cr, hc); cr.fill()
        else:
            ellipse(cr, 0, hy - 5, 46, 47, hc)
            if k == "curly": [ellipse(cr, 42 * math.cos(q * .57), hy - 6 + 42 * math.sin(q * .57), 13, 13, hc) for q in range(11)]
            if k == "band": line(cr, [(-45, hy - 12), (0, hy - 6), (45, hy - 12)], h(p["trim"]), 9); line(cr, [(-4, hy - 4), (-12, hy + 34)], h(p["trim"]), 6); line(cr, [(4, hy - 4), (12, hy + 30)], h(p["trim"]), 6)
    if p.get("basket"): poly(cr, [(-52, hy - 92), (52, hy - 92), (38, hy - 48), (-38, hy - 48)], "B07B45", ol=4); [line(cr, [(-46 + j * 4, hy - 80 + j * 13), (46 - j * 4, hy - 80 + j * 13)], h("8A5B2E"), 4) for j in range(3)]; [ellipse(cr, dx, hy - 96, 15, 12, h("7E3B4C")) for dx in (-30, -4, 24)]
    if p.get("skin"): line(cr, [(-52 * w, -292), (46 * w, -176)], h("5A3B24"), 8); cr.save(); cr.translate(46 * w, -150); cr.rotate(.2); ellipse(cr, 0, 0, 30, 46, h("7B5236")); ellipse(cr, 0, 0, 30, 46, INK, .6, False, 4); rect(cr, -8, -60, 16, 20, h("5A3B24")); cr.restore()
    if p.get("bag"): line(cr, [(48 * w, -294), (-48 * w, -170)], h("8A5B2E"), 8); rrect(cr, -86 * w, -178, 62, 56, 10, h("A5794A")); rrect(cr, -86 * w, -178, 62, 56, 10, INK, .6, False, 4)
    if p.get("bundle") or pack: rrect(cr, -60 * w, -298, 120 * w, 96, 34, h("C2A679")); rrect(cr, -60 * w, -298, 120 * w, 96, 34, INK, .55, False, 4); line(cr, [(-60 * w, -252), (60 * w, -252)], h("7A5A3C"), 7); line(cr, [(0, -298), (0, -202)], h("7A5A3C"), 7)
    cr.restore()
def crowd(cr, y, xs, s=.6, bow=0, t=0, walk=0, off=0):
    for i, x in enumerate(xs): back(cr, x, y + (i % 3) * 12, s, 3 + (i * 3 + off) % 8 if len(xs) < 8 else i, bow, t, walk=walk)   # mixes men, women, ages
def rb(i): p = FOLK[i]; return dict(pat=p["pat"], c2=p["c2"], trim=p["trim"], belt=p.get("belt"), cloak=p.get("cloak"), strap=p.get("bag") or p.get("skin"))
father = Person("man", skin="tan", top="#9C4A3A", seed=21, hairstyle="short", hair="#3B2A20", band="3F5F86", robe=rb(0), fw=.97, nose=1.25, brow=1.2)
mother = Person("woman", skin="tan", top="#47668C", hijab="#EADFC8", seed=22, robe=rb(1), fw=.93, fh=.97, nose=.9)
son = Person("boy", skin="tan", top="#DCC79C", seed=23, age="child", robe=rb(2), hairstyle="curly", fw=1.04, fh=.95, eye=1.08, nose=.8)
L1 = Person("man", skin="medium", top="#6F7F57", seed=3, hairstyle="cloth", hijab="#E7DCC6", beardstyle="jaw", hair="#4A3323", robe=rb(6), fw=.88, fh=1.05, nose=1.4)
L2 = Person("man", skin="tan", top="#E9DEC6", seed=5, hairstyle="curly", hair="#1E1712", beardstyle="full", band="9C4A3A", robe=rb(5), fw=1.10, fh=.96, nose=1.3, brow=1.5)
L3 = Person("man", skin="light", top="#7C5A41", seed=8, hairstyle="bald", hair="#9A938A", beardstyle="long", elder=True, robe=rb(8), fw=1.04, fh=.94, nose=1.2, eye=.88)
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
        L = [fixar(l) for l in ar]; sz = 69          # as large as the width allows (readable on a phone), same size on both lines
        while max(F(AQ, sz).getlength(l, direction="rtl", language="ar") for l in L) > 1800: sz -= 1
        y0 = int(14 + 1.16 * sz); p = int(2.1 * sz); y1 = y0 + p * (len(L) - 1); hh = int(y1 + 1.22 * sz + 46)
        R = Image.new("RGBA", (W_, hh + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(R); d.rectangle((0, 0, W_, hh), fill=NAVY + (236,)); d.rectangle((0, hh, W_, hh + 4), fill=GOLD + (200,))
        for i, l in enumerate(L): d.text((960, y0 + i * p), l, font=F(AQ, sz), fill=(255, 226, 150, 255), anchor="mm", direction="rtl", language="ar")
        d.text((960, hh - 25), f"Al-Baqarah {ref}  ·  Meaning, in our own words", font=F(PM, 30), fill=MINT + (255,), anchor="mm"); _rib[key] = R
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
def big_ar(im, t, s0, e0, txt, y, size, sub=None, cx=960):
    a = kk(t, s0, .5) * (1 - kk(t, e0, .35))
    if a <= 0: return
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); al = int(255 * a)
    d.text((cx, y), txt, font=F(AB, size), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar", stroke_width=5, stroke_fill=(20, 18, 30, int(al * .8)))
    if sub: d.text((cx, y + size * 1.08), sub, font=F(PM, 40), fill=CREAM + (al,), anchor="mm", stroke_width=3, stroke_fill=(20, 18, 30, int(al * .8)))
    im.alpha_composite(ov)
# ---------- frame / build ----------
SH, KIN, RIB, CAP, PIL_, AR_ = [], [], [], [], [], []
END = [560]
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo')     # the channel's logo intro (same one as Ep 7), 36.28-44.04 on the v4 clock ; make it with: ffmpeg -ss 36.28 -t 7.76 -i long/ep08_baqarah_58-66.mp4 -vf fps=25 -q:v 2 logo/%04d.jpg
def frame(t):
    if 36.20 <= t < 36.54: return Image.blend(frame(36.19), Image.new('RGB', (W_, H_)), min(1, (t - 36.20) / .30))       # fade out, logo, fade in
    if 44.02 <= t < 44.32: return Image.blend(Image.new('RGB', (W_, H_)), frame(44.33), (t - 44.02) / .30)
    if 36.54 <= t < 44.02: return Image.open(f'{LOGO}/{min(194, int((t - 36.28) * 25) + 1):04d}.jpg').convert('RGB')
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); cr = cairo.Context(s)
    i = max(j for j, x in enumerate(SH) if x[0] <= t); cur = SH[i]; nx = SH[i + 1][0] if i + 1 < len(SH) else END[0]
    cr.save(); cur[1](cr, t, t - cur[0], min(1, (t - cur[0]) / max(.01, nx - cur[0]))); cr.restore(); s.flush()
    im = Image.frombuffer("RGBA", (W_, H_), bytes(s.get_data()), "raw", "BGRA", 0, 1).copy(); im.putalpha(255)
    if i and t - cur[0] < .24:      # short dissolve between shots
        s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); c2 = cairo.Context(s2); p = SH[i - 1]; p[1](c2, t, t - p[0], 1.0); s2.flush()
        pi = Image.frombuffer("RGBA", (W_, H_), bytes(s2.get_data()), "raw", "BGRA", 0, 1).copy(); pi.putalpha(255); im = Image.blend(pi, im, (t - cur[0]) / .24)
    for r in RIB: ribbon(im, t, r)
    for k_ in KIN:      # words that go with a verse sit below the (tall) Arabic band
        kw = k_[1]; kin(im, t, *k_[0], **(dict(kw, y=kw["y"] + 84) if kw.get("y") == 400 and any(r[0] - .3 <= k_[0][0] <= r[1] for r in RIB) else kw))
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
