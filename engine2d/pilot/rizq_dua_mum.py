"""Du'a for rizq after Fajr (Ibn Majah 925), cinematic 2D, style of durood.py. python3 rizq_dua.py stills out.jpg t... | render mix.wav out.mp4"""
import sys, subprocess, json, os, math, random
from multiprocessing import Pool
from cast3 import *
from gentle import surf, img, blur, vg, rr, dust, cam, F, vignette, VW, VH
from nappy import living, back, comp, SAW
from durood import dad, mosque, hall, mx, ref, AM, GOLD
from PIL import Image, ImageDraw
J = json.load(open(os.environ.get("TL", "rizq_tl_mum.json"))); D = J["D"]; A0 = J["ar"]; CAP = J["cap"]; C = J["cut"]
def mum(cr, x, y, s, t, br=0., tilt=0., turn=0., **f): mum_body(cr, x, y, s, br); mum_wrap(cr, x, y, s, tilt, .2 * math.sin(t * 1.1), br); mum_head(cr, x, y, s, tilt, turn, .2 * math.sin(t * 1.1), **f)
def mo(t, g=.42): i = t * 30; E = J["envv"]; e = lambda j: E[max(0, min(len(E) - 1, int(j)))]; m = .25 * e(i - 1) + .5 * e(i) + .25 * e(i + 1); return g * m if m > .12 else 0
def tint(cr, c, a): cr.set_source_rgba(*h(c), a); cr.rectangle(-900, -900, 3500, 4200); cr.fill()
def s1(t, u, k):      # before sunrise; money on his mind
    bg = back(lambda cr: (cam(cr, 1.35, 300, 800), living(cr, t, 1500, 0, 345), tint(cr, "1C2A5A", .48)), 12); s, cr = surf(); cam(cr, 1.02 + .07 * k, 540, 1000); glow(cr, 540, 900, 620, h("FFCB8A"), .35)
    mum(cr, 540, 1010 + 3 * math.sin(t * 1.6), 1.95, t, math.sin(t * 1.6), tilt=.05 + .02 * math.sin(t), turn=.12, pitch=.22, lid=max(.16, blink(u, [1.3])), look=(.1, .55), smile=-.25, brow=(5, -9)); return comp(bg, s)
def coin(cr, x, y, r=46):
    ell(cr, x, y + 9, r, r * .42); cr.set_source_rgb(*h("A9761C")); cr.fill(); ell(cr, x, y, r, r * .42); paint(cr, h("F2C14E"), lw=3, hi=1.2, lo=.85); ell(cr, x, y, r * .66, r * .26); cr.set_source_rgba(*h("B9842A"), .8); cr.set_line_width(3); cr.stroke()
def txt(cr, s_, x, y, z, c): cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(z); e = cr.text_extents(s_); cr.move_to(x - e.x_advance / 2, y); cr.set_source_rgb(*h(c)); cr.show_text(s_); cr.new_path()
def s2(t, u, k):      # three bills land as she names them, still dark
    s, cr = surf(); cam(cr, 1.0 + .06 * k, 540, 1000); vg(cr, -100, 2100, "8A5B3C", "5E3A28")
    for i in range(7): cr.rectangle(-300, 60 + i * 300, 1700, 6); cr.set_source_rgba(.2, .1, .05, .35); cr.fill()
    for (x, y, r, head, big, col), t0 in zip(((330, 830, -.10, "RENT", "DUE", "C43D36"), (765, 960, .09, "SCHOOL", "FEES", "2F6FA8"), (430, 1330, -.04, "CAR LOAN", "DUE", "B8741F")), J["bills"]):
        q = spring(t - t0 + .05, 1.6, 7) if t0 > .5 else 1
        if q <= .02: continue
        cr.save(); cr.translate(x, y - 260 * (1 - q)); cr.rotate(r + .25 * (1 - q)); soft(cr, 12, 250, 260, 50, a=.45); rr(cr, -205, -250, 410, 500, 18); paint(cr, h("FFFBF2"), lw=3, lo=.93); cr.rectangle(-205, -212, 410, 96); cr.set_source_rgb(*h(col)); cr.fill(); txt(cr, head, 0, -145, 60, "FFFFFF"); txt(cr, big, 0, 10, 100, col)
        for i in range(4): rr(cr, -150, 70 + i * 40, 300 - 60 * (i % 2), 16, 8); cr.set_source_rgb(*h("C9C3B8")); cr.fill()
        cr.restore()
    for x, y, n in ((850, 1440, 4), (965, 1480, 2)): [coin(cr, x, y - i * 20) for i in range(n)]
    tint(cr, "16204A", .30); return img(s)
