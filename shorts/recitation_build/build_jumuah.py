# Build one vertical recitation Short. usage: build.py <key>
import sys, json, subprocess, numpy as np, re
sys.path.insert(0, '/home/claude/qes-media/shorts/recitation_build')
from scenes import SCENES, W, H
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FPS = 30; SR = 44100
AR = '/home/claude/qes-media/lib/fonts/AmiriQuran.ttf'
GF = '/usr/share/fonts/truetype/google-fonts/'
POP_B, POP_M, POP_R = GF + 'Poppins-Bold.ttf', GF + 'Poppins-Medium.ttf', GF + 'Poppins-Regular.ttf'
ANTON = GF + 'ofl/anton/Anton-Regular.ttf'
GOLD, CREAM, MINT = (240, 200, 105), (240, 233, 212), (150, 228, 196)
Q = json.load(open('/home/claude/qes-media/lib/data/quran.json'))
OWN = {(62,9): "Believers: when the call to prayer is made on Friday, hurry to the remembrance of Allah and leave your trading. That is better for you, if only you knew.",
       (62,10): "Then when the prayer is over, spread out in the land, seek Allah's bounty, and remember Allah often, so that you may succeed.",
       (62,11): "But when they saw trade or entertainment, they rushed off to it and left you standing. Say: what is with Allah is better than entertainment and trade, and Allah is the best of providers."}
KF = {'ٗ': 'ࣰ', 'ٞ': 'ࣱ', 'ٖ': 'ࣲ', '۞': '', ' ': ' '}
def fixar(t):
    for a, b in KF.items(): t = t.replace(a, b)
    return ' '.join(t.split())
def fixen(t):
    t = t.strip()
    if t and t[-1] not in '.?!"”)]': t += '.'
    if t.count('"') % 2 == 1: t += '"'
    return t
