from kit import *
V = {v["id"]: v["text"].replace("۞", "") for v in json.load(open("/home/claude/qes-media/lib/data/quran.json"))[1]["verses"]}
def lines(txt, n=2):
    w = txt.split(" ")
    if n == 1 or len(txt) < 95: return [txt]
    m = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(" ".join(w[i:]))))
    if w[m - 1][-2] == "ج" or w[m - 1].rstrip("ۡۖ").endswith("ج"): m -= 1          # keep the pause mark of line 2 clear of the tail of a jeem above it
    return [" ".join(w[:m]), " ".join(w[m:])]
def R(s0, e0, ref, txt): RIB.append((s0, e0, ref, lines(txt)))
XS = (640, 760, 1150, 1270)
def town_wide(cr, t, k, a="8FC7E0", b="FBE7BD"):
    desert_day(cr, t, a, b); sun(cr, 1480, 250, 62, .7); cr.save(); cr.translate(960, 800); cr.scale(.46, .46); cr.translate(-960, -880); wall_gate(cr, t, 1); cr.restore()
    hills(cr, 880, 10, "D8B27E", 1); poly(cr, [(930, 800), (990, 800), (1300, 1300), (620, 1300)], "EBD0A0")
    for x, s in ((330, .8), (470, 1.0), (1530, .95), (1690, .75)): palm(cr, x, 870, s, t)
# ---- hook ----
def h1(cr, t, u, k): cam(cr, 1.0 + .10 * k, 960, 760); town_wide(cr, t, k)
def h2(cr, t, u, k):
    cam(cr, 1.04 + .05 * k, 960, 700); sky(cr, "8FC7E0", "FBE7BD"); clouds(cr, t); wall_gate(cr, t, 1); ground(cr); crowd(cr, 1040, (700, 850, 1070, 1220), .92, 0, t)
def h3(cr, t, u, k):
    cam(cr, 1.15 + .45 * k, 960, 700); sky(cr, "8FC7E0", "FBE7BD"); wall_gate(cr, t, 1); ground(cr)
def fam(cr, t, k, ex="calm", look=(.5, -.3)):
    desert_day(cr, t, dx=60 * k); father.draw(cr, 960, 640, 1.55, t, ex, look=look); mother.draw(cr, 1400, 700, 1.4, t + .7, "calm", look=(-.3, -.2)); son.draw(cr, 560, 790, 1.25, t + 1.3, "surprised" if ex != "calm" else "smile", look=(.6, -.6))
def h4(cr, t, u, k): cam(cr, 1.0 + .06 * k, 960, 600); fam(cr, t, k)
def h5(cr, t, u, k):
    cam(cr, 1.0 + .08 * k, 960, 650); sky(cr, "8FC7E0", "FBE7BD"); clouds(cr, t); wall_gate(cr, t, inout(u / 1.6)); ground(cr)
def h6(cr, t, u, k):                  # the people ahead, laughing
    cam(cr, 1.02 + .05 * k, 960, 620); sky(cr, "8FC7E0", "FBE7BD"); wall_gate(cr, t, 1, gx=1500); ground(cr)
    for p, x, y, s, o in ((L1, 480, 700, 1.5, 0), (L3, 1330, 720, 1.4, 1.1), (L2, 900, 660, 1.6, .5)): p.draw(cr, x, y - 10 * abs(math.sin(t * 6 + o * 3)), s, t, "smile", talk=.5 + .45 * math.sin(t * 12 + o * 2), look=(.5 if x < 700 else -.5, 0), tilt=.06 * math.sin(t * 5 + o))
def h7(cr, t, u, k): cam(cr, 1.0 + .14 * k, 960, 480); desert_day(cr, t); father.draw(cr, 960, 830, 2.2, t, "calm", "worried", inout(u / 1.5), look=(.5, -.2))
def mini(cr, t, i):
    if i == 0: sky(cr, "8FC7E0", "FBE7BD"); wall_gate(cr, t, 1); ground(cr)
    elif i == 1: sky(cr, "E7A86F", "F6D7A0"); hills(cr, 780, 40, "C98F58", 2); rock(cr, 960, 900, 1.15)
    elif i == 2: sky(cr, "5F6E96", "D9B7A0"); poly(cr, [(330, 980), (800, 330), (960, 210), (1130, 360), (1600, 980)], "59506B"); poly(cr, [(960, 210), (1130, 360), (1600, 980), (1040, 980), (900, 560)], "483F5A"); ground(cr, 960, "8A6F62", "6E584F")
    else: sky(cr, "8CC5DE", "F8E6C0"); rect(cr, 0, 560, W_, 300, h("3F8DB0")); [line(cr, [(x, 620 + 60 * j + 8 * math.sin(t + x)), (x + 120, 620 + 60 * j + 8 * math.sin(t + x + 1))], h("8CC9DE"), 7) for j in range(4) for x in range(j * 70, 1900, 330)]; hills(cr, 860, 14, "EBD3A0", 1)
