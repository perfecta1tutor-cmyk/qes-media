import sys; sys.path.insert(0, "/home/claude/qes-media/engine2d")
from shotkit import *
W = sys.argv.pop(1); OUT = W + "/o/gui.mp4"; SRC = W + "/a/gui_mix.wav"; D = float(open(W + "/a/gui_shift.txt").read())
man = Person("man", skin="tan", top="#7FAEE0", cap=True, seed=4)
ARMS = {"L": arm_fold("L"), "R": arm_fold("R")}
def bubble(cr, u, x=770, y=560, s=1.0):
    a = kk(u, -.5, .3); b = 5 * math.sin(u * 2); cr.save(); cr.translate(x, y + b); cr.scale(s, s)
    for r, dx, dy in ((14, -150, 250), (24, -100, 195)): ellipse(cr, dx, dy, r, r, (1, 1, 1), .95 * a)
    rrect(cr, -240, -130, 480, 280, 60, (1, 1, 1), a); rrect(cr, -205, -85, 90, 170, 18, h("111318"), a); rrect(cr, -196, -72, 72, 144, 10, h("9FD6FF"), a)
    ptext(cr, "Job offer", -90, -25, 52, h("14192A"), a); ptext(cr, "Reply by tonight", -90, 35, 34, h("C0392B"), a); ptext(cr, "?", -90, 100, 56, h("14192A"), a); cr.restore()
def s_pray(cr, t, u, k):              # standing in prayer, mind elsewhere
    cam(cr, 1.0 + .06 * k, 540, 1000); prayer_room(cr, t); man.draw(cr, 480, 1230, 1.6, t, "worried", look=(.6, -.5) if u > .6 else (0, .5), arms=ARMS); bubble(cr, u + 1, 800, 590)
def s_offer(cr, t, u, k):             # what is on his mind: earlier today, at his desk
    vgrad(cr, 0, 0, VW, VH, h("8FA6BD"), h("5E738C")); rect(cr, 0, 1150, VW, 800, h("8A5A35"))
    rrect(cr, 60, 1230, 150, 170, 26, h("F4EBD9")); ellipse(cr, 224, 1310, 34, 44, h("F4EBD9"), 1, False, 14)
    cam(cr, 1.0 + .07 * k, 540, 900); cr.save(); big_phone(cr, 540, 920, 700, 1140, .03)
    rrect(cr, -310, -520, 620, 96, 28, h("2F6FE0")); ptext(cr, "Job offer", -275, -456, 46, (1, 1, 1))
    for i, w_ in enumerate((520, 560, 430)): rrect(cr, -300, -370 + i * 56, w_, 24, 12, h("C5CEDA"))
    rrect(cr, -300, -170, 600, 130, 26, h("FDE8E6")); ptext(cr, "Reply by tonight", 0, -88, 52, h("C0392B"), anchor="m")
    for i, (lab, cc) in enumerate((("Accept", "3F9A86"), ("Decline", "8A94A3"))):
        rrect(cr, -300 + i * 310, 60, 290, 120, 30, h(cc)); ptext(cr, lab, -155 + i * 310, 136, 44, (1, 1, 1), anchor="m")
    cr.restore(); rrect(cr, 240, 1300, 400, 70, 35, h("0B1426"), .92); ptext(cr, "EARLIER TODAY", 440, 1348, 38, h("E8C26A"), anchor="m"); hand_fist(cr, 760 + 190 * math.sin(u * 2.4) * .3, 1290, 1.2, man.skin, man.top)
def s_hear(cr, t, u, k):              # close-up: he hears his own words
    cam(cr, 1.0 + .1 * k, 540, 900); prayer_room(cr, t); man.draw(cr, 540, 1260, 2.3, t, "worried", "surprised", min(.6, u / 1.6), look=(0, .6), arms=ARMS)
