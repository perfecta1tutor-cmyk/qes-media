"""P060 'Your Mum Called. You Were Too Busy.' v5 in the chibi standard (0rJpmWLINes). 28 Dec 2026.
Same Speko Yousef lines as v4 (/home/claude/p060/lines, p9 = 'If you can, call her today...'). Bukhari 5971 / Muslim 2548; Quran 17:24 (meaning in our own words)."""
import sys, os, math, json, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from chibi import *

D = "/home/claude/p060/lines"; OUT = "/home/claude/p060/mum_called_v5.mp4"; FPS = 30; SR = 48000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
ORDER = [("p0", 0.3), ("p1", 0.35), ("p2", 0.3), ("p3", 0.5), ("p4", 0.4), ("p5", 0.5), ("p6", 0.6), ("p7", 0.6), ("p8", 0.5), ("p9", 0.5)]
AUD = {n: load(f"{D}/{n}.wav") for n, _ in ORDER}
tl = {}; t = 0.0
for n, g in ORDER: t += g; tl[n] = (t, t + len(AUD[n]) / SR); t = tl[n][1]
TOTAL = round(t + 2.6, 2)
WORDS = json.load(open(f"{D}/words.json"))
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
def ph(n, t): s, e = tl[n]; return clamp((t - s) / max(0.01, e - s))

SON = Person("husband", 5, shirt=h("3E6FA8"), plaid=h("3E6FA8"), hair=h("2E211A"), beard=h("2E211A"), trousers=h("3A3F4A"))
MUM = Person("wife", 8, hijab=h("D9C3A5"), hijab2=h("C7AE8C"), vest=h("5E7FA8"), dress=h("F4EDE2"))
KID = Person("boy", 11, tee=h("6FBF73"), shorts=h("3E6FA8"))

def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def topil(s, rgba=False):
    s.flush(); im = Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1)
    return im if rgba else im.convert("RGB")
def cam(cr, cx, cy, z): cr.translate(VW / 2, VH / 2); cr.scale(z, z); cr.translate(-cx, -cy)

def text_c(cr, s, x, y, size, c, bold=True):
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size); ext = cr.text_extents(s); cr.move_to(x - ext.width / 2 - ext.x_bearing, y); col(cr, c); cr.show_text(s)

def office(cr, t):
    cr.rectangle(-600, -800, VW + 1200, 2000); col(cr, h("DCE5EC")); cr.fill()
    cr.rectangle(-600, 1180, VW + 1200, 2200); col(cr, h("9AA8B6")); cr.fill(); stroke(cr, [(-600, 1180), (VW + 600, 1180)], lw=6)
    rr(cr, 560, 240, 440, 520, 10); fill_ink(cr, h("BFE0F5"))
    for i in range(5):
        bh_ = 140 + (i * 53) % 170; rr(cr, 580 + i * 82, 760 - bh_, 66, bh_, 4); fill_ink(cr, h("8FA6BF"), lw=4)
    stroke(cr, [(780, 240), (780, 760)], lw=8)
    rr(cr, 90, 520, 300, 340, 14); fill_ink(cr, h("FFFFFF"))
    rr(cr, 90, 520, 300, 90, 14); fill_ink(cr, h("D9534A"))
def calendar(cr, t):
    s2, e2 = tl["p2"]; days = ["MON", "TUE", "WED", "THU", "SAT"]; nums = ["28", "29", "30", "31", "2"]
    k = clamp((t - s2) / max(0.1, e2 - s2)); i = 0 if t < s2 else min(4, int(k * 5))
    text_c(cr, "DEC" if i < 4 else "JAN", 240, 580, 46, h("FFFFFF")); text_c(cr, days[i], 240, 680, 46, h("D9534A")); text_c(cr, nums[i], 240, 810, 110, INK)
