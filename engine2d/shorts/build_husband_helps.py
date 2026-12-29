"""Tue 29 Dec 12:30 'A Husband Who Helps at Home - A Sunnah We Forget' (ChatGPT G-PIVOT-WEEK-28DEC-03JAN).
Chibi standard (0rJpmWLINes). Speko Munsit voices: Huda (wife), Jad (husband), Yousef MSA (narrator). Sahih al-Bukhari 676 (Aisha).
Cover frame (thumbnail) is the first 0.5 s."""
import sys, os, math, json, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from chibi import *

D = "/home/claude/hh/lines"; OUT = "/home/claude/hh/husband_helps_v3.mp4"; FPS = 30; SR = 48000; COVER = 0.5
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
SCRIPT = {"p0": "She's been on her feet all afternoon.", "p1": "Rice on the stove, dishes in the sink, laundry waiting... and dinner in twenty minutes.",
          "p2": "Dear, have you seen my charger?", "p3": "Check the drawer.", "p4": "Wait... let me do the dishes.", "p5": "You? The dishes?",
          "p6": "Why not? It's Sunnah.", "p7": "Aisha (may Allah be pleased with her) was asked what the Prophet (peace be upon him) did at home.",
          "p8": "She said: he would help his family, and when it was time for prayer, he went out to pray.",
          "p9": "Dishes done. What's next?", "p10": "Next? You just made my whole evening.", "p11": "Help at home. It's a Sunnah many of us forget."}
ORDER = [("p0", 0.25), ("p1", 0.25), ("p2", 0.45), ("p3", 0.3), ("p4", 0.5), ("p5", 0.25), ("p6", 0.25), ("p7", 0.55), ("p8", 0.2), ("p9", 0.6), ("p10", 0.3), ("p11", 0.5)]
AUD = {n: load(f"{D}/{n}.wav") for n, _ in ORDER}
tl = {}; t = COVER
for n, g in ORDER: t += g; tl[n] = (t, t + len(AUD[n]) / SR); t = tl[n][1]
TOTAL = round(t + 2.4, 2)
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
def talks(names, t): return max(talk(n, t) for n in names)
WIFE_L = ["p1", "p3", "p5", "p10"]; HUS_L = ["p2", "p4", "p6", "p9"]
# word timings: script words spread over the line by length (Whisper mishears names/terms)
def words_for(n):
    s, e = tl[n]; ws = SCRIPT[n].split(); L = [len(w) + 1 for w in ws]; tot = sum(L); out = []; c = s
    for w, l in zip(ws, L): d = (e - s) * l / tot; out.append((w, c, c + d)); c += d
    return out
WT = {n: words_for(n) for n, _ in ORDER}

HUS = Person("husband", 5, shirt=h("3E6FA8"), plaid=h("2C5280"), hair=h("2E211A"), beard=h("2E211A"), trousers=h("3A3F4A"))
WIFE = Person("wife", 8, hijab=h("C98B8B"), hijab2=h("B07272"), vest=h("6E8F5E"), dress=h("F4EDE2"))

def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def topil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
def cam(cr, cx, cy, z): cr.translate(VW / 2, VH / 2); cr.scale(z, z); cr.translate(-cx, -cy)

# ---------- kitchen ----------
def kitchen(cr, t):
    cr.rectangle(-600, -800, VW + 1200, 2000); col(cr, h("E9E1CF")); cr.fill()
    for i in range(14):                                     # tiled splash-back
        for j in range(5): rr(cr, -300 + i * 120, 900 + j * 60, 112, 52, 6); col(cr, h("D7E6E2")); cr.fill()
    cr.rectangle(-600, 1180, VW + 1200, 2200); col(cr, h("C9A77C")); cr.fill(); stroke(cr, [(-600, 1180), (VW + 600, 1180)], lw=6)
    # window (Maghrib-ish evening light)
    rr(cr, 380, 230, 340, 420, 10); fill_ink(cr, h("F3B37A")); stroke(cr, [(550, 230), (550, 650)], lw=8); stroke(cr, [(380, 440), (720, 440)], lw=8)
    rr(cr, 340, 640, 420, 34, 8); fill_ink(cr, h("FFFFFF"))
    ell(cr, 470, 610, 30, 26); fill_ink(cr, h("C8643C"), lw=5); ell(cr, 470, 570, 22, 36); fill_ink(cr, h("5FA06A"), lw=5)
    # upper cabinets
    for x0 in (-200, 40, 800, 1040):
        rr(cr, x0, 240, 220, 330, 10); fill_ink(cr, h("8FB4A8")); ell(cr, x0 + (190 if x0 < 540 else 30), 520, 8, 8); col(cr, INK); cr.fill()
    # fridge right
    rr(cr, 920, 700, 260, 900, 20); fill_ink(cr, h("F4F6F8")); stroke(cr, [(920, 1000), (1180, 1000)], lw=6); stroke(cr, [(950, 820), (950, 920)], lw=8)
    # clock
    ell(cr, 170, 160, 60, 60); fill_ink(cr, h("FFFFFF")); stroke(cr, [(170, 160), (170, 120)], lw=6); stroke(cr, [(170, 160), (200, 170)], lw=6)

