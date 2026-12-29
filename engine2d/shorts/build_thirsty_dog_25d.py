"""Thirsty dog (Sahih al-Bukhari 2363) - 2.5D cinematic PROOF (~11 s). ChatGPT G-C318 direction.
Painterly layered scenes with parallax, warm backlight, haze and dust, no outlines.
Anonymous non-sacred traveller shown as backlit silhouette only. Original dog. Private preview."""
import sys, os, math, subprocess
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VW, VH, FPS, SR = 1080, 1920, 30, 48000
OUT = "/home/claude/dog/thirsty_dog_25d_proof.mp4"; D = "/home/claude/dog"
NAR = {"hook": 0.5, "v2": 4.7}; TOTAL = 10.8
rng = np.random.default_rng(3)
GRAIN = (rng.standard_normal((VH // 2, VW // 2)) * 7).astype(np.int16)

def rgb(hx, a=1.0): return (int(hx[0:2], 16) / 255, int(hx[2:4], 16) / 255, int(hx[4:6], 16) / 255, a)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); return s, cairo.Context(s)
def topil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).copy()
def lin(cr, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c in stops: g.add_color_stop_rgba(o, *c)
    cr.set_source(g)
def rad(cr, x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, c in stops: g.add_color_stop_rgba(o, *c)
    cr.set_source(g)

# ---------------- painterly layers ----------------
def sky(cr, sunx, suny):
    cr.rectangle(0, 0, VW, VH); lin(cr, 0, 0, 0, VH, [(0, rgb("F6B66A")), (0.45, rgb("FBD9A0")), (1, rgb("F2C58C"))]); cr.fill()
    cr.rectangle(0, 0, VW, VH); rad(cr, sunx, suny, 10, 900, [(0, rgb("FFF6DA", 1)), (0.08, rgb("FFE7B0", 0.9)), (0.4, rgb("FFC97A", 0.35)), (1, rgb("FFC97A", 0))]); cr.fill()

def dune(cr, base, amp, wl, ph, top, bot, shift):
    cr.new_path(); cr.move_to(-200, VH + 200)
    for x in range(-200, VW + 260, 30):
        xx = x + shift
        y = base - amp * math.sin(xx / wl + ph) - amp * 0.35 * math.sin(xx / (wl * 0.43) + ph * 1.7)
        cr.line_to(x, y)
    cr.line_to(VW + 260, VH + 200); cr.close_path()
    lin(cr, 0, base - amp * 1.4, 0, base + 500, [(0, top), (1, bot)]); cr.fill()

def rocks(cr, shift, y0, scale, dark=0.0):
    for i, (rx, rw, rh) in enumerate(((60, 260, 140), (330, 170, 90), (820, 320, 170), (1120, 200, 110))):
        x = rx + shift; cr.new_path()
        cr.move_to(x - rw / 2, y0); cr.curve_to(x - rw / 2, y0 - rh * 0.8, x - rw * 0.1, y0 - rh * 1.1, x + rw * 0.15, y0 - rh)
        cr.curve_to(x + rw * 0.45, y0 - rh * 0.9, x + rw / 2, y0 - rh * 0.4, x + rw / 2, y0); cr.close_path()
        lin(cr, x, y0 - rh, x, y0, [(0, rgb("8A5A36")), (1, rgb("3E2618"))]); cr.fill()
        cr.new_path(); cr.move_to(x - rw * 0.1, y0 - rh * 1.05); cr.curve_to(x + rw * 0.2, y0 - rh * 1.0, x + rw * 0.4, y0 - rh * 0.8, x + rw * 0.46, y0 - rh * 0.4)
        cr.set_source_rgba(1, 0.83, 0.55, 0.55); cr.set_line_width(6); cr.stroke()                  # warm rim light

def well(cr, x, y, s, light_from_right=True):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for sx in (-1, 1):                                                                            # timber posts
        cr.rectangle(sx * 150 - 12, -330, 24, 230); lin(cr, -12, 0, 12, 0, [(0, rgb("3A2414")), (1, rgb("7A4E2A"))]); cr.fill()
    cr.rectangle(-175, -350, 350, 22); lin(cr, 0, -350, 0, -328, [(0, rgb("9A6A3A")), (1, rgb("4A2E18"))]); cr.fill()
    cr.set_source_rgba(0.25, 0.17, 0.10, 1); cr.set_line_width(4); cr.move_to(0, -330); cr.line_to(0, -190); cr.stroke()
    cr.new_path(); cr.move_to(-195, -130); cr.curve_to(-195, -95, 195, -95, 195, -130); cr.line_to(195, 0); cr.curve_to(195, 32, -195, 32, -195, 0); cr.close_path()
    lin(cr, -195, 0, 195, 0, [(0, rgb("5C4630")), (0.6, rgb("9C8260")), (1, rgb("C9AE84"))]); cr.fill()
    for r in range(3):
        for c in range(6):
            cr.rectangle(-188 + c * 64 + (r % 2) * 30, -108 + r * 40, 2, 34); cr.set_source_rgba(0.2, 0.14, 0.08, 0.35); cr.fill()
        cr.rectangle(-190, -112 + r * 40, 380, 2); cr.set_source_rgba(0.2, 0.14, 0.08, 0.3); cr.fill()
    cr.save(); cr.scale(1, 0.18); cr.arc(0, -130 / 0.18, 195, 0, 2 * math.pi); cr.restore()
    rad(cr, 0, -130, 20, 200, [(0, rgb("120B06")), (1, rgb("3A2A1C"))]); cr.fill()
    cr.restore()

def traveller(cr, x, y, s, t, facing=1, arm_reach=0.0):
    """Backlit silhouette: robe, turban, cloth moving in wind. y = feet."""
    cr.save(); cr.translate(x, y); cr.scale(s * facing, s)
    dark = rgb("2A1A10"); w = math.sin(t * 2.6)
    cr.new_path()                                                                                   # robe: broad shoulders, flared hem
    cr.move_to(-92, -540); cr.curve_to(-110, -420, -120, -220, -150 - 12 * w, 0)
    cr.curve_to(-70, 12, 60, 12, 140 + 16 * w, -2); cr.curve_to(112, -220, 104, -420, 92, -540)
    cr.curve_to(70, -572, -70, -572, -92, -540); cr.close_path(); cr.set_source_rgba(*dark); cr.fill()
    cr.rectangle(-22, -600, 44, 50); cr.fill()                                                         # neck
    cr.save(); cr.scale(0.86, 1); cr.arc(0, -640, 50, 0, 2 * math.pi); cr.restore(); cr.fill()          # head
    cr.save(); cr.scale(1, 0.55); cr.arc(0, -682 / 0.55, 60, 0, 2 * math.pi); cr.restore(); cr.fill()   # turban
    cr.new_path(); cr.move_to(40, -670); cr.curve_to(80 + 16 * w, -640, 96 + 20 * w, -580, 84 + 24 * w, -520); cr.line_to(70, -524); cr.curve_to(80, -590, 70, -630, 34, -650); cr.close_path(); cr.fill()
    cr.new_path(); cr.move_to(-90, -520); cr.curve_to(-120, -430, -126, -360, -118, -300); cr.set_line_width(46); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()   # far arm
    ax = 62 + 120 * arm_reach                                                                       # arm
    cr.new_path(); cr.move_to(88, -520); cr.curve_to(110, -430, ax + 40, -380 + 60 * arm_reach, ax + 50, -310 + 80 * arm_reach); cr.set_line_width(46); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.set_source_rgba(1, 0.80, 0.5, 0.85); cr.set_line_width(5)                                     # rim light on the sun side
    cr.new_path(); cr.arc(0, -640, 46, -1.5, 0.6); cr.stroke()
    cr.new_path(); cr.move_to(92, -540); cr.curve_to(104, -420, 112, -220, 140 + 16 * w, -2); cr.stroke()
    cr.restore()

def dog(cr, x, y, s, t, head_low=0.8, face=1, lick=True):
    """Lean desert dog, tired crouch, side view, painted with light/shade (no outlines). y = paws."""
    cr.save(); cr.translate(x, y); cr.scale(s * face, s)
    br = math.sin(t * 13) * 5                                                                         # rapid panting breath
    fur_hi, fur, fur_lo = rgb("D9A76A"), rgb("B4834F"), rgb("6E4A2A")
    cr.save(); cr.scale(1, 0.16); cr.arc(10, 0, 230, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(0.15, 0.08, 0.03, 0.35); cr.fill()
    def leg(x0, y0, x1, y1, w0, w1, c):
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
        cr.new_path(); cr.move_to(x0 + nx * w0, y0 + ny * w0); cr.line_to(x1 + nx * w1, y1 + ny * w1); cr.line_to(x1 - nx * w1, y1 - ny * w1); cr.line_to(x0 - nx * w0, y0 - ny * w0); cr.close_path()
        cr.set_source_rgba(*c); cr.fill(); cr.save(); cr.translate(x1 + 8, y1); cr.scale(1.6, 0.7); cr.arc(0, 0, w1 + 3, 0, 2 * math.pi); cr.restore(); cr.fill()
    leg(-150, -120, -170, -8, 18, 9, fur_lo); leg(110, -110, 92, -6, 15, 8, fur_lo)                     # far legs
    cr.new_path()                                                                                     # body: deep chest, tucked waist (thin, ribs)
    cr.move_to(-190, -150); cr.curve_to(-170, -205 - br * 0.3, -40, -205, 60, -200 - br * 0.3)
    cr.curve_to(130, -196, 175, -175, 175, -130); cr.curve_to(175, -80 - br, 120, -62 - br, 70, -70 - br)
    cr.curve_to(10, -78, -60, -118, -120, -110); cr.curve_to(-170, -105, -200, -118, -190, -150); cr.close_path()
    lin(cr, 0, -205, 0, -65, [(0, fur_hi), (0.55, fur), (1, fur_lo)]); cr.fill()
    for i in range(4):                                                                               # ribs
        cr.new_path(); cr.move_to(40 + i * 24, -175); cr.curve_to(48 + i * 24, -150, 46 + i * 24, -120, 36 + i * 24, -96); cr.set_source_rgba(0.35, 0.22, 0.12, 0.35); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.move_to(-190, -150); cr.curve_to(-235, -150, -262, -118, -268, -70); cr.set_source_rgba(*fur_lo); cr.set_line_width(14); cr.stroke()  # low tired tail
    leg(-130, -125, -120, -6, 22, 10, fur); leg(140, -120, 150, -4, 19, 9, fur)                       # near legs
    hl = head_low; nx, ny = 160 + 40 * hl, -180 + 150 * hl                                             # neck -> head
    cr.new_path(); cr.move_to(120, -190); cr.curve_to(160, -205, nx + 20, ny - 50, nx + 40, ny - 20); cr.line_to(nx + 10, ny + 30); cr.curve_to(150, -110, 130, -120, 110, -130); cr.close_path()
    lin(cr, 0, -200, 0, ny + 30, [(0, fur_hi), (1, fur)]); cr.fill()
    cr.save(); cr.translate(nx + 40, ny); cr.rotate(0.9 * hl)
    cr.new_path(); cr.move_to(-40, -40); cr.curve_to(-10, -62, 40, -50, 60, -30); cr.curve_to(100, -22, 120, -12, 122, 0)   # skull + long muzzle
    cr.curve_to(118, 14, 80, 20, 50, 22); cr.curve_to(10, 30, -40, 20, -46, -6); cr.close_path()
    lin(cr, 0, -60, 0, 25, [(0, fur_hi), (1, fur)]); cr.fill()
    cr.arc(118, -2, 9, 0, 2 * math.pi); cr.set_source_rgba(0.1, 0.06, 0.04, 1); cr.fill()               # nose
    cr.new_path(); cr.move_to(-30, -42); cr.curve_to(-50, -40, -60, -6, -44, 20); cr.curve_to(-30, 4, -20, -20, -12, -40); cr.close_path(); cr.set_source_rgba(*fur_lo); cr.fill()  # ear
    cr.save(); cr.translate(36, -26); cr.scale(1, 0.55); cr.arc(0, 0, 9, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(0.12, 0.07, 0.04, 1); cr.fill()   # half-closed tired eye
    cr.new_path(); cr.move_to(24, -34); cr.curve_to(32, -38, 42, -38, 48, -32); cr.set_source_rgba(0.45, 0.28, 0.15, 1); cr.set_line_width(5); cr.stroke()
    if lick:
        op = 0.5 + 0.5 * math.sin(t * 13)
        cr.new_path(); cr.move_to(70, 20); cr.curve_to(85, 34 + 10 * op, 100, 40 + 14 * op, 112, 30 + 16 * op); cr.curve_to(104, 50 + 14 * op, 80, 48 + 8 * op, 70, 22); cr.close_path()
        cr.set_source_rgba(0.86, 0.45, 0.5, 1); cr.fill()
    cr.restore(); cr.restore()

def wet_mud(cr, x, y, w, t):
    cr.save(); cr.translate(x, y); cr.scale(1, 0.22); cr.arc(0, 0, w, 0, 2 * math.pi); cr.restore()
    rad(cr, x, y, 5, w, [(0, rgb("3E2A1A")), (0.7, rgb("5C3E24")), (1, rgb("8A6440", 0))]); cr.fill()
    cr.save(); cr.translate(x - w * 0.1, y); cr.scale(1, 0.18); cr.arc(0, 0, w * 0.45, 0, 2 * math.pi); cr.restore()
    rad(cr, x - w * 0.1, y, 2, w * 0.45, [(0, rgb("8FB4C8", 0.75)), (1, rgb("5C7C8A", 0.0))]); cr.fill()   # thin water film, sky reflection
    for k in range(3):
        r = ((t * 0.9 + k / 3) % 1.0) * w * 0.4
        cr.save(); cr.translate(x - w * 0.05, y); cr.scale(1, 0.2); cr.arc(0, 0, r, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgba(1, 0.92, 0.75, 0.5 * (1 - r / (w * 0.4))); cr.set_line_width(3); cr.stroke()

def dust(cr, t, n=40, seed=5):
    r = np.random.default_rng(seed)
    for i in range(n):
        x0, y0, sp, sz = r.uniform(-100, VW), r.uniform(0, VH), r.uniform(20, 70), r.uniform(2, 6)
        x = (x0 + t * sp) % (VW + 100) - 50; y = y0 + 20 * math.sin(t + i)
        cr.arc(x, y, sz, 0, 2 * math.pi); cr.set_source_rgba(1, 0.9, 0.7, 0.35); cr.fill()

def finish(im, blur_bg=None, haze=0.0, t=0.0):
    im = im.convert("RGB")
    if haze > 0:                                                                                     # heat shimmer: row-wise sine displacement in the lower band
        a = np.asarray(im).copy(); y0 = int(VH * 0.55)
        for y in range(y0, VH, 2):
            sh = int(haze * math.sin(y / 23 + t * 7)); a[y:y + 2] = np.roll(a[y:y + 2], sh, axis=1)
        im = Image.fromarray(a)
    a = np.asarray(im).astype(np.int16)
    g = np.repeat(np.repeat(np.roll(GRAIN, int(t * 37) % 50, axis=0), 2, 0), 2, 1)[:VH, :VW]        # film grain
    a = np.clip(a + g[..., None], 0, 255).astype(np.uint8)
    im = Image.fromarray(a)
    v = Image.new("L", (VW, VH), 0); dv = ImageDraw.Draw(v); dv.ellipse((-300, -200, VW + 300, VH + 200), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220))
    im = Image.composite(im, Image.new("RGB", (VW, VH), (40, 20, 8)), v)                            # vignette
    return im

def layer(fn, blur=0):
    s, cr = surf(); fn(cr); im = topil(s)
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im

# ---------------- shots ----------------
def shotA(t):   # 0-4.6 wide backlit: traveller climbs out of the well at dusk, parallax across layers
    u = ease(t / 4.6); p = 140 * u
    bg = layer(lambda cr: (sky(cr, 760 - p * 0.1, 760), dune(cr, 1080, 60, 260, 0.3, rgb("E8B27A"), rgb("D8985E"), p * 0.2),
                           dune(cr, 1220, 80, 330, 1.4, rgb("D99A5C"), rgb("B5753E"), p * 0.45)), blur=3)
    mid = layer(lambda cr: (well(cr, 640 - p * 0.8, 1540, 0.95), traveller(cr, 380 - p * 0.8, 1560, 0.95, t, facing=1, arm_reach=0.7),
                            dune(cr, 1560, 30, 500, 2.0, rgb("C98A50"), rgb("9A6234"), p * 0.8),
                            wet_mud(cr, 960 - p * 0.8, 1665, 120, t), dog(cr, 800 - p * 0.8, 1660, 0.6, t, head_low=0.9, face=1)))
    fg = layer(lambda cr: rocks(cr, -p * 1.8, 1980, 1.0), blur=10)
    im = Image.alpha_composite(Image.alpha_composite(bg, mid), fg)
    hz = layer(lambda cr: dust(cr, t)); im = Image.alpha_composite(im, hz)
    return finish(im, haze=3, t=t)
def shotB(t):   # 4.6-7.8 over-shoulder: huge dark silhouette left, the dog by the wet mud ahead
    u = ease((t - 4.6) / 3.2); p = 90 * u
    bg = layer(lambda cr: (sky(cr, 900, 640), dune(cr, 1000, 50, 300, 0.9, rgb("EBB77E"), rgb("D59A60"), p * 0.2), dune(cr, 1180, 70, 380, 2.3, rgb("D59656"), rgb("B0703A"), p * 0.4)), blur=6)
    mid = layer(lambda cr: (wet_mud(cr, 780 - p * 0.7, 1500, 170, t), dog(cr, 590 - p * 0.7, 1500, 0.95, t, head_low=0.95, face=1)), blur=1)
    fg = layer(lambda cr: traveller(cr, 120 - p * 1.4, 2400, 2.3, t, facing=1), blur=4)
    im = Image.alpha_composite(Image.alpha_composite(bg, mid), fg); im = Image.alpha_composite(im, layer(lambda cr: dust(cr, t, 30, 9)))
    return finish(im, haze=4, t=t)
def shotC(t):   # 7.8-10.8 close-up: tongue in the wet mud, ripples, ribs heaving
    u = ease((t - 7.8) / 3.0)
    bg = layer(lambda cr: (sky(cr, 980, 300), dune(cr, 820, 40, 300, 1.2, rgb("EEBE86"), rgb("D49A60"), 0), dune(cr, 980, 60, 360, 2.5, rgb("D29454"), rgb("A86A38"), 30 * u)), blur=14)
    mid = layer(lambda cr: (cr.translate(-120 * u, -60 * u), cr.scale(1 + 0.08 * u, 1 + 0.08 * u), wet_mud(cr, 650, 1520, 240, t), dog(cr, 150, 1440, 1.6, t, head_low=1.0, face=1)))
    im = Image.alpha_composite(bg, mid); im = Image.alpha_composite(im, layer(lambda cr: dust(cr, t, 20, 4)))
    return finish(im, haze=2, t=t)

GF = "/usr/share/fonts/truetype/google-fonts/"; PB = GF + "Poppins-Bold.ttf"; PM = GF + "Poppins-Medium.ttf"
def F(p, sz): return ImageFont.truetype(p, sz)
def txt(d, xy, s_, f, fill, sw=5): d.text(xy, s_, font=f, fill=fill, anchor="mm", stroke_width=sw, stroke_fill=(25, 12, 4))
def frame(t):
    im = (shotA if t < 4.6 else shotB if t < 7.8 else shotC)(t).convert("RGBA")
    ov = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if 0.5 <= t < 4.4:
        a = int(255 * clamp((t - 0.5) / 0.3) * (1 - clamp((t - 4.1) / 0.3)))
        txt(d, (VW / 2, 300), "He went back down a well", F(PB, 64), (255, 255, 255, a), 6)
        txt(d, (VW / 2, 390), "for a thirsty dog.", F(PB, 72), (255, 213, 110, a), 6)
    for a_, b_, s_ in ((4.8, 7.4, "He saw a dog, panting..."), (7.6, 10.4, "...licking the wet mud from thirst")):
        if a_ <= t < b_:
            a = int(255 * clamp((t - a_) / 0.2) * (1 - clamp((t - b_ + 0.2) / 0.2)))
            txt(d, (VW / 2, 1660), s_, F(PB, 54), (255, 255, 255, a), 5)
    txt(d, (VW / 2, 1780), "Sahih al-Bukhari 2363  \u00b7  Dramatisation", F(PM, 30), (255, 245, 230, 190), 3)
    d.text((VW / 2, 1868), "QURAN EXPLAINED SIMPLY", font=F(PB, 28), fill=(232, 194, 106, 220), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 150))
    return Image.alpha_composite(im, ov).convert("RGB")

def audio(out):
    n = int(TOTAL * SR); r = np.random.default_rng(7); tt = np.arange(n) / SR
    w = np.convolve(r.standard_normal(n), np.ones(900) / 900, mode="same") * (0.6 + 0.4 * np.sin(tt * 0.8)) * 0.9
    pant = np.convolve(r.standard_normal(n), np.ones(30) / 30, mode="same") * np.clip(np.sin(2 * np.pi * 2.1 * tt), 0, 1) ** 3
    o = (w + pant * 0.55 * (tt > 4.6)) * 0.35
    for k, st in NAR.items():
        v = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'{D}/{k}.wav', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
        i = int(st * SR); o[i:i + len(v)] += v[:n - i]
    fl = int(0.6 * SR); o[:fl] *= np.linspace(0, 1, fl); o[-fl:] *= np.linspace(1, 0, fl)
    o.astype(np.float32).tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32", '-af', 'loudnorm=I=-15:TP=-1.5', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(x)).resize((360, 640)) for x in sys.argv[3:]]
        sh = Image.new("RGB", (360 * len(ims), 640))
        for k, m in enumerate(ims): sh.paste(m, (k * 360, 0))
        sh.save(sys.argv[2], quality=88)
    else:
        audio(D + "/mix25.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", D + "/mix25.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); r_ = p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print(r_)
