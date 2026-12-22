"""'His Son Kept Saving Him a Seat' (Sahih al-Bukhari 1968), cinematic 2D, Sarah voice.
python3 seat.py audio | stills out.jpg t... | render out.mp4"""
import sys, subprocess, random, json, math
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import cast3 as C
from cast3 import *
from gentle import surf, img, blur, vg, rr, dust, cam, F, vignette
from nappy import living, back, comp, SAW
from durood import dad, boy, BAJU, GOLD

W = "seat_lines"; SR = 48000
GAP = [.15, .30, .40, .65, .35, .75, .30, .85, .25, .30, .75, .40]
if len(sys.argv) > 1 and sys.argv[1] == "audio":
    import soundfile as sf
    t = 0; T = []; L = []
    for i, g in enumerate(GAP):
        x, _ = sf.read(f"{W}/l{i:02d}.wav"); t += g; T.append((round(t, 3), round(t + len(x) / SR, 3))); L.append(x); t += len(x) / SR
    D = t + 1.2; m = np.zeros(int(D * SR))
    for (a, b), x in zip(T, L): i = int(a * SR); m[i:i + len(x)] += x
    rng = np.random.default_rng(3); tt = np.arange(len(m)) / SR
    # soft low room tone so the gaps are not dead air
    n = rng.standard_normal(len(m)); from scipy.signal import butter, sosfilt
    m += sosfilt(butter(2, [80, 400], "band", fs=SR, output="sos"), n) * .004
    # chair scrape when Dad carries the chair back (line 8)
    a0 = T[8][0] + .15; env = np.clip((tt - a0) / .08, 0, 1) * np.clip((a0 + .7 - tt) / .3, 0, 1)
    m += sosfilt(butter(2, [300, 2400], "band", fs=SR, output="sos"), n) * env * .05 * (1 + .5 * np.sin(tt * 90))
    sf.write(f"{W}/raw.wav", m, SR); json.dump(dict(T=T, D=D), open("seat_T.json", "w"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", "seat_mix.wav"]); print(D, T); sys.exit()

J = json.load(open("seat_T.json")); T = J["T"]; D = J["D"]
WOOD, WDK, CUP = h("A9714A"), h("7A4E31"), h("E9F2F7")

# ---------- objects ----------
def chair(cr, x, y, s, flip=1):
    cr.save(); cr.translate(x, y); cr.scale(s * flip, s)
    for lx in (-70, 70): cr.rectangle(lx - 9, -10, 18, 200); paint(cr, WDK, lw=3)
    cr.rectangle(56, -330, 20, 330); paint(cr, WDK, lw=3)
    rr(cr, 40, -340, 60, 260, 14); paint(cr, WOOD, lw=3.2)
    rr(cr, -96, -26, 192, 40, 12); paint(cr, WOOD, lw=3.2, hi=1.15); cr.restore()
def table(cr, x, y, s, plates=3):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for lx in (-330, 330): cr.rectangle(lx - 16, 0, 32, 330); paint(cr, WDK, lw=3)
    rr(cr, -400, -40, 800, 56, 16); paint(cr, WOOD, lw=3.4, hi=1.12)
    for i in range(plates): px = -240 + i * 240; ell(cr, px, -42, 78, 15); paint(cr, h("FFFDF6"), lw=3); ell(cr, px, -44, 46, 8); cr.set_source_rgb(*h("F1E6CF")); cr.fill()
    cr.restore()
def cup(cr, x, y, s):
    cr.save(); cr.translate(x, y); cr.scale(s, s); path(cr, [(-30, -70), (30, -70), (24, 0), (-24, 0)], ten=.05); paint(cr, CUP, lw=3)
    cr.arc(36, -38, 16, -1.6, 1.6); cr.set_source_rgb(*sh(CUP, .6)); cr.set_line_width(7); cr.stroke(); cr.restore()
def phone(cr, x, y, s, down=1., glow_=0.):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rr(cr, -70, -130, 140, 260, 22); paint(cr, h("2A2C36"), lw=3)
    if down < .5:
        rr(cr, -60, -118, 120, 236, 16); cr.set_source_rgb(*mix(h("9FD3F2"), h("2A2C36"), down * 2)); cr.fill()
        if glow_: glow(cr, 0, 0, 220, h("BFE6FF"), glow_)
    else:
        ell(cr, 30, -90, 12, 12); cr.set_source_rgb(*h("55586A")); cr.fill()
    cr.restore()
def evening(cr, t, dark=.55, lamp=.8, floor=1500, door=False):
    living(cr, t, floor, 0, 55, door)
    cr.save(); cr.rectangle(80, 450, 380, 480); cr.clip(); vg(cr, 440, 940, "0E1838", "2A3060"); ell(cr, 330, 560, 40, 40); cr.set_source_rgb(*h("FFF4D0")); cr.fill()
    for i in range(14): random.seed(i + 40); ell(cr, 90 + random.random() * 360, 460 + random.random() * 300, 3, 3); cr.set_source_rgba(1, 1, 1, .5 + .4 * math.sin(t * 2 + i)); cr.fill()
    cr.restore(); cr.set_source_rgb(*h("FFFAF0")); cr.rectangle(262, 445, 14, 490); cr.rectangle(80, 680, 380, 14); cr.fill()
    cr.set_source_rgba(.07, .09, .22, dark); cr.rectangle(-400, -200, 1900, 2400); cr.fill()
    if lamp: glow(cr, 560, 980, 820, h("FFC978"), .55 * lamp)
def dining(cr, t, seat="table", dark=.55, cupon=True, k=0.):
    """the dinner table, the empty seat beside the boy's"""
    evening(cr, t, dark)
    if seat == "wall": chair(cr, 980, 1330, .95, -1)
    elif seat == "moving": chair(cr, lerp(980, 760, k), lerp(1330, 1420, k), lerp(.95, 1.15, k), -1)
    table(cr, 470, 1450, 1.05)
    if seat == "table": chair(cr, 760, 1420, 1.15, -1); (cupon and cup(cr, 770, 1384, 1.1))

# ---------- shots (u = seconds into shot, k = 0..1) ----------
def s1(t, u, k):      # hook: the boy, the empty seat beside him
    bg = back(lambda cr: (cam(cr, 1.05 + .04 * k, 540, 1100), dining(cr, t)), 4); s, cr = surf(); cam(cr, 1.0 + .06 * k, 540, 1150)
    boy(cr, 250, 1200, 1.25, t, math.sin(t * 2), tilt=.05, turn=.45, lid=blink(u, [1.2, 3.6]), look=(.8, .1), smile=.55, low=.12, brow=(9, 6))
    dust(cr, t, 18, .4); return comp(bg, s)
def s2(t, u, k):      # Dad on the phone, in the doorway, turned away
    bg = back(lambda cr: (cam(cr, 1.12, 700, 900), evening(cr, t, .45, .5, 1500, True)), 8); s, cr = surf(); cam(cr, 1.0 + .05 * k, 600, 1000)
    dad(cr, 760, 950, 1.30, t, math.sin(t * 1.6), tilt=-.04, turn=-.75, lid=blink(u, [1.5, 4.0]), look=(-.6, .4), smile=.05, mo=.12 * abs(math.sin(t * 9)), brow=(2, 1))
    phone(cr, 628, 1010, .42, 0, .4)
    boy(cr, 220, 1420, 1.0, t, 0, turn=.6, lid=blink(u, [2.2]), look=(.9, -.6), smile=.2, low=.1, brow=(9, 4))
    dust(cr, t, 14, .4); return comp(bg, s)
def s3(t, u, k):      # alone at the table
    bg = back(lambda cr: (cam(cr, 1.0 + .03 * k, 540, 1100), dining(cr, t, dark=.62)), 3); s, cr = surf(); cam(cr, 1.0 + .08 * k, 380, 1200)
    boy(cr, 250, 1220, 1.25, t, .3 * math.sin(t * 1.4), tilt=.10, turn=.2, pitch=.6, lid=max(.35, blink(u, [1.4])), look=(.2, .8), smile=-.25, low=.1, brow=(10, -2))
    return comp(bg, s)
def s4(t, u, k):      # the chair is back against the wall. "It's okay, Abi."
    bg = back(lambda cr: (cam(cr, 1.0, 540, 1100), dining(cr, t, "wall", .6, False)), 3); s, cr = surf(); cam(cr, 1.0 + .05 * k, 400, 1150)
    boy(cr, 300, 1180, 1.32, t, .4 * math.sin(t * 1.6), tilt=-.03, turn=.15, lid=blink(u, [2.0, 4.0]), look=(.3, .1), smile=.3, low=.1, brow=(11, 2))
    return comp(bg, s)
_E = [None]
def s5(t, u, k):      # the hadith: nobody shown. The empty table, the lamp.
    s, cr = surf(); cam(cr, 1.0 + .14 * k, 600, 1250); dining(cr, t, "table", .5, True); dust(cr, t, 22, .5)
    cr.set_source_rgba(.04, .08, .14, .35); cr.paint(); return img(s)
def s7(t, u, k):      # phone face down
    s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1100); vg(cr, -100, 2100, "2D2433", "3A2A2A")
    glow(cr, 540, 900, 900, h("FFC978"), .45); cr.rectangle(-400, 1100, 1900, 1200); cr.set_source_rgb(*WOOD); cr.fill()
    for i in range(9): cr.rectangle(-400, 1140 + i * 90, 1900, 3); cr.set_source_rgba(*WDK, .5); cr.fill()
    f = seg(u, .5, 1.6); cr.save(); cr.translate(540, lerp(1000, 1380, f)); cr.scale(1, lerp(1, .55, f)); phone(cr, 0, 0, 1.6, f, .7 * (1 - f)); cr.restore()
    return img(s)
def s8(t, u, k):      # the chair comes back to the table
    s, cr = surf(); cam(cr, 1.0 + .04 * k, 600, 1200); dining(cr, t, "moving", .5, False, seg(u, .1, 1.8)); return img(s)
def s9(t, u, k):      # Dad sits first; the boy lights up
    bg = back(lambda cr: (cam(cr, 1.05, 540, 1100), evening(cr, t, .40, 1.0)), 5); s, cr = surf(); cam(cr, 1.0 + .05 * k, 540, 1150)
    j = spring(u - .3, 1.0, 4)
    dad(cr, 760, 1080, 1.28, t, math.sin(t * 1.8), tilt=.03, turn=-.45, lid=blink(u, [1.6]), look=(-.7, .2), smile=.85, brow=(5, 4))
    boy(cr, 290, 1210, 1.22, t, math.sin(t * 2), tilt=.06 * j, turn=.45, lid=blink(u, [.9, 2.4]), look=(.8, -.4), smile=lerp(.2, 1.0, cl(j)), low=.14, brow=(8, 8))
    table(cr, 520, 1560, 1.05); return comp(bg, s)
def s10(t, u, k):     # both, at you
    bg = back(lambda cr: (cam(cr, 1.08, 540, 1100), evening(cr, t, .35, 1.0)), 6); s, cr = surf(); cam(cr, 1.02 + .04 * k, 540, 1150)
    dad(cr, 745, 1000, 1.36, t, math.sin(t * 2), tilt=-.03, turn=-.12, lid=blink(u, [1.1, 2.9]), smile=.9, brow=(6, 5))
    boy(cr, 345, 1190, 1.26, t, math.sin(t * 2 + 1), tilt=.05, turn=.05, lid=blink(u, [1.6]), low=.14, smile=.95, mo=.15, brow=(8, 8))
    table(cr, 540, 1600, 1.05); dust(cr, t, 20, .5); return comp(bg, s)
s0 = lambda i: T[i][0] - .08
SH = [(0, s1), (s0(2), s2), (s0(3), s3), (s0(4), s4), (s0(5), s5), (s0(7), s7), (s0(8), s8), (s0(9), s9), (s0(10), s10), (99, None)]
CAP = ["Every night, he saved his dad a seat.", "Every night, it stayed empty.", "Dad was at work. Then on the phone. Then… next time.", "One night, the boy stopped asking.",
       "He pushed the chair back to the wall: “It’s okay, Abi. You’re busy.”", "“Your Lord has a right over you. Your body has a right over you. And your family has a right over you.”",
       "The Prophet ﷺ said: “He spoke the truth.”", "The next evening, Dad put his phone face down.", "He carried the chair back to the table.", "And this time, he sat down first.",
       "Who’s saving you a seat tonight?", "Send this to someone who needs it."]
def caption(d, t):
    i = max([j for j, (a, b) in enumerate(T) if a - .05 <= t] or [0]); a, b = T[i]
    if t > b + (.9 if i + 1 >= len(T) else T[i + 1][0] - b): return
    f = F(60); ws = CAP[i].split(" "); fo = lambda q: SAW if "ﷺ" in q else f; wd = lambda q: d.textlength(q, font=fo(q)); sp = d.textlength(" ", font=f)
    lines, cur, cw = [], [], 0
    for q in ws:
        if cur and cw + sp + wd(q) > 860: lines.append((cur, cw)); cur, cw = [], 0
        cw += wd(q) + (sp if cur else 0); cur.append(q)
    lines.append((cur, cw)); y = 392 if i != 5 else 560
    for L, Wd in lines:
        d.rounded_rectangle((540 - Wd / 2 - 32, y - 44, 540 + Wd / 2 + 32, y + 44), 24, fill=(13, 20, 43, 226)); x = 540 - Wd / 2
        for q in L: d.text((x, y - (6 if "ﷺ" in q else 0)), q, font=fo(q), fill=(250, 208, 110) if i in (5, 6, 10) else (255, 255, 255), anchor="lm"); x += wd(q) + sp
        y += 90
def ref(d, t, a0, b0, l1, l2, y=1500):
    if a0 < t < b0:
        a = int(255 * seg(t, a0, a0 + .4)); d.rounded_rectangle((150, y, 930, y + 134), 28, fill=(13, 20, 43, int(a * .92)), outline=(240, 201, 106, a), width=3)
        d.text((540, y + 46), l1, font=F(40), fill=(240, 201, 106, a), anchor="mm"); d.text((540, y + 98), l2, font=F(28, "Poppins-SemiBold"), fill=(255, 255, 255, a), anchor="mm")
def overlay(im, t):
    d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle((42, 92, 1038, 306), 34, fill=(13, 20, 43, 238), outline=(240, 201, 106, 255), width=4)
    for y, s_, c, z in ((160, "HE SAVED HIS DAD A SEAT", (255, 255, 255), 58), (244, "EVERY SINGLE NIGHT", (240, 201, 106), 46)): d.text((540, y), s_, font=F(z), fill=c, anchor="mm")
    caption(d, t)
    ref(d, t, T[5][0] + .3, T[7][0] - .1, "Sahih al-Bukhari 1968", "Salman to Abu ad-Darda, radiyallahu anhuma")
    if t < T[2][0]: d.text((540, 1700), "A story", font=F(30, "Poppins-SemiBold"), fill=(255, 255, 255, 170), anchor="mm")
    d.text((540, 1810), "QURAN EXPLAINED SIMPLY", font=F(30), fill=(255, 236, 190, 190), anchor="mm", stroke_width=2, stroke_fill=(60, 30, 20, 120)); return im
def frame(t):
    i = max(j for j, x in enumerate(SH) if x[0] <= t + 1e-6); a, fn = SH[i]; b = min(SH[i + 1][0], D); im = fn(t, t - a, cl((t - a) / max(b - a, .01))); im.putalpha(255)
    return overlay(Image.alpha_composite(im, vignette()), t).convert("RGB")
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = list(map(float, sys.argv[3:]))
        with Pool(4) as P: I = P.map(frame, ts)
        c = 6; r = (len(I) + c - 1) // c; z = (360, 640); o = Image.new("RGB", (z[0] * c, z[1] * r)); [o.paste(i.resize(z), (z[0] * (j % c), z[1] * (j // c))) for j, i in enumerate(I)]; o.save(sys.argv[2], quality=90)
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", "seat_mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", sys.argv[2]], stdin=subprocess.PIPE)
        with Pool(4) as P:
            for im in P.imap(frame, [i / 30 for i in range(int(D * 30))], chunksize=6): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()