def counter(cr, x0, x1, y=1380):
    rr(cr, x0, y, x1 - x0, 46, 10); fill_ink(cr, h("EDE6DA")); cr.rectangle(x0 + 10, y + 46, x1 - x0 - 20, 700); col(cr, h("8FB4A8")); cr.fill()
    for xx in range(int(x0) + 40, int(x1) - 40, 260):
        rr(cr, xx, y + 80, 220, 300, 10); fill_ink(cr, h("9CC0B4"), lw=5); ell(cr, xx + 110, y + 110, 26, 7); col(cr, INK); cr.fill()

def pot(cr, x, y, t, steam=True):
    rr(cr, x - 110, y - 120, 220, 130, 24); fill_ink(cr, h("4A5568")); rr(cr, x - 130, y - 135, 260, 30, 12); fill_ink(cr, h("5B6678"))
    for sx in (-1, 1): rr(cr, x + sx * 140 - 25, y - 100, 50, 24, 10); fill_ink(cr, h("2E3440"), lw=5)
    if steam:
        for k in range(3):
            ph_ = (t * 0.7 + k / 3) % 1; a = 1 - ph_; xx = x - 60 + k * 60 + math.sin(t * 3 + k) * 10
            stroke(cr, [(xx, y - 150 - ph_ * 150), (xx + 18, y - 190 - ph_ * 150), (xx, y - 230 - ph_ * 150)], c=(1, 1, 1), lw=10, a=0.7 * a, curve=True)

def sink(cr, x, y, dirty=1.0, t=0.0):
    rr(cr, x - 170, y - 10, 340, 60, 14); fill_ink(cr, h("C9D3DB")); stroke(cr, [(x + 120, y - 10), (x + 120, y - 120), (x + 60, y - 120)], lw=12)
    n = int(round(6 * dirty))
    for i in range(n):                                       # stack of dirty plates
        ell(cr, x - 40 + (i % 2) * 18, y - 10 - i * 18, 92, 20); fill_ink(cr, h("FFFFFF"), lw=5)
        if i % 2 == 0: ell(cr, x - 60 + (i % 2) * 18, y - 14 - i * 18, 20, 6); col(cr, h("C98A4A"), 0.8); cr.fill()
    if dirty < 0.5:                                          # clean rack
        for i in range(5): rr(cr, x - 150 + i * 24, y - 140, 16, 120, 8); fill_ink(cr, h("FFFFFF"), lw=4)

def basket_l(cr, x, y): basket(cr, x, y, full=1.0)
def phone_in_hand(cr, x, y):
    rr(cr, x - 34, y - 60, 68, 120, 12); fill_ink(cr, h("22262E"), lw=5); rr(cr, x - 26, y - 50, 52, 96, 8); col(cr, h("BFE0F5")); cr.fill()

# ---------- shots ----------
def s_wide_busy(t):
    s, cr = surf(); cam(cr, 540, 1150, 1.0 + 0.03 * t); kitchen(cr, t)
    HUS.draw(cr, 860, 1690, 0.78, t, "smile", look=(0, 0.6), arms={"R": [(30, 120), (-30, 160)], "L": [(-30, 120), (30, 160)]})
    phone_in_hand(cr, 860, 1690 - 0.78 * 290)
    WIFE.draw(cr, 360, 1650, 1.0, t, "worried", look=(0.3, 0.5), talk=talk("p1", t), arms={"R": [(70, 110), (150, 170)], "L": [(-60, 120), (-20, 190)]},
              extra=lambda c, hx, hy, hr: sweat(c, hx, hy, hr, t))
    counter(cr, -300, 700); pot(cr, 450, 1380, t); sink(cr, 160, 1380, 1.0); basket_l(cr, 620, 1370); return topil(s)
