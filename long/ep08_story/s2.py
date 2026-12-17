from s1 import *
def seg(v, a, b): return " ".join(V[v].split(" ")[a:b])
# ---- chapter 2 ----
def parched(cr, t, u, k): cam(cr, 1.0 + .07 * k, 960, 800); sky(cr, "E7A86F", "F8DCA6"); sun(cr, 1450, 220, 74, .9); hills(cr, 600, 40, "D0965C", 2); ground(cr, 640, "C98F58", "A06A3E"); [ [line(cr, [(x, y), (x + 60, y + 34), (x + 150, y + 20)], h("7E5030"), 7), line(cr, [(x + 60, y + 34), (x + 40, y + 88)], h("7E5030"), 6)] for j, y in enumerate((720, 830, 950)) for x in range(-40 + j * 90, 1950, 250)]
def pot(cr, x, y, s, fill=0, tip=0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(tip); ellipse(cr, 0, 4, 90, 14, (0, 0, 0), .15); cr.new_path(); cr.move_to(-46, -170); cr.curve_to(-120, -120, -110, -10, -50, 0); cr.line_to(50, 0); cr.curve_to(110, -10, 120, -120, 46, -170); cr.close_path(); col(cr, h("B5683F")); cr.fill_preserve(); outline(cr, lw=5, a=.6); rect(cr, -56, -190, 112, 24, h("9A5432")); ellipse(cr, 0, -190, 56, 14, h("5A2F1C")); 
    if fill: ellipse(cr, 0, -189, 48, 10, h("7FC4E0"))
    line(cr, [(-84, -96), (84, -96)], h("E3B27E"), 8); cr.restore()
def empty(cr, t, u, k): parched(cr, t, u, k); pot(cr, 620, 960, 1.5, 0, -.05); pot(cr, 900, 1000, 1.8); pot(cr, 1290, 990, 1.5, 0, 1.35)
def rock_c(cr, t, u, k):
    c = kk(t, 172.5, 1.4) if t < 180 else kk(t, 195.2, 1.0); sh = 4 * math.sin(t * 46) * (1 if .05 < c < .95 else 0); cam(cr, 1.0 + .10 * k, 960, 760, dx=sh); sky(cr, "E7A86F", "F8DCA6"); hills(cr, 700, 36, "CF965E", 2); ground(cr, 800, "C08552", "9A6339"); rock(cr, 960, 930, 1.6, c)
SPR = [(-5.5 + i) for i in range(12)]
def springs(cr, t, u, k, tents=0, n0=0, dur=1.3):
    cam(cr, 1.05 - .05 * k, 960, 560); sky(cr, "E9B27A", "F9E3B6"); hills(cr, 430, 30, "D2A066", 2); ground(cr, 470, "CE9C66", "B07C4A")
    for i, m in enumerate(SPR):
        q = kk(u, n0 + i * dur / 12, .7); ex = 960 + m * 168; x0 = 960 + m * 26
        if q > 0:
            cr.save(); cr.rectangle(-500, 0, 3000, lerp(470, 1160, q)); cr.clip()
            for lw, c in ((46 - 2 * abs(m), "4E9FC4"), (24, "8FD0E6")):
                cr.new_path(); cr.move_to(x0, 470); cr.curve_to(x0 + m * 10, 560, ex, 600, ex, 1140); col(cr, h(c)); cr.set_line_width(lw); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            cr.restore()
            for j in range(3): yy = 620 + ((t * 170 + j * 160 + i * 47) % 440); ellipse(cr, lerp(x0, ex, min(1, (yy - 470) / 420)), yy, 9, 5, (1, 1, 1), .75 if yy < 470 + 650 * q else 0)
    rock(cr, 960, 520, .95, 1)
    if tents:
        for i, m in enumerate(SPR): q = kk(u, .1 * i, .35); x = 960 + m * 168 + 84; (tent(cr, x, 800 + 46 * (i % 2), .40 * q, i) if q > .02 and m < 5.4 else None)
        q = kk(u, 1.1, .35); (tent(cr, 960 - 5.5 * 168 - 84 + 20, 800, .40 * q, 11) if q > .02 else None)
def tent(cr, x, y, s, i=0):           # low woven goat-hair tent on poles
    c = ["3E332C", "4A3A30", "352C29", "54433A"][i % 4]; cr.save(); cr.translate(x, y); cr.scale(s, s); rect(cr, -150, -78, 300, 78, shade(h(c), .62))
    poly(cr, [(-190, 0), (-150, -84), (-74, -142), (0, -112), (78, -146), (150, -84), (190, 0), (150, -8), (96, -70), (-96, -70), (-150, -8)], c, ol=4); [line(cr, [(-146 + j * 8, -76 - j * 13), (146 - j * 8, -78 - j * 13)], h("C2A679" if j % 2 else "8E3F31"), 5, .85) for j in range(2)]
    for q in (-74, 78): line(cr, [(q, -150), (q, 0)], h("8A6A48"), 7)
    for q in (-1, 1): line(cr, [(q * 180, -4), (q * 232, 14)], h("B59A6C"), 4)
    cr.restore()
def sp1(cr, t, u, k): springs(cr, t, u, k)
def sp2(cr, t, u, k): springs(cr, t, u, k, 1, -3)
def pool(cr, t, u, k):                # eat and drink
    cam(cr, 1.0 + .06 * k, 960, 760); sky(cr, "BFE0EC", "FBE7BD"); hills(cr, 560, 46, "CFA870", 2); ground(cr, 640, "8FAE62", "6E9450"); ellipse(cr, 960, 900, 780, 190, h("3F8DB0")); ellipse(cr, 960, 890, 740, 168, h("67B4D0"))
    for j in range(3): q = ((t * .5 + j / 3) % 1); ellipse(cr, 960, 890, 100 + 560 * q, 22 + 120 * q, (1, 1, 1), .5 * (1 - q), False, 5)
    pot(cr, 420, 900, 1.35, 1); pot(cr, 1520, 910, 1.35, 1); bread(cr, 1290, 730, 1.1); basket(cr, 640, 720, .9, ["8A5A32", "B23A32"]); palm(cr, 230, 800, 1.6, t); palm(cr, 1740, 800, 1.5, t)
def valley(cr, t, u, k):
    cam(cr, 1.08 - .07 * k, 960, 640); sky(cr, "9CCFE6", "FCEBC4"); clouds(cr, t); hills(cr, 520, 70, "9DB07A", 5); hills(cr, 640, 46, "86A35F", 2); hills(cr, 780, 24, "6F9450", 1)
    cr.new_path(); cr.move_to(1180, 600); cr.curve_to(900, 720, 1250, 820, 860, 1100); col(cr, h("67B4D0")); cr.set_line_width(64); cr.stroke(); [tent(cr, x, y, s, i) for i, (x, y, s) in enumerate(((520, 760, .55), (700, 830, .7), (1480, 800, .7), (1640, 740, .5)))]; [palm(cr, x, 900, 1.1, t) for x in (250, 400, 1330)]
def camp(cr, t, u, k): cam(cr, 1.0 + .06 * k, 960, 640, dx=-60 * k); sky(cr, "E9A56B", "F9DDA8"); sun(cr, 420, 250, 80, .9); hills(cr, 610, 60, "D39B60", 1.5); hills(cr, 740, 36, "C2874F", 3); ground(cr, 830, "BC804A", "96602F"); [tent(cr, x, y, s, i) for i, (x, y, s) in enumerate(((330, 880, 1.2), (620, 840, .9), (1250, 850, 1.0), (1560, 900, 1.35), (1010, 820, .65)))]
def skins(cr, t, u, k): empty(cr, t, u, k)
def cups(cr, t, u, k):                # favours disappearing
    cam(cr, 1.0 + .05 * k, 960, 600); sky(cr, "3B3A58", "7D6473"); rect(cr, 0, 780, W_, 400, h("6B4630")); rect(cr, 0, 770, W_, 22, h("8A5C3E"))
    for i, x in enumerate((420, 960, 1500)):
        a = 1 - kk(t, 211.8 + i * .75, .7) if t > 209 else 1
        if a > .02:
            cr.push_group(); (pot(cr, x, 770, 1.25, 1) if i == 0 else bread(cr, x, 740, 1.5) if i == 1 else lamp(cr, x, 770, 1.2, t)); cr.pop_group_to_source(); cr.paint_with_alpha(a)
def lamp(cr, x, y, s, t): cr.save(); cr.translate(x, y); cr.scale(s, s); glow(cr, 0, -150, 260, h("FFD98A"), .6); poly(cr, [(-90, -10), (90, -10), (120, -66), (-70, -66)], "C79A3E", ol=5); ellipse(cr, 0, -66, 90, 22, h("A97A2C")); f = 8 * math.sin(t * 9); cr.new_path(); cr.move_to(100, -72); cr.curve_to(70, -120, 108, -140 - f, 112, -180 - f); cr.curve_to(140, -140, 146, -110, 122, -72); cr.close_path(); col(cr, h("FFB347")); cr.fill(); cr.restore()
def yours(cr, t, u, k):               # tap / job / quiet night
    rect(cr, 0, 0, W_, H_, h("141B30"))
    for i, (t0, hi) in enumerate(((214.85, 215.9), (215.05, 218.0), (215.25, 218.8))):
        q = kk(t, t0 - .05, .4); on = kk(t, hi - .15, .3)
        if q <= 0: continue
        x = 40 + i * 620; cr.save(); rrect(cr, x, 150 + 50 * (1 - q), 600, 660, 30, h("2B3350")); cr.rectangle(x, 150 + 50 * (1 - q), 600, 660); cr.clip(); cr.translate(x, 150 + 50 * (1 - q))
        if i == 0:
            rect(cr, 0, 0, 600, 660, h("DCE9EC")); [rect(cr, (j % 4) * 150 + 4, (j // 4) * 110 + 4, 142, 102, h("CFE0E4")) for j in range(16)]; rect(cr, 0, 500, 600, 160, h("9AA6B2")); line(cr, [(150, 500), (150, 210), (330, 210), (330, 270)], h("7E8A96"), 40); rect(cr, 316, 270, 28, 240, h("67B4D0")); [ellipse(cr, 330 + 34 * math.sin(t * 9 + j), 505 + 6 * math.cos(t * 7 + j), 10, 6, (1, 1, 1), .8) for j in range(6)]
        elif i == 1:
            rect(cr, 0, 0, 600, 660, h("E6DDCB")); rect(cr, 0, 470, 600, 200, h("9A6A41")); rrect(cr, 160, 220, 300, 210, 14, h("2A2F38")); rect(cr, 174, 234, 272, 176, h("BFE0F0")); rect(cr, 280, 430, 60, 40, h("2A2F38")); [rect(cr, 196, 262 + j * 32, 190 - 40 * (j % 2), 14, h("5E7288")) for j in range(4)]; rrect(cr, 490, 390, 60, 80, 10, h("C0503F"))
        else:
            vgrad(cr, 0, 0, 600, 660, h("16213F"), h("3A4470")); ellipse(cr, 430, 150, 50, 50, h("F4EBD9")); [ellipse(cr, (j * 83) % 600, (j * 59) % 380, 3, 3, (1, 1, 1)) for j in range(26)]
            for j in range(4): rect(cr, 20 + j * 145, 400 - 50 * (j % 2), 130, 300, h("10182F")); [rect(cr, 44 + j * 145 + 46 * (q_ % 2), 430 - 50 * (j % 2) + 60 * (q_ // 2), 24, 30, h("FFD98A") if (j + q_) % 3 == 0 else h("1E2A4D")) for q_ in range(6)]
        cr.restore(); rect(cr, x, 150 + 50 * (1 - q), 600, 660, h("141B30"), .6 * (1 - on)); on > .02 and rrect(cr, x + 4, 154, 592, 652, 8, h("E8C26A"), on, False, 10)
# ---- chapter 3 ----
def cloth(cr, t, k=0): cam(cr, 1.0 + .04 * k, 960, 700); sky(cr, "EBC796", "F7E3BC"); hills(cr, 520, 40, "D9AE74", 2); rect(cr, 0, 640, W_, 500, h("A9734A")); poly(cr, [(180, 700), (1740, 700), (1900, 1120), (20, 1120)], "EBDCC0"); [poly(cr, [(180 + i * 260, 700), (250 + i * 260, 700), (150 + i * 313, 1120), (66 + i * 313, 1120)], "8E3F31", .35) for i in range(6)]
def food(cr, kind, x, y, s):
    cr.save(); cr.translate(x, y); cr.scale(s, s); ellipse(cr, 0, 8, 110, 18, (0, 0, 0), .14)
    if kind == "manna": poly(cr, [(-110, -40), (110, -40), (76, 10), (-76, 10)], "B5683F", ol=5); [ellipse(cr, -80 + i * 20, -46 - 14 * (i % 3), 18, 15, h("FBF4E2")) for i in range(9)]; [ellipse(cr, -80 + i * 20, -46 - 14 * (i % 3), 18, 15, h("BBA884"), .8, False, 3) for i in range(9)]
    elif kind == "quail": ellipse(cr, 0, 0, 120, 26, h("E9E2D2")); ellipse(cr, 0, 0, 120, 26, INK, .5, False, 4); [(ellipse(cr, dx, -34, 50, 34, h("B4723C")), ellipse(cr, dx, -34, 50, 34, INK, .5, False, 4), line(cr, [(dx + 40, -50), (dx + 74, -76)], h("F3E6CE"), 11)) for dx in (-46, 40)]
    elif kind == "greens": [(cr.new_path(), cr.move_to(0, 0), cr.curve_to(a - 34, -60, a - 40, -130, a * 1.3, -190), cr.curve_to(a + 44, -130, a + 34, -60, 0, 0), col(cr, h(("5C9A4A", "7AB25A")[j % 2])), cr.fill_preserve(), outline(cr, lw=4, a=.5)) for j, a in enumerate((-80, 80, -40, 40, 0))]
    elif kind == "cucumber": [(line(cr, [(-90, -20 - dy), (90, -34 - dy)], INK, 54, .6), line(cr, [(-90, -20 - dy), (90, -34 - dy)], h("4E8F3F"), 46), line(cr, [(-80, -28 - dy), (80, -42 - dy)], h("86BF6A"), 7)) for dy in (0, 48)]
    elif kind == "garlic": [(cr.new_path(), cr.move_to(dx, -130), cr.curve_to(dx + 10, -90, dx + 66, -80, dx + 52, -20), cr.curve_to(dx + 40, 6, dx - 40, 6, dx - 52, -20), cr.curve_to(dx - 66, -80, dx - 10, -90, dx, -130), col(cr, h("F6EFE2")), cr.fill_preserve(), outline(cr, lw=4, a=.6), line(cr, [(dx - 18, -70), (dx - 22, -14)], h("CDBBA6"), 5), line(cr, [(dx + 18, -70), (dx + 22, -14)], h("CDBBA6"), 5)) for dx in (-58, 58)]
    elif kind == "lentils": poly(cr, [(-112, -46), (112, -46), (74, 10), (-74, 10)], "7A5A3C", ol=5); [ellipse(cr, -88 + (i * 23) % 176, -52 - 10 * (i % 4), 15, 10, h(("C56A2E", "D9843F")[i % 2])) for i in range(26)]
    elif kind == "onion": [(cr.new_path(), cr.move_to(dx, -146), cr.curve_to(dx + 8, -110, dx + 78, -96, dx + 66, -36), cr.curve_to(dx + 50, 10, dx - 50, 10, dx - 66, -36), cr.curve_to(dx - 78, -96, dx - 8, -110, dx, -146), col(cr, h("A8506E")), cr.fill_preserve(), outline(cr, lw=4, a=.6), [line(cr, [(dx + q * 20, -96), (dx + q * 26, -14)], h("C97E97"), 5) for q in (-1, 0, 1)]) for dx in ((0,) if s > 1.9 else (-60, 62))]
    cr.restore()
def one_food(cr, t, u, k): cloth(cr, t, k); food(cr, "manna", 720, 880, 1.9); food(cr, "quail", 1220, 880, 1.9)
def many(cr, t, u, k):
    cloth(cr, t, k); T0 = (235.9, 236.9, 237.9, 238.8, 239.8) if t < 250 else (273.4, 274.3, 275.2, 276.0, 276.8)
    for i, (kd, t0) in enumerate(zip(("greens", "cucumber", "garlic", "lentils", "onion"), T0)):
        q = kk(t, t0 - .1, .3)
        if q > 0: food(cr, kd, 270 + i * 345, 900 - 240 * (1 - q) ** 2, 1.35 * (.7 + .3 * q) * (1 + .08 * math.sin(min(1, q) * math.pi)))
def covered(cr, x, y, s, c): cr.save(); cr.translate(x, y); cr.scale(s, s); poly(cr, [(-130, -40), (130, -40), (100, 70), (-100, 70)], "B07B45", ol=5); [line(cr, [(-118 + i * 9, -12 + i * 30), (118 - i * 9, -12 + i * 30)], h("8A5B2E"), 6, .8) for i in range(3)]; cr.new_path(); cr.move_to(-146, -30); cr.curve_to(-120, -150, 120, -150, 146, -30); cr.curve_to(90, -14, 50, -44, 0, -24); cr.curve_to(-50, -44, -90, -14, -146, -30); cr.close_path(); col(cr, h(c)); cr.fill_preserve(); outline(cr, lw=5, a=.6); cr.restore()
def swap(cr, t, u, k):                # an exchange; no food is called bad
    cloth(cr, t, k); q = inout((u - .7) / 1.6); a = math.pi * q; covered(cr, 960 - 330 * math.cos(a), 900 - 110 * math.sin(a), 1.7, "C79A3E"); covered(cr, 960 + 330 * math.cos(a), 900 + 60 * math.sin(a), 1.7, "5E7288")
def downroad(cr, t, u, k): cam(cr, 1.0 + .10 * k, 960, 700); desert_day(cr, t, "A9D3E6", "FCE9C2"); cr.save(); cr.translate(1180, 700); cr.scale(.30, .30); cr.translate(-960, -880); wall_gate(cr, t, 1); cr.restore(); cr.new_path(); cr.move_to(1180, 704); cr.curve_to(1100, 800, 700, 820, 620, 1120); col(cr, h("EBD0A0")); cr.set_line_width(110); cr.stroke(); [back(cr, x, y, s, (3, 5, 4)[i], 0, t, walk=1, pack=False) for i, (x, y, s) in enumerate(((700, 1010, .62), (820, 950, .5), (910, 900, .4)))]
def text1(cr, t, u, k): cam(cr, 1.0 + .06 * k, 960, 800); plain(cr, t, "443A52", "9A7365", "50404A", 840)
def text2(cr, t, u, k): cam(cr, 1.0 + .06 * k, 960, 800); plain(cr, t, "2F2E46", "75586A", "3A323F", 840)
def onion1(cr, t, u, k): cloth(cr, t, k); food(cr, "onion", 960, 960, 2.4)
m3 = Person("man", skin="light", top="#B9853A", seed=41, hairstyle="curly", hair="#4A3326", beardstyle="stubble", fw=1.05, fh=.96, nose=.95, brow=.9)     # a different modern man
def street0(cr, t, u, k): street(cr, t, u, k, False)      # nobody on screen while the voice says 'the Prophet told us'
def home(cr, t, u, k):                # something you once begged for
    cam(cr, 1.0 + .07 * k, 960, 600); sky(cr, "F3CFA0", "FBE9C6"); hills(cr, 800, 20, "9DB07A", 2); rect(cr, 640, 430, 640, 420, h("F3E6CE")); poly(cr, [(590, 440), (960, 190), (1330, 440)], "B4553F", ol=6); rrect(cr, 880, 600, 160, 250, 20, h("7A4D2C")); ellipse(cr, 1010, 730, 9, 9, h("F0C96A"))
    for x in (710, 1110): rect(cr, x, 530, 110, 110, h("BFE0F0")); line(cr, [(x + 55, 530), (x + 55, 640)], h("FFFFFF"), 8); line(cr, [(x, 585), (x + 110, 585)], h("FFFFFF"), 8)
    rect(cr, 0, 850, W_, 300, h("86A35F")); poly(cr, [(890, 850), (1030, 850), (1160, 1100), (760, 1100)], "E4D2AE"); m3.draw(cr, 420, 800, 1.2, t, "worried" if u < 1.8 else "calm", look=(.7, -.2))
def street(cr, t, u, k, who=True):              # look at those who have less, not those who have more
    u = t - 309.4; d = inout((u - 4.4) / 1.4); cam(cr, 1.05, 960, 560, dx=lerp(120, -190, 1 - d) * .6); sky(cr, "8FB8DA", "FBE3BC"); clouds(cr, t); hills(cr, 800, 22, "9DB07A", 1)
    rect(cr, 1230, 180, 560, 680, h("EFE3CC")); poly(cr, [(1190, 190), (1510, 50), (1830, 190)], "7E5A7A", ol=5); [rect(cr, 1280 + (i % 4) * 124, 250 + (i // 4) * 150, 76, 96, h("BFE0F0")) for i in range(16)]
    rect(cr, 200, 600, 330, 260, h("D9B98C")); poly(cr, [(170, 610), (365, 490), (560, 610)], "8A6A48", ol=5); rrect(cr, 330, 700, 80, 160, 10, h("6B4A30")); rect(cr, 440, 660, 56, 56, h("FFE3A0"))
    rect(cr, -200, 860, 2400, 300, h("B9A78C")); who and m3.draw(cr, 880, 800, 1.35, t, "worried" if d < .5 else "smile", look=(.9 - 1.8 * d, -.6 + .7 * d))
for a, f in ((163.3, rock_c), (167.2, parched), (169.4, empty), (171.6, rock_c), (174.3, sp1), (176.0, sp2), (178.6, pool), (181.8, valley), (185.6, camp), (189.3, skins), (193.9, rock_c), (196.45, sp1), (199.2, sp2), (202.3, pool), (204.6, valley), (206.9, cups), (214.8, yours), (222.6, market), (227.0, one_food), (231.8, valley), (235.8, many), (242.0, swap), (245.8, downroad), (249.5, text1), (255.4, text2), (264.4, one_food), (269.8, camp), (272.9, many), (277.7, onion1), (281.3, swap), (286.4, text1), (292.2, text2), (304.6, home), (309.4, street0), (312.25, street)): S(a, f)
Y = 400
K(163.5, 166.9, "2 · *Twelve Springs*", y=200, size=120, dur=.5); R(167.3, 184.2, "2:60", V[60])
K(167.5, 169.35, "Remember when Musa asked for *water*", y=Y, size=80); K(169.4, 171.5, "for his people, and We said:", y=Y, size=80, dur=1.4); K(171.75, 174.1, "“*Strike the rock* with your staff.”", y=Y, size=84, dur=1.5); K(174.45, 175.95, "*Twelve* springs burst out of it,", y=Y, size=86, dur=1.3); K(176.1, 178.4, "and *each group* knew its drinking place.", y=Y, size=80)
K(178.8, 181.5, "“*Eat and drink* from what Allah provides,", y=Y, size=80); K(181.95, 184.2, "and do *not spread corruption* through the land.”", y=Y, size=78)
for a in ((185.8, 189.1, "Now the story goes back to the desert. There's no water."), (189.4, 193.5, "Musa (alayhis salaam) asks Allah for his people."), (194.0, 196.3, "And Allah tells him: strike the stone."), (199.3, 201.9, "And every tribe knew its own drinking place."), (202.4, 204.6, "Eat and drink from what Allah gives you."), (204.65, 206.6, "And don't spread corruption on the earth."), (207.0, 209.4, "Ibn Kathir explains it like this:"), (209.7, 214.6, "don't pay back a favour with the kind of disobedience that makes favours disappear."), (214.8, 215.8, "So here's a question."), (221.0, 222.6, "And what are you doing with it?")): C(*a)
K(196.6, 199.1, "*Twelve springs.* Out of a rock.", y=170, size=92, dur=1.8); PIL_ += [(199.3, 214.5, "Tafsir Ibn Kathir 2:60", 60)]; K(219.8, 221.0, "Who *gave* you that?", y=920, size=84, dur=.6)
K(222.8, 226.6, "3 · *One Kind of Food*", y=230, size=110, dur=.5)
w61 = V[61].split(" "); i1 = next(i for i, w in enumerate(w61) if w.startswith("قَالَ")); i2 = next(i for i, w in enumerate(w61) if w.startswith("ذَٰلِكَ")); R(226.9, 241.0, "2:61 (part 1 of 3)", " ".join(w61[:i1])); R(241.9, 253.9, "2:61 (part 2 of 3)", " ".join(w61[i1:i2])); R(255.5, 263.3, "2:61 (part 3 of 3)", " ".join(w61[i2:]))
K(227.1, 228.4, "Remember when you said:", y=Y, size=74, dur=.9); K(228.5, 231.7, "“Musa, we will not put up with just *one kind of food.*", y=Y, size=76); K(231.9, 235.6, "So ask your Lord to bring out for us what the earth grows:", y=Y, size=72)
for a in ((235.85, 236.75, "its *greens,*"), (236.85, 237.75, "its *cucumbers,*"), (237.85, 238.65, "its *garlic\u2020,*"), (238.75, 239.5, "its *lentils*"), (239.6, 241.3, "and its *onions.”*")): K(*a, y=Y, size=96, dur=.3)
PIL_ += [(237.9, 241.4, "† Other early scholars say: wheat.", 1030)]
K(242.1, 245.6, "He said: “Would you trade what is *better* for what is *lesser?*", y=Y, size=74); K(245.9, 248.9, "Go down to *a town,* and you will find what you asked for.”", y=Y, size=74); K(249.7, 251.6, "*Disgrace and poverty* were laid upon them,", y=520, size=78); K(251.7, 253.9, "and they earned *the anger of Allah.*", y=660, size=78, dur=1.3)
K(255.7, 257.9, "That was because they *rejected the signs* of Allah", y=470, size=72); K(258.0, 259.9, "and *killed the prophets* unjustly.", y=580, size=72, dur=1.4); K(260.2, 263.4, "That was because they *disobeyed* and kept *crossing the limits.*", y=750, size=72, dur=2.3)
for a in ((264.5, 269.7, "They had manna and quails. Food they never had to plant, or buy, or carry home."), (269.9, 272.85, "And they said: we can't put up with one kind of food."), (273.0, 277.6, "We want herbs. Cucumbers. Garlic. Lentils. Onions."), (281.3, 286.2, "Musa (alayhis salaam) asked them: would you swap what is better for what is less?"), (286.45, 288.2, "Then the verse speaks of"), (292.25, 294.0, "And it gives its own reasons:"), (304.8, 307.6, "You have something today that you once begged for."), (309.5, 312.2, "The Prophet ﷺ told us:"), (312.3, 315.7, "look at those who have less than you, not at those who have more."), (315.9, 319.9, "Because that way, you won't look down on what Allah has given you.")): C(*a)
K(288.2, 292.0, "*humiliation,*", y=360, size=88, dur=.4); K(289.5, 292.0, "and *poverty,*", y=490, size=88, dur=.4); K(290.5, 292.0, "and *the anger of Allah.*", y=620, size=88, dur=.7)
K(277.9, 279.4, "Nothing is wrong with *an onion.*", y=170, size=80, dur=1.2); K(279.8, 281.2, "That isn't *the point.*", y=170, size=88, dur=.8)
for i, a in enumerate(((294.2, "denying the signs of Allah"), (295.7, "killing prophets without right"), (297.45, "disobeying"), (298.3, "and crossing the limits again and again"))): K(a[0], 300.0, a[1], y=330 + i * 120, size=72, dur=1.0)
K(300.2, 301.8, "Those are *the things* it condemns.", y=420, size=80, dur=1.2); K(302.0, 304.5, "It doesn't say every one of them did them all.", y=560, size=68); K(307.8, 309.2, "Has it become *boring?*", y=130, size=96, dur=.8); PIL_ += [(309.6, 319.9, "Sahih Muslim 2963", 60)]
