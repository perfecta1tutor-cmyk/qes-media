import sys; sys.path.insert(0, "/home/claude/qes-media/engine2d")
from shotkit import *
W = sys.argv.pop(1); OUT = W + "/o/sat.mp4"; SRC = W + "/a/sat_mix2.wav"
D = -0.6; ENV = envelope(SRC)     # everything after the re-voiced line sits 0.6 s earlier than in v1
def talk(t): i = int(t * FPS); return float(ENV[i]) if i < len(ENV) else 0
guy = Person("man", skin="light", top="#3F5E78", hair="#3A2A20", seed=14)
m1 = Person("man", skin="tan", top="#8A6FB0", beard=False, seed=3); m2 = Person("man", skin="medium", top="#C9824A", seed=7, hair="#1E1712"); m3 = Person("man", skin="light", top="#5E9C7A", beard=False, seed=9, hair="#6A4A2C")
REPLY = "You will regret this. Everyone will know what you really are"

def s_laugh(cr, t, u, k):
    cam(cr, 1.02 + .07 * k, 540, 1150); office_pantry(cr, t, alert=False)
    for p, x, y, s, o in ((m1, 190, 900, 1.0, 0), (m2, 540, 850, 1.0, .5), (m3, 890, 900, 1.0, 1.1)):
        j = 10 * abs(math.sin(t * 7 + o * 3)); p.draw(cr, x, y - j, s, t, "smile", talk=.55 + .45 * math.sin(t * 13 + o), look=(.5 if x < 500 else -.5 if x > 600 else 0, .8), tilt=.05 * math.sin(t * 6 + o))
    guy.draw(cr, 540, 1330, 1.55, t, "sad", "angry", min(1, u / 2), look=(0, .5))
def chat(cr, txt, cursor=True, gone=False):
    rrect(cr, -330, -560, 660, 100, 30, h("DDE4EC")); ellipse(cr, -270, -510, 34, 34, h("8A6FB0")); ptext(cr, "Work group", -215, -495, 38, h("1B2230"))
    for i, (tx, w) in enumerate((("hahaha did you see his face", 560), ("so embarrassing", 360))):
        rrect(cr, -320, -420 + i * 110, w, 84, 30, h("FFFFFF")); ptext(cr, tx, -290, -366 + i * 110, 32, h("39414F"), bold=False)
    rrect(cr, -320, 60, 640, 300, 34, h("FFFFFF")); rrect(cr, -320, 60, 640, 300, 34, h("B7C2D0"), 1, False, 4)
    ws, ln, y = txt.split(" "), "", 120
    for w_ in ws:
        if len(ln + w_) > 25: ptext(cr, ln, -290, y, 38, h("A3302A")); y += 56; ln = ""
        ln += w_ + " "
    x = ptext(cr, ln, -290, y, 38, h("A3302A"))
    if cursor: rect(cr, -286 + x, y - 34, 5, 42, h("2F6FE0"))
    if gone: ptext(cr, "Type a message", -270, 120, 34, h("9AA6B5"), bold=False)
def s_type(cr, t, u, k):
    bus_evening(cr, t); cr.save(); big_phone(cr, 540, 920, 720, 1180, -.02)
    n = int(len(REPLY) * min(1, .1 + u / 3.1)); chat(cr, REPLY[:n]); cr.restore()
    b = 14 * abs(math.sin(t * 11)); hand_fist(cr, 800 + 60 * math.sin(t * 3), 1440 + b, 1.25, guy.skin, guy.top)
def s_remember(cr, t, u, k):
    cam(cr, 1.0 + .08 * k, 540, 1050); bus_evening(cr, t)
    q = inout(u / 2.2); guy.draw(cr, 540, 1180, 1.8, t, "angry", "worried", q, look=(-.5 * q, lerp(.8, -.7, q)), arms={"R": arm_hold_front("R", int(90 * q)), "L": arm_hold_front("L", int(90 * q))})
    phone(cr, 540, 1180 + 1.8 * (190 + 70 * q), 1.8, 0, 1 - .7 * q)
def desert(cr, a="F6C98C", b="FBE9C4", sun=None):
    vgrad(cr, 0, 0, VW, VH, h(a), h(b))
    if sun: glow(cr, sun[0], sun[1], 480, h("FFE3A0"), .8); ellipse(cr, sun[0], sun[1], 70, 70, h("FFF3CF"))
def s_road(cr, t, u, k):              # the road to Ta'if
    cam(cr, 1.0 + .16 * k, 560, 980); desert(cr, sun=(820, 560)); hills(cr, 930, 70, "C79A6B", 2); hills(cr, 1010, 34, "B5875A", 4)
    town(cr, 540, 1075, .8); hills(cr, 1070, 10, "D9B27C", 1); road(cr, 1068, 540)
