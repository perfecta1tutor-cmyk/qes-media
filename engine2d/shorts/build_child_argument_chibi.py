"""'Your Child Is Watching Every Argument' v4, chibi style (reference standard: YouTube Short 0rJpmWLINes). 28 Dec 2026.
Same Speko voices as v1 (lines cut from the v1 mix), tighter timing, a cut every ~2 s, word-highlight captions, pop SFX.
Hadith: Sahih al-Bukhari 6114 (also Muslim 2609), meaning paraphrased. Usage: python3 build_child_argument_chibi.py [still_times]"""
import sys, os, math, json, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from chibi import *

CA = "/home/claude/argu/ca"; D = f"{CA}/proc"; OUT = f"{CA}/child_argument_v4.mp4"
FPS = 30; SR = 48000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
ORDER = [("W1", 0.3), ("N1", 0.45), ("N2", 0.35), ("W2", 1.1), ("C1", 0.45), ("N3", 1.3), ("W3", 0.6), ("H1", 0.3), ("N4", 0.7), ("N5", 0.5)]
AUD = {n: load(f"{D}/{n}.wav") for n, _ in ORDER}
tl = {}; t = 0.0
for n, g in ORDER: t += g; tl[n] = (t, t + len(AUD[n]) / SR); t = tl[n][1]
TOTAL = round(t + 2.6, 2)
WORDS = json.load(open(f"{D}/words.json"))
FIX = {"realize": "realise", "realize.": "realise."}
def T(n): return tl[n][0]
def E(n): return tl[n][1]
def env(n):
    a = AUD[n]; w = SR // FPS; m = len(a) // w; e = np.sqrt((a[:m * w].reshape(m, w) ** 2).mean(1)); e /= e.max() + 1e-6
    return np.clip((e - 0.1) * 1.7, 0, 1)
ENV = {n: env(n) for n, _ in ORDER}
def talk(n, t):
    s, e = tl[n]
    if not (s <= t <= e): return 0.0
    i = int((t - s) * FPS); return float(ENV[n][i]) if i < len(ENV[n]) else 0.0

W = Person("wife", 3); H = Person("husband", 7); B = Person("boy", 11)

# ---------------- camera helpers ----------------
def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def topil(s, rgba=False):
    s.flush(); im = Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1)
    return im if rgba else im.convert("RGB")
def cam(cr, cx, cy, z):
    cr.translate(VW / 2, VH / 2); cr.scale(z, z); cr.translate(-cx, -cy)
def ph(n, t): s, e = tl[n]; return clamp((t - s) / max(0.01, e - s))

def car_on_floor(cr, t, x, y, s=1.0, moving=True):
    toy_car(cr, x + (math.sin(t * 2.2) * 30 if moving else 0), y, s, t, spin=t * 8 if moving else 0)

# ---------------- shots ----------------
def s_ots(t):          # wife mid-line, husband's back blurred in fg
    s, cr = surf(); cr.save(); cam(cr, 420, 1180, 1.55)
    living_room(cr, t, day=False); W.draw(cr, 380, 1600, 1.0, t, "angry", look=(0.7, 0), talk=talk("W1", t) * 1.2,
                                          arms={"R": [(40, 100), (110, 60)]}, extra=lambda c, hx, hy, hr: anger(c, hx, hy, hr, t))
    cr.restore(); base = topil(s)
    f, cf = surf(); cf.save(); cam(cf, 420, 1180, 1.55)
    # husband's back (head + shoulders), big and soft in the right foreground
    ell(cf, 690, 1080, 130, 140); fill_ink(cf, h("5A3A26")); rr(cf, 520, 1220, 360, 420, 90); fill_ink(cf, h("B5473A"))
    cf.restore(); fg = topil(f, True).filter(ImageFilter.GaussianBlur(14))
    base.paste(fg, (0, 0), fg); return base