def rock(cr, x, y, s, crack=0):
    cr.save(); cr.translate(x, y); cr.scale(s, s); poly(cr, [(-330, 0), (-300, -210), (-170, -370), (40, -420), (230, -330), (330, -130), (350, 0)], "9C7B62"); poly(cr, [(40, -420), (230, -330), (330, -130), (350, 0), (90, 0), (120, -200)], "7F624E"); poly(cr, [(-170, -370), (40, -420), (120, -200), (-90, -230)], "B5927A")
    if crack > 0:
        P = [(60, -410), (30, -330), (75, -260), (20, -180), (62, -100), (25, -10)]; n = crack * 5; pts = P[:int(n) + 1]
        if int(n) < 5: f = n - int(n); a, b = P[int(n)], P[int(n) + 1]; pts = pts + [(lerp(a[0], b[0], f), lerp(a[1], b[1], f))]
        if len(pts) > 1: line(cr, pts, h("33251D"), 20); line(cr, pts, h("5A4233"), 8)
    cr.restore()
def h8(cr, t, u, k):                  # gate, rock, mountain, shore
    rect(cr, 0, 0, W_, H_, h("141B30"))
    for i, (t0, hi) in enumerate(((23.4, 25.5), (23.65, 26.4), (23.9, 27.1), (24.15, 27.9))):
        q = kk(t, t0 - .1, .4); on = kk(t, hi - .2, .3)
        if q > 0:
            x = 30 + i * 470; cr.save(); cr.rectangle(x, 110 + 60 * (1 - q), 450, 780); cr.clip(); cr.translate(x + 225 - 960 * .74, 110 + 60 * (1 - q)); cr.scale(.74, .74); mini(cr, t, i); cr.restore(); rect(cr, x, 110 + 60 * (1 - q), 450, 780, h("141B30"), .62 * (1 - on)); on > .02 and rrect(cr, x + 4, 114, 442, 772, 6, h("E8C26A"), on, False, 10)
def h9(cr, t, u, k):                  # one road, two ways
    cam(cr, 1.0 + .10 * k, 960, 640); sky(cr, "6F86B8", "F3C795"); sun(cr, 960, 560, 50, .6); hills(cr, 640, 30, "B88D68", 1); ground(cr, 690, "C99C6C", "A87B50")
    poly(cr, [(820, 1300), (1100, 1300), (990, 900), (930, 900)], "E9CFA2"); q = kk(t, 33.1, .8)
    poly(cr, [(930, 905), (990, 905), (940 + 18, 690), (940 - 8, 690)], "E9CFA2"); 
    if t > 34.4: a = kk(t, 34.5, .5); cr.new_path(); cr.move_to(985, 900); cr.curve_to(1150, 830, 1080, 780, 1300, 760); cr.curve_to(1420, 745, 1380, 720, 1500, 700); col(cr, h("E9CFA2"), a); cr.set_line_width(34); cr.stroke()
    back(cr, 960, 1010, .62, 0, 0, t)
