"""#578 'A Du'a For the Family You Want to Raise' (Quran 25:74) - text-led reflection Short, no voice, no music.
ChatGPT G-OWNER-REQUEST-DIRECT-THU-SWAP. Arabic verified word by word against quran.com/25/74 (Uthmani), shown in standard script.
Meaning in our own words. Mature cast (full beard, no chin strap) + chibi boy. Cover frame = first 0.5 s."""
import sys, os, math, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from chibi import *
from mature import MaturePerson

OUT = "/home/claude/ip/family_dua_2574_v7.mp4"; FPS = 30; SR = 48000; COVER = 0.5; TOTAL = 47.0
NAR = {"n0": 0.7, "e1": 4.1, "e2": 16.4, "e3": 25.5, "nsay": 33.1, "ar": 34.9, "n3": 41.0}   # Sarah (ElevenLabs v3) English; du'a in Arabic by Munsit Huda (owner instruction 29 Dec 17:32)
HUS = MaturePerson("husband", 5, shirt=h("2F5D4E"), plaid=h("2F5D4E"), hair=h("2E211A"), beard=h("2E211A"), trousers=h("3A3F4A"))
WIFE = MaturePerson("wife", 8, hijab=h("E9DCC6"), hijab2=h("D6C4A6"), vest=h("A85A4A"), dress=h("C9705C"))
BOY = Person("boy", 3, tee=h("F2A33A"), shorts=h("3E6FA8"))

def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def topil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
def cam(cr, cx, cy, z): cr.translate(VW / 2, VH / 2); cr.scale(z, z); cr.translate(-cx, -cy)
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)

def scene(t, z=1.0, cy=1150, cx=540):
    s, cr = surf(); cam(cr, cx, cy, z); living_room(cr, t, day=False); sofa(cr, 540, 1250, day=False)
    WIFE.draw(cr, 330, 1640, 0.86, t, "soft", look=(0.4, 0.1), arms={"R": [(40, 140), (90, 210)]})   # hand toward the boy's shoulder
    HUS.draw(cr, 760, 1640, 0.86, t, "soft", look=(-0.4, 0.1), arms={"L": [(-40, 140), (-90, 210)]})
    BOY.draw(cr, 545, 1660, 0.82, t, "happy", look=(0, -0.2))
    return topil(s)

GF = "/usr/share/fonts/truetype/google-fonts/"; PB = GF + "Poppins-Bold.ttf"; PM = GF + "Poppins-Medium.ttf"
AB = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf"; ANT = GF + "ofl/anton/Anton-Regular.ttf"
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]
YEL = (255, 213, 74); WHITE = (255, 255, 255); MINT = (127, 224, 194); GOLD = (232, 194, 106)
def txt(d, xy, s, f, fill, sw=6, anchor="mm", **kw): d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(20, 14, 10, fill[3] if len(fill) > 3 else 255), **kw)
AR = ["Rabbanā hab lanā", "min azwājinā wa dhurriyyātinā", "qurrata a‘yunin", "waj‘alnā lil-muttaqīna imāmā"]
MEAN = ["\u201cOur Lord, give us", "from our spouses and children", "coolness for our eyes,", "and make us an example", "for those who are mindful of You.\u201d"]
def fade(t, a, b, d=0.4): return clamp((t - a) / d) * (1 - clamp((t - b) / d))
def panel(d, y0, y1, al): d.rounded_rectangle((70, y0, VW - 70, y1), 40, fill=(20, 14, 10, int(185 * al / 255)))

