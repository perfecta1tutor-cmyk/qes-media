"""Tue 29 Dec 19:00 'You Get Rewarded for THAT? | Intimacy in Islam' (ChatGPT G-MATURE-INTIMACY-PILOT-PRIORITY, owner-approved G-OWNER-APPROVED-TODAY-ZINA-JAN06).
Mature couple 2D: engine2d/mature.py (adult-proportion variant of the approved chibi cast, no chin strap). Fully clothed, dinner-table conversation, no suggestive visuals.
Speko Munsit Huda (wife), Jad (husband), Yousef MSA (narrator). Source: Sahih Muslim 1006 (own paraphrase). Cover frame = first 0.5 s."""
import sys, os, math, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from chibi import *
from mature import MaturePerson

D = "/home/claude/ip/lines"; OUT = "/home/claude/ip/intimacy_charity_v2.mp4"; FPS = 30; SR = 48000; COVER = 0.5
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
SCRIPT = {"p0": "Wait... even intimacy between husband and wife counts as charity?", "p1": "Really? I didn't know that either.",
          "p2": "It's in Sahih Muslim. The Prophet (peace be upon him) taught that in the intimacy between a husband and wife, there is charity.",
          "p3": "The Companions were surprised, and asked how. He explained: if it were done in a forbidden way, it would be a sin. So when it is done lawfully, there is reward.",
          "p4": "Islam doesn't treat lawful intimacy as something shameful. It's part of a marriage built on kindness, care and respect.",
          "p5": "So love isn't separate from faith.", "p6": "Exactly."}
ORDER = [("p0", 0.3), ("p1", 0.35), ("p2", 0.5), ("p3", 0.35), ("p4", 0.5), ("p5", 0.45), ("p6", 0.3)]
AUD = {n: load(f"{D}/{n}.wav") for n, _ in ORDER}
tl = {}; t = COVER
for n, g in ORDER: t += g; tl[n] = (t, t + len(AUD[n]) / SR); t = tl[n][1]
TOTAL = round(t + 2.6, 2)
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
WIFE_L = ["p0", "p5"]; HUS_L = ["p1", "p6"]
def words_for(n):
    s, e = tl[n]; ws = SCRIPT[n].split(); L = [len(w) + 1 for w in ws]; tot = sum(L); out = []; c = s
    for w, l in zip(ws, L): d = (e - s) * l / tot; out.append((w, c, c + d)); c += d
    return out
WT = {n: words_for(n) for n, _ in ORDER}

HUS = MaturePerson("husband", 5, shirt=h("2F5D4E"), plaid=h("2F5D4E"), hair=h("2E211A"), beard=h("2E211A"), trousers=h("3A3F4A"))
WIFE = MaturePerson("wife", 8, hijab=h("E9DCC6"), hijab2=h("D6C4A6"), vest=h("A85A4A"), dress=h("C9705C"))

def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def topil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
def cam(cr, cx, cy, z): cr.translate(VW / 2, VH / 2); cr.scale(z, z); cr.translate(-cx, -cy)

TY = 1330   # table top
def table(cr, x0=-400, x1=1500):
    rr(cr, x0, TY, x1 - x0, 50, 14); fill_ink(cr, h("A0703F")); cr.rectangle(x0 + 20, TY + 50, x1 - x0 - 40, 900); col(cr, h("8A5A35")); cr.fill()
    stroke(cr, [(x0 + 20, TY + 50), (x1 - 20, TY + 50)], lw=6)
def dishes(cr):
    for x in (360, 720):
        ell(cr, x, TY + 4, 110, 26); fill_ink(cr, h("FFFFFF"), lw=5); ell(cr, x, TY, 70, 14); col(cr, h("EFE7D8")); cr.fill()
    rr(cr, 520, TY - 90, 40, 90, 10); fill_ink(cr, h("CFE6F2"), lw=5)   # glass
    ell(cr, 540, TY - 8, 60, 12); col(cr, (0, 0, 0), 0.12); cr.fill()