_fc = {}
def F(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
    return _fc[(p, s)]
def tw(d, t, f, rtl=False):
    b = d.textbbox((0, 0), t, font=f, direction='rtl' if rtl else None); return b[2] - b[0]
def wrap(d, text, f, maxw, rtl=False):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if tw(d, t, f, rtl) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def bwrap(d, text, f, maxw, rtl=False):
    n = len(wrap(d, text, f, maxw, rtl)); lo, hi = 200, maxw
    while hi - lo > 8:
        mid = (lo + hi) // 2
        if len(wrap(d, text, f, mid, rtl)) <= n: hi = mid
        else: lo = mid
    return wrap(d, text, f, hi, rtl)

CFG = {
 'jumuah': dict(src='/home/claude/rs/audio/062.mp3', a=114.90, b=166.0, surah=62, name="Al-Jumu'ah", hook=['THE KHUTBAH STARTS.', 'YOUR PHONE BUZZES.'], sub="Surah Al-Jumu'ah · 62:9–11",
   verses=[(9, [9, 12], [0.15, 7.04]), (10, [6, 9], [17.10, 22.12]), (11, [9, 12], [29.55, 39.88])],
   scenes=['mosque', 'mushaf', 'palms', 'lantern'], endlines=['Phone on silent', "before Jumu'ah.", 'Send this to a friend.']),
 'duha': dict(src='/home/claude/rs/audio/093.mp3', a=3.45, b=51.07, surah=93, name='Ad-Duha', hook=['HE HASN\'T', 'LEFT YOU'], sub='Surah Ad-Duha · full surah',
   verses=[(i + 1, [None], t - 0.05) for i, t in enumerate([0.28, 1.25, 4.07, 7.97, 12.58, 16.72, 21.23, 27.54, 33.53, 37.27, 42.42])],
   scenes=['sky', 'mosque', 'lantern', 'rain', 'mushaf', 'palms']),
 'sharh': dict(src='/home/claude/rs/audio/094.mp3', a=3.5, b=31.83, surah=94, name='Ash-Sharh', hook=['WITH HARDSHIP', 'COMES EASE'], sub='Surah Ash-Sharh · full surah',
   verses=[(i + 1, [None], t) for i, t in enumerate([0.2, 2.68, 6.97, 10.87, 13.64, 17.78, 21.75, 25.12])],
   scenes=['lantern', 'sky', 'mushaf', 'palms']),
 'zumar': dict(src='/home/claude/rs/audio/039.mp3', a=1167.1, b=1210.85, surah=39, name='Az-Zumar', hook=['DON\'T LOSE', 'HOPE'], sub='Surah Az-Zumar · 39:53–54',
   verses=[(53, [6, 5, 5, 4], [77.3 - 77.1, 84.3 - 77.1, 89.95 - 77.1, 96.57 - 77.1]), (54, [5, 5, 3], [103.01 - 77.1, 109.3 - 77.1, 114.35 - 77.1])],
   scenes=['rain', 'mosque', 'lantern', 'mushaf', 'sky', 'palms']),
}
key = sys.argv[1]; C = CFG[key]; OUT = f'/home/claude/rs/out/{key}'
import os; os.makedirs(OUT, exist_ok=True)
LEAD = 1.4  # recitation starts here (hook frame before it)

# ---------- audio ----------
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(C['a']), '-to', str(C['b']), '-i', C['src'], '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
n = int(0.03 * SR); r = np.linspace(0, 1, n)[:, None]; x[:n] *= r; x[-n:] *= r[::-1]
alen = len(x) / SR
END0 = LEAD + alen + 0.15; TOTAL = END0 + 2.1
NF = int(np.ceil(TOTAL * FPS)); TOTAL = NF / FPS
full = np.zeros((int(TOTAL * SR) + 10, 2), np.float32); s0 = int(LEAD * SR); full[s0:s0 + len(x)] = x
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', f'{OUT}/audio.wav'], input=full.tobytes(), check=True)

# ---------- text layers ----------
def layer(): im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def to_np(im): a = np.asarray(im).astype(np.float32); return a[:, :, :3], a[:, :, 3:] / 255

# static marks
im, d = layer()
t = 'QURAN EXPLAINED SIMPLY'; f = F(POP_M, 30); d.text(((W - tw(d, t, f)) // 2, 150), t, font=f, fill=(*CREAM, 175))
t = 'Recitation: Sheikh Ali al-Hudhaifi'; f = F(POP_R, 24); d.text(((W - tw(d, t, f)) // 2, 196), t, font=f, fill=(*CREAM, 130))
MARKS = to_np(im)
# scrim behind the text block
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([40, 300, W - 40, 1470], radius=120, fill=135)
SCRIM = np.asarray(m.filter(ImageFilter.GaussianBlur(70))).astype(np.float32)[:, :, None] / 255

# hook (frame 1)
im, d = layer()
sl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sl)
y = 560; fs = 170
lines = C['hook']
while max(tw(d, l, F(ANTON, fs)) for l in lines) > 960: fs -= 6
for i, l in enumerate(lines):
    f = F(ANTON, fs); w = tw(d, l, f); col = (255, 255, 255) if i == 0 else GOLD
    sd.text(((W - w) // 2 + 6, y + 9), l, font=f, fill=(0, 0, 0, 210))
    d.text(((W - w) // 2, y), l, font=f, fill=col, stroke_width=8, stroke_fill=(8, 10, 24)); y += int(fs * 1.22)
f = F(POP_B, 46); t = C['sub']; w = tw(d, t, f); d.text(((W - w) // 2, y + 40), t, font=f, fill=MINT, stroke_width=3, stroke_fill=(8, 10, 24))
im = Image.alpha_composite(sl.filter(ImageFilter.GaussianBlur(10)), im)
HOOK = to_np(im)

# end card
im, d = layer()
f = F(POP_B, 62)
for i, l in enumerate(C.get('endlines', ['Send this to someone', 'who needs it.'])):
    d.text(((W - tw(d, l, f)) // 2, 700 + i * 96), l, font=f, fill=CREAM)
f = F(POP_M, 38); t = f"Surah {C['name']}"; d.text(((W - tw(d, t, f)) // 2, 1040), t, font=f, fill=MINT)
END = to_np(im)

# verse cards: list of (t_on, t_off, [phrase layers with on-times], translation layer)
cards = []; sheet_text = []
vs = C['verses']
for vi, (ay, split, ons) in enumerate(vs):
    v = Q[C['surah'] - 1]['verses'][ay - 1]; src = fixar(v['text']); words = src.split()
    if split == [None]: split = [len(words)]; ons = [ons]
    assert sum(split) == len(words), (ay, split, len(words))
    phrases = []; k = 0
    for c in split: phrases.append(' '.join(words[k:k + c])); k += c
    assert ' '.join(phrases) == src
    en = fixen(OWN[(C['surah'], ay)])
    im0, d0 = layer()
    # fit Arabic: each phrase starts on its own line
    fs = 112 if len(split) == 1 else 92
    while True:
        fa = F(AR, fs); pl = [bwrap(d0, p, fa, 940, True) for p in phrases]; nl = sum(len(p) for p in pl); lh = int(fs * 2.05)
        if nl * lh <= 760 or fs <= 56: break
        fs -= 4
    fe_s = 40
    while True:
        fe = F(POP_R, fe_s); el = bwrap(d0, en, fe, 900); elh = int(fe_s * 1.42)
        if len(el) * elh <= 330 or fe_s <= 28: break
        fe_s -= 2
    ablock = nl * lh; top = 330 + 70 + max(0, (760 - ablock) // 2)
    # label
    lab = f"Surah {C['name']}, verse {ay}"
    labim, ld = layer(); f = F(POP_M, 40); ld.text(((W - tw(ld, lab, f)) // 2, 335), lab, font=f, fill=MINT)
    phl = []; y = top
    for p, lines_ in zip(phrases, pl):
        pim, pd = layer()
        for ln in lines_:
            w = tw(pd, ln, fa, True); pd.text(((W - w) // 2, y + int(fs * 0.1)), ln, font=fa, fill=GOLD, direction='rtl'); y += lh
        phl.append(to_np(pim))
    eim, ed = layer(); y = 330 + 70 + 760 + 30
    for ln in el: ed.text(((W - tw(ed, ln, fe)) // 2, y), ln, font=fe, fill=CREAM); y += elh
    t_on = [LEAD + o for o in ons]
    t_off = END0
    if vi + 1 < len(vs):
        nxt = vs[vi + 1][2]; t_off = LEAD + (nxt[0] if isinstance(nxt, list) else nxt)
    cards.append(dict(on=t_on, off=t_off, ph=phl, en=to_np(eim), lab=to_np(labim)))
    sheet_text.append((ay, fs, fe_s, phrases, en))

def blend(f, L, a):
    if a <= 0: return f
    rgb, al = L; return f * (1 - al * a) + rgb * (al * a)
def ramp(t, t0, d=0.3): return float(np.clip((t - t0) / d, 0, 1))

# ---------- scenes timeline ----------
sc = C['scenes']; seg = TOTAL / len(sc); fns = [SCENES[s]() for s in sc]
def bg(t):
    i = min(int(t / seg), len(sc) - 1); f = fns[i](t)
    tb = (i + 1) * seg
    if i + 1 < len(sc) and t > tb - 0.6:
        a = (t - (tb - 0.6)) / 0.6; f = f * (1 - a) + fns[i + 1](t) * a
    return f

changes = []
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{OUT}/audio.wav',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{OUT}/final.mp4'], stdin=subprocess.PIPE)
for fi in range(NF):
    t = fi / FPS
    f = bg(t)
    hook_a = 1 - ramp(t, 1.35, 0.3)
    scr = 1 - hook_a
    f = f * (1 - SCRIM * 0.75 * scr)
    for c in cards:
        if t < c['on'][0] - 0.01 or t >= c['off'] + 0.25: continue
        out = 1 - ramp(t, c['off'] - 0.0, 0.25) if t >= c['off'] else 1.0
        f = blend(f, c['lab'], ramp(t, c['on'][0], 0.3) * out)
        f = blend(f, c['en'], ramp(t, c['on'][0] + 0.2, 0.4) * out)
        for on, L in zip(c['on'], c['ph']): f = blend(f, L, ramp(t, on - 0.05, 0.3) * out)
    if t >= END0 - 0.1: f = blend(f, END, ramp(t, END0, 0.3))
    f = blend(f, MARKS, 1.0)
    if hook_a > 0: f = blend(f, HOOK, hook_a)
    p.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
json.dump(dict(total=TOTAL, lead=LEAD, alen=alen, end0=END0, cards=[c['on'] for c in cards], text=sheet_text), open(f'{OUT}/info.json', 'w'), ensure_ascii=False, indent=1)
print(key, 'done', round(TOTAL, 2), 's')