def dawn(cr, t, q=0., gy=1480):
    mosque(cr, t, gy); tint(cr, "2B2F6B", lerp(.55, .0, q))
    if q < .9:
        for i in range(40): random.seed(i); ell(cr, random.random() * 1300 - 100, 100 + random.random() * 640, 2.6, 2.6); cr.set_source_rgba(1, 1, 1, (1 - q) * (.45 + .3 * math.sin(t * 2 + i))); cr.fill()
        for i in (-2, -1, 0, 1, 2): glow(cr, 540 + i * 104, gy - 80, 170, h("FFC870"), .55 * (1 - q))
        glow(cr, 540, gy, 900, h("FF9E6B"), .42 * (1 - q))
def s3(t, u, k): s, cr = surf(); cam(cr, 1.0 + .10 * k, 540, 1200); dawn(cr, t, .0); return img(s)
def s3b(t, u, k): s, cr = surf(); cam(cr, 1.0 + .14 * k, 540, 900); hall(cr, t); tint(cr, "3A3A7A", .18); dust(cr, t, 34, .6); return img(s)
_H = [None]
def s4(t, u, k):
    if _H[0] is None: _H[0] = back(lambda cr: (cam(cr, 1.16, 540, 900), hall(cr, 17.)), 18)
    s, cr = surf(); cr.set_source_rgba(.05, .10, .17, .60); cr.paint(); glow(cr, 540, 950, 760, h("FFD98A"), .22 + .05 * math.sin(t * 1.6))
    for i in range(26): random.seed(i); x = random.random() * 1080; y = (random.random() * 1900 - t * (18 + 26 * random.random())) % 1900; glow(cr, x, y, 10 + 12 * random.random(), h("FFE3A0"), .5 + .4 * math.sin(t * 2 + i))
    return comp(_H[0].copy(), s)
def s6(t, u, k):      # daylight, off to work
    bg = back(lambda cr: (cam(cr, 1.16 + .10 * k, 540, 1150), mosque(cr, t, 1400)), 5); s, cr = surf(); st = abs(math.sin(t * 5.2)) * 13
    mum(cr, 540, 930 - st, 1.62, t, 0, tilt=.02 * math.sin(t * 5.2), turn=.22, lid=blink(u, [.9, 2.2]), look=(.35, 0), smile=.5, mo=mo(t), mw=.85, brow=(6, 5)); dust(cr, t, 20, .5); return comp(bg, s)
_B = [None]
def s7(t, u, k):      # after the prayer, he says it himself; the mouth follows the recording
    if _B[0] is None: _B[0] = back(lambda cr: (cam(cr, 1.3, 420, 800), living(cr, 17., 1500, 0, 372), tint(cr, "FFB070", .12)), 14)
    i = t * 30; E = J["env"]; e = lambda j: E[max(0, min(len(E) - 1, int(j)))]; m = .25 * e(i - 1) + .5 * e(i) + .25 * e(i + 1)
    s, cr = surf(); glow(cr, 540, 760, 620, h("FFE3A0"), .5); cam(cr, 1.0 + .04 * k, 540, 760)
    mum(cr, 540, 720 + 2 * math.sin(t * 1.5), 1.55, t, math.sin(t * 1.5), tilt=.025 * math.sin(t * .9), turn=.06, pitch=-.10, lid=max(.30, blink(u, [1.9, 4.6])), look=(0, -.35), smile=.12, mo=mo(t, .40), mw=.82, brow=(5, 2)); dust(cr, t, 26, .5); return comp(_B[0].copy(), s)