def lamp_glow(cr, t, a=0.22):
    g = cairo.RadialGradient(540, 700, 0, 540, 700, 900); g.add_color_stop_rgba(0, 1, 0.8, 0.5, a); g.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
    cr.set_source(g); cr.paint()
def phone_h(cr, x, y, lit=1.0):
    rr(cr, x - 36, y - 64, 72, 128, 12); fill_ink(cr, h("22262E"), lw=5); rr(cr, x - 28, y - 54, 56, 104, 8); col(cr, h("BFE0F5"), 0.6 + 0.4 * lit); cr.fill()
    for j in range(4): rr(cr, x - 20, y - 40 + j * 18, 40 - (j % 2) * 12, 7, 3); col(cr, h("7A8794")); cr.fill()

# seated = draw standing figure so its waist sits at the table line, then cover with the table
SEAT = 1745; SY = 1565   # sofa base
def couple(cr, t, wexpr, hexpr, wlook=(0.5, 0.1), hlook=(-0.5, 0.1), wphone=False, hands=False):
    warms = {"R": [(40, 150), (110, 230)]}
    if wphone: warms = {"R": [(50, 130), (40, -10)], "L": [(-20, 150), (60, 20)]}
    if hands: warms = {"R": [(60, 150), (150, 250)]}
    harms = {"L": [(-40, 150), (-110, 230)]} if not hands else {"L": [(-60, 150), (-150, 250)]}
    c = h("6E4A6A"); rr(cr, 540 - 420, SY - 300, 840, 240, 40); fill_ink(cr, c)                  # sofa back
    rr(cr, 250, SY - 250, 120, 90, 24); fill_ink(cr, h("E8C27A")); rr(cr, 720, SY - 250, 120, 90, 24); fill_ink(cr, h("D6A0B0"))  # cushions
    WIFE.draw(cr, 350, SEAT, 1.0, t, wexpr, look=wlook, talk=talks(WIFE_L, t), arms=warms)
    HUS.draw(cr, 730, SEAT, 1.0, t, hexpr, look=hlook, talk=talks(HUS_L, t), arms=harms)
    if wphone: phone_h(cr, 400, SEAT - 600)
    rr(cr, 540 - 440, SY - 140, 880, 170, 36); fill_ink(cr, c)                                      # seat front
    for sx in (-1, 1): rr(cr, 540 + sx * 440 - 55, SY - 220, 110, 250, 40); fill_ink(cr, c)        # armrests
    if hands:   # hands resting together on the seat between them (consensual hand-holding)
        ell(cr, 522, SY - 150, 28, 22); fill_ink(cr, SKIN, lw=6); ell(cr, 558, SY - 154, 28, 22); fill_ink(cr, SKIN, lw=6)
    # low coffee table with two mugs of tea in the foreground
    rr(cr, 180, 1800, 720, 40, 12); fill_ink(cr, h("8A5A35")); cr.rectangle(200, 1840, 680, 200); col(cr, h("74492A")); cr.fill()
    for mx in (380, 700):
        rr(cr, mx - 34, 1730, 68, 74, 12); fill_ink(cr, h("F4EDE2"), lw=5); cr.new_path(); cr.arc(mx + 40, 1765, 18, -1.4, 1.4); col(cr, INK); cr.set_line_width(6); cr.stroke()
        for k in range(2): stroke(cr, [(mx - 10 + k * 18, 1720 - 10 * math.sin(t * 2 + k)), (mx - 2 + k * 18, 1690), (mx - 10 + k * 18, 1660)], c=(1, 1, 1), lw=6, a=0.5, curve=True)

def room(cr, t): living_room(cr, t, day=False, rug=True); lamp_glow(cr, t)
def s_two(t, wexpr, hexpr, z=1.2, cx=540, cy=1180, **kw):
    s, cr = surf(); cam(cr, cx, cy, z); room(cr, t); couple(cr, t, wexpr, hexpr, **kw); return topil(s)