def s_gate(cr, t, u, k):              # turned away: the gate closes
    desert(cr, "E9B680", "F3D9AE"); rect(cr, 0, 620, VW, 900, h("B98A5C"))
    for i in range(9): rect(cr, -20 + i * 130, 560, 80, 64, h("B98A5C"))
    for r in range(11):
        for c in range(9): rect(cr, -60 + c * 140 + (r % 2) * 70, 640 + r * 80, 132, 72, shade(h("C59767"), .95 + .05 * ((r * 3 + c) % 3)), .8)
    cr.new_path(); cr.arc(540, 1010, 250, math.pi, 0); cr.line_to(790, 1500); cr.line_to(290, 1500); cr.close_path(); col(cr, h("5A3D28")); cr.fill()
    q = inout((u - .5) / 2.0); cr.save(); cr.new_path(); cr.arc(540, 1010, 226, math.pi, 0); cr.line_to(766, 1500); cr.line_to(314, 1500); cr.close_path(); cr.clip()
    vgrad(cr, 300, 780, 480, 720, h("FBE3B0"), h("D9B27C")); town(cr, 540, 1380, .5, "A97C50")
    w = 226 * q
    for x0 in (314, 766 - w):
        rect(cr, x0, 780, w, 720, h("7B4E2E"))
        for i in range(5): rect(cr, x0 + i * 46, 780, 5, 720, h("4E2F1A"))
        for yy in (920, 1150, 1380): rect(cr, x0, yy, w, 22, h("2F2A28"))
    cr.restore(); rect(cr, 0, 1500, VW, 420, h("D9B27C"))
def s_grief(cr, t, u, k):             # he walked away in deep grief: an empty road at dusk
    cam(cr, 1.14 - .12 * k, 540, 1000, dx=-30 * k); vgrad(cr, 0, 0, VW, VH, h("4B4A6B"), h("C98F78"))
    for i in range(6): ellipse(cr, (i * 260 + t * 14) % 1500 - 200, 480 + 70 * (i % 3), 210, 46, h("6B6685"), .6)
    hills(cr, 960, 80, "6A5563", 5); hills(cr, 1080, 40, "57454F", 2); town(cr, 250, 1105, .3, "6E5860", 1); hills(cr, 1110, 12, "8C6F62", 3); road(cr, 1112, 640, 460, "A98874")
def s_mount(cr, t, u, k):             # the two mountains, seen from below
    sh = 3.5 * math.sin(t * 38) * inout((u - 1.6) / 1.2); cam(cr, 1.0 + .22 * k, 540, 1150, dx=sh); vgrad(cr, 0, 0, VW, VH, h("7E86A8"), h("E9C9A0"))
    for x0, pk, x1, c1, c2 in ((-260, 190, 600, "6B5346", "826757"), (480, 900, 1380, "5B463C", "735A4C")):
        cr.new_path(); cr.move_to(x0, 1500); cr.line_to(pk - 120, 720); cr.line_to(pk, 500); cr.line_to(pk + 110, 760); cr.line_to(x1, 1500); cr.close_path(); col(cr, h(c2)); cr.fill()
        cr.new_path(); cr.move_to(pk, 500); cr.line_to(pk + 110, 760); cr.line_to(x1, 1500); cr.line_to(pk + 40, 1500); cr.line_to(pk - 40, 900); cr.close_path(); col(cr, h(c1)); cr.fill()
    hills(cr, 1440, 16, "8A7358", 1); town(cr, 540, 1480, .42, "B98A5C", 1); rect(cr, 0, 1478, VW, 600, h("7A6650"))
def valley(cr, t, k):
    vgrad(cr, 0, 0, VW, VH, h("9CCBE8"), h("FFE7B5")); sy = lerp(1050, 820, k); glow(cr, 540, sy, 560, h("FFE08A"), .7); ellipse(cr, 540, sy, 80, 80, h("FFF6D8"))
    hills(cr, 1030, 90, "8FA38C", 5); hills(cr, 1130, 50, "7DA06E", 2)
