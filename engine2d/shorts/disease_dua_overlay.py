"""Overlay for Short 2: 'New virus in the news? Say this du'a' (Sunan Abi Dawud 1554)."""
import sys, json, subprocess
sys.path.insert(0, "/home/claude/s1")
from overlay import F, wrap, mixed, k, card, PB, PM, LORAI, AM, NAVY, GOLD, MINT, CREAM, WHITE, VW, VH, FPS
from PIL import Image, ImageDraw, ImageFilter
AB = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf"
TL = json.load(open("timeline.json"))
L = {n: (s, e) for n, s, e, c in TL}
DUA = "اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْبَرَصِ، وَالْجُنُونِ، وَالْجُذَامِ، وَمِنْ سَيِّئِ الْأَسْقَامِ"

def band(d):
    d.rounded_rectangle((40, 70, VW - 40, 300), 30, fill=NAVY + (235,))
    d.text((VW / 2, 135), "NEW VIRUS IN THE NEWS?", font=F(PB, 64), fill=WHITE, anchor="mm")
    d.text((VW / 2, 228), "SAY THIS DU’A", font=F(PB, 70), fill=GOLD, anchor="mm")

def caption(d, s):
    fnt = F(PB, 50); y = 1520
    for l in wrap(d, s, fnt, 900):
        w = d.textlength(l, font=fnt)
        d.rounded_rectangle((VW / 2 - w / 2 - 24, y - 42, VW / 2 + w / 2 + 24, y + 40), 24, fill=(10, 15, 28, 215))
        mixed(d, (VW / 2, y), l, fnt, CREAM); y += 96

def frame(i, src):
    t = i / FPS
    im = (src if isinstance(src, Image.Image) else Image.open(src)).convert("RGB").resize((VW, VH), Image.LANCZOS)
    s2, e5 = L["m2"][0], L["m5"][1]
    blur = k(t, s2 - 0.4, 0.6) * (1 - k(t, e5 + 0.1, 0.5))
    if blur > 0.02:
        im = Image.blend(im, im.filter(ImageFilter.GaussianBlur(14)), blur)
    im = im.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    cur = None
    for n, s, e, c in TL:
        if s - 0.05 <= t <= e + 0.3: cur = (n, s, e, c)
    # du'a card: Arabic during m2, meaning added during m5
    a = k(t, s2 - 0.4) * (1 - k(t, e5 + 0.2))
    if a > 0:
        card(im, a, 470, 820); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
        mixed(d, (VW / 2, 540), "The Prophet ﷺ used to say:", F(PM, 38), MINT + (al,))
        y = 640
        for line in ("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْبَرَصِ،", "وَالْجُنُونِ، وَالْجُذَامِ،", "وَمِنْ سَيِّئِ الْأَسْقَامِ"):
            d.text((VW / 2, y), line, font=F(AB, 66), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar"); y += 105
        tr = "Allahumma inni a’udhu bika minal-barasi, wal-jununi, wal-judhami, wa min sayyi’il-asqam"
        y += 5
        for l in wrap(d, tr, F(PM, 32), 880):
            d.text((VW / 2, y), l, font=F(PM, 32), fill=MINT + (al,), anchor="mm"); y += 44
        b = k(t, L["m5"][0] - 0.2) * a
        if b > 0:
            y += 20
            for l in wrap(d, "“O Allah, I seek refuge in You from skin disease, insanity, leprosy, and evil diseases.”", F(LORAI, 40), 880):
                d.text((VW / 2, y), l, font=F(LORAI, 40), fill=CREAM + (int(255 * b),), anchor="mm"); y += 56
        d.text((VW / 2, 1235), "Sunan Abi Dawud 1554 · sahih (al-Albani)", font=F(PB, 32), fill=GOLD + (al,), anchor="mm")
    # treatment note (m6)
    s6, e6 = L["m6"]
    a = k(t, s6 + 0.3) * (1 - k(t, e6 + 0.2))
    if a > 0:
        d.rounded_rectangle((90, 360, VW - 90, 520), 28, fill=NAVY + (int(225 * a),))
        mixed(d, (VW / 2, 415), "The Prophet ﷺ told us to seek treatment", F(PB, 38), WHITE + (int(255 * a),))
        d.text((VW / 2, 475), "Sunan Abi Dawud 3855 · sahih (al-Albani)", font=F(PM, 30), fill=MINT + (int(255 * a),), anchor="mm")
    # end (m7 -> end)
    s7 = L["m7"][0]
    a = k(t, s7 + 0.2, 0.6)
    if a > 0:
        d.rounded_rectangle((70, 1335, VW - 70, 1450), 28, fill=NAVY + (int(220 * a),))
        d.text((VW / 2, 1392), "اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْبَرَصِ وَالْجُنُونِ...", font=F(AB, 50), fill=GOLD + (int(255 * a),), anchor="mm", direction="rtl", language="ar")
        b = k(t, L["m7"][1] + 0.2, 0.5)
        if b > 0:
            d.text((VW / 2, 470), "SAVE · SEND", font=F(PB, 90), fill=WHITE + (int(255 * b),), anchor="mm", stroke_width=4, stroke_fill=(10, 15, 28, int(255 * b)))
            d.text((VW / 2, 565), "to someone you love", font=F(PB, 52), fill=GOLD + (int(255 * b),), anchor="mm", stroke_width=3, stroke_fill=(10, 15, 28, int(255 * b)))
    band(d)
    if cur and cur[0] not in ("m2", "m5") and cur[3]:
        caption(d, cur[3])
    d.text((VW / 2, 1860), "QURAN EXPLAINED SIMPLY", font=F(PB, 30), fill=GOLD + (230,), anchor="mm")
    d.text((VW - 50, 330), "Dramatisation", font=F(PM, 24), fill=(60, 60, 70, 200), anchor="rm")
    return im.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "still":
        i = int(float(sys.argv[2]) * FPS); frame(i, f"fr/f_{i + 1:04d}.png").save(sys.argv[3]); sys.exit()
    NF = int(sys.argv[2])
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "v.mp4"], stdin=subprocess.PIPE)
    for i in range(NF):
        p.stdin.write(frame(i, f"fr/f_{i + 1:04d}.png").tobytes())
    p.stdin.close(); print("rc", p.wait())
