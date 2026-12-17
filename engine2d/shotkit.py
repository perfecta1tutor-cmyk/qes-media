"""Shot-based helpers on top of dua_short/chars2d: timed phrase captions, cuts, open du'a palms, phone close-ups, landscapes."""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dua_short import *
from scenes2d import *
from multiprocessing import Pool

EXPR['calm']['brow'] = (3, -1); EXPR['smile']['brow'] = (5, -1); EXPR['peaceful']['brow'] = (2, -1)   # softer, not frowning
PALM = h("E3B48F")
def cam(cr, k=1.0, cx=540, cy=1000, dx=0, dy=0):
    cr.translate(dx, dy); cr.translate(cx, cy); cr.scale(k, k); cr.translate(-cx, -cy)

def open_palm(cr, x, y, s, side, skin):
    """one cupped hand of a du'a: palm facing up, seen slightly from above; little finger on the inside, thumb outside"""
    cr.save(); cr.translate(x, y); cr.scale(s * side, s * .8); cr.rotate(.12)
    pale = tuple(c + (1 - c) * .2 for c in skin)
    segs = [((-24, -14), (-29, -50)), ((-8, -20), (-10, -64)), ((9, -20), (10, -66)), ((25, -14), (29, -54))]; thumb = ((34, 12), (54, -14))
    for (a, b) in segs + [thumb]: line(cr, [a, b], INK, 25)
    ellipse(cr, 0, 6, 45, 37, INK)
    for (a, b) in segs + [thumb]: line(cr, [a, b], pale, 17)
    ellipse(cr, 0, 6, 41, 33, pale); ellipse(cr, 0, 8, 25, 16, shade(skin, .92), .55)
    cr.restore()

def dua_arms(k=1.0, child=False):
    """arms from hanging (0) to du'a (1); hands apart so both palms read"""
    out = {}
    for side, sx in (("L", -1), ("R", 1)):
        down = [(sx * 25, 160), (sx * 30, 330)]; up = [(sx * 30, 185), (sx * (-38 if child else -84), 120)]
        out[side] = [(lerp(a[0], b[0], k), lerp(a[1], b[1], k)) for a, b in zip(down, up)]
    return out
def draw_palms(cr, p, x, y, s, t, k=1.0):
    """call after p.draw with dua_arms(k): covers the round fists by open palms"""
    if k < .55: return
    sw = 105 if p.age == "child" else 150; br = math.sin(t * 2.1 + p.seed) * 3
    for side, sx in (("L", -1), ("R", 1)):
        ax, ay = dua_arms(k, p.age == "child")[side][-1]
        open_palm(cr, x + s * (sx * (sw - 22) + ax), y + s * (40 + br + 35 + ay - 14), s * (1.0 if p.age != "child" else .9), sx, p.skin)

def ptext(cr, s, x, y, size, c, a=1, anchor="l", bold=True):
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size); e = cr.text_extents(s)
    if anchor == "m": x -= e.x_advance / 2
    cr.move_to(x, y); col(cr, c, a); cr.show_text(s); cr.new_path(); return e.x_advance

def big_phone(cr, cx, cy, w, hh, rot=0):
    cr.translate(cx, cy); cr.rotate(rot)
    rrect(cr, -w / 2 - 22, -hh / 2 - 22, w + 44, hh + 44, 70, h("0E1016")); rrect(cr, -w / 2, -hh / 2, w, hh, 52, h("F1F4F8"))