def s_wife_close(t, expr, n=None, emo=None):
    s, cr = surf(); cam(cr, 420, 1060, 1.9); kitchen(cr, t)
    ext = None
    if emo == "sweat": ext = lambda c, hx, hy, hr: sweat(c, hx, hy, hr, t)
    WIFE.draw(cr, 420, 1650, 1.0, t, expr, look=(0.6, 0), talk=talks(WIFE_L, t), arms={"R": [(70, 110), (150, 170)]}, extra=ext)
    counter(cr, -300, 900); pot(cr, 540, 1380, t)
    if emo == "?!": mark(cr, 600, 800, "?!")
    if emo == "hearts":
        for i, (x, y) in enumerate(((260, 820), (600, 780))): heart(cr, x, y - 15 * math.sin(t * 2 + i), 26)
    return topil(s)
def s_hus_close(t, expr, phone=True, emo=None, look=(0, 0.6)):
    s, cr = surf(); cam(cr, 620, 1060, 1.9); kitchen(cr, t)
    arms = {"R": [(30, 120), (-30, 160)], "L": [(-30, 120), (30, 160)]} if phone else {"R": [(60, 60), (120, -40)]}
    HUS.draw(cr, 620, 1650, 1.0, t, expr, look=look, talk=talks(HUS_L, t), arms=arms)
    if phone: phone_in_hand(cr, 620, 1650 - 290)
    if emo == "!": mark(cr, 780, 820, "!")
    if emo == "sparkle": sparkle(cr, 790, 860, 30); sparkle(cr, 450, 900, 22)
    return topil(s)
def s_sink_insert(t):
    s, cr = surf(); cam(cr, 200, 1330, 2.6); kitchen(cr, t); counter(cr, -300, 700); sink(cr, 160, 1380, 1.0); return topil(s)
def s_washing(t, clean):
    s, cr = surf(); cam(cr, 420, 1180, 1.15); kitchen(cr, t)
    sc = math.sin(t * 9) * 25
    HUS.draw(cr, 260, 1650, 1.0, t, "happy" if clean > 0.5 else "smile", look=(0, 0.6), talk=talks(HUS_L, t),
             arms={"R": [(60, 120), (120 + sc, 190)], "L": [(-40, 120), (60 - sc, 200)]})
    WIFE.draw(cr, 720, 1650, 0.95, t, "soft", look=(-0.6, 0.2), talk=talks(WIFE_L, t), arms={"L": [(-60, 110), (-120, 160)]})
    counter(cr, -300, 1400); sink(cr, 260, 1380, 1 - clean, t); pot(cr, 720, 1380, t)
    if clean > 0.5:
        for i in range(3): sparkle(cr, 160 + i * 110, 1240 - 30 * math.sin(t * 3 + i), 22)
    return topil(s)
def s_two_shot(t):
    s, cr = surf(); cam(cr, 540, 1150, 1.3); kitchen(cr, t)
    HUS.draw(cr, 380, 1650, 1.0, t, "happy", look=(0.6, 0), talk=talks(HUS_L, t), arms={"R": [(60, 80), (150, 60)]})
    WIFE.draw(cr, 700, 1650, 1.0, t, "happy", look=(-0.6, 0), talk=talks(WIFE_L, t), arms={"L": [(-60, 80), (-150, 60)]})
    counter(cr, -300, 1400)
    for i, (x, y) in enumerate(((540, 760), (470, 820), (620, 830))): heart(cr, x, y - 15 * math.sin(t * 2 + i), 26 - i * 4)
    return topil(s)

def plate(t):
    if t < COVER: return cover()
    if t < T("p1") + 1.6: return s_wide_busy(t)
    if t < T("p2") - 0.2: return s_wife_close(t, "worried", emo="sweat")
    if t < T("p3") - 0.15: return s_hus_close(t, "smile")
    if t < T("p4") - 0.2: return s_wife_close(t, "annoyed", emo="sweat")
    if t < T("p4") + 0.6: return s_sink_insert(t)
    if t < T("p5") - 0.1: return s_hus_close(t, "shocked", phone=False, emo="!", look=(-0.6, 0.4))
    if t < T("p6") - 0.1: return s_wife_close(t, "shocked", emo="?!")
    if t < T("p7") - 0.2: return s_hus_close(t, "happy", phone=False, emo="sparkle", look=(-0.5, 0))
    if t < T("p9") - 0.3: return s_washing(t, clamp((t - T("p7")) / 10))
    if t < T("p10") - 0.1: return s_washing(t, 1.0)
    if t < T("p11") - 0.2: return s_wife_close(t, "happy", emo="hearts")
    return s_two_shot(t)