def opening(cr, t, u, k): cam(cr, 1.12 - .1 * k, 960, 600); sky(cr, "27335C", "E9A874"); stars(cr, .5 * (1 - k)); sun(cr, 960, 700 - 60 * k, 60, .7); hills(cr, 700, 60, "7C5F72", 2); hills(cr, 800, 40, "5F4A5E", 4); hills(cr, 900, 20, "44364A", 1); [palm(cr, x, 930, s, t) for x, s in ((240, 1.1), (380, .8), (1600, 1.2))]
# ---- chapter 1 ----
def ch1(cr, t, u, k): cam(cr, 1.35 - .25 * k, 960, 620); sky(cr, "F1B77C", "FBE4B8"); wall_gate(cr, t, .05); ground(cr, c="CFA26D")
def v58a(cr, t, u, k): cam(cr, 1.05 + .22 * k, 960, 700); sky(cr, "8FC7E0", "FBE7BD"); clouds(cr, t); wall_gate(cr, t, inout((u - .4) / 1.4)); ground(cr); crowd(cr, 1050, (520, 700, 1220, 1400), .85, 0, t)
def basket(cr, x, y, s, cs):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for i, (c, dx, dy) in enumerate(zip(cs * 3, (-70, 0, 70, -40, 36, -5), (-60, -70, -58, -104, -106, -140))): ellipse(cr, dx, dy, 44, 42, h(c)); ellipse(cr, dx, dy, 44, 42, INK, .5, False, 4); ellipse(cr, dx - 12, dy - 14, 10, 8, (1, 1, 1), .4)
    poly(cr, [(-130, -50), (130, -50), (100, 70), (-100, 70)], "B07B45", ol=5)
    for i in range(3): line(cr, [(-120 + i * 8, -20 + i * 32), (120 - i * 8, -20 + i * 32)], h("8A5B2E"), 6, .8)
    cr.restore()
def bread(cr, x, y, s): cr.save(); cr.translate(x, y); cr.scale(s, s); [(ellipse(cr, dx, dy, 78, 30, h("D9A25E")), ellipse(cr, dx, dy, 78, 30, INK, .5, False, 4), ellipse(cr, dx, dy - 4, 52, 16, h("EFC88A"))) for dx, dy in ((0, 0), (14, -26), (-8, -52))]; cr.restore()
def market(cr, t, u, k):
    cam(cr, 1.0 + .06 * k, 960, 600, dx=-70 * k); sky(cr, "8FC7E0", "FBE7BD"); 
    for i in range(4):
        x = 60 + i * 520; rect(cr, x, 250, 440, 560, shade(h("D9B27C"), .94 + .04 * (i % 2))); rrect(cr, x + 170, 360, 90, 130, 44, h("6B4A30"))
        for j in range(8): rect(cr, x - 30 + j * 62, 470, 62, 90 + 14 * math.sin(t * 1.5 + j), h(("8E5A3E", "E5D3AE")[(j + i) % 2]))
    rect(cr, -200, 800, 2500, 60, h("9A6A41")); rect(cr, -200, 850, 2500, 300, h("7E5432"))
    for i, (x, cs) in enumerate(((200, ["B23A32", "C9503F"]), (560, ["8A9A4A", "A3AF62"]), (1270, ["8A5A32", "A4703F"]), (1640, ["5E3350", "77466A"]))): basket(cr, x, 770 - 60 * (1 - kk(u, .12 * i, .35)), 1.15, cs)
    bread(cr, 920, 770, 1.3)
def bow(cr, t, u, k):                 # going in humbly: heads lowered
    cam(cr, 1.0 + .12 * k, 960, 760); sky(cr, "F1C58C", "FBE7BD"); wall_gate(cr, t, 1); ground(cr); q = inout((u - .3) / 1.1)
    crowd(cr, 1040 - 40 * k, (600, 790, 960, 1130, 1320), .9, q, t, walk=1)
def palms_up(cr, t, u, k):            # ordinary open hands, close
    cam(cr, 1.0 + .06 * k, 960, 700); sky(cr, "C98F63", "F3CF98"); hills(cr, 820, 40, "A97850", 2)
    for sx in (-1, 1): open_palm(cr, 960 + sx * 150, 660 + 8 * math.sin(t * 1.6), 3.1, sx, father.skin); poly(cr, [(960 + sx * 60, 790), (960 + sx * 270, 790), (960 + sx * 420, 1300), (960 + sx * 90, 1300)], "9C4A3A", ol=6)
def morning(cr, t, u, k): cam(cr, 1.14 - .1 * k, 960, 700); town_wide(cr, t, k, "A9D3E6", "FCE9C2"); crowd(cr, 990, (820, 900, 1010, 1100), .33, 0, t, walk=1)
def stone(cr, t, broken=0, y=560):    # the words they were given, cut in stone
    sky(cr, "B98C62", "D9B286"); [rect(cr, -60 + c_ * 250 + (r % 2) * 125, r * 130 - 20, 240, 120, shade(h("C49A6C"), .93 + .05 * ((r * 3 + c_) % 3))) for r in range(10) for c_ in range(9)]; rrect(cr, 380, 330, 1160, 470, 30, h("E2CBA0")); rrect(cr, 380, 330, 1160, 470, 30, h("8B6641"), 1, False, 10)
    if broken > 0: line(cr, [(950, 330), (990, 430), (930, 540), (985, 660), (945, 800)][:2 + int(3 * broken)], h("5B4028"), 12)
