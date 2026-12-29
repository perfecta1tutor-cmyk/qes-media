"""Thirsty dog (Sahih al-Bukhari 2363) - full 2.5D Short. ChatGPT G-C321 PASS direction.
Reuses the painterly layers of build_thirsty_dog_25d.py. Anonymous non-sacred traveller as silhouette only."""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import build_thirsty_dog_25d as P
from build_thirsty_dog_25d import (VW, VH, FPS, SR, rgb, clamp, ease, surf, topil, lin, rad, sky, dune, rocks, well,
                                   traveller, dog, wet_mud, dust, finish, layer, F, PB, PM, GF, txt)

D = "/home/claude/dog"; OUT = D + "/thirsty_dog_25d_full.mp4"
NAR = {"hook": 0.6, "v1": 4.5, "v2": 14.3, "v3": 19.8, "v4": 25.3, "v5": 31.4, "v6": 35.4, "v7": 42.4, "v8": 50.6}
TOTAL = 56.4; COVER = 0.5

def shoe(cr, x, y, s, fill=0.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.new_path(); cr.move_to(-28, -70); cr.line_to(28, -70); cr.line_to(30, 0); cr.curve_to(70, 4, 78, 24, 60, 30); cr.line_to(-30, 30); cr.close_path()
    lin(cr, -30, 0, 70, 0, [(0, rgb("3E2414")), (0.5, rgb("7A4A26")), (1, rgb("5A3418"))]); cr.fill()
    if fill > 0:
        cr.save(); cr.translate(0, -68); cr.scale(1, 0.3); cr.arc(0, 0, 26, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(0.6, 0.8, 0.95, 0.9 * fill); cr.fill()
    cr.restore()

def walker(cr, x, y, s, t, facing=1):
    """Silhouette walking: body bob + hem sway; the robe hides the legs."""
    b = abs(math.sin(t * 4.2)) * 10
    traveller(cr, x, y - b, s, t * 1.6, facing=facing)

def crouch_drink(cr, x, y, s, t, facing=1):
    """Silhouette kneeling at the water, cupped hands raised to the mouth (drinking)."""
    cr.save(); cr.translate(x, y); cr.scale(s * facing, s); dark = rgb("1E120A")
    lift = 0.5 + 0.5 * math.sin(t * 1.6)
    cr.new_path(); cr.move_to(-150, 0); cr.curve_to(-170, -150, -120, -300, -40, -330); cr.curve_to(30, -340, 70, -300, 80, -250)
    cr.curve_to(110, -180, 120, -80, 130, 0); cr.close_path(); cr.set_source_rgba(*dark); cr.fill()      # kneeling body
    hx, hy = 70, -330
    cr.save(); cr.scale(0.86, 1); cr.arc(hx / 0.86, hy - 20, 48, 0, 2 * math.pi); cr.restore(); cr.fill()  # head bowed forward
    cr.save(); cr.scale(1, 0.55); cr.arc(hx - 8, (hy - 58) / 0.55, 56, 0, 2 * math.pi); cr.restore(); cr.fill()
    cy = -160 - 140 * lift                                                                                # cupped hands rising to the mouth
    cr.new_path(); cr.move_to(40, -270); cr.curve_to(110, -230, 140, cy + 40, 130, cy); cr.set_line_width(40); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.save(); cr.translate(140, cy); cr.scale(1.3, 0.8); cr.arc(0, 0, 26, 0, 2 * math.pi); cr.restore(); cr.fill()
    for k in range(3):
        dy = ((t * 1.4 + k / 3) % 1.0) * 150
        cr.arc(150 + k * 8, cy + 20 + dy, 5, 0, 2 * math.pi); cr.set_source_rgba(0.7, 0.85, 1, 0.7 * (1 - dy / 150)); cr.fill()
    cr.set_source_rgba(1, 0.82, 0.55, 0.6); cr.set_line_width(4); cr.new_path(); cr.arc(hx, hy - 20, 48, -1.6, 0.2); cr.stroke()
    cr.restore()

def well_inside(cr, t, light=1.0, wy=1460):
    cr.rectangle(0, 0, VW, VH); lin(cr, 0, 0, 0, VH, [(0, rgb("3A2A1C")), (1, rgb("120B06"))]); cr.fill()
    for r in range(14):
        for c in range(6):
            x = -60 + c * 210 + (r % 2) * 105; y = r * 150
            cr.rectangle(x, y, 196, 138); lin(cr, x, y, x, y + 138, [(0, rgb("5A4532", 0.55)), (1, rgb("2A1C12", 0.55))]); cr.fill()
    cr.rectangle(0, 0, VW, VH); rad(cr, 540, -200, 50, 1500, [(0, rgb("FFE2A8", 0.7 * light)), (0.5, rgb("FFC27A", 0.18 * light)), (1, rgb("000000", 0))]); cr.fill()
    cr.rectangle(0, wy, VW, VH - wy); lin(cr, 0, wy, 0, VH, [(0, rgb("3E6E86")), (1, rgb("10222C"))]); cr.fill()
    for k in range(4):
        r = ((t * 0.7 + k / 4) % 1.0) * 500
        cr.save(); cr.translate(560, wy + 20); cr.scale(1, 0.12); cr.arc(0, 0, r, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgba(1, 0.9, 0.7, 0.45 * (1 - r / 500)); cr.set_line_width(4); cr.stroke()

def bg_desert(cr, sunx, suny, p, a=0.2, b=0.45):
    sky(cr, sunx, suny); dune(cr, 1080, 60, 260, 0.3, rgb("E8B27A"), rgb("D8985E"), p * a); dune(cr, 1220, 80, 330, 1.4, rgb("D99A5C"), rgb("B5753E"), p * b)

# ---------------- shots ----------------
def sh1(t):   # 0.5-4.3 the thirsty dog at the wet mud (stakes first)
    u = ease((t - 0.5) / 3.8); p = 80 * u
    bg = layer(lambda cr: (sky(cr, 900, 560), dune(cr, 1000, 50, 300, 0.9, rgb("EBB77E"), rgb("D59A60"), p * 0.2), dune(cr, 1180, 70, 380, 2.3, rgb("D59656"), rgb("B0703A"), p * 0.4)), blur=8)
    mid = layer(lambda cr: (wet_mud(cr, 700 - p * 0.6, 1490, 230, t), dog(cr, 150 - p * 0.6, 1420, 1.5, t, head_low=1.0)))
    im = Image.alpha_composite(Image.alpha_composite(bg, mid), layer(lambda cr: dust(cr, t, 25, 2)))
    return finish(im, haze=3, t=t)
def sh2(t):   # 4.3-10.8 the traveller crosses the dunes to the well
    u = ease((t - 4.3) / 6.5); p = 160 * u
    bg = layer(lambda cr: bg_desert(cr, 760 - p * 0.1, 760, p), blur=3)
    mid = layer(lambda cr: (well(cr, 820 - p * 0.8, 1540, 0.9), walker(cr, 120 + 520 * u - p * 0.8, 1590, 0.9, t, facing=1),
                            dune(cr, 1600, 30, 500, 2.0, rgb("C98A50"), rgb("9A6234"), p * 0.8)))
    fg = layer(lambda cr: rocks(cr, -p * 1.8, 1980, 1.0), blur=10)
    im = Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(bg, mid), fg), layer(lambda cr: dust(cr, t)))
    return finish(im, haze=3, t=t)
def sh3(t):   # 10.8-14.2 at the bottom of the well he drinks
    s, cr = surf(); well_inside(cr, t); crouch_drink(cr, 420, 1470, 1.5, t)
    return finish(topil(s), t=t)
def sh4(t):   # 14.2-17.0 back up: over-shoulder to the dog
    u = ease((t - 14.2) / 2.8); p = 90 * u
    bg = layer(lambda cr: (sky(cr, 900, 640), dune(cr, 1000, 50, 300, 0.9, rgb("EBB77E"), rgb("D59A60"), p * 0.2), dune(cr, 1180, 70, 380, 2.3, rgb("D59656"), rgb("B0703A"), p * 0.4)), blur=6)
    mid = layer(lambda cr: (wet_mud(cr, 780 - p * 0.7, 1500, 170, t), dog(cr, 590 - p * 0.7, 1500, 0.95, t, head_low=0.95)), blur=1)
    fg = layer(lambda cr: traveller(cr, 120 - p * 1.4, 2400, 2.3, t), blur=4)
    return finish(Image.alpha_composite(Image.alpha_composite(bg, mid), fg), haze=4, t=t)
def sh5(t):   # 17.0-19.6 close: tongue in the wet mud
    u = ease((t - 17.0) / 2.6)
    bg = layer(lambda cr: (sky(cr, 980, 300), dune(cr, 820, 40, 300, 1.2, rgb("EEBE86"), rgb("D49A60"), 0), dune(cr, 980, 60, 360, 2.5, rgb("D29454"), rgb("A86A38"), 30 * u)), blur=14)
    mid = layer(lambda cr: (cr.translate(-100 * u, -40 * u), cr.scale(1 + 0.06 * u, 1 + 0.06 * u), wet_mud(cr, 650, 1520, 240, t), dog(cr, 150, 1440, 1.6, t, head_low=1.0)))
    return finish(Image.alpha_composite(bg, mid), haze=2, t=t)
def sh6(t):   # 19.6-25.2 he stops, looks, decides - and turns back to the well
    u = ease((t - 19.6) / 5.6); turn = t > 23.2
    bg = layer(lambda cr: bg_desert(cr, 820, 700, 60 * u), blur=5)
    mid = layer(lambda cr: (well(cr, 200, 1560, 0.9), wet_mud(cr, 900, 1650, 120, t), dog(cr, 720, 1650, 0.6, t, head_low=0.9),
                            traveller(cr, 470 + (0 if not turn else -60 * ease((t - 23.2) / 2.0)), 1600, 0.95, t, facing=(-1 if turn else 1))))
    im = Image.alpha_composite(Image.alpha_composite(bg, mid), layer(lambda cr: dust(cr, t, 30, 6)))
    return finish(im, haze=3, t=t)
def sh7(t):   # 25.2-28.6 in the well: the shoe is dipped and filled
    u = (t - 25.2) / 3.4; s, cr = surf(); well_inside(cr, t, wy=1150)
    dip = math.sin(clamp(u / 0.85) * math.pi); sy = 820 + 330 * dip
    cr.new_path(); cr.move_to(600, -40); cr.curve_to(600, 400, 560, sy - 400, 556, sy - 130); cr.set_source_rgba(*rgb("1E120A")); cr.set_line_width(90); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()  # dark sleeve
    shoe(cr, 545, sy, 1.6, fill=clamp((u - 0.35) / 0.3))
    cr.save(); cr.translate(556, sy - 118); cr.scale(1.2, 1); cr.arc(0, 0, 40, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(*rgb("2A1A10")); cr.fill()  # gripping hand
    if 0.3 < u < 0.7:
        for k in range(6):
            a = k * 1.05; r = 60 + 30 * math.sin(t * 9 + k)
            cr.arc(545 + math.cos(a) * r, 1150 - abs(math.sin(a)) * r * 0.5, 7, 0, 2 * math.pi); cr.set_source_rgba(0.8, 0.9, 1, 0.8); cr.fill()
    return finish(topil(s), t=t)
def sh8(t):   # 28.6-31.3 he climbs out with the shoe held in his mouth
    u = ease((t - 28.6) / 2.7)
    bg = layer(lambda cr: bg_desert(cr, 820, 700, 30), blur=5)
    def m(cr):
        well(cr, 540, 1600, 1.05)
        cr.save(); cr.rectangle(0, 0, VW, 1600 - 1.05 * 125); cr.clip()
        y = 2200 - 600 * u; traveller(cr, 540, y, 1.05, t, facing=1, arm_reach=0.3)
        shoe(cr, 540 + 1.05 * 62, y - 1.05 * 600, 0.55, fill=1.0, rot=1.3)
        cr.restore()
        P.well.__call__  # front stones over the climber
        cr.save(); cr.translate(540, 1600); cr.scale(1.05, 1.05)
        cr.new_path(); cr.move_to(-195, -120); cr.curve_to(-195, -95, 195, -95, 195, -120); cr.line_to(195, 0); cr.curve_to(195, 32, -195, 32, -195, 0); cr.close_path()
        lin(cr, -195, 0, 195, 0, [(0, rgb("5C4630")), (0.6, rgb("9C8260")), (1, rgb("C9AE84"))]); cr.fill(); cr.restore()
    im = Image.alpha_composite(Image.alpha_composite(bg, layer(m)), layer(lambda cr: dust(cr, t, 25, 8)))
    return finish(im, haze=3, t=t)
def sh9(t):   # 31.3-35.2 he offers the water; the dog laps from the shoe
    u = ease((t - 31.3) / 3.9)
    bg = layer(lambda cr: bg_desert(cr, 900, 640, 40 * u), blur=6)
    def m(cr):
        traveller(cr, 330, 1640, 1.05, t, facing=1, arm_reach=1.0)
        hx, hy = 330 + 1.05 * (62 + 120 + 50), 1640 - 1.05 * 230
        shoe(cr, hx + 10, hy + 70, 0.9, fill=1.0 - 0.6 * u, rot=0.25)
        dog(cr, 900, 1640, 0.85, t, head_low=0.15, face=-1, lick=True)
    im = Image.alpha_composite(Image.alpha_composite(bg, layer(m)), layer(lambda cr: dust(cr, t, 25, 3)))
    return finish(im, haze=2, t=t)
def sh10(t):  # 35.2-42.2 relief: the dog relaxes, the traveller walks on into the sun - the reveal
    u = ease((t - 35.2) / 7.0)
    bg = layer(lambda cr: (bg_desert(cr, 700, 820, 60 * u), cr.rectangle(0, 0, VW, VH), rad(cr, 700, 820, 50, 1100, [(0, rgb("FFF4D6", 0.5 * u)), (1, rgb("FFF4D6", 0))]), cr.fill()), blur=4)
    def m(cr):
        well(cr, 180, 1560, 0.85)
        walker(cr, 560 + 160 * u, 1560 - 60 * u, 0.85 - 0.25 * u, t, facing=1)
        dog(cr, 420, 1690, 0.75, t * 0.3, head_low=0.1, lick=False)
    im = Image.alpha_composite(Image.alpha_composite(bg, layer(m)), layer(lambda cr: dust(cr, t, 30, 5)))
    return finish(im, haze=2, t=t)
def sh11(t):  # 42.2-50.4 every living being: birds come to drink, the dog rests
    u = ease((t - 42.2) / 8.2)
    bg = layer(lambda cr: bg_desert(cr, 800, 700, 50 * u), blur=6)
    def m(cr):
        cr.save(); cr.translate(470, 1610); cr.scale(1, 0.25); cr.arc(0, 0, 150, 0, 2 * math.pi); cr.restore(); lin(cr, 0, 1580, 0, 1640, [(0, rgb("8FB4C8")), (1, rgb("4E6E7C"))]); cr.fill()
        for k, bx in enumerate((400, 520, 470)):
            hop = abs(math.sin(t * 3 + k * 1.3)) * 14; by = 1590 - hop - (20 if k == 2 else 0)
            cr.save(); cr.translate(bx, by); cr.scale(1 if k != 1 else -1, 1)
            cr.save(); cr.scale(1.4, 1); cr.arc(0, 0, 20, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(*rgb("6A5340")); cr.fill()
            cr.arc(22, -14, 11, 0, 2 * math.pi); cr.fill(); cr.new_path(); cr.move_to(31, -14); cr.line_to(44, -11); cr.line_to(31, -9); cr.close_path(); cr.set_source_rgba(*rgb("D49A3A")); cr.fill()
            cr.restore()
        dog(cr, 860, 1700, 0.8, t * 0.3, head_low=0.15, face=-1, lick=False)
    return finish(Image.alpha_composite(bg, layer(m)), haze=2, t=t)
def sh12(t):  # 50.4-56.4 end: the dog by the well at sunset, dust drifting
    u = ease((t - 50.4) / 6.0)
    bg = layer(lambda cr: bg_desert(cr, 700 - 40 * u, 900 + 60 * u, 40 * u), blur=5)
    m = layer(lambda cr: (well(cr, 300, 1580, 0.9), dog(cr, 760, 1690, 0.8, t * 0.3, head_low=0.1, face=-1, lick=False)))
    return finish(Image.alpha_composite(Image.alpha_composite(bg, m), layer(lambda cr: dust(cr, t, 40, 7))), haze=2, t=t)

SHOTS = [(4.3, sh1), (10.8, sh2), (14.2, sh3), (17.0, sh4), (19.6, sh5), (25.2, sh6), (28.6, sh7), (31.3, sh8), (35.2, sh9), (42.2, sh10), (50.4, sh11), (99, sh12)]
CAPS = [(4.5, 7.4, "A man walking in the desert..."), (7.4, 10.6, "...then he found a well."), (10.9, 14.1, "He went down and drank."),
        (14.3, 17.0, "He saw a dog, panting..."), (17.0, 19.4, "...licking the wet mud from thirst."),
        (19.8, 25.0, "\u201cThis dog is as thirsty as I was.\u201d"), (25.3, 28.4, "He went down again and filled his shoe..."),
        (28.6, 31.2, "...held it in his mouth and climbed up."), (31.4, 35.0, "Then he gave the dog water to drink.")]

def cover_img():
    im = sh1(2.0).convert("RGBA"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, VW, 760), fill=(25, 12, 4, 225))
    A = ImageFont.truetype(GF + "ofl/anton/Anton-Regular.ttf", 132)
    for i, (s_, c) in enumerate((("HE WENT BACK", (255, 255, 255)), ("DOWN A WELL", (255, 255, 255)), ("FOR A THIRSTY DOG", (255, 213, 110)))):
        d.text((VW / 2, 140 + i * 175), s_, font=A if i < 2 else ImageFont.truetype(GF + "ofl/anton/Anton-Regular.ttf", 112), fill=c, anchor="mm", stroke_width=8, stroke_fill=(25, 12, 4))
    d.text((VW / 2, 690), "What happened next? \u00b7 Sahih al-Bukhari 2363", font=F(PB, 38), fill=(255, 225, 170), anchor="mm", stroke_width=4, stroke_fill=(25, 12, 4))
    return im.convert("RGB")
_cv = None
def frame(t):
    global _cv
    if t < COVER:
        if _cv is None: _cv = cover_img()
        return _cv
    fn = next(f for end, f in SHOTS if t < end)
    im = fn(t).convert("RGBA"); ov = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if 0.5 <= t < 4.3:
        a = int(255 * clamp((t - 0.5) / 0.15) * (1 - clamp((t - 4.0) / 0.3)))
        d.rounded_rectangle((60, 190, VW - 60, 470), 36, fill=(25, 12, 4, int(a * 0.55)))
        txt(d, (VW / 2, 270), "He went back down a well", F(PB, 70), (255, 255, 255, a), 6)
        txt(d, (VW / 2, 380), "for a thirsty dog.", F(PB, 84), (255, 213, 110, a), 7)
    for a_, b_, s_ in CAPS:
        if a_ <= t < b_:
            a = int(255 * clamp((t - a_) / 0.2) * (1 - clamp((t - b_ + 0.2) / 0.2)))
            fs = 54
            while d.textlength(s_, font=F(PB, fs)) > 960: fs -= 2
            txt(d, (VW / 2, 1180 if 31.3 <= t < 35.2 else 1440), s_, F(PB, fs), (255, 255, 255, a), 5)
    if 35.6 <= t < 42.2:
        a = int(255 * clamp((t - 36.4) / 0.5) * (1 - clamp((t - 41.9) / 0.3)))
        d.rounded_rectangle((80, 200, VW - 80, 600), 40, fill=(25, 12, 4, int(a * 0.6)))
        fA, fM = F(PB, 62), ImageFont.truetype("/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf", 74)
        w1, w2 = d.textlength("ALLAH ", font=fA), d.textlength("\uFDFB", font=fM); x0 = VW / 2 - (w1 + w2) / 2
        d.text((x0, 300), "ALLAH ", font=fA, fill=(255, 213, 110, a), anchor="lm", stroke_width=6, stroke_fill=(25, 12, 4))
        d.text((x0 + w1, 292), "\uFDFB", font=fM, fill=(255, 213, 110, a), anchor="lm", stroke_width=4, stroke_fill=(25, 12, 4))
        txt(d, (VW / 2, 400), "appreciated his deed", F(PB, 60), (255, 255, 255, a), 6)
        txt(d, (VW / 2, 500), "and forgave him.", F(PB, 72), (255, 213, 110, a), 7)
    if 42.6 <= t < 50.4:
        a = int(255 * clamp((t - 42.8) / 0.5) * (1 - clamp((t - 50.1) / 0.3))); b = int(255 * clamp((t - 46.6) / 0.5) * (1 - clamp((t - 50.1) / 0.3)))
        d.rounded_rectangle((70, 180, VW - 70, 660), 40, fill=(25, 12, 4, int(max(a, b) * 0.6)))
        txt(d, (VW / 2, 270), "\u201cIs there reward for us", F(PB, 54), (255, 255, 255, a), 5); txt(d, (VW / 2, 340), "even with animals?\u201d", F(PB, 54), (255, 255, 255, a), 5)
        txt(d, (VW / 2, 470), "\u201cIn every living being", F(PB, 60), (255, 213, 110, b), 6); txt(d, (VW / 2, 550), "there is a reward.\u201d", F(PB, 60), (255, 213, 110, b), 6)
    if t >= 50.6:
        a = int(255 * clamp((t - 50.7) / 0.4))
        d.rounded_rectangle((70, 200, VW - 70, 700), 40, fill=(25, 12, 4, int(a * 0.6)))
        txt(d, (VW / 2, 310), "ONE ACT OF MERCY", F(PB, 84), (255, 213, 110, a), 7)
        txt(d, (VW / 2, 420), "Never think a kind act is too small", F(PB, 46), (255, 255, 255, a), 5)
        b = int(255 * clamp((t - 52.6) / 0.4))
        txt(d, (VW / 2, 560), "Share this with someone", F(PB, 54), (255, 225, 170, b), 5); txt(d, (VW / 2, 630), "who is kind to animals", F(PB, 54), (255, 225, 170, b), 5)
    txt(d, (VW / 2, 1540), "Sahih al-Bukhari 2363  \u00b7  Dramatisation", F(PM, 32), (255, 245, 230, 200), 3)
    return Image.alpha_composite(im, ov).convert("RGB")

def audio(out):
    n = int(TOTAL * SR); r = np.random.default_rng(11); tt = np.arange(n) / SR
    w = np.convolve(r.standard_normal(n), np.ones(900) / 900, mode="same") * (0.6 + 0.4 * np.sin(tt * 0.8)) * 0.9
    pant = np.convolve(r.standard_normal(n), np.ones(30) / 30, mode="same") * np.clip(np.sin(2 * np.pi * 2.1 * tt), 0, 1) ** 3
    pm = (((tt > 0.5) & (tt < 4.3)) | ((tt > 14.2) & (tt < 25.2))).astype(float)
    lap = np.convolve(r.standard_normal(n), np.ones(12) / 12, mode="same") * np.clip(np.sin(2 * np.pi * 3.0 * tt), 0, 1) ** 6 * ((tt > 31.6) & (tt < 35.0))
    o = w * 0.35 + pant * 0.25 * pm + lap * 0.35
    inside = ((tt > 10.8) & (tt < 14.2)) | ((tt > 25.2) & (tt < 28.6))                              # in the well: hollow drip + splash
    for st in np.arange(11.0, 14.2, 0.9).tolist() + np.arange(25.4, 28.6, 0.8).tolist():
        i = int(st * SR); L = int(0.25 * SR); k = np.arange(L) / SR
        o[i:i + L] += (np.sin(2 * np.pi * (900 - 2000 * k) * k) * np.exp(-k * 18) * 0.12)[:max(0, n - i)]
    o = np.where(inside, o * 0.6, o)
    for k_, st in NAR.items():
        v = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'{D}/{k_}.wav', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
        i = int(st * SR); o[i:i + len(v)] += v[:n - i]
    fl = int(0.6 * SR); o[:fl] *= np.linspace(0, 1, fl); o[-fl:] *= np.linspace(1, 0, fl)
    o.astype(np.float32).tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32", '-af', 'loudnorm=I=-15:TP=-1.5', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(x)).resize((270, 480)) for x in sys.argv[3:]]
        sh = Image.new("RGB", (270 * len(ims), 480))
        for k, m in enumerate(ims): sh.paste(m, (k * 270, 0))
        sh.save(sys.argv[2], quality=88)
    elif len(sys.argv) > 1 and sys.argv[1] == "cover":
        cover_img().save(sys.argv[2], quality=92)
    else:
        audio(D + "/mixfull.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", D + "/mixfull.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); r_ = p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print(r_)