# ---------- overlay ----------
GF = "/usr/share/fonts/truetype/google-fonts/"; PB = GF + "Poppins-Bold.ttf"; PM = GF + "Poppins-Medium.ttf"
AB = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf"; ANT = GF + "ofl/anton/Anton-Regular.ttf"
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]
YEL = (255, 213, 74); WHITE = (255, 255, 255); MINT = (127, 224, 194); GOLD = (232, 194, 106)
def txt(d, xy, s, f, fill, sw=6, anchor="mm", **kw): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(20, 14, 10, fill[3] if len(fill) > 3 else 255), **kw)
def captions(d, t):
    for n, (s, e) in tl.items():
        if not (s - 0.05 <= t <= e + 0.25) or n in ("p7", "p8"): continue
        ws = WT[n]; chunks = [ws[i:i + 3] for i in range(0, len(ws), 3)]; cur = chunks[-1]
        for c in chunks:
            if t <= c[-1][2] + 0.05: cur = c; break
        line = " ".join(w for w, _, _ in cur).upper(); fs = 66
        while d.textlength(line, font=F(PB, fs)) > 940 and fs > 40: fs -= 2
        f = F(PB, fs); x = VW / 2 - d.textlength(line, font=f) / 2; y = 1490
        for w, a, b in cur:
            wu = w.upper(); txt(d, (x, y), wu, f, YEL if a - 0.02 <= t < b + 0.02 else WHITE, anchor="lm"); x += d.textlength(wu + " ", font=f)
        return
def hadith(d, t):
    a = clamp((t - T("p7") - 0.1) / 0.4) * (1 - clamp((t - E("p8") - 0.4) / 0.4))
    if a <= 0: return
    al = int(255 * a); d.rounded_rectangle((60, 90, VW - 60, 480), 36, fill=(20, 14, 10, int(170 * a))); y = 170
    for ln in ("كَانَ يَكُونُ فِي مِهْنَةِ أَهْلِهِ", "فَإِذَا حَضَرَتِ الصَّلَاةُ خَرَجَ إِلَى الصَّلَاةِ"):
        txt(d, (VW / 2, y), ln, F(AB, 60), GOLD + (al,), direction="rtl", language="ar"); y += 100
    txt(d, (VW / 2, y + 5), "SAHIH \u00b7 al-Bukhari 676", F(PB, 40), WHITE + (al,), sw=5); txt(d, (VW / 2, y + 58), "meaning in our own words", F(PM, 30), MINT + (al,), sw=4)
    # English meaning as captions
    ln = SCRIPT["p7"] if t < T("p8") - 0.1 else SCRIPT["p8"]
    words = ln.split(); rows = []; cur = ""
    for w in words:
        c = (cur + " " + w).strip()
        if d.textlength(c.upper(), font=F(PB, 54)) > 950 and cur: rows.append(cur); cur = w
        else: cur = c
    rows.append(cur); yy = 1450; d.rounded_rectangle((40, 1400, VW - 40, 1400 + 72 * len(rows) + 30), 30, fill=(20, 14, 10, int(150 * a)))
    for r in rows: txt(d, (VW / 2, yy), r.upper(), F(PB, 54), WHITE + (al,)); yy += 72
def pill_tags(d, lines, al=255, y0=150):
    for i, (s, fg, bg) in enumerate(lines):
        f = F(PB, 56); w = d.textlength(s, font=f); y = y0 + i * 104
        d.rounded_rectangle((VW / 2 - w / 2 - 34, y - 46, VW / 2 + w / 2 + 34, y + 46), 46, fill=bg + (al,), outline=(40, 28, 22, al), width=6)
        d.text((VW / 2, y), s, font=f, fill=fg + (al,), anchor="mm")