def v59a(cr, t, u, k): cam(cr, 1.0 + .05 * k); stone(cr, t, kk(t, 82.4, 1.2))
def plain(cr, t, a="3A3550", b="8E6A62", c="4A3B45", y=800):     # bare land, wind and drifting cloud: nothing that pictures the punishment
    sky(cr, a, b); clouds(cr, t * 3.2, 130, "B9A6B4", .20, 5); hills(cr, y - 110, 40, shade_hex(c, 1.22), 5, t * 16); hills(cr, y, 24, c, 2, t * 9); ground(cr, y + 70, c, "2F2833")
    for j in range(16): x = (j * 173 + t * 150) % 2300 - 200; yy = y + 40 + (j * 61) % 230; line(cr, [(x, yy), (x + 90, yy - 6 * math.sin(t + j))], h("C9B3A6"), 4, .30)
def shade_hex(c, k): return "%02X%02X%02X" % tuple(int(min(1, v * k) * 255) for v in h(c))
def v59b(cr, t, u, k): cam(cr, 1.0 + .06 * k, 960, 800); plain(cr, t)
def gate_c(cr, t, u, k): cam(cr, 1.0 + .08 * k, 960, 700); sky(cr, "8FC7E0", "FBE7BD"); clouds(cr, t); wall_gate(cr, t, .6 + .4 * k); ground(cr); back(cr, 640, 1040, .95, 3, 0, t); back(cr, 1290, 1050, .95, 10, 0, t)
def load(cr, t, u, k):                # a heavy load, carried (ordinary image for 'off our shoulders')
    cam(cr, 1.0 + .06 * k, 960, 700); desert_day(cr, t, "E9B680", "F8DDAE", dx=80 * k); [back(cr, x, 1000, 1.05, i, .5, t, pack=True, walk=1) for i, x in ((6, 640), (9, 960), (5, 1290))]
def changed(cr, t, u, k): h2(cr, t, u, k)
def drag(cr, t, u, k):                # marks in the dust up to the gate, no people
    cam(cr, 1.35 - .12 * k, 960, 860); sky(cr, "D9B286", "F0D2A0"); wall_gate(cr, t, 1); ground(cr, c="DDB985")
    for x0, x1 in ((720, 900), (860, 940), (1040, 985), (1210, 1020)):
        q = kk(u, .2, 1.6); cr.new_path(); cr.move_to(x0, 1100); cr.curve_to(x0 + 30, 1040, x1 - 30, 980, lerp(x0, x1, q), lerp(1100, 890, q)); col(cr, h("B08A5C")); cr.set_line_width(34); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.new_path(); cr.move_to(x0, 1100); cr.curve_to(x0 + 30, 1040, x1 - 30, 980, lerp(x0, x1, q), lerp(1100, 890, q)); col(cr, h("CBA573")); cr.set_line_width(12); cr.stroke()
    [ellipse(cr, 700 + (i * 97) % 520, 960 - ((u * 40 + i * 23) % 90), 30, 14, h("F0DDB8"), .35) for i in range(9)]
def grain(cr, t, u, k):
    cam(cr, 1.0 + .10 * k, 960, 600); sky(cr, "D8C3A0", "EBDDBF"); ellipse(cr, 960, 850, 700, 90, (0, 0, 0), .07)
    cr.new_path(); cr.move_to(350, 720); cr.curve_to(650, 480 + 20 * math.sin(t), 1200, 900, 1600, 600 + 20 * math.sin(t * 1.2)); col(cr, h("3A2A20")); cr.set_line_width(7); cr.stroke()
    cr.save(); cr.translate(930, 690); cr.rotate(-.3); cr.new_path(); cr.move_to(-170, 0); cr.curve_to(-90, -90, 90, -90, 170, 0); cr.curve_to(90, 90, -90, 90, -170, 0); col(cr, h("D9A548")); cr.fill_preserve(); outline(cr, lw=6); line(cr, [(-130, 0), (130, 0)], h("A97A2C"), 8); cr.restore()