def s_husb_close(t):
    s, cr = surf(); cam(cr, 540, 1050, 1.9); living_room(cr, t, day=False)
    H.draw(cr, 540, 1600, 1.0, t, "guilty", look=(-0.6, 0.4), extra=lambda c, hx, hy, hr: sweat(c, hx, hy, hr, t)); return topil(s)
def s_wide_night(t, focus_kid):
    s, cr = surf(); cam(cr, 540, 1250, 1.12); living_room(cr, t, day=False); sofa(cr, 540, 1240, day=False)
    W.draw(cr, 300, 1560, 0.85, t, "annoyed", look=(0.6, 0), talk=0.3 * abs(math.sin(t * 9)) if not focus_kid else 0, arms={"R": [(40, 100), (100, 70)]})
    H.draw(cr, 790, 1560, 0.85, t, "guilty", look=(-0.6, 0.2), extra=lambda c, hx, hy, hr: sweat(c, hx, hy, hr, t))
    base = topil(s)
    if focus_kid: base = base.filter(ImageFilter.GaussianBlur(6))
    k, ck = surf(); cam(ck, 540, 1250, 1.12)
    B.draw(ck, 520, 1830, 0.8, t, "worried" if focus_kid else "neutral", look=(0, -0.5) if focus_kid else (0.3, 0.6),
           arms={"R": [(30, 60), (80, 110)]}); car_on_floor(ck, t, 640, 1800, 0.7, moving=not focus_kid)
    kid = topil(k, True)
    if not focus_kid: kid = kid.filter(ImageFilter.GaussianBlur(5))
    base.paste(kid, (0, 0), kid); return base
def s_car_insert(t):
    s, cr = surf(); cam(cr, 600, 1770, 3.0); living_room(cr, t, day=False)
    stop = clamp((t - (T("N1") + 1.5)) / 0.5)
    toy_car(cr, 600 + 40 * (1 - ease(stop)) * math.sin(t * 3), 1790, 1.0, t, spin=t * 8 * (1 - stop))
    return topil(s)
def s_kid_close(t, expr="worried", lookx=None):
    s, cr = surf(); cam(cr, 540, 1290, 2.0); living_room(cr, t, day=False)
    lx = lookx if lookx is not None else (-0.8 if (t * 0.9) % 2 < 1 else 0.8)
    B.draw(cr, 540, 1700, 1.0, t, expr, look=(lx, -0.2)); return topil(s)
def s_day_wife_asks(t):
    s, cr = surf(); cam(cr, 540, 1250, 1.25); living_room(cr, t, day=True); sofa(cr, 540, 1240); basket(cr, 860, 1700)
    W.draw(cr, 330, 1620, 0.95, t, "smile", look=(0.6, 0.3), talk=talk("W2", t), arms={"R": [(60, 80), (170, 60)]})
    B.draw(cr, 620, 1760, 0.85, t, "neutral", look=(-0.6, -0.3)); toy_car(cr, 720, 1740, 0.7); return topil(s)
def s_kid_shouts(t):
    s, cr = surf(); cam(cr, 540, 1290, 2.0); living_room(cr, t, day=True)
    B.draw(cr, 540, 1700, 1.0, t, "annoyed", look=(-0.6, -0.2), talk=talk("C1", t) * 1.3, arms={"L": [(-40, 40), (-90, 0)]}); return topil(s)
def s_parents_shocked(t, k):
    s, cr = surf(); cam(cr, 540, 1150, 1.45); living_room(cr, t, day=True); sofa(cr, 540, 1240)
    W.draw(cr, 360, 1620, 0.95, t, "shocked", look=(0.3, 0.4), extra=lambda c, hx, hy, hr: mark(c, hx - 150, hy - 120, "!"))
    H.draw(cr, 740, 1620, 0.95, t, "shocked", look=(-0.3, 0.4), extra=lambda c, hx, hy, hr: mark(c, hx + 110, hy - 120, "?!"))
    return topil(s)