def s8(t, u, k):
    bg = back(lambda cr: (cam(cr, 1.35, 300, 800), living(cr, t, 1500, 0, 400)), 12); s, cr = surf(); cam(cr, 1.02 + .05 * k, 540, 1000); glow(cr, 540, 900, 620, h("FFF0B8"), .7)
    mum(cr, 540, 1010 + 4 * math.sin(t * 2), 1.95, t, math.sin(t * 2), tilt=.03 * math.sin(t * 1.2), turn=.08, lid=blink(u, [1.0, 2.9, 4.4]), smile=.6, mo=mo(t), mw=.85, brow=(8, 6)); dust(cr, t, 26, .6); return comp(bg, s)
SH = [(0, s2), (C[1], s1), (C[2], s3), (C[3], s3b), (C[4], s7), (C[5], s4), (C[6], s6), (C[7], s8), (99, None)]
AR = ["اللَّهُمَّ إِنِّي أَسْأَلُكَ", "عِلْمًا نَافِعًا،", "وَرِزْقًا طَيِّبًا،", "وَعَمَلًا مُتَقَبَّلًا"]; TL = ["Allahumma inni as’aluka", "‘ilman nafi‘an,", "wa rizqan tayyiban,", "wa ‘amalan mutaqabbalan"]
EN = ["O Allah, I ask You for", "useful knowledge,", "good provision,", "and accepted deeds."]
def card(d, t, st):
    DK = (16, 30, 46); HI = (52, 62, 66); G_, W_, M_ = (246, 208, 112), (255, 252, 240), (127, 224, 200)
    d.rounded_rectangle((50, 436, 1030, 1700), 44, fill=DK + (255,), outline=(240, 201, 106, 255), width=4)
    for i in range(4):
        on = seg(t, st[i] - .06, st[i] + .2); now = on > .5 and (i == 3 or t < st[i + 1] - .06) and t < C[6] - .3; y = 558 + i * 284; B = HI if now else DK
        if now: d.rounded_rectangle((84, y - 106, 996, y + 170), 28, fill=HI + (255,), outline=G_ + (255,), width=3)
        d.text((540, y - 12), AR[i], font=AM(88), fill=mx(mx(B, W_, .5), G_ if now else W_, on), anchor="mm", direction="rtl", language="ar"); d.text((540, y + 88), TL[i], font=F(40, "Poppins-SemiBold"), fill=mx(mx(B, M_, .5), M_, on), anchor="mm"); d.text((540, y + 136), EN[i], font=F(42, "Poppins-SemiBold"), fill=mx(mx(B, W_, .45), W_, on), anchor="mm")
    d.text((540, 1656), "Sunan Ibn Majah 925 · Sahih", font=F(34, "Poppins-SemiBold"), fill=G_, anchor="mm")