def overlay(img, t):
    im = img.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    a = 1 - clamp((t - 2.6) / 0.4)
    if a > 0 and t >= COVER: pill_tags(d, (("SHE'S DOING EVERYTHING.", (190, 50, 45), (255, 255, 255)), ("HE'S ON HIS PHONE.", (255, 255, 255), (190, 50, 45))), int(255 * a))
    hadith(d, t)
    a = clamp((t - T("p11")) / 0.4)
    if a > 0: txt(d, (VW / 2, 210), "HELP AT HOME.", F(PB, 80), WHITE + (int(255 * a),), sw=7); txt(d, (VW / 2, 310), "IT'S SUNNAH.", F(PB, 80), YEL + (int(255 * a),), sw=7)
    if t >= COVER: captions(d, t)
    d.text((VW - 40, 1840), "Dramatisation", font=F(PM, 24), fill=(255, 255, 255, 170), anchor="rm", stroke_width=2, stroke_fill=(0, 0, 0, 120))
    d.text((VW / 2, 1868), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=GOLD + (230,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return im.convert("RGB")

_cover = None
def cover():
    """Designed thumbnail = first 0.5 s (Shorts feed shows a frame)."""
    global _cover
    if _cover is not None: return _cover
    s, cr = surf(); cam(cr, 540, 1120, 1.25); kitchen(cr, 0.3)
    HUS.draw(cr, 820, 1650, 0.95, 0.3, "smile", look=(0, 0.6), arms={"R": [(30, 120), (-30, 160)], "L": [(-30, 120), (30, 160)]}); phone_in_hand(cr, 820, 1650 - 0.95 * 290)
    WIFE.draw(cr, 320, 1650, 1.0, 0.3, "worried", look=(0.6, 0.2), arms={"R": [(70, 110), (150, 170)]}, extra=lambda c, hx, hy, hr: sweat(c, hx, hy, hr, 0.3))
    counter(cr, -300, 600); pot(cr, 420, 1380, 0.3); sink(cr, 120, 1380, 1.0)
    im = topil(s).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((0, 1330, VW, VH), fill=(0, 0, 0, 235))
    txt(d, (VW / 2, 1450), "SHE'S DOING EVERYTHING", F(ANT, 104), WHITE, sw=7)
    txt(d, (VW / 2, 1600), "HE'S ON HIS PHONE...", F(ANT, 118), YEL, sw=7)
    txt(d, (VW / 2, 1745), "until he remembers a Sunnah", F(PB, 52), (255, 120, 110), sw=5)
    _cover = im.convert("RGB"); return _cover
def frame(t): return cover() if t < COVER else overlay(plate(t), t)

# ---------- audio ----------
def tone(f, n, dec, g):
    tt = np.arange(int(n * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec) * g).astype(np.float32)
def pop(): tt = np.arange(int(0.09 * SR)) / SR; f = np.linspace(900, 420, len(tt)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30) * 0.22).astype(np.float32)
def ding(): return tone(1568, 0.7, 6, 0.07) + tone(2349, 0.7, 6, 0.035)
def whoosh():
    rng = np.random.default_rng(5); n = rng.standard_normal(int(0.5 * SR)).astype(np.float32); n = np.convolve(n, np.ones(40) / 40, mode='same')
    return n * np.sin(np.linspace(0, np.pi, len(n))) ** 2 * 0.25
def kitchen_bed(n):   # soft simmer + room tone
    rng = np.random.default_rng(3); x = rng.standard_normal(n).astype(np.float32); x = np.convolve(x, np.ones(200) / 200, mode='same')
    return x * 0.05
def splash(n):
    rng = np.random.default_rng(9); x = rng.standard_normal(n).astype(np.float32); x = np.convolve(x, np.ones(12) / 12, mode='same')
    m = 0.5 + 0.5 * np.sin(np.arange(n) / SR * 2 * np.pi * 3.0); return x * m * 0.05
def audio(out):
    o = np.zeros(int(TOTAL * SR), np.float32)
    def put(a, s, g=1.0): i = int(s * SR); o[i:i + len(a)] += g * a[:max(0, len(o) - i)]
    put(kitchen_bed(len(o)), 0)
    for n, (s, e) in tl.items(): put(AUD[n], s)
    put(pop(), T("p3") - 0.1); put(pop(), T("p4") + 0.6); put(pop(), T("p5") - 0.1); put(whoosh(), T("p7") - 0.35)
    put(splash(int((T("p9") - T("p7")) * SR)), T("p7"))
    for s in (T("p9") - 0.3, T("p10") + 0.4, T("p11") + 0.2): put(ding(), s)
    o /= max(1, np.abs(o).max() / 0.95); o.tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32", '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(x)).resize((360, 640)) for x in sys.argv[3:]]
        cols = 6; rows = (len(ims) + cols - 1) // cols; sh = Image.new("RGB", (360 * cols, 640 * rows))
        for k, m in enumerate(ims): sh.paste(m, ((k % cols) * 360, (k // cols) * 640))
        sh.save(sys.argv[2], quality=88); print({k: (round(a, 2), round(b, 2)) for k, (a, b) in tl.items()}, TOTAL)
    elif len(sys.argv) > 1 and sys.argv[1] == "cover":
        cover().save(sys.argv[2], quality=92)
    else:
        audio("/home/claude/hh/mix.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", "/home/claude/hh/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); r = p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print(r, TOTAL)
