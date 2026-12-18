import sys; sys.path.insert(0, "/home/claude/qes-media/engine2d")
from shotkit import *
W = sys.argv.pop(1); OUT = W + "/o/wor.mp4"; SRC = "/home/claude/qes-media/shorts/duas_part3_worry_night_v3.mp4"   # audio copied unchanged
her = Person("woman", skin="light", top="#6B5B8E", hijab="#D9C7E8", seed=8)
boy = Person("boy", skin="light", top="#E0703A", seed=11, age="child"); kid = Person("woman", skin="light", top="#3F8F86", hijab="#F3D9C9", seed=13, age="child")
def grip(cr, x, y, rot, skin):
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    for i in range(4): line(cr, [(-26, -36 + i * 23), (26, -36 + i * 23)], INK, 30)
    for i in range(4): line(cr, [(-26, -36 + i * 23), (26, -36 + i * 23)], skin, 21)
    cr.restore()
def car_in(cr, t): car_evening(cr, t); rrect(cr, 230, 760, 620, 1200, 120, h("2E3340")); rrect(cr, 340, 640, 400, 260, 90, h("363C4A"))
def wheel(cr, cy, r, skin):
    cr.new_path(); cr.arc(540, cy, r, 0, 2 * math.pi); col(cr, h("0D0F14")); cr.set_line_width(58); cr.stroke()
    cr.new_path(); cr.arc(540, cy, r, 0, 2 * math.pi); col(cr, h("2B303B")); cr.set_line_width(40); cr.stroke()
    ellipse(cr, 540, cy + 20, 92, 74, h("22262F"))
    for sx in (-1, 1):
        x, y = 540 + sx * r * math.cos(.52), cy - r * math.sin(.52); grip(cr, x, y, .5 if x < 540 else -.5, skin)
def arms_w(s, cy, chin, r):           # arms reaching the rim
    out = {}
    for side, sx in (("L", -1), ("R", 1)):
        hx, hy = (sx * r * math.cos(.52)) / s - sx * 128, (cy - r * math.sin(.52) - chin) / s - 75; out[side] = [(sx * 62, 130), (hx, hy)]
    return out
def seat(cr, t, chin, s, e, e2=None, ek=0, look=(0, 0), tilt=0, cy=1570, r=275, talk=0):
    car_in(cr, t); her.draw(cr, 540, chin, s, t, e, e2, ek, look=look, arms=arms_w(s, cy, chin, r), tilt=tilt, talk=talk); wheel(cr, cy, r, her.skin)
def s_car(cr, t, u, k): cam(cr, 1.0 + .06 * k, 540, 900); seat(cr, t, 1040, 1.5, "worried", look=(0, .4))
def block(cr, t):
    vgrad(cr, 0, 0, VW, VH, h("1B2447"), h("4A3F66"))
    for j in range(26): ellipse(cr, (j * 197) % 1060 + 10, 330 + (j * 83) % 260, 3, 3, (1, 1, 1), .8)
    rect(cr, 130, 480, 820, 960, h("343C5E"))
    for r in range(8):
        rect(cr, 130, 560 + r * 105, 820, 10, h("4A5378"))
        for c in range(8):
            on = (r * 5 + c * 3) % 4 != 0; rect(cr, 165 + c * 98, 500 + r * 105, 58, 48, h("FFD98A") if on else h("222A48"), .92 if on else 1)
    rect(cr, 130, 1330, 820, 120, h("232A45")); rect(cr, 450, 1330, 180, 120, h("FFE3A0")); glow(cr, 540, 1390, 240, h("FFE3A0"), .35); rect(cr, 0, 1450, VW, 600, h("23262F"))
def s_out(cr, t, u, k):               # outside: the parked car under her block
    cam(cr, 1.0 + .10 * k, 540, 1400); block(cr, t); y = 1600
    rrect(cr, 300, y - 160, 330, 150, 60, h("8A5A9C")); rrect(cr, 330, y - 138, 130, 90, 20, h("FFE7B0"), .8); rrect(cr, 474, y - 138, 125, 90, 20, h("FFE7B0"), .8)
    rrect(cr, 215, y - 70, 520, 120, 46, h("8A5A9C")); rect(cr, 215, y - 14, 520, 10, h("6E4580"))
    for x in (325, 625): ellipse(cr, x, y + 46, 50, 50, h("14161C")); ellipse(cr, x, y + 46, 22, 22, h("8A94A3"))
    ellipse(cr, 728, y - 20, 14, 20, h("FFF3CF"))
def cloud(cr, x, y, r, a):
    for dx, dy, q in ((-.6, .1, .62), (.6, .1, .62), (-.25, -.45, .62), (.3, -.45, .6), (0, .4, .66), (0, 0, .85)): ellipse(cr, x + dx * r, y + dy * r, r * q, r * q, (1, 1, 1), a)
