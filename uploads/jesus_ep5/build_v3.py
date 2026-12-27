# v3 (27 Dec): removed Ep4 corner labels (dusklake 'THE REQUEST 5:112', famdua 'FOR US'), darkroom in-point 58.0 (wall shot), quran out-point 383.5.
# v2 (27 Dec): Ep4 crossfade remnants removed: dusklake/lamp/olivesun in-points +1.0 s; lampbooks (Ep4 'THE SCHOLARS SAY' label + 'DID THE TABLE COME DOWN' card) replaced by darkroom.
import json, subprocess, os, sys, re, difflib, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/claude/ep5')
W, H, FPS, SR = 1920, 1080, 30, 48000
FD = '/home/claude/qes-media/lib/fonts/'
GF = '/usr/share/fonts/truetype/google-fonts/'
def F(p, s): return ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
AR = FD + 'AmiriQuran.ttf'; LO = GF + 'Lora-Variable.ttf'; PB = FD + 'Poppins-Bold.ttf'; PSB = GF + 'Poppins-Medium.ttf'; PR = FD + 'Poppins-Regular.ttf'
GOLD = (240, 198, 104); CREAM = (245, 240, 230); MINT = (142, 226, 196)
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

LINES = json.load(open('lines50.json'))
N = len(LINES)
LD = [dur(f'vo/l{i:02d}.mp3') for i in range(N)]
CARDLINES = {11, 17, 21, 23, 27, 28, 32, 37, 43, 44, 45}
SECTIONS = {6: 'PREVIOUSLY', 10: 'THE GATHERING  ·  5:109', 16: 'REMEMBER MY FAVOUR  ·  5:110', 23: 'THE QUESTION  ·  5:116',
            26: 'HIS ANSWER  ·  5:116-118', 37: 'THE REPLY  ·  5:119', 42: 'THE PROPHET MUHAMMAD (PEACE BE UPON HIM)', 47: 'FOR YOU'}
# timeline
t = 0.6; LS = []; LOGO_T = None
for i in range(N):
    LS.append(t); t += LD[i]
    pause = 0.55
    if i in CARDLINES or (i + 1) in SECTIONS or i + 1 in CARDLINES: pause = 0.95
    if i == 5:
        LOGO_T = t + 0.5; t = LOGO_T + 7.5 + 0.6; continue
    t += pause
END_T = t + 0.4; TOTAL = END_T + 8.0
print('total', round(TOTAL, 1), 'logo', round(LOGO_T, 2), file=sys.stderr)

# ---------------- sources ----------------
E = 'ep4v6.mp4'; FM = '/home/claude/fm/'
SRC = {  # name: (file, start, end, crop_mode)
 'desert': ('new/desert.mp4', 0, 7.9, 'n'), 'arab': ('new/arab.mp4', 0, 8, 'n'), 'dawn': ('new/dawn.mp4', 0, 8, 'n'),
 'hill': (E, 0.5, 7.6, 'e'), 'village': (E, 12.2, 19.4, 'e'), 'aerial': (E, 20.2, 25.6, 'e'), 'sunrays': (E, 26.2, 37.0, 'e'),
 'darkroom': (E, 58.0, 61.6, 'e'), 'boats': (E, 88.3, 97.5, 'e'), 'lakepath': (E, 98.2, 103.6, 'e'), 'dusklake': (E, 141.3, 149.4, 'e'),
 'storm': (E, 268.3, 281.0, 'e'), 'lamp': (E, 301.2, 305.2, 'e'), 'olivesun': (E, 307.3, 315.4, 'e'), 'lampbooks': (E, 316.3, 323.4, 'e'),
 'quran': (E, 372.3, 383.5, 'e'), 'famdua': (E, 354.2, 359.6, 'e'), 'girlsdua': (E, 366.2, 371.6, 'e'), 'road': (E, 396.3, 408.4, 'e'),
 'milky': (E, 409.3, 413.4, 'e'),
 'cradle': (FM + 's06.mp4', 0.3, 7.8, 'n'), 'clay': (FM + 's01.mp4', 0.3, 7.8, 'n'), 'faerial': (FM + 's03.mp4', 0.3, 7.8, 'n'), 'olive_road': (FM + 's27.mp4', 0.3, 7.8, 'n'),
}
# shots: (first line index, [source names played in order within the shot span], card)
SHOTS = [
 (0, ['desert']), (2, ['milky']), (4, ['olive_road']),
 (6, ['hill']), (7, ['boats']), (8, ['village', 'aerial']), (9, ['sunrays']),
 (10, ['milky']), (11, ['desert']), (12, ['lakepath', 'boats']), (14, ['storm']),
 (16, ['dawn']), (17, ['dawn']), (18, ['cradle', 'clay', 'darkroom', 'faerial']), (19, ['sunrays']),
 (21, ['faerial']), (22, ['olivesun']),
 (23, ['milky']), (24, ['storm']), (25, ['boats']),
 (26, ['dawn']), (27, ['dawn']), (28, ['road']), (29, ['lakepath', 'olivesun']), (31, ['storm']),
 (32, ['dawn']), (33, ['lamp', 'darkroom']), (35, ['quran']),
 (37, ['sunrays']), (38, ['village', 'aerial']), (40, ['storm']),
 (42, ['arab']), (43, ['arab', 'lamp']), (45, ['milky']), (46, ['road']),
 (47, ['girlsdua']), (48, ['olive_road']), (49, ['road']),
]