def s_parents_look(t):
    s, cr = surf(); cam(cr, 540, 1100, 1.6); living_room(cr, t, day=True); sofa(cr, 540, 1240)
    W.draw(cr, 380, 1620, 0.95, t, "guilty", look=(0.8, 0)); H.draw(cr, 720, 1620, 0.95, t, "guilty", look=(-0.8, 0))
    base = topil(s); k, ck = surf(); cam(ck, 540, 1100, 1.6)
    B.draw(ck, 540, 2050, 1.0, t, "neutral", look=(0, -0.6)); kid = topil(k, True).filter(ImageFilter.GaussianBlur(8))
    base.paste(kid, (0, 0), kid); return base
def s_apology(t, who):
    s, cr = surf(); cam(cr, 540, 1120, 1.5); living_room(cr, t, day=True); sofa(cr, 540, 1240)
    if who == "W3":
        W.draw(cr, 430, 1620, 0.95, t, "guilty", look=(0.7, 0.1), talk=talk("W3", t), arms={"R": [(50, 90), (130, 60)]})
        H.draw(cr, 720, 1620, 0.95, t, "soft", look=(-0.7, 0))
    else:
        W.draw(cr, 430, 1620, 0.95, t, "soft", look=(0.7, 0), arms={"R": [(50, 90), (130, 60)]})
        H.draw(cr, 720, 1620, 0.95, t, "smile", look=(-0.7, 0), talk=talk("H1", t), arms={"L": [(-50, 90), (-120, 60)]})
        a = clamp((t - T("H1") - 0.6) / 0.4); heart(cr, 580, 760 - 30 * a, 26 * a, a) if a > 0 else None
    return topil(s)
def s_kid_smiles(t):
    s, cr = surf(); cam(cr, 540, 1290, 2.0); living_room(cr, t, day=True)
    B.draw(cr, 540, 1700, 1.0, t, "smile", look=(0, -0.3)); sparkle(cr, 700, 980, 30 * (0.8 + 0.2 * math.sin(t * 6))); return topil(s)
def s_tidy(t):
    s, cr = surf(); z = 1.15 + 0.06 * ph("N4", t); cam(cr, 560, 1330, z); living_room(cr, t, day=True); sofa(cr, 540, 1240)
    k = ease(clamp((t - T("N4") - 1.0) / 2.5)); bx, by = 820, 1720
    basket(cr, bx, by, full=k)
    W.draw(cr, 330, 1640, 0.9, t, "smile", look=(0.6, 0.3)); H.draw(cr, 600, 1640, 0.9, t, "smile", look=(0.6, 0.3), arms={"R": [(60, 100), (150, 150)]})
    cx, cy = lerp(640, bx, k), lerp(1770, by - 70 - 60 * math.sin(k * math.pi), k)
    B.draw(cr, 520, 1810, 0.8, t, "happy", look=(0.8, 0), arms={"R": [(50, 60), (cx - 520 - 60, cy - 1810 + 260)]} if k < 0.95 else None)
    toy_car(cr, cx, cy, 0.7); return topil(s)
def s_end(t):
    s, cr = surf(); z = 1.35 - 0.25 * ease(clamp((t - T("N5")) / 6)); cam(cr, 540, 1300, z); living_room(cr, t, day=True); sofa(cr, 540, 1240); basket(cr, 860, 1720, 1)
    W.draw(cr, 320, 1630, 0.9, t, "happy", look=(0.5, 0.2)); H.draw(cr, 760, 1630, 0.9, t, "smile", look=(-0.5, 0.2))
    B.draw(cr, 540, 1800, 0.85, t, "happy", look=(0, -0.3))
    for i, (x, y) in enumerate(((440, 860), (640, 800), (540, 740))):
        a = clamp((t - T("N5") - 0.5 - i * 0.4) / 0.4)
        if a > 0: heart(cr, x, y - 20 * math.sin(t * 2 + i), 24 + 6 * i, a)
    return topil(s)