def s_worry(cr, t, u, k):
    cam(cr, 1.0 + .05 * k, 540, 1100); seat(cr, t, 1150, 1.3, "worried", "stressed", k, look=(-.6, -.7) if u < 1.1 else (0, -.9) if u < 2.2 else (.6, -.7), cy=1600, r=250)
    for x, y, t0, kind in ((205, 560, 6.55, 0), (540, 480, 7.7, 1), (880, 560, 8.72, 2)):
        a = kk(t, t0 - .1, .3); b = 7 * math.sin(t * 1.6 + x)
        if a <= 0: continue
        cr.save(); cr.translate(x, y + b); cr.scale(.6 + .4 * a, .6 + .4 * a); cloud(cr, 0, 0, 125, 1)
        if kind == 0:
            rrect(cr, -30, -66, 60, 40, 12, h("5B3A22"), 1, False, 10); rrect(cr, -72, -42, 144, 100, 16, h("A8662F")); rect(cr, -72, 0, 144, 10, h("7A4820")); ellipse(cr, 62, 52, 26, 26, h("D93A2F")); ptext(cr, "!", 62, 66, 38, (1, 1, 1), anchor="m")
        elif kind == 1:
            rrect(cr, -54, -78, 108, 150, 10, h("F3F5F8")); rrect(cr, -54, -78, 108, 150, 10, h("9AA6B5"), 1, False, 4); rect(cr, -54, -78, 108, 38, h("D93A2F")); ptext(cr, "BILL", 0, -49, 28, (1, 1, 1), anchor="m")
            for i in range(2): rect(cr, -36, -22 + i * 22, 72 - 20 * i, 8, h("AEB8C6"))
            ptext(cr, "$", 0, 60, 48, h("D93A2F"), anchor="m")
        else:
            cr.save(); cr.new_path(); cr.arc(0, 0, 104, 0, 7); cr.clip(); kid.draw(cr, -48, 50, .40, t, "calm"); boy.draw(cr, 50, 56, .40, t + 1, "smile"); cr.restore()
        cr.restore()
def s_rem(cr, t, u, k): cam(cr, 1.0 + .07 * k, 540, 900); seat(cr, t, 1180, 2.1, "stressed", "calm", min(1, u / 2.5), look=(.3, -.5) if u < 4 else (0, 0), cy=1830, r=330)
def s_dua(cr, t, u, k):               # hands off the wheel, open palms, du'a
    cam(cr, 1.0 + .07 * k, 540, 1270); car_evening(cr, t); rect(cr, 0, 0, VW, 1500, h("0B1426"), .45); rrect(cr, 300, 1230, 480, 800, 90, h("2E3340"))
    her.draw(cr, 540, 1538, .94, t, "peaceful", arms=dua_arms(1)); draw_palms(cr, her, 540, 1538, .94, t)
def s_breath(cr, t, u, k):
    q = math.sin(min(1, u / 4) * math.pi); cam(cr, 1.03, 540, 1000, dy=-14 * q); seat(cr, t, 1100, 1.75, "calm" if u < 2.6 else "peaceful" if u < 4.0 else "smile", look=(0, 0), cy=1690, r=290)
def s_lift(cr, t, u, k):              # 'and I go up': in the lift, floors rising
    vgrad(cr, 0, 0, VW, VH, h("C9CFD8"), h("9BA5B3")); rect(cr, 0, 1500, VW, 420, h("6B7480"))
    for x in (270, 540, 810): line(cr, [(x, 320), (x, 1500)], h("AEB7C3"), 5)
    glow(cr, 540, 330, 620, (1, 1, 1), .4); rect(cr, 60, 1180, 960, 20, h("7F8996"))
    her.draw(cr, 540, 1040, 1.45, t, "calm", "smile", min(1, u / 1.5), look=(.5, -.6) if u < 2.2 else (0, 0))
    rrect(cr, 880, 760, 130, 200, 22, h("2B303B")); fl = min(8, 1 + int(u * 1.1)); ptext(cr, str(fl), 945, 850, 78, h("FFB347"), anchor="m"); cr.new_path(); yy = 935 - 8 * ((u * 1.5) % 1); cr.move_to(925, yy); cr.line_to(945, yy - 26); cr.line_to(965, yy); cr.close_path(); col(cr, h("FFB347")); cr.fill()
PH = [("اللَّهُمَّ رَحْمَتَكَ أَرْجُو،", "Allahumma rahmataka arju", "O Allah, it is Your mercy that I hope for.", 19.3, 29.95), ("فَلَا تَكِلْنِي إِلَى نَفْسِي", "fala takilni ila nafsi", "Do not leave me to myself", 21.85, 33.85), ("طَرْفَةَ عَيْنٍ،", "tarfata ’ayn", "even for the blink of an eye,", 23.95, 35.3),
      ("وَأَصْلِحْ لِي شَأْنِي كُلَّهُ،", "wa aslih li sha’ni kullah", "and set right all my affairs.", 25.2, 37.05), ("لَا إِلَهَ إِلَّا أَنْتَ", "la ilaha illa ant", "There is no god but You.", 27.4, 40.05)]
