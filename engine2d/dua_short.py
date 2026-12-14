"""Generic 2D du'a/verse story Short: audio lines -> timeline -> scene + overlay cards -> mp4.
A short is a dict (see build_* scripts). Cards sit in the top zone (330-900 px); the character's face stays below."""
import sys, os, json, math, subprocess
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chars2d import *

FPS = 25; SR = 48000
GF = "/usr/share/fonts/truetype/google-fonts/"
PB, PM = GF + "Poppins-Bold.ttf", GF + "Poppins-Medium.ttf"
LORAI = GF + "Lora-Italic-Variable.ttf"
AB = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Bold.ttf"; AM = "/usr/share/fonts/opentype/fonts-hosny-amiri/Amiri-Regular.ttf"
AQ = "/usr/share/fonts/opentype/fonts-hosny-amiri/AmiriQuran.ttf"
NAVY = (11, 20, 38); GOLD = (232, 194, 106); MINT = (127, 224, 194); CREAM = (244, 235, 217); WHITE = (255, 255, 255)
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]
def wrap(d, s, fnt, maxw):
    out, cur = [], ""
    for w in s.split():
        tt = (cur + " " + w).strip()
        if d.textlength(tt, font=fnt) > maxw and cur: out.append(cur); cur = w
        else: cur = tt
    if cur: out.append(cur)
    return out
def mixed(d, xy, s, fnt, fill):
    parts, cur, sp = [], "", None
    for ch in s:
        isp = ch in "ﷺﷻ"
        if sp is None or isp == sp: cur += ch
        else: parts.append((cur, sp)); cur = ch
        sp = isp
    if cur: parts.append((cur, sp))
    big = F(AM, int(fnt.size * 1.4))
    w = sum(d.textlength(p, font=big if s_ else fnt) for p, s_ in parts); x = xy[0] - w / 2
    for p, s_ in parts:
        f = big if s_ else fnt
        d.text((x, xy[1] - (fnt.size * 0.3 if s_ else 0)), p, font=f, fill=fill, anchor="lm"); x += d.textlength(p, font=f)
def kk(t, t0, d=0.4): t_ = max(0, min(1, (t - t0) / d)); return 1 - (1 - t_) ** 3
def card(im, a, y0, hh):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle((60, y0, VW - 60, y0 + hh), 36, fill=NAVY + (int(232 * a),), outline=GOLD + (int(140 * a),), width=3)
    im.alpha_composite(ov)

def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                                        capture_output=True).stdout, np.float32)

def prep_audio(lines_dir, names, gaps, tail=3.0, lead=0.2):
    """names: list of line names (files lines_dir/<n>.wav); gaps: dict name->gap before. Returns timeline dict + total."""
    t = lead; tl = {}
    for n in names:
        t += gaps.get(n, 0.35)
        d = len(load(f"{lines_dir}/{n}.wav")) / SR
        tl[n] = (t, t + d); t += d
    return tl, t + tail

def mix(tl, lines_dir, total, out_wav, sfx=None):
    out = np.zeros(int(total * SR), np.float32); rng = np.random.default_rng(7)
    for n, (s, e) in tl.items():
        a = load(f"{lines_dir}/{n}.wav"); i = int(s * SR); out[i:i + len(a)] += a[:len(out) - i]
    b = np.cumsum(rng.standard_normal(len(out)).astype(np.float32)); b -= np.convolve(b, np.ones(9601) / 9601, mode='same'); b /= np.abs(b).max()
    out += b * 10 ** (-38 / 20)
    def whoosh(sec):
        n_ = rng.standard_normal(int(sec * SR)).astype(np.float32); n_ = np.convolve(n_, np.ones(60) / 60, mode='same')
        return n_ * np.sin(np.linspace(0, np.pi, len(n_))) ** 2 * 0.08
    for st in (sfx or {}).get("whoosh", []):
        w = whoosh(0.8); i = int(st * SR); out[i:i + len(w)] += w[:len(out) - i]
    tt = np.arange(int(3 * SR)) / SR
    for f, dl in ((523.25, 0), (659.25, 0.15), (783.99, 0.3)):
        c = (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 1.4) * 0.05).astype(np.float32); i = int((total - 2.6 + dl) * SR)
        out[i:i + len(c)] += c[:len(out) - i]
    out /= max(1, np.abs(out).max() / 0.98); out.tofile(out_wav + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', out_wav + ".f32",
                    '-af', 'loudnorm=I=-11.5:TP=-1.0:LRA=7', '-ac', '2', '-ar', '48000', out_wav])