def overlay(im, t):
    d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle((42, 92, 1038, 306), 34, fill=(13, 20, 43, 238), outline=(240, 201, 106, 255), width=4)
    for y, s, c, z in ((162, "WORRIED ABOUT RIZQ?", (255, 255, 255), 70), (246, "SAY THIS DU’A AFTER FAJR", (240, 201, 106), 58)): d.text((540, y), s, font=F(z), fill=c, anchor="mm")
    if C[4] <= t < C[5]:     # his words, large, one part at a time
        a = J["a1"]; j = 0 if t < a[2] - .15 else 1 if t < a[3] - .15 else 2; DK = (16, 30, 46); G_, W_, M_ = (246, 208, 112), (255, 252, 240), (127, 224, 200)
        d.rounded_rectangle((50, 1040, 1030, 1720), 44, fill=DK + (255,), outline=G_ + (255,), width=4); ar = lambda y, i, z, c: d.text((540, y), AR[i], font=AM(z), fill=c, anchor="mm", direction="rtl", language="ar"); tx = lambda y, q, z, c: d.text((540, y), q, font=F(z, "Poppins-SemiBold"), fill=c, anchor="mm")
        if j == 0: q = t >= a[1] - .05; ar(1160, 0, 98, W_ if q else G_); ar(1308, 1, 98, G_ if q else W_); tx(1430, "Allahumma inni as’aluka", 44, M_); tx(1486, "‘ilman nafi‘an,", 44, M_); tx(1562, "O Allah, I ask You for useful knowledge,", 42, W_)
        else: ar(1230, j + 1, 132, G_); tx(1404, TL[j + 1], 54, M_); tx(1490, EN[j + 1], 54, W_)
        tx(1660, "Sunan Ibn Majah 925 · Sahih", 34, G_)
    if C[5] <= t < C[6]:
        card(d, t, A0); f = F(50); q = "SAY IT WITH ME"; w = d.textlength(q, font=f) / 2; d.rounded_rectangle((540 - w - 36, 334, 540 + w + 36, 416), 30, fill=(246, 208, 112, 255)); d.text((540, 375), q, font=f, fill=(16, 30, 46, 255), anchor="mm")
    c = [x for x in CAP if x[0] - .05 <= t < x[1]]
    if c:
        a, _, tx, ts = c[0]; f = F(64); w = tx.split(" "); fo = lambda q: SAW if "ﷺ" in q else f; wd = lambda q: d.textlength(q, font=fo(q)); sp = d.textlength(" ", font=f); L, cur, cw = [], [], 0
        for j, q in enumerate(w):
            if cur and cw + sp + wd(q) > 850: L.append((cur, cw)); cur, cw = [], 0
            cw += wd(q) + (sp if cur else 0); cur.append(j)
        L.append((cur, cw)); y = 392
        for l, W in L:
            d.rounded_rectangle((540 - W / 2 - 34, y - 46, 540 + W / 2 + 34, y + 46), 26, fill=(13, 20, 43, 228)); x = 540 - W / 2
            for j in l: on = t >= ts[j] - .05; now = on and (j + 1 >= len(ts) or t < ts[j + 1] - .05); d.text((x, y - (6 if "ﷺ" in w[j] else 0)), w[j], font=fo(w[j]), fill=(250, 208, 110) if now else (255, 255, 255, 255 if on else 110), anchor="lm"); x += wd(w[j]) + sp
            y += 92
    ref(d, t, C[3] + .15, C[4], "After Fajr · Sunan Ibn Majah 925", "Graded sahih (Darussalam)")
    d.text((540, 1810), "QURAN EXPLAINED SIMPLY", font=F(30), fill=(255, 236, 190, 190), anchor="mm", stroke_width=2, stroke_fill=(60, 30, 20, 120)); return im
def frame(t):
    i = max(j for j, x in enumerate(SH) if x[0] <= t + 1e-6); a, fn = SH[i]; b = min(SH[i + 1][0], D); im = fn(t, t - a, cl((t - a) / (b - a))); im.putalpha(255); return overlay(Image.alpha_composite(im, vignette()), t).convert("RGB")
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = list(map(float, sys.argv[3:]))
        with Pool(2) as P: I = P.map(frame, ts)
        c = 5; r = (len(I) + c - 1) // c; z = (432, 768); o = Image.new("RGB", (z[0] * c, z[1] * r)); [o.paste(i.resize(z), (z[0] * (j % c), z[1] * (j // c))) for j, i in enumerate(I)]; o.save(sys.argv[2], quality=90)
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", sys.argv[2], "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[3]], stdin=subprocess.PIPE)
        with Pool(2) as P:
            for im in P.imap(frame, [i / 30 for i in range(int(D * 30))], chunksize=6): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()