def desk(cr):
    rr(cr, -200, 1430, VW + 400, 80, 14); fill_ink(cr, h("A0703F")); cr.rectangle(-200, 1500, VW + 400, 900); col(cr, h("8A5A35")); cr.fill()
    rr(cr, 560, 1180, 380, 260, 16); fill_ink(cr, h("2E3440")); rr(cr, 582, 1200, 336, 216, 8); fill_ink(cr, h("EEF2F6"), lw=4)
    rr(cr, 582, 1200, 336, 44, 8); col(cr, h("3B82F6")); cr.fill()
    for j in range(4): rr(cr, 602, 1262 + j * 36, 230 - (j % 2) * 70, 14, 7); col(cr, h("9AA6B2")); cr.fill()
    rr(cr, 520, 1430, 460, 30, 10); fill_ink(cr, h("6E7681"))
def phone(cr, x, y, s, t, state):
    sh = math.sin(t * 40) * 7 if state == "ring" else 0
    cr.save(); cr.translate(x + sh, y); cr.scale(s, s)
    rr(cr, -150, -270, 300, 540, 46); fill_ink(cr, h("22262E"))
    scr = {"ring": h("2B3A5E"), "dark": h("0E1016"), "missed": h("2B3A5E"), "call": h("1F6B4E")}[state]
    rr(cr, -128, -244, 256, 488, 32); col(cr, scr); cr.fill()
    if state == "ring":
        ell(cr, 0, -120, 62, 62); fill_ink(cr, h("D9C3A5"), lw=5); text_c(cr, "M", 0, -96, 70, h("7A4E7E"))
        text_c(cr, "Mum", 0, 20, 58, h("FFFFFF")); text_c(cr, "incoming call", 0, 62, 26, h("BFE0F5"), False)
        ell(cr, -66, 168, 42, 42); fill_ink(cr, h("E0453A"), lw=5); ell(cr, 66, 168, 42, 42); fill_ink(cr, h("2EB872"), lw=5)
    elif state == "missed":
        text_c(cr, "3 missed calls", 0, -170, 30, h("BFE0F5"), False)
        for i, d in enumerate(("Mon", "Wed", "Sat")):
            rr(cr, -112, -130 + i * 100, 224, 80, 16); col(cr, h("3B4C74")); cr.fill()
            text_c(cr, "Mum", -40, -78 + i * 100, 34, h("FF8C82")); text_c(cr, d, 60, -78 + i * 100, 26, h("DDE5EC"), False)
    elif state == "call":
        text_c(cr, "Mum", 0, -30, 58, h("FFFFFF")); text_c(cr, f"0:{int((t - T('p8')) % 60):02d}", 0, 24, 32, h("BFF0D8"), False)
    cr.restore()
    if state == "ring":
        g = cairo.RadialGradient(x, y, 0, x, y, 360 * s); g.add_color_stop_rgba(0, 0.6, 0.85, 1, 0.25); g.add_color_stop_rgba(1, 0.6, 0.85, 1, 0)
        cr.set_source(g); cr.arc(x, y, 360 * s, 0, 2 * math.pi); cr.fill()

# ---------- shots ----------
def s_ring(t):
    s, cr = surf(); cam(cr, 540, 1060, 1.0 + 0.04 * t); office(cr, t); calendar(cr, t)
    SON.draw(cr, 300, 1700, 1.0, t, "worried" if t < 2.4 else "guilty", look=(0.7, 0.4), arms={"R": [(60, 110), (170, 80)]},
             extra=(lambda c, hx, hy, hr: sweat(c, hx, hy, hr, t)) if t > 2.4 else None)
    desk(cr); phone(cr, 790, 900, 0.95, t, "ring" if t < 2.6 else "dark"); return topil(s)
def s_decline_insert(t):
    s, cr = surf(); cam(cr, 540, 960, 1.6); office(cr, t); desk(cr); phone(cr, 540, 960, 1.0, t, "ring")
    k = clamp((t - (E("p0") - 1.1)) / 0.5); ell(cr, 474 + 20 * k, 1150 - 20 * k, 30, 34); fill_ink(cr, SKIN, lw=6)
    return topil(s)
