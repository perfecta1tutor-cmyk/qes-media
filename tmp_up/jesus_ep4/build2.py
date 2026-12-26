import json, subprocess, math, re, difflib, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
FONTS = '/home/claude/qes-media/lib/fonts/'
W, H, FPS = 1920, 1080, 30
SR = 48000
GOLD = (240, 198, 104); CREAM = (245, 240, 230); NAVY = (14, 27, 48)
PREVIEW = '--preview' in sys.argv

def font(n, s): return ImageFont.truetype(FONTS + n, s, layout_engine=ImageFont.Layout.RAQM)
FSB = {s: font('Poppins-SemiBold.ttf', s) for s in (24, 28, 32, 36, 40, 44, 52)}
FB = {s: font('Poppins-Bold.ttf', s) for s in (30, 36, 44, 56, 64, 76)}
FR = {s: font('Poppins-Regular.ttf', s) for s in (24, 26, 30)}
FQ = {s: font('AmiriQuran.ttf', s) for s in (56, 64, 72, 96)}

LINES = json.load(open('lines.json'))
WORDS = json.load(open('words.json'))

def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def pcm(f, ar=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(ar), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()

# ---------------- timeline ----------------
LOGO_SRC = ('ref/fm.mp4', 22.17, 29.80)
SECTION = {6, 9, 13, 15, 17, 19, 21}
VO = [pcm(f'vo/l{i:02d}.mp3') for i in range(len(LINES))]
# ChatGPT FIX G-C160 applied by trimming (no re-voice): keep-segments in line-local seconds
TRIM = {5: [(3.6, None)], 7: [(0.0, 2.95), (16.7, None)], 12: []}
NEWTXT = {5: 'He asked who would stand with him.', 7: 'The Quran calls them, al-Hawaariyyoon. And Allah says He inspired them to believe.', 12: ''}
GAP = 0.35
for i, segs in TRIM.items():
    a = VO[i]; ww = WORDS[f'vo/l{i:02d}.mp3']; parts = []; nw = []; off = 0.0
    for (s0, s1) in segs:
        s1 = s1 if s1 is not None else len(a) / SR
        seg = a[int(s0 * SR):int(s1 * SR)].copy(); f = int(0.03 * SR)
        seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        parts.append(seg)
        nw += [(w[0], w[1] - s0 + off, w[2] - s0 + off) for w in ww if w[1] >= s0 - 0.02 and w[2] <= s1 + 0.05]
        off += len(seg) / SR + GAP
        parts.append(np.zeros(int(GAP * SR), np.float32))
    VO[i] = np.concatenate(parts[:-1]) if parts else np.zeros(0, np.float32)
    WORDS[f'vo/l{i:02d}.mp3'] = nw; LINES[i] = NEWTXT[i]
LD = [len(a) / SR for a in VO]


NEWTXT_N = json.load(open('newlines.json'))
WORDS_N = json.load(open('words_n.json'))
SEQ = [('l0',0.6),('l1',0.55),('n01',0.7),('l2',0.8),('LOGO',0),('l3',0.5),('l4',0.9),('l5',0.55),('l6',1.1),('n13',0.6),('l7',0.8),
       ('n02',0.6),('n03',0.5),('l8',0.8),('n04',1.1),('l9',0.6),('l10',0.8),('l11',0.8),('n05',0.5),('n14',0.6),('l13',1.1),('n06',0.6),
       ('l14',0.7),('l15',1.1),('n07',0.8),('n08',1.0),('n09',0.6),('l16',0.7),('l17',1.1),('l18',0.8),('n10',0.6),('l19',1.1),('n11',0.6),
       ('l20',0.9),('n12',0.6),('n16',1.1),('l21',0.9),('l22',0.9)]
KEYS = []; VO2 = []; LINES2 = []; WORDS2 = {}
for k, p in SEQ:
    if k == 'LOGO': continue
    if k[0] == 'l':
        i = int(k[1:]); a = VO[i]; txt = LINES[i]; ww = WORDS[f'vo/l{i:02d}.mp3']
    else:
        a = pcm(f'vo/{k}.mp3'); txt = NEWTXT_N[k]; ww = WORDS_N[f'vo/{k}.mp3']
    KEYS.append(k); VO2.append(a); LINES2.append(txt); WORDS2[f'vo/x{len(KEYS)-1:02d}.mp3'] = ww
LINES, VO = LINES2, VO2
LD = [len(a) / SR for a in VO]
t = 0.0; LS = []; j = 0
for k, p in SEQ:
    if k == 'LOGO':
        LOGO_T = t + 0.4; t = LOGO_T + (LOGO_SRC[2] - LOGO_SRC[1]) + 0.5; continue
    t += p; LS.append(t); t += LD[j]; j += 1
IDX = {k: n for n, k in enumerate(KEYS)}
END_T = LS[IDX['l22']]
TOTAL = END_T + LD[IDX['l22']] + 9.0
NF = int(TOTAL * FPS)
print('total', round(TOTAL, 2), 'logo at', round(LOGO_T, 2), file=sys.stderr)
def L(k, a=0.0): return LS[IDX[k]] + a
def LE(k, a=0.0): return LS[IDX[k]] + LD[IDX[k]] + a

# word timings: map script words onto whisper timings
def norm(w): return re.sub(r'[^a-z0-9]', '', w.lower())
CAPS = []  # (start, end, [(word, ws, we)])
ALLW = []
for i, line in enumerate(LINES):
    sw = line.split()
    ww = WORDS2[f'vo/x{i:02d}.mp3']
    if not sw: ALLW.append([]); continue
    a = [norm(x) for x in sw]; b = [norm(x[0]) for x in ww]
    times = [None] * len(sw)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = (ww[blk.b + k][1], ww[blk.b + k][2])
    # interpolate gaps
    known = [k for k, v in enumerate(times) if v]
    for k in range(len(sw)):
        if times[k] is None:
            prev = max([j for j in known if j < k], default=None)
            nxt = min([j for j in known if j > k], default=None)
            s0 = times[prev][1] if prev is not None else 0.0
            s1 = times[nxt][0] if nxt is not None else LD[i]
            lo = prev if prev is not None else -1; hi = nxt if nxt is not None else len(sw)
            n = hi - lo - 1; pos = k - lo
            seg = (s1 - s0) / max(n, 1)
            times[k] = (s0 + seg * (pos - 1), s0 + seg * pos)
    words = [(sw[k], LS[i] + times[k][0], LS[i] + times[k][1]) for k in range(len(sw))]
    ALLW.append(words)
    # chunk
    cur = []
    for k, wd in enumerate(words):
        cur.append(wd)
        txt = ' '.join(x[0] for x in cur)
        brk = wd[0][-1] in '.?!:,' and len(cur) >= 3
        if len(cur) >= 7 or len(txt) > 40 or brk or k == len(words) - 1:
            CAPS.append(cur); cur = []
CAPW = [(c[0][1], c[-1][2], c) for c in CAPS]

def wt(k, word, nth=0):
    hits = [w for w in ALLW[IDX[k]] if norm(w[0]).startswith(norm(word))]
    return hits[min(nth, len(hits) - 1)][1]


# ---------------- images ----------------
def load_img(name):
    if name.startswith('fm_'):
        im = Image.open(f'img/{name}.png').convert('RGB').crop((192, 0, 1728, 864))
    elif name.startswith('img5top'):
        im = Image.open('img/img5.jpg').convert('RGB').crop((500, 0, 1496, 560))
    else:
        im = Image.open(f'img/{name}.jpg').convert('RGB')
    im = im.resize((2304, 1296), Image.LANCZOS)
    return np.asarray(im)[:, :, ::-1].copy()
IMG = {}
def img(name):
    if name not in IMG: IMG[name] = load_img(name)
    return IMG[name]

# shot = (start, end, image, (cx0,cy0,z0), (cx1,cy1,z1)) ; c in 0..1 of source, z = zoom (1 = full frame)

# ---- video sources ----
FMV = {'F_aerial': (10.9, 18.7), 'F_market': (42.95, 47.45), 'F_window': (5.45, 10.75), 'F_kids': (64.35, 68.3),
       'F_supper': (147.7, 162.6), 'F_lakeboats': (162.8, 170.7), 'F_road': (186.4, 195.7)}
CLIPS = {c: f'clips/{c}.mp4' for c in ['c01','c02','c03','c04','c05','c06','c07','c08','c09','c10','c11','c12','c13','c14','c15','c16']}
FALLBACK = {'c01':'img1','c02':'img6','c03':'img2','c04':'img4','c05':'img3','c06':'img7','c07':'img8','c08':'F_aerial','c09':'F_lakeboats',
            'c10':'img5top','c11':'img6','c12':'img1','c13':'img7','c14':'img7','c15':'img1','c16':'F_road'}
def have(c): return os.path.exists(CLIPS.get(c, '')) and os.path.getsize(CLIPS[c]) > 10000
def S(name):
    if name in CLIPS and not have(name): return FALLBACK[name]
    return name
VC = {}
CLIPCUT = {'c04': (0, 2.5), 'c15': (3.0, 6.5)}  # QA: c04 has a standing robed figure entering after 2.6 s; c15 cloth morph at 1-2.5 s
def vframes(name):
    if name in VC: return VC[name]
    if name in FMV:
        a, b = FMV[name]
        cmd = ['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', 'ref/fm.mp4', '-vf', 'crop=1536:864:192:0,scale=896:504', '-r', '30']
    else:
        a, b = CLIPCUT.get(name, (0, 99))
        cmd = ['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', CLIPS[name], '-vf', 'scale=896:504:flags=lanczos', '-r', '30']
    raw = subprocess.run(cmd + ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 504, 896, 3)
    if len(VC) >= 2: VC.pop(next(iter(VC)))
    VC[name] = fr
    return fr
def isvid(name): return name in FMV or name in CLIPS
SHOTS = []
X = 0.7
def shot(s, e, name, a=(0.5, 0.5, 1.0), b=(0.5, 0.5, 1.08)):
    SHOTS.append((s, e, S(name), a, b))
def span(s, e, names, kb=None):
    n = len(names); d = (e - s) / n
    for q, nm in enumerate(names):
        s0 = s + q * d - (X if q else 0); e0 = s + (q + 1) * d
        k = kb[q] if kb else ((0.5, 0.5, 1.0), (0.5, 0.5, 1.08))
        shot(s0, e0, nm, *k)
def nxt(k):
    j = IDX[k] + 1
    return LS[j] if j < len(LS) else END_T
# assignments: (item key, [sources])
PLAN = [('l0', ['c01']), ('l1', ['c15']), ('n01', ['c08', 'F_aerial']), ('l2', ['c02']),
        ('l3', ['fm_1', 'F_kids', 'F_window']), ('l4', ['c03']), ('l5', ['c04']), ('l6', ['c05']), ('n13', ['c09']),
        ('l7', ['F_aerial']), ('n02', ['c09', 'img3']), ('n03', ['img4']), ('l8', ['c05', 'img3']), ('n04', ['F_lakeboats']),
        ('l9', ['fm_166', 'c15']), ('l10', ['c01']), ('l11', ['c12']), ('n05', ['c12']), ('n14', ['img4']),
        ('l13', ['c02', 'c15']), ('n06', ['c13', 'F_supper']), ('l14', ['F_supper']), ('l15', ['c02']), ('n07', ['img6']),
        ('n08', ['c11']), ('n09', ['c11', 'c13']), ('l16', ['c16']), ('l17', ['c06']), ('l18', ['c06']), ('n10', ['c14']),
        ('l19', ['c07']), ('n11', ['c07', 'img8']), ('l20', ['c14']), ('n12', ['c14', 'img7']), ('n16', ['F_road']), ('l21', ['c10'])]
for q, (k, srcs) in enumerate(PLAN):
    s = 0.0 if q == 0 else L(k, -0.45)
    e = (L(PLAN[q + 1][0], -0.45) + X) if q + 1 < len(PLAN) else END_T + 0.1
    if k == 'l2': e = LOGO_T + 0.2
    if k == 'l3': s = LOGO_T + 7.55
    span(s, e, srcs)

def bg_frame(sh, tt):
    s, e, name, a, b = sh
    p = (tt - s) / max(e - s, 1e-3); p = max(0, min(1, p))
    p = p * p * (3 - 2 * p) * 0.6 + p * 0.4
    cx, cy, z = [a[k] + (b[k] - a[k]) * p for k in range(3)]
    src = img(name); sh_, sw_ = src.shape[:2]
    vw = sw_ / z; vh = sh_ / z
    x0 = min(max(cx * sw_ - vw / 2, 0), sw_ - vw); y0 = min(max(cy * sh_ - vh / 2, 0), sh_ - vh)
    sc = W / vw
    M = np.array([[sc, 0, -x0 * sc], [0, sc, -y0 * sc]], np.float32)
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# logo frames
LOGO_FR = None
def logo_frames():
    global LOGO_FR
    if LOGO_FR is None:
        n = int((LOGO_SRC[2] - LOGO_SRC[1]) * FPS)
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(LOGO_SRC[1]), '-i', LOGO_SRC[0], '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
        LOGO_FR = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return LOGO_FR

# ---------------- overlays ----------------
def shadow_text(d, xy, txt, f, fill, anchor='la', sh=3, sa=170):
    x, y = xy
    d.text((x + sh, y + sh), txt, font=f, fill=(0, 0, 0, sa), anchor=anchor)
    d.text((x, y), txt, font=f, fill=fill, anchor=anchor)

def wrap_lines(d, txt, f, maxw):
    out, cur = [], ''
    for w_ in txt.split():
        tt = (cur + ' ' + w_).strip()
        if d.textlength(tt, font=f) > maxw and cur: out.append(cur); cur = w_
        else: cur = tt
    if cur: out.append(cur)
    return out

def layer(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def L_label(txt):
    im = layer(); d = ImageDraw.Draw(im)
    f = FSB[28]; tw = d.textlength(txt, font=f)
    d.rounded_rectangle((48, 44, 48 + tw + 62, 96), 10, fill=(10, 18, 32, 150))
    d.rectangle((64, 58, 68, 82), fill=GOLD)
    d.text((84, 70), txt, font=f, fill=CREAM, anchor='lm')
    return im

def L_ref(txt):
    im = layer(); d = ImageDraw.Draw(im)
    shadow_text(d, (W - 44, H - 34), txt, FSB[24], (235, 228, 210, 235), anchor='rs', sh=2)
    return im

def L_tag(txt):
    im = layer(); d = ImageDraw.Draw(im)
    shadow_text(d, (W - 44, 70), txt, FR[24], (235, 228, 210, 220), anchor='rm', sh=2)
    return im

def grad(im, y0, y1, a):
    g = np.zeros((H, W), np.uint8)
    for y in range(H):
        if y < y0: v = 0
        elif y < y1: v = a * (1 - abs((y - (y0 + y1) / 2) / ((y1 - y0) / 2)) ** 2)
        else: v = 0
        g[y] = int(max(v, 0))
    dark = Image.new('RGBA', (W, H), (5, 10, 20, 0)); dark.putalpha(Image.fromarray(g))
    return Image.alpha_composite(dark, im)

def L_verse(ar, en, ref=None, y=250, arsize=72, en2=None):
    im = layer(); d = ImageDraw.Draw(im)
    f = FQ[arsize]
    w = d.textlength(ar, font=f, direction='rtl', language='ar')
    if w > 1700:
        f = FQ[56]; w = d.textlength(ar, font=f, direction='rtl', language='ar')
    for dx, dy in ((3, 3),):
        d.text(((W - w) / 2 + dx, y + dy), ar, font=f, fill=(0, 0, 0, 160), direction='rtl', language='ar')
    d.text(((W - w) / 2, y), ar, font=f, fill=GOLD, direction='rtl', language='ar')
    bb = d.textbbox(((W - w) / 2, y), ar, font=f, direction='rtl', language='ar')
    yy = bb[3] + 34
    for ln in wrap_lines(d, en, FSB[40], 1400):
        shadow_text(d, (W / 2, yy), ln, FSB[40], CREAM, anchor='mt'); yy += 54
    if en2:
        yy += 6
        for ln in wrap_lines(d, en2, FR[30], 1300):
            shadow_text(d, (W / 2, yy), ln, FR[30], (230, 224, 210, 240), anchor='mt'); yy += 42
    if ref:
        shadow_text(d, (W / 2, yy + 14), ref, FSB[28], GOLD, anchor='mt')
    return grad(im, y - 160, yy + 170, 195)

def L_quote(txt, ref, y=330):
    im = layer(); d = ImageDraw.Draw(im); yy = y
    for ln in wrap_lines(d, txt, FB[56], 1400):
        shadow_text(d, (W / 2, yy), ln, FB[56], CREAM, anchor='mt'); yy += 74
    shadow_text(d, (W / 2, yy + 16), ref, FSB[32], GOLD, anchor='mt')
    return grad(im, y - 160, yy + 180, 185)

def L_hadith():
    im = layer(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((260, 230, W - 260, 690), 24, fill=(10, 20, 36, 205), outline=GOLD + (200,), width=3)
    shadow_text(d, (W / 2, 290), 'THE PROPHET MUHAMMAD (PEACE BE UPON HIM) SAID', FSB[32], GOLD, anchor='mt', sh=0)
    yy = 380
    for ln in wrap_lines(d, '“Every prophet has a hawari (disciple), and my hawari is az-Zubayr.”', FB[44], 1240):
        shadow_text(d, (W / 2, yy), ln, FB[44], CREAM, anchor='mt', sh=0); yy += 64
    shadow_text(d, (W / 2, yy + 34), 'Sahih al-Bukhari 2846 · Sahih Muslim 2415', FSB[28], GOLD, anchor='mt', sh=0)
    return im

def L_title():
    im = layer(); d = ImageDraw.Draw(im)
    im = grad(im, 140, 900, 210); d = ImageDraw.Draw(im)
    ar = 'سُورَةُ المَائِدَة'
    f = FQ[96]; w = d.textlength(ar, font=f, direction='rtl', language='ar')
    d.text(((W - w) / 2, 260), ar, font=f, fill=GOLD, direction='rtl', language='ar')
    bb = d.textbbox(((W - w) / 2, 260), ar, font=f, direction='rtl', language='ar')
    shadow_text(d, (W / 2, bb[3] + 40), "AL-MA'IDAH · THE TABLE", FB[76], CREAM, anchor='mt')
    shadow_text(d, (W / 2, bb[3] + 150), 'Surah 5 of the Quran', FSB[36], GOLD, anchor='mt')
    return im

def L_reasons(n):
    im = layer(); d = ImageDraw.Draw(im)
    items = ['To eat from it', 'For our hearts to be at rest', 'To know you told us the truth', 'To be its witnesses']
    im = grad(im, 100, 920, 200); d = ImageDraw.Draw(im)
    shadow_text(d, (W / 2, 190), 'THEY GAVE FOUR REASONS', FSB[36], GOLD, anchor='mt')
    for k in range(n):
        y = 300 + k * 110
        d.ellipse((560, y, 620, y + 60), outline=GOLD, width=3)
        d.text((590, y + 31), str(k + 1), font=FB[36], fill=GOLD, anchor='mm')
        shadow_text(d, (650, y + 30), items[k], FB[44], CREAM, anchor='lm')
    shadow_text(d, (W / 2, 770), 'Quran 5:113', FSB[28], GOLD, anchor='mt')
    return im

def L_views(n):
    im = layer(); im = grad(im, 120, 920, 200); d = ImageDraw.Draw(im)
    shadow_text(d, (W / 2, 200), 'DID THE TABLE COME DOWN? TWO VIEWS', FSB[36], GOLD, anchor='mt')
    boxes = [('IT CAME DOWN', 'Most scholars, as Ibn Kathir records: Allah said “I will send it down”, and His promise is true.'),
             ('IT WAS NOT SENT', 'Mujahid and al-Hasan al-Basri: the disciples withdrew their request after the warning.')]
    for k in range(n):
        x0 = 210 + k * 770
        d.rounded_rectangle((x0, 300, x0 + 730, 700), 20, fill=(10, 20, 36, 200), outline=GOLD + (190,), width=3)
        d.text((x0 + 365, 350), boxes[k][0], font=FB[44], fill=GOLD, anchor='mt')
        yy = 440
        for ln in wrap_lines(d, boxes[k][1], FSB[32], 640):
            d.text((x0 + 365, yy), ln, font=FSB[32], fill=CREAM, anchor='mt'); yy += 48
    shadow_text(d, (W / 2, 750), 'Tafsir Ibn Kathir, 5:115', FSB[28], GOLD, anchor='mt')
    return im

def L_next():
    im = layer(); im = grad(im, 280, 820, 200); d = ImageDraw.Draw(im)
    shadow_text(d, (W / 2, 420), 'NEXT EPISODE', FSB[36], GOLD, anchor='mt')
    shadow_text(d, (W / 2, 490), 'The Question on the Day of Judgement', FB[64], CREAM, anchor='mt')
    shadow_text(d, (W / 2, 600), 'Surah Al-Ma\'idah 5:116–118', FSB[32], GOLD, anchor='mt')
    return im

def L_end():
    im = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(im)
    d.text((W / 2, 130), 'NEXT EPISODE: The Question on the Day of Judgement', font=FB[44], fill=CREAM, anchor='mt')
    d.text((W / 2, 220), 'Meanwhile, watch: 5 Miracles of Jesus in the Quran', font=FSB[36], fill=GOLD, anchor='mt')
    th = Image.open('ref/fm_thumb.jpg').convert('RGB').resize((768, 432), Image.LANCZOS)
    d.rectangle((W / 2 - 388, 300 - 4, W / 2 + 388, 300 + 436), fill=GOLD)
    im.paste(th, (int(W / 2 - 384), 300))
    d.text((W / 2, 790), 'Subscribe: Quran Explained Simply', font=FB[44], fill=GOLD, anchor='mt')
    d.text((W / 2, 870), 'Share this story with someone who would love it.', font=FSB[32], fill=CREAM, anchor='mt')
    return im


_bg_still = bg_frame
def bg_frame(sh, tt):
    s, e, name, a, b = sh
    if not isvid(name): return _bg_still(sh, tt)
    fr = vframes(name); n = len(fr)
    dur_ = e - s; srcdur = n / 30.0
    speed = min(1.0, max(0.55, srcdur / max(dur_, 0.1)))
    pos = (tt - s) * speed * 30.0
    if dur_ * speed > srcdur and name in CLIPS:  # ping-pong for long holds
        per = 2 * (n - 1); m = int(pos) % per; k = m if m < n else per - m
    else:
        k = min(int(pos), n - 1)
    img_ = fr[max(0, k)]
    p = max(0, min(1, (tt - s) / max(dur_, 1e-3))); z = 1.0 + 0.06 * p
    hh, ww = img_.shape[:2]; vw, vh = ww / z, hh / z; x0 = (ww - vw) / 2; y0 = (hh - vh) / 2
    sc = W / vw
    M = np.array([[sc, 0, -x0 * sc], [0, sc, -y0 * sc]], np.float32)
    out = cv2.warpAffine(img_, M, (W, H), flags=cv2.INTER_LANCZOS4 if name in CLIPS else cv2.INTER_LINEAR)
    if name in CLIPS:
        bl = cv2.GaussianBlur(out, (0, 0), 1.2); out = cv2.addWeighted(out, 1.35, bl, -0.35, 0)
    return out

# overlay schedule
OV = []
def ov(s, e, key, fn, fade=0.45): OV.append((s, e, key, fn, fade))
ov(L('l1', -0.2), L('n01', -0.3), 'title', L_title)
for k, txt in [('l3', 'LAST TIME · 3:49'), ('l6', 'THE HELPERS · 3:52'), ('n04', 'THE REQUEST · 5:112'), ('l13', "THE DU'A · 5:114"),
               ('l15', 'THE ANSWER · 5:115'), ('n08', 'A PATTERN · 17:59'), ('l17', 'WHAT THE SCHOLARS SAY'), ('l19', 'FOR US')]:
    ov(L(k, -0.3), L(k, 5.2), 'lab' + txt, (lambda tx: (lambda: L_label(tx)))(txt))
ov(LOGO_T + 7.8, LOGO_T + 14.5, 'tag', lambda: L_tag('Illustrative scenes (AI-generated)'))
for s, e, txt in [(L('l3'), LE('l3'), 'Quran 3:49 · 5:110'), (L('l4'), LE('l4'), 'Quran 5:110'), (L('l6'), LE('n13'), 'Quran 3:52'),
                  (L('l7'), LE('l7'), 'Quran 3:52 · 5:111'), (L('n02'), LE('n02'), 'Quran 61:14'),
                  (L('l9'), LE('l10'), 'Quran 5:112'), (L('l11'), LE('n14'), 'Quran 5:113'), (L('l13'), LE('l14'), 'Quran 5:114'),
                  (L('l15'), LE('n07'), 'Quran 5:115'), (L('n08'), LE('n08'), 'Quran 26:154–155 · 17:59 · 91:14'), (L('n09'), LE('l16'), 'Quran 5:115'),
                  (L('l17'), LE('l17'), 'Tafsir Ibn Kathir, 5:115')]:
    ov(s, e, 'ref' + txt + str(round(s)), (lambda tx: (lambda: L_ref(tx)))(txt), 0.3)
ov(wt('l4', 'This'), LE('l4', 0.2), 'q510', lambda: L_quote('“This is nothing but clear magic.”', 'Quran 5:110'))
ov(L('l6'), wt('l6', 'And') - 0.1, 'v352a', lambda: L_verse('مَنۡ أَنصَارِيٓ إِلَى ٱللَّهِۖ', '“Who are my helpers for Allah?”', 'Quran 3:52'))
ov(wt('l6', 'And'), LE('l6', 0.3), 'v352b', lambda: L_verse('نَحۡنُ أَنصَارُ ٱللَّهِ', '“We are Allah\'s helpers. We believe in Allah.”', 'Quran 3:52', en2='Bear witness that we have submitted.'))
ov(wt('n02', 'O'), LE('n02', 0.4), 'q6114', lambda: L_quote('“O you who believe, be helpers of Allah…”', 'Quran 61:14'))
ov(wt('l8', 'He') if any(norm(w[0]) == 'he' for w in ALLW[IDX['l8']]) else L('l8', 5.0), LE('l8', 0.3), 'hadith', L_hadith)
ov(wt('l9', 'Isa'), LE('l9', 0.3), 'v5112', lambda: L_verse('هَلۡ يَسۡتَطِيعُ رَبُّكَ أَن يُنَزِّلَ عَلَيۡنَا مَآئِدَةࣰ مِّنَ ٱلسَّمَآءِۖ', '“Can your Lord send down to us a table of food from the sky?”', 'Quran 5:112', arsize=64))
ov(wt('l10', 'Be'), wt('l10', 'As') - 0.1, 'q5112b', lambda: L_quote('“Be mindful of Allah, if you are believers.”', 'Quran 5:112'))
REAS = [wt('l11', 'We', 0), wt('l11', 'We', 1), wt('l11', 'We', 2), wt('l11', 'And')]
for q in range(4):
    ov(REAS[q], (REAS[q + 1] if q < 3 else LE('n05', 0.4)), f'reas{q}', (lambda n: (lambda: L_reasons(n)))(q + 1), 0.15 if q else 0.4)
ov(wt('l13', 'O'), wt('l13', 'And', 0) - 0.1, 'v5114', lambda: L_verse('رَبَّنَآ أَنزِلۡ عَلَيۡنَا مَآئِدَةࣰ مِّنَ ٱلسَّمَآءِ', '“Our Lord, send down to us a table of food from the sky…”', 'Quran 5:114', en2='“…a celebration for the first of us and the last of us, and a sign from You.”'))
ov(wt('l13', 'And', 0), LE('l13', 0.3), 'v5114b', lambda: L_verse('وَأَنتَ خَيۡرُ ٱلرَّـٰزِقِينَ', '“And provide for us. You are the best of providers.”', 'Quran 5:114'))
ov(wt('n06', 'He', 0), LE('n06', 0.3), 'q_eid', lambda: L_quote('“…a celebration for the first of us and the last of us”', 'Quran 5:114'))
ov(wt('l15', 'I', 0), LE('l15', 0.4), 'v5115', lambda: L_verse('إِنِّي مُنَزِّلُهَا عَلَيۡكُمۡۖ', '“I will send it down to you.”', 'Quran 5:115', en2='“But whoever of you disbelieves after that, I will punish him with a punishment I will not give to anyone else in the worlds.”'))
ov(wt('n08', 'They'), LE('n08', 0.4), 'q1759', lambda: L_quote('“We gave Thamud the she-camel as a clear sign, but they wronged her.”', 'Quran 17:59'))
ov(wt('l17', 'Most'), L('l18', 0.15), 'views1', lambda: L_views(1), 0.4)
ov(L('l18', 0.0), LE('l18', 0.4), 'views2', lambda: L_views(2), 0.15)
ov(wt('l19', 'best') - 0.6, LE('l19', 1.4), 'v5114c', lambda: L_verse('وَأَنتَ خَيۡرُ ٱلرَّـٰزِقِينَ', '“You are the best of providers.”', 'Quran 5:114'))
ov(wt('l21', 'And', 0), LE('l21', 0.2), 'next', L_next)
ov(END_T - 0.3, TOTAL + 1, 'end', L_end, 0.6)

LCACHE = {}
def get_layer(key, fn):
    if key not in LCACHE:
        im = fn(); a = np.asarray(im)
        ys, xs = np.nonzero(a[:, :, 3])
        if len(ys) == 0: LCACHE[key] = None
        else:
            y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            LCACHE[key] = (a[y0:y1, x0:x1, 2::-1].copy(), a[y0:y1, x0:x1, 3:4].copy(), y0, x0)
        if len(LCACHE) > 12: LCACHE.pop(next(iter(LCACHE)))
    return LCACHE[key]

# captions
CC = {}
def cap_layer(ci, wi):
    key = (ci, wi)
    if key in CC: return CC[key]
    words = CAPW[ci][2]
    im = layer(); d = ImageDraw.Draw(im); f = FSB[44]
    txt = ' '.join(w[0] for w in words)
    tw = d.textlength(txt, font=f)
    x = (W - tw) / 2; y = H - 128
    for k, w in enumerate(words):
        col = GOLD if k == wi else (255, 255, 255)
        for dx, dy in ((2, 3), (0, 3), (3, 0)):
            d.text((x + dx, y + dy), w[0], font=f, fill=(0, 0, 0, 200))
        d.text((x, y), w[0], font=f, fill=col)
        x += d.textlength(w[0] + ' ', font=f)
    a = np.asarray(im)
    ys, xs = np.nonzero(a[:, :, 3])
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    CC[key] = (a[y0:y1, x0:x1, 2::-1].copy(), a[y0:y1, x0:x1, 3:4].copy(), y0, x0)
    if len(CC) > 20: CC.pop(next(iter(CC)))
    return CC[key]

def comp(base, lay, alpha):
    if lay is None: return base
    rgb, a, y0, x0 = lay
    a = a.astype(np.float32) * (alpha / 255.0)
    h, w = rgb.shape[:2]
    reg = base[y0:y0 + h, x0:x0 + w]
    base[y0:y0 + h, x0:x0 + w] = reg * (1 - a) + rgb.astype(np.float32) * a
    return base

def frame(fi):
    tt = fi / FPS
    if LOGO_T <= tt < LOGO_T + (LOGO_SRC[2] - LOGO_SRC[1]):
        lf = logo_frames(); k = min(int((tt - LOGO_T) * FPS), len(lf) - 1)
        return lf[k]
    act = [s for s in SHOTS if s[0] <= tt < s[1]]
    if not act:
        base = np.zeros((H, W, 3), np.float32)
    else:
        base = bg_frame(act[0], tt).astype(np.float32)
        if len(act) > 1:
            s2 = act[1]; a = min(1, (tt - s2[0]) / X)
            base = base * (1 - a) + bg_frame(s2, tt).astype(np.float32) * a
    # fade in from black at start, around logo
    if tt < 0.6: base *= tt / 0.6
    for s, e, key, fn, fade in OV:
        if s <= tt < e:
            al = min(1, (tt - s) / fade, (e - tt) / fade) if fade > 0 else 1
            base = comp(base, get_layer(key, fn), max(0, al))
    if tt < END_T - 0.2 and not (L('l1', -0.2) <= tt < L('n01', -0.3)):
        for ci, (s, e, words) in enumerate(CAPW):
            if s - 0.05 <= tt < e + 0.25:
                wi = max([k for k, w in enumerate(words) if w[1] <= tt + 0.03], default=0)
                base = comp(base, cap_layer(ci, wi), 1.0)
                break
    if tt > TOTAL - 1.0: base *= max(0, (TOTAL - tt) / 1.0)
    return np.clip(base, 0, 255).astype(np.uint8)

# ---------------- audio ----------------
def smooth(x, k):
    c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64)]))
    y = (c[k:] - c[:-k]) / k
    pad_l = k // 2
    return np.concatenate([np.full(pad_l, y[0]), y, np.full(len(x) - len(y) - pad_l, y[-1])]).astype(np.float32)