def dusk_gate(cr, t, u, k): cam(cr, 1.12 - .08 * k, 960, 640); sky(cr, "3A3F63", "B97F6E"); wall_gate(cr, t, .04, "night", c="8E7260"); ground(cr, c="7E6658", c2="5C4B46")
def one(cr, t, u, k): cam(cr, 1.0 + .05 * k); stone(cr, t, 0)
def ref(cr, t, u, k): h9(cr, 33.5 + u, u, k)
def dots70(cr, t, u, k):              # more than seventy, one by one
    sky(cr, "1D2A4D", "5C5A86"); stars(cr, .8); hills(cr, 930, 30, "1A2240", 2)
    n = int(72 * min(1, max(0, (u - .9) / 4.6)))
    for i in range(72): x = 420 + (i % 18) * 64; y = 560 + (i // 18) * 70; on = i < n; (glow(cr, x, y, 34, h("FFD98A"), .5) if on else None); ellipse(cr, x, y, 15, 15, h("FFE3A0") if on else h("46507A"))
man = Person("man", skin="medium", top="#3F5E78", hair="#2A2320", seed=14, beardstyle="full", glasses=True, fw=.95, fh=1.02, nose=1.1)
def room(cr, t, night=True):
    sky(cr, "2B3350" if night else "EBDCC0", "4A4866" if night else "D8C19A"); rect(cr, 1180, 170, 480, 460, h("F3E6C9")); vgrad(cr, 1200, 190, 440, 420, h("16213F" if night else "BFE0F0"), h("3A4470" if night else "FBE9C2"))
    if night: ellipse(cr, 1530, 280, 34, 34, h("F4EBD9")); [ellipse(cr, 1230 + (j * 71) % 380, 210 + (j * 47) % 240, 3, 3, (1, 1, 1)) for j in range(14)]
    line(cr, [(1420, 190), (1420, 610)], h("F3E6C9"), 14); rect(cr, 0, 880, W_, 300, h("4A3B45" if night else "B58C62")); glow(cr, 330, 420, 520, h("FFD98A"), .38 if night else .1); line(cr, [(330, 900), (330, 470)], h("7A5A3C"), 16); poly(cr, [(220, 470), (440, 470), (390, 330), (270, 330)], "F0CB86")
def say(cr, t, u, k):
    cam(cr, 1.0 + .06 * k, 960, 560); room(cr, t); q = t > 158.4; man.draw(cr, 830, 800, 1.6, t, "calm" if not q else "peaceful", talk=.55 * abs(math.sin(t * 9)) if 158.5 < t < 159.6 else 0, arms=dua_arms(inout((t - 157.4) / .8))); draw_palms(cr, man, 830, 800, 1.6, t, inout((t - 157.4) / .8))
for a, f in ((0, h1), (2.35, h2), (4.85, h3), (8.3, h4), (12.5, h5), (15.3, h6), (19.35, h7), (23.3, h8), (28.5, h9), (36.2, opening), (55.6, ch1), (60.3, gate_c), (65.3, v58a), (66.5, market), (68.85, bow), (71.6, palms_up), (73.8, morning),
             (79.9, v59a), (85.4, v59b), (92.9, gate_c), (95.9, market), (97.9, bow), (100.4, gate_c), (106.8, load), (111.2, gate_c), (115.8, morning), (122.8, changed), (125.7, drag), (133.8, grain), (137.6, h3), (139.3, dusk_gate), (142.4, one), (147.9, ref), (150.0, dots70), (156.3, say)): S(a, f)
# kinetic
K(.05, 2.25, "Allah offered them *forgiveness.*", y=250, size=96); K(2.4, 4.8, "Some *changed the words* they were told to say.", y=170, size=80)
K(4.95, 8.2, "What happened next is *a warning* for all of us.", y=190, size=84); PIL_.append((8.1, 12.3, "Dramatisation. The command and the changed word are from Quran 2:58–59.", 60))
C(8.45, 10.6, "Picture a family at a town gate."); C(10.65, 12.5, "They have been told to do two things."); K(12.6, 13.6, "Go in *humbly*", y=170, size=92, dur=.6); K(13.7, 15.2, "and say *one word.*", y=170, size=92, dur=.6)
C(15.4, 17.5, "The people ahead of them are laughing."); C(17.55, 19.3, "They are saying something else."); C(19.45, 21.2, "Now it's the father's turn."); K(21.3, 23.2, "*One word.* What would you say?", y=120, size=84)
C(23.45, 28.5, "Today: nine verses about a gate, a rock, a mountain and a shore."); K(28.7, 31.4, "One question runs through all of them.", y=170, size=72); K(31.7, 33.2, "When Allah tells you something…", y=170, size=72); K(33.25, 34.4, "do you *follow it…*", y=170, size=100, dur=.6); K(34.6, 36.0, "or *edit it?*", y=170, size=100, dur=.4)
AR_.append((44.35, 48.9, "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ", 330, 110)); K(49.2, 51.8, "Quran Explained Simply", y=300, size=92); K(52.0, 55.4, "Episode 8 · *Al-Baqarah 58–66*", y=300, size=92)
K(55.95, 60.0, "1 · *One Word*", y=200, size=120, dur=.5); C(60.4, 63.6, "Here is the meaning, in our own words.")
R(63.9, 78.6, "2:58", V[58]); R(79.9, 91.6, "2:59", V[59]); Y = 400
K(64.0, 65.3, "Remember when We said:", y=Y, size=66, dur=.7); K(65.4, 66.4, "“Enter *this town,*", y=Y, size=92, dur=.6); K(66.5, 68.8, "and *eat freely* from it wherever you like.", y=Y, size=78); K(68.95, 71.5, "Go in through the gate with *humility,*", y=Y, size=84)
K(71.65, 73.7, "and ask for your sins to be *lifted.*", y=Y, size=84); K(73.9, 75.4, "We will *forgive* you your sins,", y=Y, size=84); K(75.7, 78.5, "and We will give *even more* to those who do good.”", y=Y, size=80)
K(80.1, 81.6, "But those who did wrong", y=430, size=70, dur=1.1); K(81.7, 83.9, "replaced what they had been told to say", y=560, size=66, maxw=1060); K(84.0, 85.3, "with *different words.*", y=700, size=76, dur=.7)
K(85.8, 89.2, "So We sent *a punishment* down from the sky on those who did wrong,", y=520, size=74); K(89.8, 91.5, "because they *kept disobeying.*", y=520, size=80)
for a in ((93.1, 95.85, "Allah told them: enter this town."), (95.9, 97.95, "Eat from it wherever you like."), (98.0, 100.4, "Go through the gate humbly, and say:"), (101.2, 106.7, "Ibn Abbas (radiyallahu anhuma) explained that word as asking for Allah's forgiveness."), (106.85, 110.9, "In other words: ya Allah, take our sins off our shoulders."),
          (111.4, 115.3, "That was the command. Go in humbly, and ask for forgiveness."), (115.8, 118.3, "And with it came a promise from Allah:"), (118.4, 122.6, "We will forgive your sins, and We will give more to those who do good."), (125.7, 129.0, "The Prophet ﷺ told us how."), (129.05, 131.95, "Instead of going in humbly, they dragged themselves in."),
          (132.0, 135.2, "And instead of asking for forgiveness, they said something like:"), (139.4, 142.3, "Then a punishment came down on those who did wrong."), (150.1, 155.95, "The Prophet ﷺ said he asked Allah for forgiveness more than seventy times a day."), (156.35, 158.3, "So our word is still there."), (159.7, 163.0, "It takes two seconds. Say it, and mean it.")): C(*a)
AR_ += [(100.45, 106.6, "حِطَّةٌ", 225, 150, "hittah"), (158.4, 163.2, "أَسْتَغْفِرُ اللّٰهَ", 130, 110, "Astaghfirullah")]
PIL_ += [(101.3, 110.8, "Tafsir Ibn Kathir 2:58", 60), (116.0, 122.4, "Which town? The verse doesn’t name it. Ibn Kathir: Jerusalem is the correct view; Jericho is also recorded.", 60), (125.9, 139.1, "Sahih al-Bukhari 3403", 60), (150.2, 156.0, "Sahih al-Bukhari 6307", 60)]
K(122.95, 125.5, "But those who did wrong *changed the word.*", y=180, size=84); K(135.3, 136.6, "“a grain in a hair”", y=260, size=96, dur=.8); K(136.8, 139.1, "*A joke.* At the gate of mercy.", y=190, size=88)
K(142.6, 144.4, "It wasn't a *long* command.", y=430, size=84); K(144.6, 146.0, "It wasn't a *hard* one.", y=550, size=84); K(146.1, 147.8, "They just wanted *their own version.*", y=690, size=64, maxw=1100); K(148.0, 148.95, "*Follow it…*", y=170, size=104, dur=.4); K(149.05, 150.0, "or *edit it?*", y=170, size=104, dur=.4); K(152.8, 155.9, "More than *seventy* times a day", y=330, size=88)