def s_close(t, who, expr, look, emo=None, phone=False):
    x = 350 if who == "w" else 730
    s, cr = surf(); cam(cr, x, SEAT - 700, 2.05); room(cr, t)
    couple(cr, t, expr if who == "w" else "soft", expr if who == "h" else "soft", wlook=look if who == "w" else (0.5, 0), hlook=look if who == "h" else (-0.5, 0), wphone=phone)
    if emo == "!": mark(cr, x + 130, SEAT - 860, "!")
    if emo == "?": mark(cr, x + 130, SEAT - 860, "?")
    return topil(s)
def s_phone_insert(t):
    s, cr = surf(); cam(cr, 400, SEAT - 600, 4.2); room(cr, t); couple(cr, t, "shocked", "soft", wphone=True)
    return topil(s)
def s_hands(t):
    s, cr = surf(); cam(cr, 540, SY - 300, 2.0); room(cr, t); couple(cr, t, "peace", "peace", hands=True); return topil(s)

def plate(t):
    if t < COVER: return cover()
    if t < T("p0") + 1.4: return s_close(t, "w", "shocked", (0.0, 0.7), phone=True)
    if t < T("p1") - 0.15: return s_phone_insert(t) if t < E("p0") - 1.2 else s_close(t, "w", "shocked", (0.6, 0), emo="?", phone=True)
    if t < T("p2") - 0.2: return s_close(t, "h", "shocked" if t < T("p1") + 0.6 else "smile", (-0.6, 0))
    if t < T("p2") + 3.2: return s_two(t, "soft", "soft", wphone=True)
    if t < T("p3") - 0.15: return s_close(t, "w", "soft", (0.0, 0.7), phone=True)
    if t < T("p3") + 3.4: return s_two(t, "shocked", "smile", z=1.5, cy=1100)
    if t < T("p4") - 0.25: return s_close(t, "h", "smile", (-0.6, 0))
    if t < T("p4") + 3.2: return s_hands(t)
    if t < T("p5") - 0.2: return s_two(t, "happy", "happy", hands=True)
    if t < T("p6") - 0.1: return s_close(t, "w", "happy", (0.6, 0))
    if t < E("p6") + 0.6: return s_close(t, "h", "happy", (-0.6, 0))
    return s_two(t, "happy", "happy", z=1.2, hands=True)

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
        if not (s - 0.05 <= t <= e + 0.25): continue
        ws = WT[n]; chunks = [ws[i:i + 3] for i in range(0, len(ws), 3)]; cur = chunks[-1]
        for c in chunks:
            if t <= c[-1][2] + 0.05: cur = c; break
        line = " ".join(w for w, _, _ in cur).upper(); fs = 66
        while d.textlength(line, font=F(PB, fs)) > 940 and fs > 40: fs -= 2
        f = F(PB, fs); x = VW / 2 - d.textlength(line, font=f) / 2; y = 1500
        for w, a, b in cur:
            wu = w.upper(); txt(d, (x, y), wu, f, YEL if a - 0.02 <= t < b + 0.02 else WHITE, anchor="lm"); x += d.textlength(wu + " ", font=f)
        return
def hadith(d, t):
    a = clamp((t - T("p2") - 1.0) / 0.4) * (1 - clamp((t - E("p3") - 0.3) / 0.4))
    if a <= 0: return
    al = int(255 * a); d.rounded_rectangle((90, 110, VW - 90, 400), 36, fill=(20, 14, 10, int(170 * a)))
    txt(d, (VW / 2, 190), "وَفِي بُضْعِ أَحَدِكُمْ صَدَقَةٌ", F(AB, 72), GOLD + (al,), direction="rtl", language="ar")
    txt(d, (VW / 2, 290), "SAHIH \u00b7 Muslim 1006", F(PB, 40), WHITE + (al,), sw=5); txt(d, (VW / 2, 345), "meaning in our own words", F(PM, 30), MINT + (al,), sw=4)
def pill_tags(d, lines, al=255, y0=150):
    for i, (s, fg, bg) in enumerate(lines):
        f = F(PB, 56); w = d.textlength(s, font=f); y = y0 + i * 104
        d.rounded_rectangle((VW / 2 - w / 2 - 34, y - 46, VW / 2 + w / 2 + 34, y + 46), 46, fill=bg + (al,), outline=(40, 28, 22, al), width=6)
        d.text((VW / 2, y), s, font=f, fill=fg + (al,), anchor="mm")