def s_desk(t):
    s, cr = surf(); cam(cr, 540, 1050, 1.0); office(cr, t); calendar(cr, t)
    SON.draw(cr, 330, 1700, 1.0, t, "neutral", look=(0.8, 0.3), arms={"R": [(60, 120), (200, 140)], "L": [(-10, 130), (60, 170)]}); desk(cr)
    return topil(s)
def s_missed(t):
    s, cr = surf(); cam(cr, 540, 1000, 1.0); office(cr, t); calendar(cr, t); desk(cr); phone(cr, 780, 860, 0.9, t, "missed"); return topil(s)
def home(cr, t): living_room(cr, t, day=False, rug=True)
def s_reads(t, expr):
    s, cr = surf(); cam(cr, 540, 1150, 1.45); home(cr, t); sofa(cr, 540, 1240, day=False)
    SON.draw(cr, 540, 1650, 1.0, t, expr, look=(0, 0.7), arms={"R": [(30, 120), (-40, 170)], "L": [(-30, 120), (40, 170)]})
    rr(cr, 485, 1270, 110, 170, 18); fill_ink(cr, h("22262E"), lw=6); rr(cr, 497, 1282, 86, 146, 12); col(cr, h("BFE0F5")); cr.fill()
    return topil(s)
def s_son_close(t, expr):
    s, cr = surf(); cam(cr, 540, 1080, 2.0); home(cr, t); SON.draw(cr, 540, 1650, 1.0, t, expr, look=(0, 0.3)); return topil(s)
def s_memory(t):
    s, cr = surf(); cam(cr, 540, 1250, 1.2); living_room(cr, t, day=True)
    MUM.draw(cr, 660, 1640, 0.95, t, "happy", look=(-0.7, 0.3), arms={"L": [(-60, 80), (-160, 40)]})
    KID.draw(cr, 330, 1780, 0.85, t, "happy", look=(0.7, -0.4), talk=talk("p7", t), arms={"R": [(50, 20), (90, -110)]})
    heart(cr, 500, 900 - 20 * math.sin(t * 2), 28)
    im = topil(s); warm = Image.new("RGB", im.size, (255, 226, 170)); return Image.blend(im, warm, 0.18)
def s_call(t):
    s, cr = surf()
    cr.save(); cr.rectangle(0, 0, VW / 2, VH); cr.clip(); cr.translate(270, 960); cr.scale(1.35, 1.35); cr.translate(-270, -1150); home(cr, t)
    SON.draw(cr, 270, 1650, 1.0, t, "happy" if t > T("p8") + 2.5 else "smile", look=(0.4, 0), talk=talk("p8", t) * 0.5, arms={"R": [(60, 40), (10, -200)]})
    rr(cr, 350, 960, 46, 90, 10); fill_ink(cr, h("22262E"), lw=5); ell(cr, 366, 1021, 24, 26); fill_ink(cr, SKIN, lw=6); cr.restore()
    cr.save(); cr.rectangle(VW / 2, 0, VW / 2, VH); cr.clip(); cr.translate(810, 960); cr.scale(1.35, 1.35); cr.translate(-810, -1150); living_room(cr, t, day=False)
    MUM.draw(cr, 810, 1650, 1.0, t, "happy", look=(-0.4, 0), arms={"L": [(-60, 40), (-10, -200)]})
    rr(cr, 684, 960, 46, 90, 10); fill_ink(cr, h("22262E"), lw=5); ell(cr, 714, 1021, 24, 26); fill_ink(cr, SKIN, lw=6); cr.restore()
    stroke(cr, [(VW / 2, 0), (VW / 2, VH)], c=(1, 1, 1), lw=12); stroke(cr, [(VW / 2, 0), (VW / 2, VH)], lw=4)
    for i, (x, y) in enumerate(((420, 760), (660, 720))):
        a = clamp((t - T("p8") - 1.5 - i * 0.4) / 0.4)
        if a > 0: heart(cr, x, y - 15 * math.sin(t * 2 + i), 30, a)
    return topil(s)