CUTS = None
def plate(t):
    w1e, n1, n2, w2, c1, n3, w3, h1, n4, n5 = E("W1"), T("N1"), T("N2"), T("W2"), T("C1"), T("N3"), T("W3"), T("H1"), T("N4"), T("N5")
    if t < w1e + 0.05: return s_ots(t)
    if t < n1 + 0.2: return s_husb_close(t)
    if t < n1 + 1.4: return s_wide_night(t, False)
    if t < n2: return s_car_insert(t)
    if t < n2 + 1.4: return s_kid_close(t)
    if t < w2 - 0.6: return s_wide_night(t, True)
    if t < c1: return s_day_wife_asks(t)
    if t < E("C1") + 0.15: return s_kid_shouts(t)
    if t < n3 + 1.2: return s_parents_shocked(t, 0)
    if t < n3 + 2.6: return s_parents_look(t)
    if t < w3: return s_kid_close(t, "worried", 0.0)
    if t < h1: return s_apology(t, "W3")
    if t < E("H1") + 0.3: return s_apology(t, "H1")
    if t < n4: return s_kid_smiles(t)
    if t < n5: return s_tidy(t)
    return s_end(t)

# ---------------- overlay (PIL) ----------------
GF = "/usr/share/fonts/truetype/google-fonts/"; PB = GF + "Poppins-Bold.ttf"; PM = GF + "Poppins-Medium.ttf"
AB = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf"; AMR = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Regular.ttf"
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]
YEL = (255, 213, 74); WHITE = (255, 255, 255); MINT = (127, 224, 194); GOLD = (232, 194, 106)
def txt(d, xy, s, f, fill, sw=6, anchor="mm", **kw): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(20, 14, 10, fill[3] if len(fill) > 3 else 255), **kw)
def captions(d, t):
    for n, (s, e) in tl.items():
        if not (s - 0.05 <= t <= e + 0.25): continue
        ws = [(FIX.get(w, w), s + a, s + b) for w, a, b in WORDS[n]]
        # chunks of up to 4 words, shown while spoken
        chunks = [ws[i:i + 3] for i in range(0, len(ws), 3)]
        cur = chunks[-1]
        for c in chunks:
            if t <= c[-1][2] + 0.05: cur = c; break
        line = " ".join(w for w, _, _ in cur).upper(); fs = 64
        while d.textlength(line, font=F(PB, fs)) > 940 and fs > 40: fs -= 2
        f = F(PB, fs)
        x = VW / 2 - d.textlength(line, font=f) / 2; y = 1470
        for w, a, b in cur:
            wu = w.upper(); col_ = YEL if a - 0.02 <= t < b + 0.02 else WHITE
            sp = []
            if "ﷺ" in wu:
                txt(d, (x, y), wu, F(AMR, 70), col_, anchor="lm")
            else:
                txt(d, (x, y), wu, f, col_, anchor="lm")
            x += d.textlength(wu + " ", font=f)
        return
