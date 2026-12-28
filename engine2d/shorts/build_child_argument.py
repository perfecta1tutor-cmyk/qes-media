"""'Your Child Is Watching Every Argument' Short (28 Dec 2026). 2D cairo engine, 1080x1920, 25 fps, ~55 s.
Brief: ChatGPT QES-20261228-G-OWNER-CHILD-ARGUMENT-TODAY. Voices: Speko Munsit (Huda wife, Jad husband, Yousef narrator),
Gemini Puck acted as a child (pitch +10%). Hadith: Sahih al-Bukhari 6114 (also Muslim 2609), meaning paraphrased.
Usage: python3 build_child_argument.py [still_times...]  (lines in $CA/proc, output in $CA)"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dua_short import *
from PIL import Image, ImageFilter, ImageDraw
import dua_short as _ds
_LF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib", "fonts")
if not os.path.exists(AB):
    AB = _ds.AB = f"{_LF}/Amiri-Bold.ttf"; AM = _ds.AM = f"{_LF}/Amiri-Regular.ttf"; AQ = _ds.AQ = f"{_LF}/AmiriQuran.ttf"

CA = os.environ.get("CA", "/home/claude/argu/ca"); D = f"{CA}/proc"
START = dict(W1=0.30, N1=3.40, N2=7.80, W2=12.70, C1=16.70, N3=22.40, W3=29.60, H1=32.40, N4=39.30, N5=47.20)
TOTAL = 55.0
tl = {n: (s, s + len(load(f"{D}/{n}.wav")) / SR) for n, s in START.items()}
talk = talk_env(tl, D)

CAPS = {"W1": "“You never listen to me!”", "N1": "She thought she was only arguing with her husband.",
        "N2": "She didn't realise someone else was learning.", "W2": "“Can you put your toys away, please?”",
        "C1": "“You never listen to me!”", "N3": "Children don't only listen to what we teach. They learn from what we do.",
        "W3": "“I'm sorry I spoke to you like that.”", "H1": "“I'm sorry too. Let's talk.”",
        "N4": "The Prophet ﷺ taught us that real strength is controlling ourselves when we are angry.",
        "N5": "You don't have to be perfect parents. But remember, little eyes are always watching."}

wife = Person("woman", skin="medium", top="#5B6E8C", hijab="#E9D8C4", seed=3, scarf_trim="#C9B497")
husb = Person("man", skin="medium", top="#7A8F6A", hair="#241C17", beard=True, seed=7)
kid = Person("boy", skin="medium", top="#E0703A", hair="#2B211C", seed=11, age="child")

# ---------------- set ----------------
def toy_car(cr, x, y, s=1.0, t=0.0, spin=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -70, -38, 140, 44, 16, h("D63B2F")); rrect(cr, -70, -38, 140, 44, 16, INK, 0.9, False, 4)
    rrect(cr, -38, -70, 74, 38, 12, h("D63B2F")); rrect(cr, -28, -62, 54, 26, 8, h("BFE0F5"))
    for wx in (-40, 40):
        ellipse(cr, wx, 8, 20, 20, h("22252B")); ellipse(cr, wx, 8, 8, 8, h("C9CED6"))
        a = spin; line(cr, [(wx + math.cos(a) * 7, 8 + math.sin(a) * 7), (wx - math.cos(a) * 7, 8 - math.sin(a) * 7)], h("22252B"), 3)
    cr.restore()

def basket(cr, x, y, full=0.0):
    rrect(cr, x - 95, y - 70, 190, 120, 18, h("C89A5B"));
    for i in range(5): line(cr, [(x - 80 + i * 40, y - 62), (x - 80 + i * 40, y + 42)], h("A87C45"), 5)
    rrect(cr, x - 95, y - 70, 190, 120, 18, INK, 0.85, False, 4)
    ellipse(cr, x - 40, y - 72, 26, 20, h("4E9A5A")); ellipse(cr, x + 30, y - 76, 22, 22, h("3B82F6"))
    rrect(cr, x - 5, y - 96, 40, 40, 6, h("F2C14E"))

def room(cr, t, day):
    if day: vgrad(cr, -600, -600, VW + 1200, 2000, h("F1E2C6"), h("E2CCA4"))
    else: vgrad(cr, -600, -600, VW + 1200, 2000, h("B8A98F"), h("8E7F69"))
    # window
    wx, wy, ww, wh = 600, 260, 380, 520
    if day:
        vgrad(cr, wx, wy, ww, wh, h("CFE9F7"), h("FFF3D1")); glow(cr, wx + ww / 2, wy + wh / 2, 520, h("FFF1C2"), 0.45)
    else:
        vgrad(cr, wx, wy, ww, wh, h("1E2742"), h("3B3557"))
        for i in range(5):
            bx = wx + 20 + i * 72; bh = 120 + (i * 47) % 150; rect(cr, bx, wy + wh - bh, 56, bh, h("141A2E"))
            for j in range(int(bh / 45)):
                if (i + j) % 2: rect(cr, bx + 18, wy + wh - bh + 14 + j * 45, 14, 16, h("FFD98A"), 0.8)
    line(cr, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], h("FFFFFF") if day else h("6E5F4C"), 14)
    rrect(cr, wx - 10, wy - 10, ww + 20, wh + 20, 6, h("FFFFFF") if day else h("6E5F4C"), 1, False, 18)
    for sx in (wx - 90, wx + ww - 10):
        cr.new_path(); cr.move_to(sx, wy - 50); cr.curve_to(sx + 60, wy + 220, sx + 10, wy + 460, sx + 50, wy + wh + 60)
        cr.line_to(sx + 110, wy + wh + 60); cr.curve_to(sx + 90, wy + 420, sx + 120, wy + 220, sx + 110, wy - 50); cr.close_path()
        col(cr, h("C98E6E") if day else h("7E5A48")); cr.fill()
    # frame (geometric pattern, no faces) + shelf
    rrect(cr, 120, 360, 300, 220, 8, h("6E4F35")); rect(cr, 140, 380, 260, 180, h("1F5E4A"))
    for i in range(4):
        ellipse(cr, 270, 470, 110 - i * 24, 70 - i * 14, h("C9A24A"), 0.9, False, 4)
    # floor lamp (night glow)
    line(cr, [(90, 760), (90, 1300)], h("3A2E28"), 8)
    cr.new_path(); cr.move_to(30, 760); cr.line_to(150, 760); cr.line_to(120, 680); cr.line_to(60, 680); cr.close_path(); col(cr, h("E8C98A")); cr.fill()
    if not day: glow(cr, 90, 740, 420, h("FFD98A"), 0.35)
    # floor
    rect(cr, -600, 1330, VW + 1200, 1400, h("B08A5E") if day else h("7A5E40"))
    for i in range(14): line(cr, [(-600, 1360 + i * 90), (VW + 600, 1360 + i * 90)], h("9C7650") if day else h("6A5036"), 3)
    ellipse(cr, 540, 1640, 470, 170, h("C9645A") if day else h("8E4A44"))
    ellipse(cr, 540, 1640, 400, 130, h("E2A06A") if day else h("A0704A"), 0.9, False, 10)

def sofa(cr, day):
    c = h("4F6D7A") if day else h("3A505A")
    rrect(cr, 330, 930, 700, 300, 40, c); rrect(cr, 330, 930, 700, 300, 40, INK, 0.85, False, 5)
    rrect(cr, 300, 1110, 760, 200, 30, shade(c, 1.1)); rrect(cr, 300, 1110, 760, 200, 30, INK, 0.85, False, 5)
    for x in (300, 1000): rrect(cr, x - 30, 1030, 90, 260, 30, shade(c, 0.9)); rrect(cr, x - 30, 1030, 90, 260, 30, INK, 0.85, False, 5)
    rrect(cr, 380, 980, 150, 130, 26, h("E2C27A") if day else h("A88E5A"))

def coffee_table(cr, day):
    rrect(cr, 40, 1530, 360, 46, 10, h("8A5A35") if day else h("5E3E26"))
    for x in (70, 360): rect(cr, x, 1576, 18, 170, h("6E4429"))
    ellipse(cr, 160, 1520, 40, 14, h("FFFFFF")); rrect(cr, 135, 1478, 50, 44, 8, h("FFFFFF"))

# ---------------- camera / layers ----------------
def surface(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def cam(cr, cx, cy, z):   # world point (cx,cy) to frame centre, zoom z
    cr.translate(VW / 2, VH / 2); cr.scale(z, z); cr.translate(-cx, -cy)
def to_pil(s, rgba=False):
    s.flush(); im = Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1)
    return im if rgba else im.convert("RGB")
def blurred(im, r): return im.filter(ImageFilter.GaussianBlur(r)) if r > 0.3 else im

def ph(name, t): s, e = tl[name]; return clamp((t - s) / max(0.01, e - s))
def T(name): return tl[name][0]
def E(name): return tl[name][1]

def car_x(t):
    if t < 5.2: return 470 + 60 * math.sin(t * 1.6)
    return 470 + 60 * math.sin(5.2 * 1.6)

# ---------------- shots ----------------
def shot1(t):   # 0-3.0 over husband's shoulder, wife mid-argument (night)
    s, cr = surface(); z = 1.55 + 0.03 * t
    cam(cr, 520, 900, z); room(cr, t, False); sofa(cr, False)
    wife.draw(cr, 470, 900, 0.95, t, "stressed", "angry", 0.6, talk=talk("W1", t), look=(0.5, 0.1), arms={"R": [(40, 150), (60, 300)]})
    bg = to_pil(s)
    # foreground: husband's back (shoulder + head), soft
    f, c2 = surface(); cam(c2, 520, 900, z)
    hx, hy = 790, 1150
    ellipse(c2, hx, hy - 150, 112, 128, h("241C17")); ellipse(c2, hx - 106, hy - 140, 18, 26, husb.skin)
    c2.new_path(); c2.move_to(hx - 220, hy + 400); c2.curve_to(hx - 220, hy - 10, hx - 70, hy - 40, hx, hy - 40)
    c2.curve_to(hx + 70, hy - 40, hx + 220, hy - 10, hx + 220, hy + 400); c2.close_path(); col(c2, husb.top); c2.fill()
    exhale = clamp((t - 1.9) / 0.6) * (1 - clamp((t - 2.7) / 0.3))
    fg = blurred(to_pil(f, True), 7).transform((VW, VH), Image.AFFINE, (1, 0, 0, 0, 1, -18 * exhale))
    bg = bg.convert("RGBA"); bg.alpha_composite(fg); return bg.convert("RGB")

def wide_night(t, rack):   # 3.0-7.0 rack focus from adults (fg) to child (bg)
    s, cr = surface(); cam(cr, 560, 1250, 1.12); room(cr, t, False)
    kid.draw(cr, 560, 1440, 0.55, t, "neutral", "worried", clamp((t - 4.6) / 1.5), look=(0.3 * math.sin(t), -0.6))
    toy_car(cr, car_x(t) + 60, 1600, 0.55, t, spin=car_x(t) / 20)
    bg = blurred(to_pil(s, True), 9 * (1 - rack))
    f, c2 = surface(); cam(c2, 560, 1250, 1.12)
    wife.draw(c2, 230, 1010, 1.2, t, "stressed", look=(1, 0))
    husb.draw(c2, 920, 1030, 1.2, t, "sad", look=(-0.5, 0.8))
    fg = blurred(to_pil(f, True), 1 + 10 * rack)
    bg.alpha_composite(fg); return bg.convert("RGB")

def child_close(t):   # 7.0-12.0 eye-level child, glances, grip loosens
    s, cr = surface(); k = clamp((t - 7.0) / 5.0); cam(cr, 560, 1320, 2.1 + 0.25 * inout(k)); room(cr, t, False)
    lk = math.sin((t - 7.0) * 1.4) * 0.9 if t < 10.4 else 0.0
    kid.draw(cr, 560, 1440, 0.55, t, "worried", "sad", clamp((t - 9.0) / 2), look=(lk, 0.1 if t < 10.4 else 0.5),
             arms={"R": [(15, 100), (-30, 175 + 25 * clamp((t - 9.5) / 1.2))]})
    drop = clamp((t - 9.5) / 1.2)
    toy_car(cr, 545, 1625 + 20 * drop, 0.45, t, spin=0.4)
    return to_pil(s)

def day_wide(t, cx=560, cy=1250, z=1.05):
    s, cr = surface(); cam(cr, cx, cy, z); room(cr, t, True); sofa(cr, True); return s, cr

def shot4(t):   # 12.0-16.6 later, daylight, mother kneels, asks
    k = clamp((t - 12.0) / 4.6)
    s, cr = day_wide(t, 560, 1300, 1.25 + 0.08 * k)
    husb.draw(cr, 800, 1020, 0.62, t, "calm", look=(-0.4, 0.3))
    kid.draw(cr, 560, 1460, 0.55, t, "neutral", look=(-0.6, 0), arms={"R": [(20, 110), (-10, 190)]})
    toy_car(cr, 600, 1640, 0.45, t)
    gest = 0.5 + 0.5 * math.sin(max(0, t - 12.8) * 3) if T("W2") <= t <= E("W2") else 0
    wife.draw(cr, 300, 1250, 0.85, t, "calm", "smile", 0.5, talk=talk("W2", t), look=(0.7, 0.3),
              arms={"R": [(60, 120), (170 + 30 * gest, 140)]})
    basket(cr, 900, 1600); coffee_table(cr, True)
    return to_pil(s)

def shot5(t):   # 16.6-22.0 child repeats phrase -> cut to mother stunned, father notices
    if t < E("C1") + 0.15:
        s, cr = day_wide(t, 520, 1350, 1.9)
        wife.draw(cr, 300, 1250, 0.85, t, "calm", look=(0.7, 0.3))
        kid.draw(cr, 560, 1460, 0.55, t, "stressed", talk=talk("C1", t), look=(-0.9, -0.2), tilt=0.04,
                 arms={"R": [(20, 110), (-10, 190)]})
        toy_car(cr, 600, 1640, 0.45, t); return to_pil(s)
    k = clamp((t - E("C1")) / 3.5)
    s, cr = day_wide(t, 440, 1130, 1.9 - 0.25 * inout(k))
    husb.draw(cr, 800, 1020, 0.62, t, "neutral", "surprised", clamp((t - E("C1") - 0.6) / 0.8), look=(-0.6, 0.6))
    wife.draw(cr, 300, 1250, 0.85, t, "surprised", "sad", clamp((t - E("C1") - 1.5) / 2.5), look=(0.8, 0.5))
    return to_pil(s)

def shot6(t):   # 22.0-29.0 parents exchange a look, son holds toy in fg
    k = clamp((t - 22.0) / 7.0)
    s, cr = day_wide(t, 560, 1180, 1.2 + 0.06 * k)
    wife.draw(cr, 330, 1180, 0.85, t, "sad", "calm", clamp((t - 25) / 3), look=(1, -0.1))
    husb.draw(cr, 790, 1020, 0.62, t, "sad", "calm", clamp((t - 25) / 3), look=(-1, 0.2))
    bg = to_pil(s, True)
    f, c2 = surface(); cam(c2, 560, 1180, 1.2 + 0.06 * k)
    kid.draw(c2, 560, 1620, 0.75, t, "worried", look=(0, -0.6), arms={"R": [(20, 110), (-40, 150)]})
    toy_car(c2, 520, 1700, 0.6, t)
    bg.alpha_composite(blurred(to_pil(f, True), 3)); return bg.convert("RGB")

def shot7(t):   # 29.0-39.0 repair: wife to husband, both apologise; child watches
    if t < 35.6:
        k = clamp((t - 29.0) / 1.6)
        s, cr = day_wide(t, 620, 1080, 1.55)
        husb.draw(cr, 800, 1020, 0.62, t, "sad", "calm", clamp((t - T("H1") + 0.4) / 0.8), talk=talk("H1", t), look=(-0.8, 0.1))
        wife.draw(cr, lerp(330, 520, inout(k)), lerp(1180, 1130, inout(k)), 0.7, t, "sad", "calm", 0.6, talk=talk("W3", t),
                  look=(0.9, -0.1), arms={"R": [(50, 110), (120, 160)]} if t > 31.6 else None)
        return to_pil(s)
    k = clamp((t - 35.6) / 3.4)
    s, cr = day_wide(t, 560, 1340, 1.6 - 0.1 * k)
    kid.draw(cr, 560, 1460, 0.55, t, "worried", "smile", clamp((t - 36.4) / 2.2) * 0.6, look=(0.4, -0.5))
    toy_car(cr, 600, 1640, 0.45, t)
    return to_pil(s)

def shot8(t):   # 39.0-47.0 parents crouch, put toy away together; hadith card
    k = clamp((t - 40.5) / 4.0); kk_ = inout(k)
    s, cr = day_wide(t, 640, 1380, 1.3)
    basket(cr, 900, 1600)
    wife.draw(cr, 380, 1330, 0.62, t, "smile", look=(0.8, 0.4), arms={"R": [(50, 120), (110 + 40 * kk_, 200 - 20 * kk_)]})
    husb.draw(cr, 760, 1330, 0.62, t, "smile", look=(-0.6, 0.5), arms={"L": [(-40, 130), (-90 + 60 * kk_, 210 - 30 * kk_)]})
    kid.draw(cr, 590, 1470, 0.55, t, "smile", look=(0.4 * kk_, -0.2), arms={"R": [(30, 100), (60 + 190 * kk_, 170 - 30 * kk_)]})
    cx = lerp(640, 905, kk_); cy = lerp(1640, 1540, kk_) - 60 * math.sin(math.pi * kk_)
    if k < 1: toy_car(cr, cx, cy, 0.45, t)
    else: toy_car(cr, 905, 1545, 0.4, t)
    basket(cr, 900, 1600) if k >= 1 else None
    return to_pil(s)

def shot9(t):   # 47.0-55.0 child smiles, parents kind, slow pull back
    k = clamp((t - 47.0) / 8.0)
    s, cr = day_wide(t, 560, lerp(1420, 1250, inout(k)), lerp(1.9, 1.05, inout(k)))
    wife.draw(cr, 330, 1180, 0.85, t, "smile", look=(0.6, 0.3))
    husb.draw(cr, 790, 1020, 0.62, t, "smile", look=(-0.6, 0.4))
    kid.draw(cr, 560, 1460, 0.55, t, "smile", look=(0, -0.3))
    toy_car(cr, 905, 1545, 0.4, t); basket(cr, 900, 1600); coffee_table(cr, True)
    return to_pil(s)

def plate(t):
    if t < 3.0: return shot1(t)
    if t < 7.0: return wide_night(t, inout(clamp((t - 3.3) / 1.8)))
    if t < 12.0: return child_close(t)
    if t < 16.6: return shot4(t)
    if t < 22.0: return shot5(t)
    if t < 29.0: return shot6(t)
    if t < 39.0: return shot7(t)
    if t < 47.0: return shot8(t)
    return shot9(t)

# ---------------- overlay ----------------
HAD_AR = "لَيْسَ الشَّدِيدُ بِالصُّرَعَةِ، إِنَّمَا الشَّدِيدُ الَّذِي يَمْلِكُ نَفْسَهُ عِنْدَ الْغَضَبِ"
def over(img, t):
    im = img.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    # fade from/to black at cuts is avoided; tiny 3-frame dip only at the time jump (12.0)
    # title band: hook only (ChatGPT G-C246-URGENT-FIX), fades out by 3.4 s
    ab = 1 - clamp((t - 2.9) / 0.5)
    if ab > 0:
        d.rounded_rectangle((40, 70, VW - 40, 250), 28, fill=NAVY + (int(225 * ab),))
        d.text((VW / 2, 122), "YOUR CHILD IS WATCHING", font=F(PB, 56), fill=WHITE + (int(255 * ab),), anchor="mm")
        d.text((VW / 2, 200), "EVERY ARGUMENT", font=F(PB, 62), fill=GOLD + (int(255 * ab),), anchor="mm")
    if 12.0 <= t < 14.2:
        a = int(235 * min(1, (t - 12.0) / 0.3) * (1 - clamp((t - 13.8) / 0.4)))
        d.text((VW / 2, 200), "Later that day", font=F(PB, 44), fill=CREAM + (a,), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, a))
    # hadith: floating at the top, no box, clear of faces; English meaning is in the captions
    a = kk(t, T("N4") + 0.6, 0.5) * (1 - kk(t, E("N4") + 0.4, 0.5))
    if a > 0:
        al = int(255 * a); y = 140
        for ln in ["لَيْسَ الشَّدِيدُ بِالصُّرَعَةِ،", "إِنَّمَا الشَّدِيدُ الَّذِي يَمْلِكُ نَفْسَهُ عِنْدَ الْغَضَبِ"]:
            d.text((VW / 2, y), ln, font=F(AB, 54), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar", stroke_width=5, stroke_fill=(0, 0, 0, al)); y += 92
        d.text((VW / 2, y + 5), "Sahih al-Bukhari 6114", font=F(PB, 36), fill=WHITE + (al,), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, al))
        d.text((VW / 2, y + 55), "meaning paraphrased", font=F(PM, 30), fill=MINT + (al,), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, al))
    # end line
    a = kk(t, 53.3, 0.5)
    if a > 0:
        al = int(255 * a)
        d.text((VW / 2, 180), "Teach them love", font=F(PB, 66), fill=WHITE + (al,), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, al))
        d.text((VW / 2, 270), "by showing them love.", font=F(PB, 60), fill=GOLD + (al,), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, al))
    # captions (max 2 lines, mobile-safe centre-low)
    cur = None; fnt = F(PB, 50)
    for n, (s, e) in tl.items():
        if s - 0.05 <= t <= e + 0.35:
            ls = wrap(d, CAPS[n], fnt, 880); chunks = [ls[i:i + 2] for i in range(0, len(ls), 2)]
            if len(chunks) > 1:   # split by word share across the line's duration
                wc = [sum(len(x.split()) for x in c) for c in chunks]; acc = 0; k = clamp((t - s) / (e - s))
                for c, w in zip(chunks, wc):
                    acc += w / sum(wc); cur = c
                    if k <= acc: break
            else: cur = chunks[0]
    if cur:
        lines_ = cur
        y = 1500
        for l in lines_[:2]:
            w = d.textlength(l, font=fnt)
            d.rounded_rectangle((VW / 2 - w / 2 - 24, y - 42, VW / 2 + w / 2 + 24, y + 40), 24, fill=(10, 15, 28, 215))
            mixed(d, (VW / 2, y), l, fnt, CREAM); y += 92
    d.text((VW / 2, 1860), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=GOLD + (220,), anchor="mm")
    d.text((VW - 50, 1780), "Dramatisation", font=F(PM, 24), fill=(255, 255, 255, 170), anchor="rm")
    return im.convert("RGB")

def frame(t): return over(plate(t), t)

def audio(out):
    SRr = SR; o = np.zeros(int(TOTAL * SRr), np.float32); rng = np.random.default_rng(3)
    for n, (s, e) in tl.items():
        a = load(f"{D}/{n}.wav"); g = 0.9 if n.startswith("N") else 1.0; i = int(s * SRr); o[i:i + len(a)] += g * a[:len(o) - i]
    # room tone (soft brown noise)
    b = np.cumsum(rng.standard_normal(len(o)).astype(np.float32)); b -= np.convolve(b, np.ones(4801) / 4801, mode='same'); b /= np.abs(b).max()
    o += b * 10 ** (-44 / 20)
    # toy wheels foley: soft rolling ticks while the car moves (3.0-5.2 s and the put-away 40.5-44.5 s)
    for t0, t1 in ((0.0, 5.2), (40.5, 44.5)):
        tt = np.arange(int((t1 - t0) * SRr)) / SRr
        roll = rng.standard_normal(len(tt)).astype(np.float32); roll = np.convolve(roll, np.ones(30) / 30, mode='same')
        roll *= (0.5 + 0.5 * np.sin(2 * np.pi * 7 * tt)) * 0.035 * np.minimum(1, np.minimum(tt / 0.3, (t1 - t0 - tt) / 0.3))
        i = int(t0 * SRr); o[i:i + len(roll)] += roll
    o /= max(1, np.abs(o).max() / 0.95); o.tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SRr), '-ac', '1', '-i', out + ".f32",
                    '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: frame(float(tt)).save(f"{CA}/still_{tt}.png")
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", "30", "-i", "-",
                              "-i", f"{CA}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", f"apad", "-t", str(TOTAL), "-movflags", "+faststart",
                              f"{CA}/child_argument_v3.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * 30)): p.stdin.write(frame(i / 30).tobytes())
        p.stdin.close(); print(p.wait())
