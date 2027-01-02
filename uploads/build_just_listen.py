"""Sat 2 Jan 19:00 'Just Listen' couple Short (C353 storyboard; ChatGPT G-C353 topic PASS; owner: 3D, proceed).
Footage: 2 Canva H3 Max 3d-render clips (VAHfdkOIAWk = A, VAHfdlqbT-I = B), no speech/music in the clips.
Voices: Speko Munsit Huda (wife), Jad (husband), Yousef MSA (narrator). Hadith: Sahih al-Bukhari 5189 / Sahih Muslim 2448 (meaning).
Cover = first 0.5 s."""
import os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 48000
D = "/home/claude/jl"; L = D + "/lines"; OUT = D + "/just_listen_v1.mp4"; COVER = 0.5
LIB = "/home/claude/hh/lib/fonts/"; GF = "/usr/share/fonts/truetype/google-fonts/"
PB = GF + "Poppins-Bold.ttf"; PM = GF + "Poppins-Medium.ttf"; ANT = GF + "ofl/anton/Anton-Regular.ttf"; AB = LIB + "Amiri-Bold.ttf"
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]

# ---- segments: (clip, src_start, src_end, speed, freeze_after)
SEG = [("A", 0.0, 3.0, 1.0, 0), ("A", 3.0, 8.0, 0.75, 0), ("A", 8.0, 12.0, 1.0, 0), ("A", 12.0, 15.0, 0.72, 0),
       ("B", 0.0, 3.0, 1.0, 0), ("B", 3.0, 8.0, 1.0, 0), ("B", 8.0, 12.0, 0.8, 0), ("B", 12.0, 15.0, 0.6, 0)]
# build base timeline: list of (t_out_start, t_out_end, clip, src_start, speed)
segs = []; t = COVER
for c, a, b, sp, fr in SEG:
    dur = (b - a) / sp; segs.append((t, t + dur, c, a, sp)); t += dur
BASE_END = t
SCRIPT = {"n0": "She's had the longest day.", "w1": "My manager shouted at me in front of everyone, and then...",
          "h2": "Just tell him to stop. Or find a new job. Easy.", "w3": "Never mind.",
          "n4": "He almost missed it. She didn't need a fix. She needed to be heard.",
          "h5": "Sorry. Phone's away. Tell me everything. I'm listening.", "w6": "He made me redo the whole report. I just felt so small.",
          "h7": "That sounds really hard. I'm glad you told me.", "w10": "Thank you. I feel lighter already.",
          "n8": "Aisha (may Allah be pleased with her) once told the Prophet (peace be upon him) a long story about eleven women and their husbands.",
          "n9": "He listened to the very end. Then he said: \"I am to you as Abu Zar' was to Umm Zar'.\" In the story, Abu Zar' was a kind and generous husband.",
          "n11": "Husband or wife, sometimes the kindest answer is just listening. When did you last just listen?"}
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
def load_fast(p, r): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-af', f'atempo={r}', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
AUD = {k: (load_fast(f"{L}/{k}.wav", 1.07) if k in ("n8", "n9", "n11") else load(f"{L}/{k}.wav")) for k in SCRIPT}
def dur(k): return len(AUD[k]) / SR
S = {s: i for i, s in enumerate(segs)}
def seg_t(i): return segs[i][0]
START = {"n0": 0.65, "w1": 2.6}
START["h2"] = START["w1"] + dur("w1") + 0.2
START["w3"] = seg_t(2) + 1.2
START["n4"] = max(START["w3"] + dur("w3") + 0.35, seg_t(3) - 0.6)
START["h5"] = seg_t(4) + 0.35
START["w6"] = max(seg_t(5) + 0.4, START["h5"] + dur("h5") + 0.25)
START["h7"] = START["w6"] + dur("w6") + 0.25
START["w10"] = max(seg_t(6) + 1.6, START["h7"] + dur("h7") + 0.25)
HAD0 = max(START["w10"] + dur("w10") + 0.35, seg_t(7) + 0.3)
START["n8"] = HAD0 + 0.35
START["n9"] = START["n8"] + dur("n8") + 0.3
HAD1 = START["n9"] + dur("n9") + 0.3
START["n11"] = HAD1 + 0.2
TOTAL = round(START["n11"] + dur("n11") + 1.1, 2)
tl = {k: (START[k], START[k] + dur(k)) for k in SCRIPT}