def overlay(img, t, S, tl):
    """S: short config. img: PIL RGB. Returns PIL RGB."""
    dua = S.get("dua"); blur = 0
    if dua:
        s0, e0 = tl[dua["from"]][0], tl[dua["to"]][1]
        blur = kk(t, s0 - 0.4, 0.6) * (1 - kk(t, e0 + 0.1, 0.5))
    if blur > 0.02: img = Image.blend(img, img.filter(ImageFilter.GaussianBlur(14)), blur)
    im = img.convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    if dua:
        a = kk(t, s0 - 0.4) * (1 - kk(t, e0 + 0.2))
        if a > 0:
            card(im, a, 330, dua.get("h", 820)); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
            mixed(d, (VW / 2, 400), dua["intro"], F(PM, 38), MINT + (al,))
            y = 500
            for ln in dua["arabic"]:
                d.text((VW / 2, y), ln, font=F(AB, dua.get("asize", 62)), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar"); y += dua.get("alh", 98)
            y += 5
            for l in wrap(d, dua["translit"], F(PM, 30), 880):
                d.text((VW / 2, y), l, font=F(PM, 30), fill=MINT + (al,), anchor="mm"); y += 42
            b = kk(t, tl[dua["meaning_line"]][0] - 0.2) * a
            if b > 0:
                y += 14
                for l in wrap(d, "“" + dua["meaning"] + "”", F(LORAI, 38), 880):
                    d.text((VW / 2, y), l, font=F(LORAI, 38), fill=CREAM + (int(255 * b),), anchor="mm"); y += 52
            d.text((VW / 2, 330 + dua.get("h", 820) - 50), dua["ref"], font=F(PB, 32), fill=GOLD + (al,), anchor="mm")
    for c in S.get("cards", []):   # small top cards: verse excerpts / notes
        s0, e0 = tl[c["line"]][0] + c.get("delay", 0), tl[c["line"]][1] + c.get("hold", 0.3)
        a = kk(t, s0 - 0.2) * (1 - kk(t, e0))
        if a <= 0: continue
        card(im, a, 330, c["h"]); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a); y = 400
        ar = c.get("arabic") or []
        for ln in ([ar] if isinstance(ar, str) else ar):
            d.text((VW / 2, y + 10), ln, font=F(AQ, c.get("asize", 56)), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar"); y += 100
        if ar: y += 10
        for l in wrap(d, c["text"], F(LORAI, 42), 880):
            d.text((VW / 2, y), l, font=F(LORAI, 42), fill=CREAM + (al,), anchor="mm"); y += 58
        d.text((VW / 2, y + 22), c["ref"], font=F(PB, 30), fill=GOLD + (al,), anchor="mm")
    endc = S.get("end")
    if endc:
        a = kk(t, tl[endc["line"]][0] + endc.get("delay", 0.4), 0.6)
        if a > 0:
            card(im, a, 330, 330); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
            d.text((VW / 2, 420), endc["t1"], font=F(PB, 62), fill=WHITE + (al,), anchor="mm")
            d.text((VW / 2, 510), endc["t2"], font=F(PB, 58), fill=GOLD + (al,), anchor="mm")
            d.text((VW / 2, 600), endc.get("t3", "Send this to someone who needs it."), font=F(PM, 36), fill=MINT + (al,), anchor="mm")
    # band
    d.rounded_rectangle((40, 70, VW - 40, 300), 30, fill=NAVY + (235,))
    d.text((VW / 2, 135), S["band"][0], font=F(PB, 62), fill=WHITE, anchor="mm")
    d.text((VW / 2, 228), S["band"][1], font=F(PB, 66), fill=GOLD, anchor="mm")
    if S.get("series"):
        d.text((VW / 2, 1808), S["series"], font=F(PB, 28), fill=MINT + (235,), anchor="mm")
    # captions
    cur = None
    for n, (s, e) in tl.items():
        if s - 0.05 <= t <= e + 0.3 and S["captions"].get(n): cur = S["captions"][n]
    if cur:
        fnt = F(PB, 50); y = 1520
        for l in wrap(d, cur, fnt, 900):
            w = d.textlength(l, font=fnt)
            d.rounded_rectangle((VW / 2 - w / 2 - 24, y - 42, VW / 2 + w / 2 + 24, y + 40), 24, fill=(10, 15, 28, 215))
            mixed(d, (VW / 2, y), l, fnt, CREAM); y += 96
    d.text((VW / 2, 1860), "QURAN EXPLAINED SIMPLY", font=F(PB, 30), fill=GOLD + (230,), anchor="mm")
    d.text((VW - 50, 330), "Dramatisation", font=F(PM, 24), fill=(60, 60, 70, 190), anchor="rm")
    return im.convert("RGB")

def surf_to_pil(s):
    s.flush(); return Image.frombuffer("RGBA", (VW, VH), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")

def render(S, tl, total, scene_fn, out_mp4, mix_wav, still=None):
    def frame(t):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, VW, VH); cr = cairo.Context(s)
        scene_fn(cr, t); return overlay(surf_to_pil(s), t, S, tl)
    if still is not None: return frame(still)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                          "-i", mix_wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); return p.wait()

def talk_env(tl, lines_dir):
    env = {n: envelope(f"{lines_dir}/{n}.wav") for n in tl}
    def talk(n, t, off=0.0):
        s, e = tl[n]
        if not (s + off <= t <= e): return 0.0
        i = int((t - s) * FPS); return float(env[n][i]) if i < len(env[n]) else 0.0
    return talk