def s_quote(cr, t, u, k): cam(cr, 1.0 + .07 * k, 540, 1000); valley(cr, t, k); hills(cr, 1290, 24, "6C9A58", 1); road(cr, 1290, 540, 420, "D9C08A")
def s_hope(cr, t, u, k):              # generations later: homes, trees, a masjid
    cam(cr, 1.12 - .08 * k, 540, 1150); valley(cr, t, 1); hills(cr, 1250, 20, "6C9A58", 1)
    for x, s in ((170, .8), (330, 1), (800, 1), (950, .85)): rect(cr, x - 60 * s, 1300 - 110 * s, 120 * s, 110 * s, h("F0E2C6")); cr.new_path(); cr.move_to(x - 76 * s, 1300 - 110 * s); cr.line_to(x, 1300 - 180 * s); cr.line_to(x + 76 * s, 1300 - 110 * s); cr.close_path(); col(cr, h("C8643C")); cr.fill(); rect(cr, x - 16 * s, 1300 - 60 * s, 32 * s, 60 * s, h("8A5A35"))
    rect(cr, 450, 1170, 190, 130, h("FFFFFF")); cr.new_path(); cr.arc(545, 1172, 72, math.pi, 0); cr.close_path(); col(cr, h("3F9A86")); cr.fill(); rect(cr, 660, 1040, 34, 260, h("FFFFFF")); cr.new_path(); cr.move_to(652, 1040); cr.line_to(677, 980); cr.line_to(702, 1040); cr.close_path(); col(cr, h("3F9A86")); cr.fill()
    rect(cr, -100, 1296, VW + 200, 700, h("7DB064"))
    for i in range(7): x = 60 + i * 165; rect(cr, x - 7, 1330 + 22 * (i % 2), 14, 50, h("7A5234")); ellipse(cr, x, 1315 + 22 * (i % 2), 42, 46, h("4E9A5A"))
def s_delete(cr, t, u, k):            # he deletes it, on screen
    bus_evening(cr, t); cr.save(); big_phone(cr, 540, 920, 720, 1180, -.02); n = int(len(REPLY) * (1 - min(1, max(0, (u - .35) / 1.35))))
    chat(cr, REPLY[:n], n > 0, n == 0); rrect(cr, 190, 385, 130, 90, 24, h("C8D2DE")); ptext(cr, "DEL", 255, 444, 36, h("39414F"), anchor="m"); cr.restore()
    hand_fist(cr, 800, 1462 + (10 if (u * 6) % 1 < .5 and n else 0), 1.25, guy.skin, guy.top)
def s_smile(cr, t, u, k):
    cam(cr, 1.08 - .06 * k, 540, 1050); bus_evening(cr, t); guy.draw(cr, 540, 1200, 1.7, t, "calm", "smile", min(1, u / 1.2), look=(.3, -.2))

def c(a, b, x): return (a + D, b + D, x)
def c2(a, b, x): return (a + D + .55, b + D + .55, x)   # after the second re-voiced line
def quote(im, a, t):
    card(im, a, 340, 440); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a); y = 420
    for l in wrap(d, "“No, I hope that Allah will let them beget children who will worship Allah alone, and will worship none besides Him.”", F(LORAI, 48), 860): d.text((VW / 2, y), l, font=F(LORAI, 48), fill=CREAM + (al,), anchor="mm"); y += 66
    d.text((VW / 2, 720), "Sahih al-Bukhari 3231 · Sahih Muslim 1795", font=F(PB, 34), fill=GOLD + (al,), anchor="mm")
S = dict(band=("WANT REVENGE?", "READ THIS FIRST"), total=51.16,
  shots=[(0, s_laugh), (2.7, s_type), (6.3, s_remember), (11.05, s_road), (17.5, s_gate), (22.65, s_grief), (25.1, s_mount), (31.2, s_quote), (36.95, s_hope), (41.5, s_delete), (43.65, s_smile)],
  caps=[(0, 2.65, "They laughed at me in front of everyone."), (2.75, 4.6, "I'm typing the perfect reply…"), (4.65, 6.25, "the one that will destroy him."),
        (6.4, 10.95, "Then I remember a question someone once asked the Prophet ﷺ"), c(11.95, 17.7, "Aishah (radiyallahu anha) asked him if he had ever faced a day harder than Uhud."),
        c(17.8, 23.2, "He said yes: the day he asked a leader of Ta’if for support, and was turned away."), c(23.3, 25.5, "He walked away in deep grief."),
        c(25.6, 28.6, "Then the angel of the mountains came, and said:"), c(28.65, 31.7, "if you wish, I will bring the two mountains down on them."),
        (36.98, 39.2, "He was offered the chance to have them crushed…"), (39.25, 41.2, "but he chose hope."), c2(41.55, 43.3, "I delete my reply."), c2(43.45, 45.2, "Someone hurt you today?"), c2(45.3, 46.25, "Choose hope."), c2(46.3, 48.8, "And send this to someone who needs it.")],
  cards=[dict(t=(31.3, 36.7), fn=quote),
         dict(t=(45.55, 99), fn=tcard(340, 330, [("Someone hurt you?", PB, 60, WHITE, 420), ("Choose hope.", PB, 60, GOLD, 510), ("Hope doesn’t mean accepting abuse.", PM, 36, MINT, 610)]))])
if __name__ == "__main__": build(S, SRC, OUT)
