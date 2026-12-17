import sys; sys.path.insert(0, "/home/claude/qes-media/engine2d")
from shotkit import *
OUT = sys.argv.pop(1); SRC = OUT.replace('/o/fri.mp4', '/a/fri_mix.wav')
ENV = envelope(SRC)
def talk(t): i = int(t * FPS); return float(ENV[i]) if i < len(ENV) else 0
dad = Person("man", skin="tan", top="#E8E3D8", cap=True, seed=12)
girl = Person("woman", skin="tan", top="#E58FA3", hijab="#FBE3E6", seed=13, age="child")
gran = Person("woman", skin="tan", top="#7A6A9C", hijab="#EDE3F2", seed=5, glasses=True)

def table(cr): rect(cr, 0, 1470, VW, 450, h("9A6A41")); rect(cr, 0, 1455, VW, 34, h("B27E50"))
def s_put_down(cr, t, u, k):          # dad puts the phone away, girl notices
    cam(cr, 1.02 + .05 * k); home_window(cr, t); glow(cr, 540, 600, 700, h("FFC97A"), .25)
    q = inout(u / 1.5)
    dad.draw(cr, 720, 1120, 1.35, t, "calm", "smile", q, look=(-.2, .8) if u < 1.6 else (-.8, .3),
             arms={"L": [(-30, 160), (lerp(40, -30, q), lerp(120, 255, q))]})
    girl.draw(cr, 270, 1290, 1.15, t, "surprised" if u > .8 else "calm", look=(.8, -.1))
    table(cr)
    px, py = lerp(590, 520, q), lerp(1290, 1500, q)
    cr.save(); cr.translate(px, py); cr.scale(1, lerp(1, .45, q)); cr.rotate(lerp(0, .5, q)); rrect(cr, -60, -110, 120, 220, 22, h("111318")); rrect(cr, -50, -96, 100, 192, 14, h("9FD6FF"), 1 - q); cr.restore()
    ellipse(cr, px + 58, py - 10, 36, 40, INK); ellipse(cr, px + 58, py - 10, 31, 35, dad.skin)
def s_girl_ask(cr, t, u, k):          # close-up: she asks
    cam(cr, 1.0 + .06 * k, 540, 1000); home_window(cr, t)
    girl.draw(cr, 540, 1230, 2.5, t, "surprised", "calm", min(1, u / 1.5), talk=talk(t) * .9, look=(.5, -.5), tilt=.05)
def s_dad_tells(cr, t, u, k):         # over to dad, looking down at her
    cam(cr, 1.0 + .05 * k, 600, 1000); home_window(cr, t); glow(cr, 300, 500, 700, h("FFC97A"), .3)
    dad.draw(cr, 660, 1290, 1.75, t, "smile", talk=talk(t) * .9, look=(-.9, .6), tilt=-.05)
    girl.draw(cr, 190, 1500, 1.15, t, "calm", look=(.9, -.8), tilt=.08)
def sky(cr, k):                       # k 0 Asr -> 1 Maghrib
    vgrad(cr, 0, 0, VW, VH, tuple(lerp(a, b, k) for a, b in zip(h("BFE0F5"), h("6B4F86"))), tuple(lerp(a, b, k) for a, b in zip(h("FFF0C8"), h("F39A5B"))))
def s_sun(cr, t, u, k):               # last hour after Asr
    sky(cr, .25 + .55 * k); sx, sy = lerp(330, 800, k), lerp(860, 1180, inout(k))
    glow(cr, sx, sy, 520, h("FFD27A"), .7); ellipse(cr, sx, sy, 92, 92, h("FFE9A8"))
    hills(cr, 1330, 22, "7E6A72", 1); town(cr, 300, 1400, .75, "8D6C70", k > .6); town(cr, 820, 1410, .7, "846468", k > .6); hills(cr, 1420, 20, "4C4058", 3)
def s_quiet(cr, t, u, k):             # she goes quiet, then raises her hands
    cam(cr, 1.0 + .05 * k, 540, 1150); home_window(cr, t); rect(cr, 0, 0, VW, VH, h("F2A35E"), .14)
    q = inout((u - 1.45) / .9)
    girl.draw(cr, 540, 1070, 1.9, t, "calm" if u < 1.9 else "peaceful", look=(0, .8), arms=dua_arms(q, True)); draw_palms(cr, girl, 540, 1070, 1.9, t, q)