def lit(t, k, i):                     # 1 while this phrase is spoken, 0 otherwise; done = already spoken
    s0 = PH[i][k]; e0 = PH[i + 1][k] if i < 4 else (29.9 if k == 3 else 42); return kk(t, s0 - .08, .25) * (1 - kk(t, e0 - .05, .25)), t >= s0 - .08
def bar(im, y, hh, a): ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle((92, y - hh / 2, VW - 92, y + hh / 2), 24, fill=GOLD + (int(46 * a),)); im.alpha_composite(ov)
def mx(c, v): return tuple(int(lerp(n, x, max(0, min(1, v)))) for n, x in zip(NAVY, c)) + (255,)      # fade by mixing with the card colour
def dua(im, a, t):
    """first the Arabic, large, phrase by phrase as it is said; then the meaning, large, with the whole Arabic kept above it"""
    card(im, a, 330, 930); m = kk(t, 29.75, .45)
    if a < .6: return
    if m < .5:
        A = 1 - 2 * m
        for i in range(5):
            q, done = lit(t, 3, i); y = 470 + i * 153; bar(im, y + 25, 147, q * A); d = ImageDraw.Draw(im, "RGBA"); v = A * (1 if q > .5 else .72 if done else .46)
            d.text((VW / 2, y), PH[i][0], font=F(AB, 70), fill=mx(tuple(int(lerp(c, e, q)) for c, e in zip(GOLD, (255, 240, 190))), v), anchor="mm", direction="rtl", language="ar"); d.text((VW / 2, y + 74), PH[i][1], font=F(PM, 36), fill=mx(MINT, v), anchor="mm")
        d = ImageDraw.Draw(im, "RGBA"); mixed(d, (VW / 2, 376), "The du’a for the one in distress:", F(PM, 36), mx(MINT, A))
    else:
        A = 2 * m - 1; d = ImageDraw.Draw(im, "RGBA")
        for j, ln in enumerate((PH[0][0] + " " + PH[1][0], PH[2][0] + " " + PH[3][0], PH[4][0])): d.text((VW / 2, 398 + j * 88), ln, font=F(AB, 52), fill=mx(GOLD, A), anchor="mm", direction="rtl", language="ar")
        d.line((300, 640, VW - 300, 640), fill=mx(GOLD, .5 * A), width=2); y = 712
        for i in range(5):
            q, done = lit(t, 4, i); ls = wrap(d, PH[i][2], F(PB, 46), 700 if i == 0 else 880); hh = 60 * len(ls); bar(im, y + (hh - 60) / 2, hh + 28, q * A); d = ImageDraw.Draw(im, "RGBA"); v = A * (1 if q > .5 else .72 if done else .46)
            for l in ls: d.text((VW / 2, y), l, font=F(PB, 46), fill=mx(WHITE if q > .5 else CREAM, v), anchor="mm"); y += 60
            y += 26
    d = ImageDraw.Draw(im, "RGBA"); d.text((VW / 2, 1226), "Sunan Abi Dawud 5090 · hasan (al-Albani)", font=F(PB, 32), fill=mx(GOLD, .95), anchor="mm")
S = dict(band=("MIND WON’T STOP?", "SAY THIS DU’A"), series="DU’AS FOR HARD MOMENTS · PART 3", total=56.24,
  shots=[(0, s_car), (2.85, s_out), (6.2, s_worry), (12.55, s_rem), (19.4, s_dua), (42.05, s_breath), (47.3, s_lift)],
  caps=[(0, 2.8, "I'm sitting in the car outside our block."), (2.9, 4.7, "I can't go up yet…"), (4.75, 6.2, "my mind won't stop."), (6.5, 7.6, "His job."), (7.65, 8.65, "The bills."), (8.7, 9.8, "The kids."),
        (9.95, 12.6, "Every thought makes the next one louder."), (12.85, 17.5, "Then I remember the du’a the Prophet\u00a0ﷺ"), (17.55, 19.35, "taught for the one in distress:"),
        (42.2, 43.55, "Not to myself."), (43.6, 45.4, "Not even for a blink."), (45.7, 47.2, "I breathe…"), (47.3, 48.4, "and I go up."), (48.55, 51.2, "Save it for the nights your mind won't stop."), (51.4, 53.8, "And send it to someone who needs it.")],
  cards=[dict(t=(19.3, 41.9), fn=dua), dict(t=(49.4, 99), fn=tcard(340, 250, [("For the nights your", PB, 58, WHITE, 425), ("mind won’t stop.", PB, 58, GOLD, 510)]))])
if __name__ == "__main__": build(S, SRC, OUT)