def s_path(cr, t, u, k):              # a straight road under ordinary daylight
    cam(cr, 1.0 + .12 * k, 540, 1150); vgrad(cr, 0, 0, VW, VH, h("8CC0E4"), h("FFF0CB")); hills(cr, 1080, 60, "8FA38C", 5); hills(cr, 1170, 26, "7DA06E", 2); rect(cr, -200, 1200, 1500, 900, h("7DB064"))
    cr.new_path(); cr.move_to(528, 1196); cr.line_to(552, 1196); cr.line_to(900, 2000); cr.line_to(180, 2000); cr.close_path(); col(cr, h("E6CF9C")); cr.fill()
    for i in range(9):
        z = ((i + t * .55) % 9) / 9; y = 1200 + 760 * z ** 2; r = 10 + 60 * z ** 2
        for sx in (-1, 1): x = 540 + sx * (40 + 470 * z ** 2); rect(cr, x - r * .12, y - r, r * .24, r, h("7A5234")); ellipse(cr, x, y - r * 1.5, r * .8, r, h("4E9A5A"))
def s_day(cr, t, u, k):               # one day passing: Fajr to Isha
    C = ["3D4A78", "8CC0E4", "F2C98A", "E0794F", "1B2447"]; B = ["E7A77A", "E9F4FA", "FFEFC8", "F6B26B", "3B3D6B"]; p = min(3.999, 4.3 * k); i = int(p); f = inout(p - i)
    mixc = lambda L: tuple(lerp(a, b, f) for a, b in zip(h(L[i]), h(L[i + 1]))); vgrad(cr, 0, 0, VW, VH, mixc(C), mixc(B))
    an = math.pi * (1.02 - min(1, k * 1.25) * 1.08); sx, sy = 540 + 460 * -math.cos(math.pi - an), 1240 - 310 * math.sin(an)
    if k < .74: glow(cr, sx, sy, 300, h("FFE08A"), .6); ellipse(cr, sx, sy, 64, 64, h("FFF3CF"))
    if k > .75:
        q = kk(k, .75, .15); ellipse(cr, 800, 960, 56, 56, h("F4EBD9"), q)
        for j in range(18): ellipse(cr, (j * 197) % 1060 + 10, 900 + (j * 83) % 300, 3, 3, (1, 1, 1), q)
    c = h("262B45"); rect(cr, 0, 1380, VW, 600, c); rect(cr, 330, 1240, 420, 150, c); cr.new_path(); cr.arc(540, 1250, 130, math.pi, 0); cr.close_path(); col(cr, c); cr.fill()
    for x in (270, 780): rect(cr, x, 1040, 44, 350, c); cr.new_path(); cr.move_to(x - 10, 1040); cr.line_to(x + 22, 960); cr.line_to(x + 54, 1040); cr.close_path(); col(cr, c); cr.fill()
    for x in (400, 500, 600): rrect(cr, x, 1290, 70, 100, 34, h("FFD98A"), .9)
def s_wide(cr, t, u, k):              # wider, quieter: he stands in the room
    cam(cr, 1.02 + .07 * k, 540, 1200); cr.save(); cr.translate(0, 0); prayer_room(cr, t); cr.restore(); man.draw(cr, 300, 1240, 1.15, t, "calm" if u < 2 else "peaceful", look=(0, .7), arms=ARMS)
def s_ask(cr, t, u, k):               # next rak'ah, really asking
    cam(cr, 1.0 + .08 * k, 540, 850); prayer_room(cr, t); rect(cr, 0, 0, VW, VH, h("F2A35E"), .1); man.draw(cr, 540, 1150, 2.0, t, "peaceful", arms=ARMS)
def s_after(cr, t, u, k):             # AFTER the prayer: sitting with the phone, calm now
    cam(cr, 1.05 - .05 * k, 540, 1150); prayer_room(cr, t); rect(cr, 0, 0, VW, VH, h("F2A35E"), .12)
    q = inout((u - 1.2) / .8); man.draw(cr, 540, 1200, 1.6, t, "calm", "smile", inout((u - .5) / 1.2), look=(0, .8) if u < 2.4 else (0, 0), arms={"R": arm_hold_front("R", 60), "L": [(-25, 160), (-30, 330)]}); phone(cr, 540 + 1.6 * 62, 1200 + 1.6 * 245, 1.7, .08, 1 - .8 * q)

