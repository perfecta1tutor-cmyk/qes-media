"""Overlay + timing for Short 1: 'You ask for directions 17 times a day' (Al-Fatiha 1:6)."""
import sys, os, json, glob, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
VW, VH, FPS = 1080, 1920, 25
GF = "/usr/share/fonts/truetype/google-fonts/"
PB, PM = GF + "Poppins-Bold.ttf", GF + "Poppins-Medium.ttf"
LORA = GF + "Lora-Variable.ttf"; LORAI = GF + "Lora-Italic-Variable.ttf"
AQ = "/usr/share/fonts/opentype/fonts-hosny-amiri/AmiriQuran.ttf"; AM = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Regular.ttf"
NAVY = (11, 20, 38); GOLD = (232, 194, 106); MINT = (127, 224, 194); CREAM = (244, 235, 217); WHITE = (255, 255, 255); RED = (224, 73, 60)
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]

def wrap(d, s, fnt, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    if cur: out.append(cur)
    return out

def mixed(d, xy, s, fnt, fill, anchor="mm"):
    """draw text with ﷺ/ﷻ via Amiri, centred at xy"""
    parts, cur, sp = [], "", None
    for ch in s:
        isp = ch in "ﷺﷻ"
        if sp is None or isp == sp: cur += ch
        else: parts.append((cur, sp)); cur = ch
        sp = isp
    if cur: parts.append((cur, sp))
    big = F(AM, int(fnt.size * 1.4))
    w = sum(d.textlength(p, font=big if s_ else fnt) for p, s_ in parts)
    x = xy[0] - w / 2
    for p, s_ in parts:
        f = big if s_ else fnt
        d.text((x, xy[1] - (fnt.size * 0.3 if s_ else 0)), p, font=f, fill=fill, anchor="lm")
        x += d.textlength(p, font=f)

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def k(t, t0, d=0.4): return ease((t - t0) / d)

TL = json.load(open("timeline.json"))  # list of [name, start, end, caption]
CARDS = {"l3", "l5"}

def band(d):
    d.rounded_rectangle((40, 70, VW - 40, 300), 30, fill=NAVY + (235,))
    d.text((VW / 2, 135), "DECIDING SOMETHING BIG?", font=F(PB, 62), fill=WHITE, anchor="mm")
    d.text((VW / 2, 228), "YOU ASK FOR THIS 17× A DAY", font=F(PB, 64), fill=GOLD, anchor="mm")

def caption(d, s):
    fnt = F(PB, 50)
    lines = wrap(d, s, fnt, 900)
    y = 1520
    for l in lines:
        w = d.textlength(l, font=fnt)
        d.rounded_rectangle((VW / 2 - w / 2 - 24, y - 42, VW / 2 + w / 2 + 24, y + 40), 24, fill=(10, 15, 28, 215))
        d.text((VW / 2, y), l, font=fnt, fill=CREAM, anchor="mm"); y += 96

def card(im, a, y0, h):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle((60, y0, VW - 60, y0 + h), 36, fill=NAVY + (int(232 * a),), outline=GOLD + (int(140 * a),), width=3)
    im.alpha_composite(ov)

def frame(i, src):
    t = i / FPS
    im = (src if isinstance(src, Image.Image) else Image.open(src)).convert("RGB").resize((VW, VH), Image.LANCZOS).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    cur = None
    for name, s, e, cap in TL:
        if s - 0.05 <= t <= e + 0.3: cur = (name, s, e, cap)
    # thought bubble: job offer (0-5 s)
    a = k(t, 0.8) * (1 - k(t, 5.0))
    if a > 0:
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
        for r, (cx, cy) in ((12, (650, 700)), (20, (700, 650))):
            o.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, int(230 * a)))
        o.rounded_rectangle((560, 380, 1020, 620), 34, fill=(255, 255, 255, int(235 * a)))
        o.rounded_rectangle((600, 410, 680, 520), 14, fill=(17, 19, 24, int(255 * a)))
        o.rounded_rectangle((608, 420, 672, 506), 8, fill=(159, 214, 255, int(255 * a)))
        o.text((700, 440), "Job offer", font=F(PB, 40), fill=(20, 25, 40, int(255 * a)))
        o.text((700, 492), "Reply by tonight", font=F(PM, 30), fill=(200, 60, 50, int(255 * a)))
        o.text((790, 570), "?", font=F(PB, 44), fill=(20, 25, 40, int(255 * a)), anchor="mm")
        im.alpha_composite(ov)
    L = {n: (s, e) for n, s, e, c in TL}
    # verse card 1:6 (l3 start -> l4 start)
    s3 = L["l3"][0]; e3 = L["l4"][0] - 0.1
    a = k(t, s3 - 0.3) * (1 - k(t, e3))
    if a > 0:
        card(im, a, 330, 560); d = ImageDraw.Draw(im, "RGBA")
        al = int(255 * a)
        d.text((VW / 2, 450), "ٱهۡدِنَا ٱلصِّرَٰطَ ٱلۡمُسۡتَقِيمَ", font=F(AQ, 84), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar")
        d.text((VW / 2, 590), "Ihdinas-siratal-mustaqim", font=F(PM, 40), fill=MINT + (al,), anchor="mm")
        d.text((VW / 2, 675), "“Guide us to the straight path.”", font=F(LORAI, 50), fill=CREAM + (al,), anchor="mm")
        d.text((VW / 2, 790), "Surah Al-Fatiha 1:6 · Saheeh International", font=F(PM, 32), fill=MINT + (al,), anchor="mm")
    # 17 a day counter (l4)
    s4, e4 = L["l4"]
    a = k(t, s4 - 0.1) * (1 - k(t, e4 + 0.2))
    if a > 0:
        card(im, a, 330, 470); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
        n = int(min(17, max(0, (t - s4) / 3.2 * 17)) + 0.999)
        d.text((VW / 2, 450), f"×{n}", font=F(PB, 150), fill=GOLD + (al,), anchor="mm")
        d.text((VW / 2, 560), "every day, at least", font=F(PM, 36), fill=CREAM + (al,), anchor="mm")
        groups = [("Fajr", 2), ("Dhuhr", 4), ("Asr", 4), ("Maghrib", 3), ("Isha", 4)]
        x0 = 120; idx = 0
        for gi, (nm, c) in enumerate(groups):
            gx = x0 + gi * 172
            for j in range(c):
                on = idx < n; idx += 1
                cx = gx + (j % 2) * 44 + 40; cy = 635 + (j // 2) * 44
                d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=(GOLD if on else (60, 70, 95)) + (al,))
            d.text((gx + 62, 740), nm, font=F(PM, 26), fill=MINT + (al,), anchor="mm")
    # hadith card (l5)
    s5, e5 = L["l5"]
    a = k(t, s5 - 0.2) * (1 - k(t, e5 + 0.4))
    if a > 0:
        card(im, a, 340, 560); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
        mixed(d, (VW / 2, 420), "The Prophet \uFDFA said that Allah says:", F(PM, 36), MINT + (al,))
        y = 510
        for l in wrap(d, "\u201CThis is for My servant, and My servant will receive what he asks for.\u201D", F(LORAI, 52), 880):
            d.text((VW / 2, y), l, font=F(LORAI, 52), fill=CREAM + (al,), anchor="mm"); y += 72
        d.text((VW / 2, y + 30), "Sahih Muslim 395 \u00B7 sahih", font=F(PB, 34), fill=GOLD + (al,), anchor="mm")
        d.text((VW / 2, y + 80), "(said of Al-Fatiha, verses 6\u20137)", font=F(PM, 28), fill=MINT + (al,), anchor="mm")
    # end card (l7 -> end)
    s7 = L["l7"][0]
    a = k(t, s7 + 2.2, 0.6)
    if a > 0:
        card(im, a, 330, 360); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
        d.text((VW / 2, 415), "Slow down at verse 6", font=F(PB, 64), fill=WHITE + (al,), anchor="mm")
        d.text((VW / 2, 505), "in your next salah.", font=F(PB, 64), fill=GOLD + (al,), anchor="mm")
        d.text((VW / 2, 610), "Send this to someone who needs it.", font=F(PM, 38), fill=MINT + (al,), anchor="mm")
    band(d)
    if cur and cur[0] not in CARDS and not (cur[0] == "l7" and t > L["l7"][0] + 2.2):
        caption(d, cur[3])
    d.text((VW / 2, 1860), "QURAN EXPLAINED SIMPLY", font=F(PB, 30), fill=GOLD + (230,), anchor="mm")
    d.text((VW - 50, 330), "Dramatisation", font=F(PM, 24), fill=(255, 255, 255, 170), anchor="rm")
    return im.convert("RGB")

if __name__ == "__main__":
    mode = sys.argv[1]
    NF = int(sys.argv[2]) if mode == "render" else 0
    files = [f"fr/f_{i + 1:04d}.png" for i in range(NF)]
    if mode == "still":
        i = int(float(sys.argv[2]) * FPS); frame(i, f"fr/f_{i + 1:04d}.png").save(sys.argv[3]); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "v.mp4"], stdin=subprocess.PIPE)
    for i, f in enumerate(files):
        p.stdin.write(frame(i, f).tobytes())
    p.stdin.close(); print("rc", p.wait())
