"""Thirsty dog (Sahih al-Bukhari 2363) - MOTION PROOF, shots 1-3 (~19 s). Private preview only.
G-STORY-PILOT-TONIGHT. 2D engine, stylised historical desert. Anonymous traveller (not a prophet/companion), original dog.
Narrator: Munsit Yousef. No music: synthesised wind + panting."""
import sys, os, math, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from chibi import *
from mature import MaturePerson

OUT = "/home/claude/dog/thirsty_dog_proof.mp4"; FPS = 30; SR = 48000; D = "/home/claude/dog"
NAR = {"v0": 0.6, "v1": 5.4, "v2": 12.4}; TOTAL = 19.6
CLOTH = h("D9C7A3")
MAN = MaturePerson("husband", 4, shirt=CLOTH, plaid=CLOTH, trousers=CLOTH, hair=h("2B1E16"), beard=h("2B1E16"))

def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def topil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
def cam(cr, cx, cy, z): cr.translate(VW / 2, VH / 2); cr.scale(z, z); cr.translate(-cx, -cy)
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)

def desert(cr, t):
    g = cairo.LinearGradient(0, -400, 0, 1150); g.add_color_stop_rgb(0, 0.98, 0.80, 0.45); g.add_color_stop_rgb(1, 1.0, 0.93, 0.74)
    cr.rectangle(-2000, -2000, 5000, 3200); cr.set_source(g); cr.fill()
    for r, a in ((260, 0.10), (190, 0.16), (130, 1.0)):                       # sun + glow
        ell(cr, 820, 200, r, r); col(cr, (1, 0.97, 0.80), a); cr.fill()
    for k, (yb, c) in enumerate(((1050, h("E7B77A")), (1150, h("D9A262")), (1260, h("C98E4E")))):
        cr.new_path(); cr.move_to(-2000, yb)
        for x in range(-2000, 3001, 100): cr.line_to(x, yb - 60 * math.sin(x / (380 + 90 * k) + k))
        cr.line_to(3000, 3000); cr.line_to(-2000, 3000); cr.close_path(); col(cr, c); cr.fill()
    for i in range(6):                                                          # heat shimmer
        y = 1000 + i * 14; ph = t * 3 + i
        cr.new_path(); cr.move_to(-200, y)
        for x in range(-200, 1400, 40): cr.line_to(x, y + 3 * math.sin(x / 50 + ph))
        col(cr, (1, 1, 1), 0.10); cr.set_line_width(3); cr.stroke()

def mud(cr, x, y, w):
    ell(cr, x, y, w, w * 0.28); fill_ink(cr, h("8A5A34"), lw=6)
    for i in range(7):
        a = i * 0.9; stroke(cr, [(x + math.cos(a) * w * 0.2, y + math.sin(a) * w * 0.06), (x + math.cos(a) * w * 0.8, y + math.sin(a) * w * 0.22)], c=h("5E3A20"), lw=4)
    ell(cr, x - w * 0.2, y + 2, w * 0.25, w * 0.06); col(cr, (0.55, 0.40, 0.28), 0.8); cr.fill()