def plate(t):
    if t < 2.6: return s_ring(t)
    if t < E("p0") + 0.1: return s_decline_insert(t) if t < E("p0") - 0.6 else s_ring(t)
    if t < T("p2"): return s_desk(t)
    if t < T("p3"): return s_missed(t)
    if t < T("p4"): return s_son_close(t, "shocked")
    if t < T("p5"): return s_reads(t, "worried")
    if t < T("p6"): return s_son_close(t, "guilty")
    if t < T("p7"): return s_reads(t, "sad")
    if t < T("p8"): return s_memory(t)
    return s_call(t)

# ---------- overlay ----------
GF = "/usr/share/fonts/truetype/google-fonts/"; PB = GF + "Poppins-Bold.ttf"; PM = GF + "Poppins-Medium.ttf"
AB = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf"; AQ = "/usr/share/fonts/opentype/fonts-hosny-amiri/AmiriQuran.ttf"; AMR = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Regular.ttf"
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]
YEL = (255, 213, 74); WHITE = (255, 255, 255); MINT = (127, 224, 194); GOLD = (232, 194, 106)
def txt(d, xy, s, f, fill, sw=6, anchor="mm", **kw): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(20, 14, 10, fill[3] if len(fill) > 3 else 255), **kw)
FIX = {"mom": "mum", "Mom": "Mum"}
def captions(d, t):
    for n, (s, e) in tl.items():
        if not (s - 0.05 <= t <= e + 0.25): continue
        ws = [(FIX.get(w.strip(".,"), w.strip(".,")) + (w[-1] if w[-1] in ".,?!:" else ""), s + a, s + b) for w, a, b in WORDS[n]]
        chunks = [ws[i:i + 3] for i in range(0, len(ws), 3)]; cur = chunks[-1]
        for c in chunks:
            if t <= c[-1][2] + 0.05: cur = c; break
        line = " ".join(w for w, _, _ in cur).upper(); fs = 64
        while d.textlength(line, font=F(PB, fs)) > 940 and fs > 40: fs -= 2
        f = F(PB, fs); x = VW / 2 - d.textlength(line, font=f) / 2; y = 1470
        for w, a, b in cur:
            wu = w.upper(); col_ = YEL if a - 0.02 <= t < b + 0.02 else WHITE
            txt(d, (x, y), wu, f, col_, anchor="lm"); x += d.textlength(wu + " ", font=f)
        return
def card(d, t, n, lines, font, size, ref, ref2):
    a = clamp((t - T(n) - 0.2) / 0.4) * (1 - clamp((t - E(n) - 0.3) / 0.4))
    if a <= 0: return
    al = int(255 * a); y = 150
    for ln in lines: txt(d, (VW / 2, y), ln, F(font, size), GOLD + (al,), direction="rtl", language="ar"); y += int(size * 1.7)
    txt(d, (VW / 2, y + 5), ref, F(PB, 38), WHITE + (al,), sw=5); txt(d, (VW / 2, y + 55), ref2, F(PM, 30), MINT + (al,), sw=4)