def s_grandma(cr, t, u, k):           # what she asks for
    home_window(cr, t); rect(cr, 0, 0, VW, VH, h("F2A35E"), .16)
    girl.draw(cr, 330, 1190, 1.35, t, "peaceful", arms=dua_arms(1, True)); draw_palms(cr, girl, 330, 1190, 1.35, t)
    a = kk(u, .0, .4); b = 6 * math.sin(t * 1.3)
    for r, x, y in ((16, 480, 930), (28, 535, 875)): ellipse(cr, x, y + b, r, r, (1, 1, 1), .95 * a)
    cr.save(); cr.new_path(); cr.save(); cr.translate(720, 660 + b); cr.scale(300, 265); cr.arc(0, 0, 1, 0, 7); cr.restore(); col(cr, h("FFF8EC"), a); cr.fill_preserve(); cr.clip()
    gran.draw(cr, 720, 800 + b, .95, t, "smile", look=(-.3, .3)); cr.restore()
def s_together(cr, t, u, k):          # both asking, sky turning
    cam(cr, 1.08 - .08 * k, 540, 1000); home_window(cr, t); rect(cr, 0, 0, VW, VH, h("E8824A"), .12 + .2 * k)
    q = inout(u / .8)
    dad.draw(cr, 720, 1050, 1.4, t, "calm" if u < .7 else "peaceful", look=(0, -.4), arms=dua_arms(q)); draw_palms(cr, dad, 720, 1050, 1.4, t, q)
    girl.draw(cr, 270, 1190, 1.2, t, "peaceful", arms=dua_arms(1, True)); draw_palms(cr, girl, 270, 1190, 1.2, t)
def s_phone(cr, t, u, k):             # phone face down, buzzing, nobody picks it up
    cam(cr, 1.0 + .08 * k, 540, 1150); home_window(cr, t); rect(cr, 0, 0, VW, VH, h("D9653B"), .3)
    rect(cr, 0, 1050, VW, 900, h("9A6A41")); rect(cr, 0, 1035, VW, 34, h("B27E50"))
    bz = 5 * math.sin(t * 70) if (u % 1.6) < .45 else 0
    glow(cr, 540, 1270, 330, h("9FD6FF"), .55 if bz else .2)
    cr.save(); cr.translate(540 + bz, 1270); cr.scale(1, .55); cr.rotate(.35); rrect(cr, -130, -240, 260, 480, 44, h("15181F")); rrect(cr, -108, -216, 70, 130, 24, h("2A2F3A")); ellipse(cr, -73, -175, 20, 20, h("0B0D12")); ellipse(cr, -73, -125, 20, 20, h("0B0D12")); cr.restore()
def s_end(cr, t, u, k):
    cam(cr, 1.0 + .04 * k, 540, 1100); home_window(cr, t); rect(cr, 0, 0, VW, VH, h("D9653B"), .28)
    dad.draw(cr, 720, 1180, 1.3, t, "smile", look=(-.7, .3)); girl.draw(cr, 290, 1310, 1.15, t, "smile", look=(.7, -.4))

S = dict(band=("THERE’S AN HOUR EVERY FRIDAY", "YOU SHOULDN’T WASTE"), total=41.0,
  shots=[(0, s_put_down), (2.68, s_girl_ask), (5.35, s_dad_tells), (12.72, s_sun), (19.0, s_quiet), (22.6, s_grandma), (25.75, s_together), (31.95, s_phone), (35.4, s_end)],
  caps=[(0, 2.6, "Friday, after Asr."), (2.68, 5.3, "My daughter asks why I'm not on my phone."), (5.4, 8.55, "I tell her: the Prophet ﷺ said"),
        (8.6, 12.65, "Friday has an hour when a Muslim asks Allah for something, and He gives it to him."), (14.1, 18.9, "And he said: look for it in the last hour, after Asr."),
        (19.1, 20.4, "She goes quiet."), (20.45, 22.5, "Then she raises her little hands…"), (22.65, 25.7, "and asks Allah to make Grandma better."),
        (25.8, 28.35, "Scholars differ on exactly which hour it is."), (28.4, 31.9, "So we keep asking, together, until Maghrib."),
        (32.0, 33.8, "Friday's last hour."), (33.85, 35.4, "Don't waste it on your phone."), (35.45, 38.6, "Send this to someone before Maghrib.")],
  cards=[dict(t=(14.2, 18.5), fn=tcard(340, 250, [("The last hour after ‘Asr", PB, 56, GOLD, 430), ("Sunan Abi Dawud 1048 · sahih (al-Albani)", PM, 34, MINT, 520)])),
         dict(t=(35.9, 99), fn=tcard(340, 250, [("Asr to Maghrib", PB, 62, WHITE, 425), ("Don’t waste it.", PB, 56, GOLD, 515)]))])
if __name__ == "__main__": build(S, SRC, OUT)
