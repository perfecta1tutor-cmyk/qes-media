"""Just Listen v3 (Nazz 2 Jan): narrator-led. Husband/wife voices removed (AI footage has too little mouth movement);
their words shown as speech bubbles. Narrator: Speko minimax English_expressive_narrator ('Storyteller', owner's pick).
Hadith wording per ChatGPT G-C436 (no 'listened to the end'; divorce caveat). Footage = v1 master frames (no new generations).
Story frames 1:1 with v1; hadith section slowed to fit the new narration; ending verbatim timing after it."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 48000
MF = "mf/%05d.jpg"; NMF = 1746
GF = "/usr/share/fonts/truetype/google-fonts/"; PB = GF + "Poppins-Bold.ttf"; ANT = GF + "ofl/anton/Anton-Regular.ttf"
YEL = (255, 213, 74); ROSE = (214, 92, 120); BLUE = (70, 140, 210); WHITE = (255, 255, 255)

def load(p, a=0, b=None):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32)
    return x[int(a * SR): None if b is None else int(b * SR)].copy()
NAR = load("narr.wav"); H3 = load("h3.wav")
def cut(src, a, b):
    x = src[int(a * SR):int(b * SR)].copy(); n = 480; r = np.linspace(0, 1, n); x[:n] *= r; x[-n:] *= r[::-1]; return x
# (key, source, a, b, text shown as caption)
CH = [("C1", NAR, 0.00, 1.86, "She came home after the longest day."),
      ("C2", NAR, 2.06, 4.93, "Her manager had shouted at her, in front of everyone."),
      ("C3", NAR, 5.30, 6.94, "He barely looked up from his phone."),
      ("C4", NAR, 7.26, 10.71, "\"Just tell him to stop,\" he said. \"Or find a new job.\""),
      ("C5", NAR, 11.04, 12.56, "\"Never mind,\" she whispered."),
      ("C6", NAR, 12.92, 16.98, "He almost missed it. She didn't need a fix. She needed to be heard."),
      ("C7", NAR, 17.24, 18.65, "So he put his phone away."),
      ("C8", NAR, 19.22, 21.72, "\"Tell me everything,\" he said. \"I'm listening.\""),
      ("C9", NAR, 22.09, 26.46, "She told him how small she had felt. And this time, he just listened."),
      ("C10", NAR, 26.95, 28.99, "Slowly, she felt lighter."),
      ("H1", H3, 0.00, 7.90, "The Prophet (peace be upon him) said: \"The best of you are those who are best to their families, and I am the best of you to my family.\""),
      ("H2", H3, 8.12, 12.30, "And sometimes, being the best to your family starts with putting the phone down."),
      ("E", NAR, 49.64, 56.02, "Husband or wife, sometimes the kindest answer is just listening. When did you last just listen?")]
AUD = {k: cut(s, a, b) for k, s, a, b, _ in CH}; TXT = {k: t for k, _, _, _, t in CH}
def dur(k): return len(AUD[k]) / SR
# ---- placement on the v1 story frames (seconds = v1 master time)
# 200+ = clip C (ignoring, VAHfeGHgpBo), 100+ = clip B2 (listening, VAHfeAy9AZ4). No v1 footage in the story.
EDIT = [(200.0, 204.74, 1.0), (204.76, 210.19, 0.8), (211.5, 215.05, 0.5),
        (100.0, 103.02, 1.0), (108.55, 112.68, 1.0), (103.08, 108.47, 1.0), (112.75, 115.05, 0.5)]
SEGS = []; _t = 0.0
for a, b, sp in EDIT:
    d_ = (b - a) / sp; SEGS.append((_t, _t + d_, a, sp)); _t += d_
STORY_OUT = _t
def story_ms(t):
    for s0, s1, a, sp in SEGS:
        if t < s1: return a + (t - s0) * sp
    return 31.69
def o_of(i, ms): s0, s1, a, sp = SEGS[i]; return s0 + (ms - a) / sp
TARGET = {"C1": 0.6, "C2": 2.75, "C3": o_of(1, 204.76) + 0.9, "C4": 0, "C5": o_of(2, 211.5) + 1.9, "C6": 0,
          "C7": o_of(3, 100.0) + 0.6, "C8": o_of(4, 108.55) + 0.35, "C9": o_of(5, 103.08) + 0.3, "C10": o_of(6, 112.75) + 0.6}
ST = {}; prev = 0
for k in ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10"]:
    ST[k] = max(TARGET[k], prev + 0.3); prev = ST[k] + dur(k)
STORY_END = 31.69            # v1 hadith fade start (master time)
V1_HAD1 = 51.00              # v1 hadith fade-out start (n11 began 51.20)
HAD0 = STORY_OUT
ST["H1"] = HAD0 + 0.45
ST["H2"] = ST["H1"] + dur("H1") + 0.45
HAD1 = ST["H2"] + dur("H2") + 0.6
K = (V1_HAD1 - STORY_END) / (HAD1 - HAD0)      # frame-rate factor in the hadith section
ST["E"] = HAD1 + 0.6                  # ending title appears with the line, as in v1
TOTAL = None
TOTAL = round(ST["E"] + dur("E") + 1.2, 2)
def ms_of(t):
    if t < HAD0: return story_ms(t)
    if t < HAD1: return STORY_END + (t - HAD0) * K
    return V1_HAD1 + (t - HAD1)
def had_alpha(ms):   # v1 card alpha at master time ms
    c = lambda x: max(0.0, min(1.0, x)); return c((ms - STORY_END) / 0.5) * (1 - c((ms - V1_HAD1) / 0.5))

# ---- bubbles: (start, end, who, text, tail_x) in story (= v1) time
BUB = [(2.8, 4.95, "w", "My manager shouted at me in front of everyone...", 320),
       (5.1, 7.6, "w", "Are you even listening?", 330),
       (7.9, o_of(1, 210.19) - 0.05, "h", "Mm... just tell him to stop. Or find a new job. Easy.", 700),
       (o_of(2, 211.5) + 1.6, o_of(2, 211.5) + 3.9, "w", "Never mind.", 540),
       (o_of(4, 108.7), o_of(4, 112.6), "h", "Sorry. Phone's away. Tell me everything. I'm listening.", 540),
       (o_of(5, 103.3), o_of(5, 108.3), "w", "He made me redo the whole report. I just felt so small.", 300)]
BC = {"w": ROSE, "h": BLUE}
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _f[(p, s)]
def wrap(d, s, f, maxw):
    rows, cur = [], ""
    for w in s.split():
        c = (cur + " " + w).strip()
        if d.textlength(c, font=f) > maxw and cur: rows.append(cur); cur = w
        else: cur = c
    rows.append(cur); return rows
def bubble(d, t):
    for s, e, who, text, tx in BUB:
        if not (s <= t < e): continue
        a = min(1, (t - s) / 0.18, (e - t) / 0.18); al = int(255 * a)
        f = F(PB, 46); rows = wrap(d, text, f, 800); lh = 62
        bw = max(d.textlength(r, font=f) for r in rows) + 70; bh = lh * len(rows) + 46
        cx = min(max(tx, bw / 2 + 30), W - bw / 2 - 30); y0 = 150; x0 = cx - bw / 2
        col = BC[who]
        tip_x = min(max(tx, x0 + 60), x0 + bw - 60)
        d.polygon([(tip_x - 26, y0 + bh - 4), (tip_x + 26, y0 + bh - 4), (tip_x, y0 + bh + 48)], fill=(255, 255, 255, al), outline=col + (al,))
        d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 34, fill=(255, 255, 255, al), outline=col + (al,), width=6)
        d.rectangle((tip_x - 20, y0 + bh - 8, tip_x + 20, y0 + bh - 1), fill=(255, 255, 255, al))
        for i, r in enumerate(rows): d.text((cx, y0 + 23 + lh / 2 + i * lh), r, font=f, fill=(30, 22, 18, al), anchor="mm")
        return

# ---- captions (narration) in the lower band
def words(s, e, text):
    ws = text.replace("(", "").replace(")", "").split(); Ls = [len(w) + 1 for w in ws]; tot = sum(Ls); o = []; c = s
    for w, l in zip(ws, Ls): dd = (e - s) * l / tot; o.append((w, c, c + dd)); c += dd
    return o
LINES = [(k, ST[k], ST[k] + dur(k), words(ST[k], ST[k] + dur(k), TXT[k])) for k in ST if not k.startswith("H")]
def captions(d, t):
    for k, s, e, ws in LINES:
        if not (s - 0.05 <= t <= e + 0.25): continue
        chunks = [ws[i:i + 3] for i in range(0, len(ws), 3)]; cur = chunks[-1]
        for c in chunks:
            if t <= c[-1][2] + 0.05: cur = c; break
        line = " ".join(w for w, _, _ in cur).upper(); fs = 66
        while d.textlength(line, font=F(PB, fs)) > 960 and fs > 40: fs -= 2
        f = F(PB, fs); x = W / 2 - d.textlength(line, font=f) / 2; y = 1430
        for w, a, b in cur:
            wu = w.upper(); d.text((x, y), wu, font=f, fill=YEL if a - 0.02 <= t < b + 0.02 else WHITE, anchor="lm", stroke_width=6, stroke_fill=(20, 14, 10))
            x += d.textlength(wu + " ", font=f)
        return
def hadith_text(d, t, al):
    k = "H1" if t < ST["H2"] - 0.15 else "H2"
    if k == "H1": return
    al = int(al * min(1.0, max(0.0, (t - ST["H2"] + 0.4) / 0.3)))
    f = F(PB, 50); rows = wrap(d, TXT[k].upper(), f, 930)
    for i, r in enumerate(rows): d.text((W / 2, 1300 + i * 72), r, font=f, fill=(255, 255, 255, al), anchor="mm", stroke_width=5, stroke_fill=(20, 14, 10, al))

# ---- frames
from PIL import ImageDraw as _D
_card = Image.open(MF % (int(42.0 * FPS) + 1)).convert("RGB").crop((56, 296, W - 56, 764))
_cm = Image.new("L", _card.size, 0); _D.Draw(_cm).rounded_rectangle((0, 0, _card.size[0] - 1, _card.size[1] - 1), 44, fill=255)
CARD = np.asarray(_card, np.float32); CARDM = np.asarray(_cm, np.float32)[:, :, None] / 255.0
def b2_bg(t):
    """Background for hadith + ending, from the olive-shirt clip B2 only."""
    if t < HAD1:   # calm two-shot held with a slow push-in, dimmed under the card
        im = Image.fromarray(b2frame(int(7.6 * 24)).astype(np.uint8)); z = 1 + 0.004 * (t - HAD0)
    else:          # ending: the two-shot plays slowly
        src = 112.8 + min(2.2, (t - HAD1) * 0.3); im = Image.fromarray(base(src).astype(np.uint8)); z = 1.0
    if z > 1:
        w, h = int(W / z), int(H / z); x0 = (W - w) // 2; y0 = int((H - h) * 0.55); im = im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.BILINEAR)
    return np.asarray(im, np.float32)
_c = {}
def mframe(i):
    i = max(0, min(NMF - 1, i))
    if i not in _c:
        if len(_c) > 12: _c.clear()
        _c[i] = np.asarray(Image.open(MF % (i + 1)).convert("RGB"), np.float32)
    return _c[i]
_c2 = {}
def b2frame(i):
    i = max(0, min(361, i))
    if i not in _c2:
        if len(_c2) > 12: _c2.clear()
        _c2[i] = np.asarray(Image.open("b2f/%05d.jpg" % (i + 1)).convert("RGB"), np.float32)
    return _c2[i]
_c3 = {}
def cframe(i):
    i = max(0, min(361, i))
    if i not in _c3:
        if len(_c3) > 12: _c3.clear()
        _c3[i] = np.asarray(Image.open("cf/%05d.jpg" % (i + 1)).convert("RGB"), np.float32)
    return _c3[i]
def base(ms):
    if ms >= 199:
        x = (ms - 200.0) * 24; i = int(np.floor(x)); fr = x - i
        return cframe(i) if fr < 0.02 else cframe(i) * (1 - fr) + cframe(i + 1) * fr
    if ms >= 99:
        x = (ms - 100.0) * 24; i = int(np.floor(x)); fr = x - i
        return b2frame(i) if fr < 0.02 else b2frame(i) * (1 - fr) + b2frame(i + 1) * fr
    x = ms * FPS; i = int(np.floor(x)); fr = x - i
    return mframe(i) if fr < 0.02 else mframe(i) * (1 - fr) + mframe(i + 1) * fr
def cover(im, y0, y1, alpha, x0=0, x1=W, fe=18):
    band = Image.fromarray(im[y0 - 30:y1 + 30, x0:x1].astype(np.uint8)).filter(ImageFilter.GaussianBlur(22))
    im[y0 - 30:y1 + 30, x0:x1] = np.asarray(band, np.float32)
    r = np.zeros(H, np.float32)
    for y in range(max(0, y0 - fe), min(H, y1 + fe)):
        r[y] = 1.0 if y0 <= y <= y1 else (y - (y0 - fe)) / fe if y < y0 else 1 - (y - y1) / fe
    m = (r * alpha)[:, None, None]
    im[:, x0:x1] = im[:, x0:x1] * (1 - m) + np.array([18, 12, 9], np.float32) * m
    return im
def frame(t):
    if t >= HAD0: return frame_end(t)
    ms = ms_of(t); im = base(ms).copy()
    if t < 0.5: return cover_frame()
    ha = had_alpha(ms)
    im = cover(im, 1366, 1494, 0.55)
    if ha > 0: im = cover(im, 1222, 1690, 0.93 * ha, 24, W - 24)  # old hadith narration box
    pil = Image.fromarray(im.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil, "RGBA")
    if ha > 0: hadith_text(d, t, int(255 * ha))
    else: captions(d, t)
    d.text((W - 40, 1800), "Dramatisation \u00b7 AI-generated animation", font=F(GF + "Poppins-Medium.ttf", 24), fill=(255, 255, 255, 170), anchor="rm", stroke_width=2, stroke_fill=(0, 0, 0, 120))
    d.text((W / 2, 1850), "QURAN EXPLAINED SIMPLY", font=F(PB, 30), fill=(232, 194, 106, 230), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    if t < HAD0: bubble(d, t)
    a = min(1.0, max(0.0, (t - 0.5) / 0.2)) * (1 - min(1.0, max(0.0, (t - 2.45) / 0.3)))
    if a > 0: pills(d, a)
    return np.asarray(pil.convert("RGB"))

AMIRI = "fonts/Amiri-Bold.ttf"; GOLD = (232, 194, 106); MINT = (127, 224, 194)
def card(d, al):
    x0, x1, y0 = 56, W - 56, 250
    en = wrap(d, "\u201cThe best of you are those who are best to their families, and I am the best of you to my family.\u201d", F(PB, 42), 880)
    h = 90 + 130 + 58 * len(en) + 80
    d.rounded_rectangle((x0, y0, x1, y0 + h), 40, fill=(20, 14, 10, int(al * 0.86)), outline=GOLD + (al,), width=4)
    d.text((W / 2, y0 + 55), "THE PROPHET (PEACE BE UPON HIM) SAID", font=F(PB, 40), fill=MINT + (al,), anchor="mm", stroke_width=4, stroke_fill=(20, 14, 10, al))
    d.text((W / 2, y0 + 150), "\u062e\u064e\u064a\u0652\u0631\u064f\u0643\u064f\u0645\u0652 \u062e\u064e\u064a\u0652\u0631\u064f\u0643\u064f\u0645\u0652 \u0644\u0650\u0623\u064e\u0647\u0652\u0644\u0650\u0647\u0650\u060c \u0648\u064e\u0623\u064e\u0646\u064e\u0627 \u062e\u064e\u064a\u0652\u0631\u064f\u0643\u064f\u0645\u0652 \u0644\u0650\u0623\u064e\u0647\u0652\u0644\u0650\u064a",
           font=F(AMIRI, 64), fill=GOLD + (al,), anchor="mm", direction="rtl", language="ar", stroke_width=3, stroke_fill=(20, 14, 10, al))
    for i, r in enumerate(en): d.text((W / 2, y0 + 250 + i * 58), r, font=F(PB, 42), fill=(255, 255, 255, al), anchor="mm", stroke_width=4, stroke_fill=(20, 14, 10, al))
    d.text((W / 2, y0 + 250 + 58 * len(en) + 30), "Jami\u2019 at-Tirmidhi 3895 \u00b7 Sahih", font=F(GF + "Poppins-Medium.ttf", 34), fill=MINT + (al,), anchor="mm", stroke_width=3, stroke_fill=(20, 14, 10, al))
def pills(d, a):
    al = int(255 * a)
    for i, (s_, fg, bg) in enumerate((("SHE NEEDED TO TALK.", (190, 50, 45), (255, 255, 255)), ("HE GAVE HER ADVICE.", (255, 255, 255), (190, 50, 45)))):
        f = F(PB, 58); w = d.textlength(s_, font=f); y = 170 + i * 108
        d.rounded_rectangle((W / 2 - w / 2 - 36, y - 48, W / 2 + w / 2 + 36, y + 48), 48, fill=bg + (al,), outline=(40, 28, 22, al), width=6)
        d.text((W / 2, y), s_, font=f, fill=fg + (al,), anchor="mm")
_cov = None
def cover_frame():
    global _cov
    if _cov is None:
        im = Image.fromarray(base(201.5).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
        d.rectangle((0, 1330, W, H), fill=(0, 0, 0, 225))
        d.text((W / 2, 1450), "SHE DIDN'T NEED ADVICE", font=F(ANT, 104), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=(20, 14, 10))
        d.text((W / 2, 1600), "SHE NEEDED THIS...", font=F(ANT, 124), fill=YEL, anchor="mm", stroke_width=7, stroke_fill=(20, 14, 10))
        d.text((W / 2, 1740), "a Sunnah of listening", font=F(PB, 52), fill=(255, 150, 170), anchor="mm", stroke_width=5, stroke_fill=(20, 14, 10))
        _cov = np.asarray(im.convert("RGB"))
    return _cov
def frame_end(t):
    c = lambda x: max(0.0, min(1.0, x))
    ha = c((t - HAD0) / 0.5) * (1 - c((t - HAD1) / 0.5))
    if t < HAD0 + 0.5:   # crossfade from the last story frame into the hadith background
        im = base(ms_of(HAD0 - 0.001)) * (1 - ha) + b2_bg(t) * ha
    elif t < HAD1 + 0.5:
        im = b2_bg(min(t, HAD1 - 0.001)) * ha + b2_bg(max(t, HAD1)) * (1 - ha) if t >= HAD1 else b2_bg(t)
    else: im = b2_bg(t)
    im = im * (1 - 0.59 * ha) + np.array([12, 8, 6], np.float32) * 0.59 * ha          # dim like v1
    if ha > 0:
        r = np.zeros(H, np.float32); r[1222:1690] = 0.75 * ha * min(1.0, max(0.0, (t - ST["H2"] + 0.4) / 0.3)); im = im * (1 - r[:, None, None]) + np.array([20, 14, 10], np.float32) * r[:, None, None]
    else:
        im = cover(im.copy(), 1366, 1494, 0.55)
    pil = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(pil, "RGBA")
    if ha > 0: card(d, int(255 * ha)); hadith_text(d, t, int(255 * ha))
    else:
        captions(d, t)
        a = c((t - ST["E"]) / 0.4); al = int(255 * a)
        if a > 0:
            d.text((W / 2, 250), "WHEN DID YOU LAST", font=F(ANT, 96), fill=WHITE + (al,), anchor="mm", stroke_width=7, stroke_fill=(20, 14, 10, al))
            d.text((W / 2, 370), "JUST LISTEN?", font=F(ANT, 120), fill=YEL + (al,), anchor="mm", stroke_width=8, stroke_fill=(20, 14, 10, al))
    d.text((W - 40, 1800), "Dramatisation \u00b7 AI-generated animation", font=F(GF + "Poppins-Medium.ttf", 24), fill=(255, 255, 255, 170), anchor="rm", stroke_width=2, stroke_fill=(0, 0, 0, 120))
    d.text((W / 2, 1850), "QURAN EXPLAINED SIMPLY", font=F(PB, 30), fill=(232, 194, 106, 230), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return np.asarray(pil.convert("RGB"))

def audio():
    o = np.zeros(int(TOTAL * SR) + SR, np.float32)
    rng = np.random.default_rng(3); x = rng.standard_normal(len(o)).astype(np.float32); o += np.convolve(x, np.ones(400) / 400, mode='same') * 0.006
    for k in ST:
        i = int(ST[k] * SR); a = AUD[k]; o[i:i + len(a)] += a
    o = o[:int(TOTAL * SR)]; o.tofile("mix7.f32")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', 'mix7.f32', '-af', 'highshelf=f=6000:g=-3,loudnorm=I=-18:TP=-2:LRA=9', '-ac', '2', '-ar', '48000', 'mix7.wav'], check=True)

if __name__ == "__main__":
    import sys
    print({k: (round(v, 2), round(v + dur(k), 2)) for k, v in ST.items()}, "HAD1", round(HAD1, 2), "K", round(K, 3), "TOTAL", TOTAL)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        ims = [Image.fromarray(frame(float(x))).resize((270, 480)) for x in sys.argv[2:]]
        sh = Image.new("RGB", (270 * len(ims), 480))
        for i, m in enumerate(ims): sh.paste(m, (i * 270, 0))
        sh.save("v7_stills.jpg", quality=88); sys.exit()
    audio()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", "mix7.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", "just_listen_v7.mp4"], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); print(p.wait(), TOTAL)