def overlay(img, t):
    im = img.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    # hook title (first 2.6 s): two pill tags like the reference
    a = 1 - clamp((t - 2.3) / 0.4)
    if a > 0:
        al = int(255 * a)
        for i, (s, fg, bg) in enumerate((("YOUR CHILD IS WATCHING", (190, 50, 45), (255, 255, 255)), ("EVERY ARGUMENT", (255, 255, 255), (190, 50, 45)))):
            f = F(PB, 54); w = d.textlength(s, font=f); y = 150 + i * 100
            d.rounded_rectangle((VW / 2 - w / 2 - 34, y - 44, VW / 2 + w / 2 + 34, y + 44), 44, fill=bg + (al,), outline=(40, 28, 22, al), width=6)
            d.text((VW / 2, y), s, font=f, fill=fg + (al,), anchor="mm")
    # 'Later that day' pill
    s0 = E("N2") + 0.4; a = clamp((t - s0) / 0.2) * (1 - clamp((t - T("W2") - 0.2) / 0.3))
    if a > 0:
        al = int(255 * a); f = F(PB, 50); w = d.textlength("LATER THAT DAY", font=f)
        d.rounded_rectangle((VW / 2 - w / 2 - 34, 170 - 42, VW / 2 + w / 2 + 34, 170 + 42), 42, fill=(255, 255, 255, al), outline=(40, 28, 22, al), width=6)
        d.text((VW / 2, 170), "LATER THAT DAY", font=f, fill=(40, 28, 22, al), anchor="mm")
    # hadith (floating, top, clear of faces)
    a = clamp((t - T("N4") - 0.4) / 0.4) * (1 - clamp((t - E("N4") - 0.3) / 0.4))
    if a > 0:
        al = int(255 * a); y = 150
        for ln in ["لَيْسَ الشَّدِيدُ بِالصُّرَعَةِ،", "إِنَّمَا الشَّدِيدُ الَّذِي يَمْلِكُ نَفْسَهُ عِنْدَ الْغَضَبِ"]:
            txt(d, (VW / 2, y), ln, F(AB, 56), GOLD + (al,), direction="rtl", language="ar"); y += 92
        txt(d, (VW / 2, y + 5), "Sahih al-Bukhari 6114", F(PB, 38), WHITE + (al,), sw=5)
        txt(d, (VW / 2, y + 55), "meaning paraphrased", F(PM, 30), MINT + (al,), sw=4)
    # end line
    a = clamp((t - (E("N5") + 0.2)) / 0.4)
    if a > 0:
        al = int(255 * a)
        txt(d, (VW / 2, 200), "TEACH THEM LOVE", F(PB, 74), WHITE + (al,), sw=7)
        txt(d, (VW / 2, 295), "BY SHOWING THEM LOVE.", F(PB, 64), YEL + (al,), sw=7)
    captions(d, t)
    d.text((VW - 40, 1840), "Dramatisation", font=F(PM, 24), fill=(255, 255, 255, 170), anchor="rm", stroke_width=2, stroke_fill=(0, 0, 0, 120))
    d.text((VW / 2, 1868), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=GOLD + (230,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return im.convert("RGB")

def frame(t): return overlay(plate(t), t)

# ---------------- audio ----------------
def sfx_pop(n=0.09, f0=900, f1=420):
    tt = np.arange(int(n * SR)) / SR; f = np.linspace(f0, f1, len(tt)); ph_ = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph_) * np.exp(-tt * 30) * 0.22).astype(np.float32)
def sfx_ding():
    tt = np.arange(int(0.7 * SR)) / SR
    return ((np.sin(2 * np.pi * 1568 * tt) + 0.5 * np.sin(2 * np.pi * 2349 * tt)) * np.exp(-tt * 6) * 0.07).astype(np.float32)
def sfx_whoosh():
    rng = np.random.default_rng(5); n = rng.standard_normal(int(0.5 * SR)).astype(np.float32); n = np.convolve(n, np.ones(40) / 40, mode='same')
    return n * np.sin(np.linspace(0, np.pi, len(n))) ** 2 * 0.25
def audio(out):
    o = np.zeros(int(TOTAL * SR), np.float32)
    def put(a, s, g=1.0):
        i = int(s * SR); o[i:i + len(a)] += g * a[:max(0, len(o) - i)]
    for n, (s, e) in tl.items(): put(AUD[n], s)
    for s in (0.25, E("C1") + 0.2, E("C1") + 0.35): put(sfx_pop(), s)
    put(sfx_whoosh(), E("N2") + 0.3)
    for s in (T("H1") + 0.6, T("N5") + 0.5, T("N5") + 0.9, T("N5") + 1.3, E("N5") + 0.2): put(sfx_ding(), s)
    o /= max(1, np.abs(o).max() / 0.95); o.tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32",
                    '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: frame(float(tt)).save(f"{CA}/v4_{tt}.png")
        print({k: (round(a, 2), round(b, 2)) for k, (a, b) in tl.items()}, TOTAL)
    else:
        audio(f"{CA}/mix4.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", f"{CA}/mix4.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); print(p.wait(), TOTAL)