# ---------------- cards ----------------
Q = json.load(open('/home/claude/dl/qj/package/dist/quran_en.json'))
def V(s, a): return Q[s - 1]['verses'][a - 1]['text']
KF = {'ٗ': 'ࣰ', 'ٞ': 'ࣱ', 'ٖ': 'ࣲ', '۞': '', '\u00a0': ' '}
def fixar(t):
    for a, b in KF.items(): t = t.replace(a, b)
    return ' '.join(t.split())
v116 = V(5, 116).split(); k = [i for i, w in enumerate(v116) if 'سُبۡحَٰنَكَ' in w][0] - 1
v110 = V(5, 110).split(); k110 = [i for i, w in enumerate(v110) if 'وَٰلِدَتِكَ' in w][0]
def strip_q(s): return s.strip().strip('"').replace('\\"', '"')
CARD = {
 11: ('QURAN  ·  Al-Ma\'idah 5:109', V(5, 109), LINES[11]),
 17: ('QURAN  ·  Al-Ma\'idah 5:110', ' '.join(v110[:k110 + 1]), LINES[17]),
 21: ('QURAN  ·  Al Imran 3:51', V(3, 51), '"Allah is my Lord and your Lord, so worship Him. That is the straight path."'),
 23: ('QURAN  ·  Al-Ma\'idah 5:116', ' '.join(v116[:k]), LINES[23].replace('And then, the question. ', '')),
 27: ('QURAN  ·  Al-Ma\'idah 5:116', ' '.join(v116[k:]), LINES[27]),
 28: ('QURAN  ·  Al-Ma\'idah 5:117', V(5, 117), LINES[28]),
 32: ('QURAN  ·  Al-Ma\'idah 5:118', V(5, 118), LINES[32]),
 37: ('QURAN  ·  Al-Ma\'idah 5:119', V(5, 119), LINES[37]),
 44: ('HADITH  ·  Sahih Muslim 202  (meaning)', None, 'The Prophet (peace be upon him) recited the words of Ibrahim and of Isa, raised his hands and wept: "O Allah, my ummah, my ummah." Jibril was sent to him, then sent back with the message: "We will please you concerning your ummah, and We will not grieve you."'),
 45: ('HADITH  ·  Sahih al-Bukhari 4625  (meaning)', None, 'The Prophet (peace be upon him) said that on the Day of Judgement he will say what the righteous servant (Isa) said: "I was a witness over them as long as I was among them."'),
}
def tw(d, t, f, rtl=False):
    b = d.textbbox((0, 0), t, font=f, direction='rtl' if rtl else None); return b[2] - b[0]
def wrap(d, text, f, m, rtl=False):
    L = []; c = ''
    for w in text.split():
        t = (c + ' ' + w).strip()
        if tw(d, t, f, rtl) <= m or not c: c = t
        else: L.append(c); c = w
    return L + [c]