def overlay(img, t):
    im = img.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    a = fade(t, 0.5, 3.9)
    if a > 0:
        al = int(255 * a); panel(d, 150, 520, al)
        txt(d, (VW / 2, 250), "BEFORE YOU SLEEP TONIGHT", F(PB, 58), WHITE + (al,), sw=6)
        txt(d, (VW / 2, 345), "SAY THIS FOR", F(PB, 64), WHITE + (al,), sw=6)
        txt(d, (VW / 2, 440), "YOUR FAMILY", F(PB, 78), YEL + (al,), sw=7)
    a = fade(t, 3.9, 16.1)
    if a > 0:
        al = int(255 * a); panel(d, 150, 600, al)
        txt(d, (VW / 2, 245), "SURAH AL-FURQAN \u00b7 25:74", F(PB, 56), YEL + (al,), sw=6)
        txt(d, (VW / 2, 345), "The servants of", F(PB, 54), WHITE + (int(al * clamp((t - 8.0) / 0.4)),), sw=5)
        txt(d, (VW / 2, 420), "the Most Merciful", F(PB, 54), WHITE + (int(al * clamp((t - 8.0) / 0.4)),), sw=5)
        txt(d, (VW / 2, 520), "and the du'a they make for their families", F(PM, 36), MINT + (int(al * clamp((t - 12.9) / 0.4)),), sw=4)
    a = fade(t, 16.1, 25.2)
    if a > 0:
        al = int(255 * a); panel(d, 130, 760, al)
        for i, line in enumerate(MEAN):
            la = int(255 * clamp((t - 16.4 - i * 0.8) / 0.5) * a)
            txt(d, (VW / 2, 230 + i * 92), line, F(PB, 52), (YEL if i == 2 else WHITE) + (la,), sw=5)
        txt(d, (VW / 2, 700), "meaning in our own words \u00b7 Quran 25:74", F(PM, 32), MINT + (al,), sw=4)
    a = fade(t, 25.2, 32.7)
    if a > 0:
        al = int(255 * a); panel(d, 150, 620, al)
        txt(d, (VW / 2, 245), "\u201cCOOLNESS OF THE EYES\u201d", F(PB, 58), YEL + (al,), sw=6)
        txt(d, (VW / 2, 340), "= peace and comfort", F(PB, 50), WHITE + (al,), sw=5)
        la = int(al * clamp((t - 28.8) / 0.4))
        txt(d, (VW / 2, 450), "Early scholars: seeing your family", F(PM, 40), MINT + (la,), sw=4)
        txt(d, (VW / 2, 510), "close to Allah", F(PB, 46), MINT + (la,), sw=4)
    a = fade(t, 32.9, 40.55)
    if a > 0:
        al = int(255 * a)
        PH = [(34.9, "رَبَّنَا هَبْ لَنَا", "Rabbanā hab lanā", "Our Lord, give us"),
              (35.94, "مِنْ أَزْوَاجِنَا وَذُرِّيَّاتِنَا", "min azwājinā wa dhurriyyātinā", "from our spouses and our children"),
              (37.54, "قُرَّةَ أَعْيُنٍ", "qurrata a‘yunin", "coolness for our eyes"),
              (38.58, "وَاجْعَلْنَا لِلْمُتَّقِينَ إِمَامًا", "waj‘alnā lil-muttaqīna imāmā", "and make us an example for the mindful")]
        d.rectangle((0, 0, VW, VH), fill=(12, 10, 18, int(150 * a)))          # dim the scene: words take the whole screen
        if t < 34.9:
            txt(d, (VW / 2, 760), "SAY IT WITH ME", F(PB, 60), MINT + (al,), sw=5)
            txt(d, (VW / 2, 860), "Quran 25:74", F(PB, 44), WHITE + (al,), sw=4)
        else:
            k = max(i for i, p in enumerate(PH) if t >= p[0]); st, ar, tr, en = PH[k]
            pa = int(al * clamp((t - st) / 0.18))
            fs = 118
            while d.textlength(ar, font=F(AB, fs), direction="rtl", language="ar") > 980 and fs > 70: fs -= 4
            txt(d, (VW / 2, 720), ar, F(AB, fs), GOLD + (pa,), sw=6, direction="rtl", language="ar")
            txt(d, (VW / 2, 900), tr, F(PM, 46), MINT + (pa,), sw=4)
            fe = 58
            while d.textlength(en, font=F(PB, fe)) > 980 and fe > 38: fe -= 2
            txt(d, (VW / 2, 1000), en, F(PB, fe), WHITE + (pa,), sw=5)
            txt(d, (VW / 2, 1180), "Quran 25:74 \u00b7 Surah Al-Furqan", F(PM, 34), (200, 200, 200, pa), sw=3)
    a = clamp((t - 40.8) / 0.4)
    if a > 0:
        al = int(255 * a); panel(d, 150, 560, al)
        txt(d, (VW / 2, 260), "SAY IT TONIGHT.", F(PB, 72), YEL + (al,), sw=7)
        txt(d, (VW / 2, 370), "Share it with someone", F(PB, 52), WHITE + (al,), sw=5)
        txt(d, (VW / 2, 450), "raising a family.", F(PB, 52), WHITE + (al,), sw=5)
    d.text((VW / 2, 1868), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=GOLD + (230,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return im.convert("RGB")

_cover = None
def cover():
    global _cover
    if _cover is not None: return _cover
    im = scene(0.3, z=1.05, cy=1150).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((0, 0, VW, 640), fill=(0, 0, 0, 225))
    txt(d, (VW / 2, 180), "THE DU'A FOR THE", F(ANT, 110), WHITE, sw=7)
    txt(d, (VW / 2, 330), "FAMILY YOU WANT", F(ANT, 120), YEL, sw=7)
    txt(d, (VW / 2, 480), "TO RAISE", F(ANT, 120), YEL, sw=7)
    txt(d, (VW / 2, 590), "Quran 25:74", F(PB, 40), MINT, sw=4)
    _cover = im.convert("RGB"); return _cover

def frame(t):
    if t < COVER: return cover()
    z = 1.0 + 0.22 * ease((t - COVER) / (TOTAL - COVER)); return overlay(scene(t, z=z, cy=1150 + 60 * ease((t - COVER) / (TOTAL - COVER))), t)

def tone(f, n, dec, g):
    tt = np.arange(int(n * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec) * g).astype(np.float32)
def chime(): return tone(1046.5, 1.6, 2.5, 0.05) + tone(1568, 1.6, 3, 0.025)
def audio(out):
    o = np.zeros(int(TOTAL * SR), np.float32)
    rng = np.random.default_rng(3); x = rng.standard_normal(len(o)).astype(np.float32); x = np.convolve(x, np.ones(400) / 400, mode='same') * 0.05
    o += x                                                       # soft room tone (synthesised)
    for s in (0.55, 3.95, 16.15, 25.25, 32.95, 40.85):
        c = chime(); i = int(s * SR); o[i:i + len(c)] += c[:len(o) - i]
    o *= 0.6
    for n, st in NAR.items():
        v = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'/home/claude/ip/fd2/{n}.wav', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
        i = int(st * SR); o[i:i + len(v)] += v[:len(o) - i] * 0.9
    fl = int(1.0 * SR); o[:fl] *= np.linspace(0.3, 1, fl); o[-fl:] *= np.linspace(1, 0, fl)
    o.tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32", '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(x)).resize((360, 640)) for x in sys.argv[3:]]
        sh = Image.new("RGB", (360 * len(ims), 640))
        for k, m in enumerate(ims): sh.paste(m, (k * 360, 0))
        sh.save(sys.argv[2], quality=88)
    else:
        audio("/home/claude/ip/fd_mix.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", "/home/claude/ip/fd_mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); r = p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print(r, TOTAL)