def build_audio():
    n = int(TOTAL * SR) + SR
    vo = np.zeros(n, np.float32)
    for i, a in enumerate(VO):
        s = int(LS[i] * SR); vo[s:s + len(a)] += a
    pk = np.sqrt(np.mean(vo[vo != 0] ** 2)); vo *= 0.12 / pk
    # logo audio
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(LOGO_SRC[1]), '-t', str(LOGO_SRC[2] - LOGO_SRC[1]), '-i', LOGO_SRC[0], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    lg = np.frombuffer(raw, np.float32).copy()
    fade = np.ones(len(lg)); m = int(0.3 * SR); fade[:m] = np.linspace(0, 1, m); fade[-m:] = np.linspace(1, 0, m)
    s = int(LOGO_T * SR); vo[s:s + len(lg)] += lg * fade * 0.9
    # music pad: slow minor chords
    rng = np.random.default_rng(7)
    tt = np.arange(n) / SR
    chords = [(146.83, 174.61, 220.0), (116.54, 146.83, 174.61), (130.81, 164.81, 196.0), (110.0, 130.81, 164.81)]
    pad = np.zeros(n, np.float32)
    seg = 9.0
    for ci in range(int(TOTAL / seg) + 2):
        c = chords[ci % 4]; s0 = int(ci * seg * SR); s1 = min(n, int((ci + 1) * seg * SR + 3 * SR))
        if s0 >= n: break
        t_ = np.arange(s1 - s0) / SR
        env = np.minimum(1, t_ / 3.0) * np.minimum(1, (len(t_) / SR - t_) / 3.0)
        sig = np.zeros(len(t_), np.float32)
        for f0 in c:
            for det in (-0.6, 0.6):
                sig += np.sin(2 * np.pi * (f0 + det) * t_ + rng.uniform(0, 6)) * 0.5
                sig += np.sin(2 * np.pi * (f0 * 2 + det) * t_ + rng.uniform(0, 6)) * 0.12
        pad[s0:s1] += sig * env
    pad += np.sin(2 * np.pi * 73.42 * tt) * 0.8 * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 11))
    pad /= np.max(np.abs(pad)); pad *= 0.045
    # simple lowpass smoothing
    pad = smooth(pad, 24)
    # wind sfx on hillside shots
    noise = rng.standard_normal(n).astype(np.float32)
    k = np.exp(-np.arange(400) / 80.0); k /= k.sum()
    wind = np.convolve(noise, k, mode='same') * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 5.3) * np.sin(2 * np.pi * tt / 2.1))
    wmask = np.zeros(n, np.float32)
    for s, e, name, a, b in SHOTS:
        if name in ('img1', 'img6', 'img5top'):
            i0, i1 = int(s * SR), int(e * SR); wmask[i0:i1] = 1
    wmask = smooth(wmask, SR)
    wind = wind / np.max(np.abs(wind)) * 0.035 * wmask
    # gentle water lapping on lake shots
    wav = np.convolve(noise, np.exp(-np.arange(60) / 15.0) / 15, mode='same') * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 3.7) ** 8)
    lmask = np.zeros(n, np.float32)
    for s, e, name, a, b in SHOTS:
        if name in ('img3', 'fm_166'):
            lmask[int(s * SR):int(e * SR)] = 1
    lmask = smooth(lmask, SR)
    wav = wav / np.max(np.abs(wav)) * 0.03 * lmask
    # silence music under logo
    lgmask = np.ones(n, np.float32); lgmask[int((LOGO_T - 0.3) * SR):int((LOGO_T + 7.9) * SR)] = 0
    lgmask = smooth(lgmask, SR // 2)
    mix = vo + (pad + wind + wav) * lgmask
    end = int((TOTAL - 1.5) * SR); mix[end:] *= np.linspace(1, 0, len(mix) - end)
    mix = mix[:int(TOTAL * SR)]
    st = np.stack([mix, mix], 1)
    st.astype(np.float32).tofile('mix.f32')

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'master.mp4'
    if not PREVIEW: build_audio()
    if '--audio-only' in sys.argv: sys.exit()
    frames = range(NF)
    if PREVIEW:
        for tt in [float(x) for x in os.environ.get('PT', '1,5').split(',')]:
            Image.fromarray(frame(int(tt * FPS))[:, :, ::-1]).save(f'prev_{tt:06.1f}.jpg', quality=85)
        sys.exit()
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'mix.f32',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                            '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', out], stdin=subprocess.PIPE)
    for fi in frames:
        enc.stdin.write(frame(fi).tobytes())
        if fi % 900 == 0: print('frame', fi, '/', NF, file=sys.stderr, flush=True)
    enc.stdin.close(); enc.wait()
    print('done', out, file=sys.stderr)