def overlay(img, t):
    im = img.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    a = 1 - clamp((t - 2.4) / 0.4)
    if a > 0:
        al = int(255 * a)
        for i, (s, fg, bg) in enumerate((("YOUR MUM CALLED.", (190, 50, 45), (255, 255, 255)), ("YOU WERE TOO BUSY.", (255, 255, 255), (190, 50, 45)))):
            f = F(PB, 56); w = d.textlength(s, font=f); y = 150 + i * 104
            d.rounded_rectangle((VW / 2 - w / 2 - 34, y - 46, VW / 2 + w / 2 + 34, y + 46), 46, fill=bg + (al,), outline=(40, 28, 22, al), width=6)
            d.text((VW / 2, y), s, font=f, fill=fg + (al,), anchor="mm")
    card(d, t, "p4", ["مَنْ أَحَقُّ النَّاسِ بِحُسْنِ صَحَابَتِي؟", "أُمُّكَ ۔ ثُمَّ أُمُّكَ ۔ ثُمَّ أُمُّكَ ۔ ثُمَّ أَبُوكَ"], AB, 56, "SAHIH · Bukhari 5971 · Muslim 2548", "meaning in our own words")
    card(d, t, "p6", ["وَٱخۡفِضۡ لَهُمَا جَنَاحَ ٱلذُّلِّ مِنَ ٱلرَّحۡمَةِ", "وَقُل رَّبِّ ٱرۡحَمۡهُمَا كَمَا رَبَّيَانِي صَغِيرٗا"], AQ, 54, "Surah Al-Isra 17:24", "Meaning, in our own words")
    a = clamp((t - (E("p9") - 1.5)) / 0.4)
    if a > 0:
        al = int(255 * a)
        txt(d, (VW / 2, 200), "CALL HER BACK.", F(PB, 80), WHITE + (al,), sw=7); txt(d, (VW / 2, 300), "TODAY.", F(PB, 80), YEL + (al,), sw=7)
    captions(d, t)
    d.text((VW - 40, 1840), "Dramatisation", font=F(PM, 24), fill=(255, 255, 255, 170), anchor="rm", stroke_width=2, stroke_fill=(0, 0, 0, 120))
    d.text((VW / 2, 1868), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=GOLD + (230,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return im.convert("RGB")
def frame(t): return overlay(plate(t), t)

# ---------- audio ----------
def tone(f, n, dec, g):
    tt = np.arange(int(n * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec) * g).astype(np.float32)
def ringtone():
    out = np.zeros(int(2.6 * SR), np.float32)
    for k in range(4):
        b = np.concatenate([tone(1318, 0.12, 8, 0.10), tone(1046, 0.12, 8, 0.10)]); i = int(k * 0.6 * SR); out[i:i + len(b)] += b[:len(out) - i]
    return out
def pop(): tt = np.arange(int(0.09 * SR)) / SR; f = np.linspace(900, 420, len(tt)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30) * 0.22).astype(np.float32)
def ding(): return tone(1568, 0.7, 6, 0.07) + np.pad(tone(2349, 0.7, 6, 0.035), (0, 0))
def whoosh():
    rng = np.random.default_rng(5); n = rng.standard_normal(int(0.5 * SR)).astype(np.float32); n = np.convolve(n, np.ones(40) / 40, mode='same')
    return n * np.sin(np.linspace(0, np.pi, len(n))) ** 2 * 0.25
def audio(out):
    o = np.zeros(int(TOTAL * SR), np.float32)
    def put(a, s, g=1.0): i = int(s * SR); o[i:i + len(a)] += g * a[:max(0, len(o) - i)]
    for n, (s, e) in tl.items(): put(AUD[n], s)
    put(ringtone(), 0.0, 0.8); put(pop(), 2.6); put(whoosh(), T("p4") - 0.3); put(whoosh(), T("p7") - 0.3)
    for s in (T("p8") + 1.5, T("p8") + 1.9, E("p9") - 1.5): put(ding(), s)
    o /= max(1, np.abs(o).max() / 0.95); o.tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32", '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: frame(float(tt)).save(f"/home/claude/p060/c_{tt}.png")
        print({k: (round(a, 2), round(b, 2)) for k, (a, b) in tl.items()}, TOTAL)
    else:
        audio("/home/claude/p060/mix5.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", "/home/claude/p060/mix5.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); print(p.wait(), TOTAL)