def src_at(t):
    """(clip, src time) for output time t; after the last segment, hold its last frame."""
    if t >= BASE_END: c, a, b = "B", 14.95, 0; return c, 14.95
    for s, e, c, a, sp in segs:
        if s <= t < e: return c, a + (t - s) * sp
    return "A", 0.0

# decode clips to frames (24 fps source) once
NF = {c: len(os.listdir(f"{D}/f{c}")) for c in "AB"}
_cache = {}
def fr(c, i):
    i = max(0, min(NF[c] - 1, i)); key = (c, i)
    if key not in _cache:
        if len(_cache) > 40: _cache.clear()
        _cache[key] = Image.open(f"{D}/f{c}/{i + 1:04d}.jpg").convert("RGB")
    return _cache[key]
def base(t):
    c, st = src_at(t); im = fr(c, int(round(st * 24)))
    if t > BASE_END:
        z = 1 + 0.004 * (t - BASE_END); w, h = int(W / z), int(H / z); x0 = (W - w) // 2; y0 = int((H - h) * 0.55)
        im = im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.BILINEAR)
    return im

YEL = (255, 213, 74); WHITE = (255, 255, 255); ROSE = (255, 170, 190); GOLD = (232, 194, 106); MINT = (127, 224, 194)
SPK = {"w": ROSE, "h": (150, 215, 255), "n": WHITE}
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def txt(d, xy, s, f, fill, sw=6, anchor="mm", **kw):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(20, 14, 10, fill[3] if len(fill) > 3 else 255), **kw)
def words_for(k):
    s, e = tl[k]; ws = SCRIPT[k].replace("(", "").replace(")", "").split(); Ls = [len(w) + 1 for w in ws]; tot = sum(Ls); out = []; c = s
    for w, l in zip(ws, Ls): dd = (e - s) * l / tot; out.append((w, c, c + dd)); c += dd
    return out
WT = {k: words_for(k) for k in SCRIPT}
def captions(d, t):
    for k, (s, e) in tl.items():
        if k in ("n8", "n9") or not (s - 0.05 <= t <= e + 0.25): continue
        ws = WT[k]; chunks = [ws[i:i + 3] for i in range(0, len(ws), 3)]; cur = chunks[-1]
        for c in chunks:
            if t <= c[-1][2] + 0.05: cur = c; break
        line = " ".join(w for w, _, _ in cur).upper(); fs = 70
        while d.textlength(line, font=F(PB, fs)) > 960 and fs > 40: fs -= 2
        f = F(PB, fs); x = W / 2 - d.textlength(line, font=f) / 2; y = 1430
        base_c = SPK[k[0]]
        for w, a, b in cur:
            wu = w.upper(); txt(d, (x, y), wu, f, YEL if a - 0.02 <= t < b + 0.02 else base_c, anchor="lm"); x += d.textlength(wu + " ", font=f)
        return
def pills(d, lines, al, y0=170):
    for i, (s, fg, bg) in enumerate(lines):
        f = F(PB, 58); w = d.textlength(s, font=f); y = y0 + i * 108
        d.rounded_rectangle((W / 2 - w / 2 - 36, y - 48, W / 2 + w / 2 + 36, y + 48), 48, fill=bg + (al,), outline=(40, 28, 22, al), width=6)
        d.text((W / 2, y), s, font=f, fill=fg + (al,), anchor="mm")
def wrap(d, s, f, maxw):
    rows, cur = [], ""
    for w in s.split():
        c = (cur + " " + w).strip()
        if d.textlength(c, font=f) > maxw and cur: rows.append(cur); cur = w
        else: cur = c
    rows.append(cur); return rows