def hand_fist(cr, x, y, s, skin, sleeve, rot=0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    line(cr, [(0, 40), (30, 340)], INK, 108); line(cr, [(0, 40), (30, 340)], sleeve, 96)
    line(cr, [(-12, -10), (-16, -92)], INK, 40); ellipse(cr, 0, 20, 54, 56, INK)
    line(cr, [(-12, -10), (-16, -92)], skin, 30); ellipse(cr, 0, 20, 48, 50, skin); cr.restore()

# ---------- landscapes (never any figure) ----------
def hills(cr, y, amp, c, seed, t=0):
    cr.new_path(); cr.move_to(-200, VH + 100)
    for i in range(0, 36): 
        x = -200 + i * 44; cr.line_to(x, y + amp * math.sin(i * .41 + seed) + amp * .45 * math.sin(i * .93 + seed * 2))
    cr.line_to(VW + 300, VH + 100); cr.close_path(); col(cr, h(c)); cr.fill()
def town(cr, x, y, s, wallc="B98A5C", lit=0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for i, (bx, bw, bh) in enumerate(((-300, 110, 150), (-200, 90, 210), (-120, 130, 170), (20, 100, 230), (110, 130, 160), (230, 90, 190))):
        rect(cr, bx, -bh, bw, bh, shade(h(wallc), .86 + .05 * (i % 3)))
        for j in range(2): rect(cr, bx + 22 + j * 40, -bh + 40, 18, 28, h("FFD98A") if lit else h("5B3F2A"), .95 if lit else .8)
    rect(cr, -360, -95, 720, 95, h(wallc))
    for i in range(18): rect(cr, -360 + i * 41, -113, 24, 20, h(wallc))
    cr.restore()
def road(cr, y0, x0, w1=520, c="E4C794"):
    cr.new_path(); cr.move_to(x0 - 9, y0); cr.curve_to(x0 + 40, y0 + 180, 250, y0 + 330, 540 - w1 / 2, VH + 40)
    cr.line_to(540 + w1 / 2, VH + 40); cr.curve_to(640, y0 + 380, x0 + 130, y0 + 190, x0 + 9, y0); cr.close_path(); col(cr, h(c)); cr.fill()

# ---------- overlay ----------
def overlay2(img, t, S):
    im = img.convert("RGBA")
    for c in S.get("cards", []):
        a = kk(t, c["t"][0]) * (1 - kk(t, c["t"][1]))
        if a > 0: c["fn"](im, a, t)
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle((40, 70, VW - 40, 300), 30, fill=NAVY + (235,))
    for txt, y, sz, c in ((S["band"][0], 135, 62, WHITE), (S["band"][1], 228, 66, GOLD)):
        while F(PB, sz).getlength(txt) > 940: sz -= 2
        d.text((VW / 2, y), txt, font=F(PB, sz), fill=c, anchor="mm")
    for s0, e0, txt in S["caps"]:
        if s0 - .05 <= t < e0:
            ls = wrap(d, txt, F(PB, 52), 900); y = 1560
            for l in ls:
                w = d.textlength(l, font=F(PB, 52)); d.rounded_rectangle((VW / 2 - w / 2 - 24, y - 44, VW / 2 + w / 2 + 24, y + 42), 24, fill=(10, 15, 28, 225))
                mixed(d, (VW / 2, y), l, F(PB, 52), CREAM); y += 100
    d.rounded_rectangle((330, 1836, 750, 1886), 20, fill=NAVY + (150,)); d.text((VW / 2, 1861), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=GOLD + (240,), anchor="mm")
    if S.get("series"): d.text((VW / 2, 1812), S["series"], font=F(PB, 26), fill=MINT + (240,), anchor="mm")
    d.rounded_rectangle((56, 1836, 250, 1886), 16, fill=NAVY + (130,)); d.text((153, 1861), "Dramatisation", font=F(PM, 24), fill=(255, 255, 255, 220), anchor="mm")
    return im.convert("RGB")
def wrap(d, s, fnt, maxw):            # like dua_short.wrap, but a no-break space (Prophet\u00a0\uFDFA) never splits
    out, cur = [], ""
    for w in s.split(" "):
        tt = (cur + " " + w) if cur else w
        if d.textlength(tt, font=fnt) > maxw and cur: out.append(cur); cur = w
        else: cur = tt
    return out + [cur]
def tcard(y0, hh, rows, sub=None):
    """rows: (text, font, size, colour, y)"""
    def fn(im, a, t):
        card(im, a, y0, hh); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
        for (txt, f, sz, c, y) in rows:
            if f == AQ: d.text((VW / 2, y), txt, font=F(AQ, sz), fill=c + (al,), anchor="mm", direction="rtl", language="ar")
            else: mixed(d, (VW / 2, y), txt, F(f, sz), c + (al,))
    return fn

_S = {}
def _frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); cr = cairo.Context(s)
    cur = [x for x in _S["shots"] if x[0] <= t][-1]; nxt = [x[0] for x in _S["shots"] if x[0] > t] + [_S["total"]]
    cr.save(); cur[1](cr, t, t - cur[0], (t - cur[0]) / (nxt[0] - cur[0])); cr.restore()
    return overlay2(surf_to_pil(s), t, _S)
def _part(a):
    i0, i1, out = a
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "19", "-preset", "fast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(_frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); return out
def build(S, audio, out):
    _S.update(S)
    if len(sys.argv) > 1:
        d = os.path.dirname(out); n = []
        for tt in sys.argv[1:]: _frame(float(tt)).resize((432, 768)).save(f"{d}/st_{float(tt):05.1f}.png"); n.append(f"{d}/st_{float(tt):05.1f}.png")
        W = Image.new("RGB", (432 * min(6, len(n)), 768 * ((len(n) + 5) // 6)))
        for i, f in enumerate(n): W.paste(Image.open(f), (432 * (i % 6), 768 * (i // 6)))
        W.save(out.replace(".mp4", "_sheet.jpg"), quality=88); return
    N = round(S["total"] * FPS); m = N // 2
    with Pool(2) as P: parts = P.map(_part, [(0, m, out + ".a.mp4"), (m, N, out + ".b.mp4")])
    open(out + ".txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", out + ".txt", "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy"] + (["-c:a", "copy"] if not audio.endswith(".wav") else ["-c:a", "aac", "-b:a", "192k"]) + ["-movflags", "+faststart", out], check=True)
    for p in parts + [out + ".txt"]: os.remove(p)