def well(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for sx in (-1, 1): rr(cr, sx * 150 - 14, -330, 28, 230, 8); fill_ink(cr, h("8B5A2B"), lw=6)
    rr(cr, -175, -345, 350, 26, 10); fill_ink(cr, h("8B5A2B"), lw=6)
    stroke(cr, [(0, -320), (0, -170)], c=h("6B4A2A"), lw=5)
    rr(cr, -22, -175, 44, 40, 8); fill_ink(cr, h("7A6A55"), lw=6)                 # bucket
    rr(cr, -190, -130, 380, 150, 30); fill_ink(cr, h("B9A58A"))
    for r in range(3):
        for c_ in range(5):
            rr(cr, -180 + c_ * 74 + (r % 2) * 30, -120 + r * 46, 66, 38, 8); col(cr, (0.55, 0.47, 0.38), 0.35); cr.fill()
    ell(cr, 0, -130, 190, 34); fill_ink(cr, h("4A3A2E"))
    cr.restore()

def dog(cr, x, y, s, t, pant=1.0, head_down=0.0, face=1):
    """Lean desert dog in 3/4 side view. face=1 looks right."""
    cr.save(); cr.translate(x, y); cr.scale(s * face, s)
    br = math.sin(t * 14) * 4 * pant                                           # fast panting breath
    fur, dark = h("C99A62"), h("9C6F3E")
    ell(cr, 0, 6, 170, 18); col(cr, (0, 0, 0), 0.15); cr.fill()
    for lx, ph in ((-110, 0), (-70, 1), (70, 0.5), (110, 1.5)):               # legs
        pill(cr, (lx, -110), (lx + 4, -8), 26, fur if lx in (-110, 70) else dark)
        ell(cr, lx + 12, -6, 20, 10); fill_ink(cr, dark, lw=5)
    cr.new_path(); cr.move_to(-150, -150); cr.curve_to(-210, -200 + math.sin(t * 3) * 10, -230, -250, -210, -270)  # tail
    col(cr, INK); cr.set_line_width(26); cr.stroke(); cr.new_path(); cr.move_to(-150, -150); cr.curve_to(-210, -200 + math.sin(t * 3) * 10, -230, -250, -210, -270); col(cr, fur); cr.set_line_width(16); cr.stroke()
    ell(cr, 0, -150 + br * 0.5, 165, 62 + br); fill_ink(cr, fur)                 # body (ribs show = thin)
    for i in range(4): stroke(cr, [(-20 + i * 26, -175), (-30 + i * 26, -125)], c=dark, lw=3)
    hy = -230 + head_down * 120; hxp = 150 + head_down * 30
    pill(cr, (110, -170), (hxp - 10, hy + 20), 60, fur)                        # neck
    cr.save(); cr.translate(hxp, hy); cr.rotate(0.25 * head_down)
    ell(cr, 0, 0, 62, 54); fill_ink(cr, fur)                                     # head
    rr(cr, 30, -8, 78, 46, 20); fill_ink(cr, fur)                                # snout
    ell(cr, 106, 4, 12, 10); col(cr, INK); cr.fill()                              # nose
    cr.new_path(); cr.move_to(-34, -36); cr.curve_to(-40, -80, 0, -84, 10, -46); cr.curve_to(-6, -10, -30, 10, -46, 20); cr.close_path(); fill_ink(cr, dark)   # floppy ear
    ell(cr, 18, -14, 10, 11); col(cr, INK); cr.fill(); ell(cr, 21, -17, 3.5, 3.5); col(cr, (1, 1, 1)); cr.fill()
    stroke(cr, [(6, -30), (30, -28)], lw=4)                                     # tired brow
    if pant > 0:                                                                 # open mouth + tongue
        op = 10 + 6 * (0.5 + 0.5 * math.sin(t * 14))
        cr.new_path(); cr.move_to(40, 30); cr.curve_to(70, 30 + op, 100, 30 + op, 108, 26); col(cr, h("5A2A2A")); cr.set_line_width(8); cr.stroke()
        ell(cr, 62, 44 + op * 0.8, 16, 22 + op * 0.6); fill_ink(cr, h("E98A9A"), lw=5)
    cr.restore(); cr.restore()

def turban(cr, x, y, s):
    cy = y + s * (-694.6) - s * 62
    ell(cr, x, cy, 100 * s, 52 * s); fill_ink(cr, h("F3EEE2"))
    for k in (-1, 0, 1): stroke(cr, [(x - 85 * s, cy + k * 14 * s - 6 * s), (x + 85 * s, cy + k * 14 * s + 6 * s)], c=h("CFC6B2"), lw=4)

def sweat(cr, x, y, s, t):
    for k, (dx, ph) in enumerate(((70, 0), (-75, 0.5))):
        p = (t * 0.8 + ph) % 1.0
        ex, ey = x + dx * s, y + s * (-720) + p * 60 * s
        cr.new_path(); cr.move_to(ex, ey - 16 * s); cr.curve_to(ex + 11 * s, ey, ex + 9 * s, ey + 12 * s, ex, ey + 12 * s); cr.curve_to(ex - 9 * s, ey + 12 * s, ex - 11 * s, ey, ex, ey - 16 * s)
        col(cr, (0.55, 0.80, 1.0), 0.9 * (1 - p)); cr.fill()

def man(cr, x, y, s, t, expr, look=(0, 0), arms=None, hot=False):
    MAN.draw(cr, x, y, s, t, expr, look=look, arms=arms)
    turban(cr, x, y, s)
    if hot: sweat(cr, x, y, s, t)

# ---------------- shots ----------------
def s1(t):   # 0-5.4 dog panting by dry mud, slow push-in
    u = ease(t / 5.4); s, cr = surf(); cam(cr, 560, 1250 - 40 * u, 1.55 + 0.25 * u); desert(cr, t)
    mud(cr, 640, 1440, 150); dog(cr, 470, 1470, 1.1, t, pant=1.0, head_down=0.15)
    return topil(s)
def s2(t):   # 5.4-8.8 traveller in the heat
    u = ease((t - 5.4) / 3.4); s, cr = surf(); cam(cr, 540, 1150, 1.05 + 0.15 * u); desert(cr, t)
    man(cr, 540, 1700, 0.95, t, "worried", look=(0, -0.2), arms={"R": [(40, 110), (20, -60)]}, hot=True)   # hand shading eyes
    return topil(s)
def s3(t):   # 8.8-12.4 he finds the well: relief
    u = ease((t - 8.8) / 3.6); s, cr = surf(); cam(cr, 600, 1180, 1.0 + 0.1 * u); desert(cr, t)
    well(cr, 760, 1560, 1.1); man(cr, 330, 1700, 0.9, t, "happy" if t > 10 else "worried", look=(0.6, 0.1), arms={"R": [(60, 110), (140, 150)]}, hot=t < 10.5)
    return topil(s)
def s4(t):   # 12.4-19.6 back up from the well, he sees the dog
    u = ease((t - 12.4) / 7.2); s, cr = surf(); cam(cr, 540 + 160 * u, 1300, 0.95 + 0.3 * u); desert(cr, t)
    well(cr, 180, 1540, 0.9); man(cr, 440, 1700, 0.85, t, "soft" if t > 15.5 else "neutral", look=(0.8, 0.3))
    mud(cr, 960, 1690, 120); dog(cr, 760, 1700, 0.8, t, pant=1.0, head_down=0.75 if (t % 2.4) < 1.4 else 0.3, face=1)
    return topil(s)

GF = "/usr/share/fonts/truetype/google-fonts/"; PB = GF + "Poppins-Bold.ttf"; PM = GF + "Poppins-Medium.ttf"
def F(p, sz): return ImageFont.truetype(p, sz)
def txt(d, xy, s_, f, fill, sw=6): d.text(xy, s_, font=f, fill=fill, anchor="mm", stroke_width=sw, stroke_fill=(30, 18, 10))
CAP = [(0.6, 3.9, "One small act of mercy..."), (2.4, 5.2, "...changed everything."), (5.4, 8.6, "A man walking in the desert"), (8.6, 12.2, "Then he found a well"),
       (12.4, 15.0, "He came back up..."), (15.0, 18.0, "...and saw a thirsty dog")]
def frame(t):
    im = (s1 if t < 5.4 else s2 if t < 8.8 else s3 if t < 12.4 else s4)(t).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    if t < 5.2:
        a = int(255 * clamp((t - 0.3) / 0.4))
        txt(d, (VW / 2, 260), "ONE SMALL ACT OF MERCY", F(PB, 64), (255, 255, 255, a), 7)
        txt(d, (VW / 2, 350), "CHANGED EVERYTHING", F(PB, 76), (255, 213, 74, int(255 * clamp((t - 2.4) / 0.4))), 7)
    for a_, b_, s_ in CAP:
        if a_ <= t < b_ and t >= 5.4: txt(d, (VW / 2, 1600), s_, F(PB, 56), (255, 255, 255, 255), 6)
    if t >= 18.0:
        a = int(255 * clamp((t - 18.0) / 0.4))
        txt(d, (VW / 2, 300), "WHAT DID HE DO NEXT?", F(PB, 70), (255, 213, 74, a), 7)
    txt(d, (VW / 2, 1760), "Sahih al-Bukhari 2363  \u00b7  Dramatisation", F(PM, 30), (255, 255, 255, 200), 3)
    d.text((VW / 2, 1868), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=(232, 194, 106, 230), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return im.convert("RGB")

def audio(out):
    n = int(TOTAL * SR); rng = np.random.default_rng(7)
    w = rng.standard_normal(n).astype(np.float32); w = np.convolve(w, np.ones(800) / 800, mode="same")
    w *= (0.6 + 0.4 * np.sin(np.arange(n) / SR * 0.7)) * 0.9                    # gusting desert wind
    o = w.astype(np.float32)
    tt = np.arange(n) / SR                                                       # dog panting: short breathy bursts at ~2.3 Hz
    pant = rng.standard_normal(n).astype(np.float32); pant = np.convolve(pant, np.ones(30) / 30, mode="same")
    env = np.clip(np.sin(2 * np.pi * 2.3 * tt), 0, 1) ** 3
    mask = ((tt < 5.4) | (tt > 12.4)).astype(np.float32)
    o += pant * env * mask * 0.6
    o *= 0.35
    for k, st in NAR.items():
        v = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'{D}/{k}.wav', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
        i = int(st * SR); o[i:i + len(v)] += v[:n - i]
    fl = int(0.8 * SR); o[:fl] *= np.linspace(0, 1, fl); o[-fl:] *= np.linspace(1, 0, fl)
    o.tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32", '-af', 'loudnorm=I=-15:TP=-1.5', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(x)).resize((360, 640)) for x in sys.argv[3:]]
        sh = Image.new("RGB", (360 * len(ims), 640))
        for k, m in enumerate(ims): sh.paste(m, (k * 360, 0))
        sh.save(sys.argv[2], quality=88)
    else:
        audio(D + "/mix.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", D + "/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); r = p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print(r)