def c(a, b, x): return (a + D, b + D, x)
def verse(im, a, t):
    card(im, a, 340, 560); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
    d.text((VW / 2, 465), "ٱهۡدِنَا ٱلصِّرَٰطَ ٱلۡمُسۡتَقِيمَ", font=F(AQ, 88), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar")
    d.text((VW / 2, 620), "Guide us along the straight path.", font=F(LORAI, 52), fill=CREAM + (al,), anchor="mm")
    d.text((VW / 2, 720), "Surah Al-Fatiha 1:6", font=F(PB, 38), fill=MINT + (al,), anchor="mm"); d.text((VW / 2, 800), "Meaning, in our own words", font=F(PM, 32), fill=MINT + (al,), anchor="mm")
def count(im, a, t):                  # the total never counts up: 17 from the first frame, prayers light one by one
    card(im, a, 340, 500); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a); u = t - (12.5 + D)
    d.text((VW / 2, 438), "17", font=F(PB, 140), fill=GOLD + (al,), anchor="mm"); d.text((VW / 2, 540), "obligatory rak‘ahs on an ordinary day", font=F(PB, 42), fill=CREAM + (al,), anchor="mm")
    for i, (nm, n) in enumerate((("Fajr", 2), ("Dhuhr", 4), ("Asr", 4), ("Maghrib", 3), ("Isha", 4))):
        x = 164 + i * 188; on = kk(u, .3 + i * .55, .3); f_ = tuple(int(lerp(p, q, on)) for p, q in zip((110, 120, 145), GOLD))
        d.text((x, 640), str(n), font=F(PB, 64), fill=f_ + (al,), anchor="mm"); d.text((x, 705), nm, font=F(PM, 32), fill=MINT + (al,), anchor="mm")
        if i < 4: d.text((x + 94, 640), "+", font=F(PM, 40), fill=CREAM + (int(.6 * al),), anchor="mm")
    d.text((VW / 2, 785), "For someone at home. When travelling, some are shortened.", font=F(PM, 28), fill=CREAM + (int(.85 * al),), anchor="mm")
def hadith(im, a, t):
    card(im, a, 340, 520); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a); mixed(d, (VW / 2, 415), "The Prophet\u00a0ﷺ told us that Allah says:", F(PM, 38), MINT + (al,)); y = 510
    for l in wrap(d, "“This is for My servant, and My servant will receive what he asks for.”", F(LORAI, 52), 860): d.text((VW / 2, y), l, font=F(LORAI, 52), fill=CREAM + (al,), anchor="mm"); y += 72
    d.text((VW / 2, 750), "Sahih Muslim 395", font=F(PB, 36), fill=GOLD + (al,), anchor="mm"); d.text((VW / 2, 805), "(said of Al-Fatiha, verses 6–7)", font=F(PM, 30), fill=MINT + (al,), anchor="mm")
T = 40.0 + D
S = dict(band=("DECIDING SOMETHING BIG?", "YOU ASK FOR THIS 17× A DAY"), total=round(T * 25) / 25,
  shots=[(0, s_pray), (2.55, s_offer), (5.2, s_hear), (7.9, s_path), (12.2 + D, s_day), (18.6 + D, s_wide), (27.15 + D, s_ask), (31.15 + D, s_after)],
  caps=[(0, 1.68, "I'm standing in prayer…"), (1.7, 3.7, "but my mind is on the job offer."), (3.75, 5.2, "I have to reply tonight."), (5.4, 7.85, "Then I hear the words I say every single time:"),
        c(12.5, 14.95, "17 times a day, in every rak'ah…"), c(15.2, 17.4, "I've been asking Allah for directions."), c(17.45, 18.6, "And I never noticed."),
        c(27.5, 29.65, "So in the next rak'ah, I slow down…"), c(29.9, 31.1, "and I really ask."), c(31.5, 33.2, "Deciding something big?"), c(33.3, 35.4, "Slow down at verse 6 tonight."), c(35.6, 37.9, "And send this to someone who needs it.")],
  cards=[dict(t=(7.8, 12.0 + D), fn=verse), dict(t=(12.4 + D, 18.5 + D), fn=count), dict(t=(18.75 + D, 27.0 + D), fn=hadith),
         dict(t=(33.3 + D, 99), fn=tcard(340, 260, [("Slow down at verse 6", PB, 62, WHITE, 425), ("in your next salah.", PB, 58, GOLD, 515)]))])
if __name__ == "__main__": build(S, SRC, OUT)