def hadith(im, t):
    a = clamp((t - HAD0) / 0.5) * (1 - clamp((t - HAD1) / 0.5))
    if a <= 0: return im
    dim = Image.new("RGBA", (W, H), (12, 8, 6, int(150 * a))); im = Image.alpha_composite(im, dim); d = ImageDraw.Draw(im, "RGBA"); al = int(255 * a)
    d.rounded_rectangle((60, 300, W - 60, 760), 40, fill=(20, 14, 10, int(190 * a)), outline=GOLD + (al,), width=4)
    txt(d, (W / 2, 390), "THE PROPHET (PEACE BE UPON HIM) SAID", F(PB, 40), MINT + (al,), sw=4)
    txt(d, (W / 2, 500), "كُنْتُ لَكِ كَأَبِي زَرْعٍ لِأُمِّ زَرْعٍ", F(AB, 74), GOLD + (al,), sw=4, direction="rtl", language="ar")
    txt(d, (W / 2, 610), "\u201cI am to you as Abu Zar\u2019 was to Umm Zar\u2019.\u201d", F(PB, 42), WHITE + (al,), sw=5)
    txt(d, (W / 2, 690), "Sahih al-Bukhari 5189 \u00b7 Sahih Muslim 2448 (meaning)", F(PM, 32), MINT + (al,), sw=4)
    k = "n8" if t < tl["n9"][0] - 0.1 else "n9"; f = F(PB, 52); rows = wrap(d, SCRIPT[k].upper(), f, 940)
    y0 = 1300; d.rounded_rectangle((40, y0 - 60, W - 40, y0 - 60 + 74 * len(rows) + 50), 30, fill=(20, 14, 10, int(160 * a)))
    for i, r in enumerate(rows): txt(d, (W / 2, y0 + i * 74), r, f, WHITE + (al,))
    return im
def overlay(img, t):
    im = img.convert("RGBA"); im = hadith(im, t); d = ImageDraw.Draw(im, "RGBA")
    a = clamp((t - COVER) / 0.2) * (1 - clamp((t - 3.4) / 0.4))
    if a > 0: pills(d, (("SHE NEEDED TO TALK.", (190, 50, 45), (255, 255, 255)), ("HE GAVE HER ADVICE.", (255, 255, 255), (190, 50, 45))), int(255 * a))
    a = clamp((t - tl["n11"][0]) / 0.4)
    if a > 0:
        al = int(255 * a); txt(d, (W / 2, 250), "WHEN DID YOU LAST", F(ANT, 96), WHITE + (al,), sw=7); txt(d, (W / 2, 370), "JUST LISTEN?", F(ANT, 120), YEL + (al,), sw=8)
    captions(d, t)
    d.text((W - 40, 1800), "Dramatisation \u00b7 AI-generated animation", font=F(PM, 24), fill=(255, 255, 255, 170), anchor="rm", stroke_width=2, stroke_fill=(0, 0, 0, 120))
    d.text((W / 2, 1850), "QURAN EXPLAINED SIMPLY", font=F(PB, 30), fill=GOLD + (230,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return im.convert("RGB")
_cover = None
def cover():
    global _cover
    if _cover is not None: return _cover
    im = fr("A", int(6.2 * 24)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((0, 1330, W, H), fill=(0, 0, 0, 225))
    txt(d, (W / 2, 1450), "SHE DIDN'T NEED ADVICE", F(ANT, 104), WHITE, sw=7)
    txt(d, (W / 2, 1600), "SHE NEEDED THIS...", F(ANT, 124), YEL, sw=7)
    txt(d, (W / 2, 1740), "a Sunnah of listening", F(PB, 52), (255, 150, 170), sw=5)
    _cover = im.convert("RGB"); return _cover
def frame(t): return cover() if t < COVER else overlay(base(t), t)

def audio(out):
    o = np.zeros(int(TOTAL * SR), np.float32)
    def put(a, s, g=1.0):
        i = int(s * SR); n = max(0, min(len(a), len(o) - i)); o[i:i + n] += g * a[:n]
    # room tone from the clips (quiet), following the segment timing at normal speed
    for c in "AB":
        pass
    rng = np.random.default_rng(3); x = rng.standard_normal(len(o)).astype(np.float32); x = np.convolve(x, np.ones(220) / 220, mode='same'); put(x * 0.03, 0)
    for k, (s, e) in tl.items(): put(AUD[k], s)
    o /= max(1, np.abs(o).max() / 0.95); o.tofile(out + ".f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', out + ".f32", '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ac', '2', '-ar', '48000', out])

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [frame(float(x)).resize((270, 480)) for x in sys.argv[3:]]
        cols = 8; rows = (len(ims) + cols - 1) // cols; sh = Image.new("RGB", (270 * cols, 480 * rows))
        for k, m in enumerate(ims): sh.paste(m, ((k % cols) * 270, (k // cols) * 480))
        sh.save(sys.argv[2], quality=85); print({k: (round(a, 2), round(b, 2)) for k, (a, b) in tl.items()}, "BASE_END", round(BASE_END, 2), "TOTAL", TOTAL)
    elif len(sys.argv) > 1 and sys.argv[1] == "cover":
        cover().save(sys.argv[2], quality=92)
    else:
        audio(D + "/mix.wav")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-i", D + "/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", OUT + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); r = p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print(r, TOTAL)