def overlay(img, t):
    im = img.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    a = 1 - clamp((t - (T("p1") + 0.3)) / 0.4)
    if a > 0: pill_tags(d, (("INTIMACY IN ISLAM", (120, 40, 60), (255, 255, 255)), ("EVEN THAT IS CHARITY?", (255, 255, 255), (150, 50, 70))), int(255 * a))
    hadith(d, t)
    a = clamp((t - (E("p6") + 0.4)) / 0.4)
    if a > 0:
        txt(d, (VW / 2, 220), "LOVE AND FAITH,", F(PB, 78), WHITE + (int(255 * a),), sw=7); txt(d, (VW / 2, 320), "NOT SEPARATE.", F(PB, 78), YEL + (int(255 * a),), sw=7)
        txt(d, (VW / 2, 1520), "Share with someone who needs this", F(PB, 46), WHITE + (int(255 * a),), sw=5)
    captions(d, t)
    d.text((VW - 40, 1840), "Dramatisation", font=F(PM, 24), fill=(255, 255, 255, 170), anchor="rm", stroke_width=2, stroke_fill=(0, 0, 0, 120))
    d.text((VW / 2, 1868), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=GOLD + (230,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return im.convert("RGB")

_cover = None
def cover():
    global _cover
    if _cover is not None: return _cover
    s, cr = surf(); cam(cr, 540, 1120, 1.35); room(cr, 0.3)
    couple(cr, 0.3, "shocked", "shocked", wlook=(0.6, 0), hlook=(-0.6, 0), wphone=True); mark(cr, 470, SEAT - 880, "!"); mark(cr, 860, SEAT - 860, "?")
    im = topil(s).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((0, 1330, VW, VH), fill=(0, 0, 0, 235))
    txt(d, (VW / 2, 1460), "EVEN THAT COUNTS", F(ANT, 128), WHITE, sw=7)
    txt(d, (VW / 2, 1630), "AS CHARITY?", F(ANT, 150), YEL, sw=7)
    txt(d, (VW / 2, 1775), "a hadith many married couples never heard", F(PB, 40), (255, 150, 160), sw=4)
    _cover = im.convert("RGB"); return _cover
def frame(t): return cover() if t < COVER else overlay(plate(t), t)

# ---------- audio ----------
def tone(f, n, dec, g):
    tt = np.arange(int(n * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec) * g).astype(np.float32)
def pop(): tt = np.arange(int(0.09 * SR)) / SR; f = np.linspace(900, 420, len(tt)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30) * 0.22).astype(np.float32)
def ding(): return tone(1568, 0.7, 6, 0.06) + tone(2349, 0.7, 6, 0.03)
def whoosh():
    rng = np.random.default_rng(5); n = rng.standard_normal(int(0.5 * SR)).astype(np.float32); n = np.convolve(n, np.ones(40) / 40, mode='same')
    return n * np.sin(np.linspace(0, np.pi, len(n))) ** 2 * 0.22
def room_tone(n):
    rng = np.random.default_rng(3); x = rng.standard_normal(n).astype(np.float32); x = np.convolve(x, np.ones(300) / 300, mode='same'); return x * 0.04
def audio(out):
    o = np.zeros(int(TOTAL * SR), np.float32)
    def put(a, s, g=1.0): i = int(s * SR); o[i:i + len(a)] += g * a[:max(0, len(o) - i)]
    put(room_tone(len(o)), 0)
    for n, (s, e) in tl.items(): put(AUD[n], s)
    put(pop(), T("p0") + 1.4); put(pop(), T("p1") - 0.1); put(whoosh(), T("p2") + 0.8); put(ding(), T("p4") + 3.2); put(ding(), E("p6") + 0.4)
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
        audio("/home/claude/ip/mix.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", "/home/claude/ip/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); r = p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print(r, TOTAL)