os.makedirs('cards', exist_ok=True)
def make_card(i):
    lab, ar, en = CARD[i]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pan = Image.new('RGBA', (W, H), (8, 14, 28, 150)); im.alpha_composite(pan); d = ImageDraw.Draw(im)
    blocks = []; tot = 0
    if ar:
        s = 72
        while True:
            fa = F(AR, s); al = wrap(d, fixar(ar), fa, 1600, True); lh = int(s * 2.2)
            if len(al) * lh <= 470 or s <= 40: break
            s -= 2
        blocks.append(('ar', al, fa, lh)); tot += len(al) * lh + 40
    e = 44 if ar else 50
    while True:
        fe = F(LO, e); el = wrap(d, en, fe, 1500); eh = int(e * 1.45)
        if len(el) * eh <= (300 if ar else 520) or e <= 28: break
        e -= 1
    blocks.append(('en', el, fe, eh)); tot += len(el) * eh
    y = (H - tot) // 2
    for kind, ls, f, lh in blocks:
        for ln in ls:
            if kind == 'ar': d.text(((W - tw(d, ln, f, True)) // 2, y + int(lh * .05)), ln, font=f, fill=GOLD + (255,), direction='rtl')
            else: d.text(((W - tw(d, ln, f)) // 2, y), ln, font=f, fill=CREAM + (255,))
            y += lh
        if kind == 'ar': y += 40
    fl = F(PSB, 34); d.text(((W - tw(d, lab, fl)) // 2, y + 30), lab, font=fl, fill=MINT + (255,))
    im.save(f'cards/c{i:02d}.png')
for i in CARD: make_card(i)
def make_label(i):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(PSB, 28); t = SECTIONS[i]
    w = tw(d, t, f); d.rounded_rectangle([56, 48, 56 + w + 44, 104], 8, fill=(8, 14, 28, 170)); d.rectangle([56, 48, 62, 104], fill=GOLD + (255,))
    d.text((80, 56), t, font=f, fill=CREAM + (255,)); im.save(f'cards/s{i:02d}.png')
for i in SECTIONS: make_label(i)
def endcard():
    im = Image.new('RGBA', (W, H), (8, 14, 28, 170)); d = ImageDraw.Draw(im)
    c = lambda t, y, f, col: d.text(((W - tw(d, t, f)) // 2, y), t, font=f, fill=col + (255,))
    c('NEXT EPISODE', 330, F(PSB, 40), MINT); c("Jesus's Return", 400, F(PB, 96), GOLD)
    c('What the Prophet (peace be upon him) told us about the day he will come back', 540, F(PR, 34), CREAM)
    c('Subscribe: Quran Explained Simply', 700, F(PSB, 44), CREAM); c('Send this to someone who needs it.', 770, F(PR, 36), CREAM)
    im.save('cards/end.png')
endcard()

# ---------------- shot rendering ----------------
os.makedirs('seg', exist_ok=True)
def crop_f(mode):
    if mode == 'e': return 'crop=1707:960:106:0,scale=1920:1080'
    return 'scale=1920:1080'
def render_piece(name, D, out, zoom_in=True):
    f, s0, s1, mode = SRC[name]; S = s1 - s0
    if D <= S: inp = f"-ss {s0 + (S - D) / 2:.3f} -t {D:.3f} -i {f}"; pre = ''
    elif D <= S * 1.8: inp = f"-ss {s0} -t {S:.3f} -i {f}"; pre = f'setpts={D / S:.4f}*PTS,'
    else:
        inp = f"-ss {s0} -t {S:.3f} -i {f}"; pre = f'split[x][y];[y]reverse[r];[x][r]concat=n=2:v=1:a=0,setpts={max(1.0, D / (2 * S)):.4f}*PTS,'
    z = "scale='iw*(1+0.06*t/{D})':-1,crop=1920:1080".format(D=D) if zoom_in else "scale='iw*(1.06-0.06*t/{D})':-1,crop=1920:1080".format(D=D)
    vf = f"[0:v]{pre}fps={FPS},{crop_f(mode)},scale=2034:1144,{z.replace('scale=','scale=w=').replace(':-1',':h=-2:eval=frame')},trim=duration={D:.3f},setpts=PTS-STARTPTS[v]"
    sh(f"ffmpeg -v error -y {inp} -filter_complex \"{vf}\" -map [v] -an -r {FPS} -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {out}")
spans = []
for j, (li, srcs) in enumerate(SHOTS):
    st = 0.0 if j == 0 else LS[li] - 0.35
    en = (LS[SHOTS[j + 1][0]] - 0.35) if j + 1 < len(SHOTS) else END_T
    spans.append((st, en, li, srcs))
# split out logo
pieces = []
for j, (st, en, li, srcs) in enumerate(spans):
    if st < LOGO_T < en:  # cut shot at logo
        pieces.append((st, LOGO_T, li, srcs)); pieces.append(('LOGO',)); pieces.append((LOGO_T + 7.5, en, li, srcs))
    else: pieces.append((st, en, li, srcs))
SEG = []
for n, p in enumerate(pieces):
    if p[0] == 'LOGO':
        o = f'seg/{n:03d}.mp4'; sh(f"ffmpeg -v error -y -i /home/claude/fm/logo_intro.mp4 -an -r {FPS} -vf fps={FPS},scale=1920:1080 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {o}"); SEG.append(o); continue
    st, en, li, srcs = p; D = en - st; parts = []
    sub = D / len(srcs)
    for m, s in enumerate(srcs):
        o = f'seg/{n:03d}_{m}.mp4'; render_piece(s, sub, o, zoom_in=(n + m) % 2 == 0); parts.append(o)
    if len(parts) > 1:
        with open('seg/l.txt', 'w') as fh: fh.write(''.join(f"file '{os.path.abspath(x)}'\n" for x in parts))
        o = f'seg/{n:03d}.mp4'; sh(f"ffmpeg -v error -y -f concat -safe 0 -i seg/l.txt -c copy {o}")
    else: o = parts[0]
    SEG.append(o)
with open('seg/all.txt', 'w') as fh: fh.write(''.join(f"file '{os.path.abspath(x)}'\n" for x in SEG))
sh("ffmpeg -v error -y -f concat -safe 0 -i seg/all.txt -c copy base.mp4")
# end-card background extends last shot; append 8 s of milky
render_piece('milky', 8.0, 'seg/end_bg.mp4')
with open('seg/all2.txt', 'w') as fh: fh.write(f"file '{os.path.abspath('base.mp4')}'\nfile '{os.path.abspath('seg/end_bg.mp4')}'\n")
sh("ffmpeg -v error -y -f concat -safe 0 -i seg/all2.txt -c copy base2.mp4")
print('base', dur('base2.mp4'), 'expected', TOTAL, file=sys.stderr)

# ---------------- captions (ASS) ----------------
WD = json.load(open('words.json'))
def norm(w): return re.sub(r'[^a-z0-9]', '', w.lower())
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h}:{m:02d}:{s:05.2f}"
ev = []
for i, line in enumerate(LINES):
    if i in CARDLINES: continue
    sw = line.replace('\\"', '"').split(); ww = WD[f'vo/l{i:02d}.mp3']
    a = [norm(x) for x in sw]; b = [norm(x[0]) for x in ww]; times = [None] * len(sw)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for q in range(blk.size): times[blk.a + q] = (ww[blk.b + q][1], ww[blk.b + q][2])
    known = [q for q, v in enumerate(times) if v]
    for q in range(len(sw)):
        if times[q] is None:
            pv = max([x for x in known if x < q], default=None); nx = min([x for x in known if x > q], default=None)
            s0 = times[pv][1] if pv is not None else 0.0; s1 = times[nx][0] if nx is not None else LD[i]
            times[q] = (s0, max(s0 + 0.05, s1))
    cur = []
    for q, wd in enumerate(sw):
        cur.append((wd, LS[i] + times[q][0], LS[i] + times[q][1]))
        txt = ' '.join(x[0] for x in cur)
        if len(cur) >= 6 or len(txt) > 36 or (wd[-1] in '.?!:,' and len(cur) >= 3) or q == len(sw) - 1:
            ev.append(cur); cur = []
for k2 in range(len(ev) - 1):
    pass
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins Medium,54,&H0068C6F0,&H00F0F0F5,&H00141414,&H80000000,0,0,0,0,100,100,0,0,1,3,2,2,80,80,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
out = []
for k2, c in enumerate(ev):
    s = c[0][1]; e = c[-1][2] + 0.25
    if k2 + 1 < len(ev): e = min(e, ev[k2 + 1][0][1] - 0.02)
    parts = ''; prev = s
    for wd, a1, b1 in c:
        cs = max(1, int(round((b1 - prev) * 100))); parts += f"{{\\kf{cs}}}{wd} "; prev = b1
    out.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{parts.strip()}")
open('caps.ass', 'w').write(hdr + '\n'.join(out) + '\n')

# ---------------- overlays (cards, labels, end) ----------------
ovs = []
for i in CARD:
    s = LS[i] - 0.2; e = LS[i] + LD[i] + 0.6
    if i == 44: s = LS[43] - 0.2
    ovs.append((f'cards/c{i:02d}.png', s, e))
for i in SECTIONS: ovs.append((f'cards/s{i:02d}.png', LS[i] - 0.3, LS[i] + 4.0))
ovs.append(('cards/end.png', END_T + 0.2, TOTAL))
ins = ' '.join(f'-loop 1 -i {p}' for p, _, _ in ovs)
fc = '[0:v]null[b0]'; last = 'b0'
for n, (p, s, e) in enumerate(ovs):
    fc += f";[{n + 1}:v]format=rgba,fade=t=in:st={s:.2f}:d=0.35:alpha=1,fade=t=out:st={e - 0.35:.2f}:d=0.35:alpha=1[o{n}];[{last}][o{n}]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})':shortest=1[b{n + 1}]"; last = f'b{n + 1}'
fc += f";[{last}]ass=caps.ass:fontsdir={GF},fade=t=out:st={TOTAL - 1.2:.2f}:d=1.2[v]"
open('fc.txt', 'w').write(fc)

# ---------------- audio ----------------
ains = ' '.join(f'-i vo/l{i:02d}.mp3' for i in range(N)) + ' -i /home/claude/fm/logo_intro.mp4'
af = ';'.join(f"[{i}:a]aresample={SR},aformat=channel_layouts=stereo,adelay={int(LS[i] * 1000)}|{int(LS[i] * 1000)}[n{i}]" for i in range(N))
af += f";[{N}:a]aresample={SR},aformat=channel_layouts=stereo,volume=0.9,adelay={int(LOGO_T * 1000)}|{int(LOGO_T * 1000)}[lg]"
tt = np.arange(int(TOTAL * SR)) / SR
pad = sum(a * np.sin(2 * np.pi * f * tt + np.sin(2 * np.pi * 0.07 * tt * kk)) for kk, (f, a) in enumerate([(73.42, 0.5), (110.0, 0.35), (146.83, 0.25), (220.0, 0.12), (293.66, 0.06)], 1))
pad *= 0.55 + 0.45 * np.sin(2 * np.pi * tt / 23.0) ** 2
env = np.ones_like(tt); fi = int(3 * SR); env[:fi] = np.linspace(0, 1, fi); env[-fi:] = np.linspace(1, 0, fi)
lo, hi = int(LOGO_T * SR), int((LOGO_T + 7.4) * SR); env[lo:hi] *= 0.15
pad = pad * env / np.max(np.abs(pad)) * 0.09
noise = np.convolve(np.random.default_rng(1).standard_normal(len(tt)), np.ones(400) / 400, 'same') * 0.6
pad = pad + noise * 0.02 * env
stt = np.stack([pad, pad * 0.97], 1); w = wave.open('pad.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((stt * 32767).astype(np.int16).tobytes()); w.close()
ains += ' -i pad.wav'
mix = ''.join(f'[n{i}]' for i in range(N)) + f'[lg][{N + 1}:a]'
af += f";{mix}amix=inputs={N + 2}:normalize=0:duration=longest,atrim=0:{TOTAL:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open('af.txt', 'w').write(af)
sh(f"ffmpeg -v error -y {ains} -filter_complex_script af.txt -map [a] -ar {SR} -c:a pcm_s16le mix.wav")

# ---------------- final ----------------
sh(f"ffmpeg -v error -y -i base2.mp4 {ins} -i mix.wav -filter_complex_script fc.txt -map [v] -map {len(ovs) + 1}:a -t {TOTAL:.3f} -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart master_tmp.mp4")
os.replace('master_tmp.mp4', 'ep5_master_v3.mp4')
json.dump(dict(LS=LS, LD=LD, LOGO_T=LOGO_T, END_T=END_T, TOTAL=TOTAL), open('timeline.json', 'w'))
print('done', dur('ep5_master_v3.mp4'), file=sys.stderr)
