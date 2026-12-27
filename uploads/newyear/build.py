import json, subprocess, os, re, difflib
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/claude/ny')
W, H, FPS = 1080, 1920, 30
A = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
PM = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
LO = '/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
AR = '/home/claude/qes-media/lib/fonts/AmiriQuran.ttf'
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
LINES = ["A new year starts this week.", "Islam has no special New Year du'a. But the Prophet, peace be upon him, taught du'as for every fresh start.", "The first is from the Quran.",
 "\"Our Lord, give us good in this world, and good in the Hereafter, and protect us from the punishment of the Fire.\"", "It was the du'a the Prophet, peace be upon him, made more than any other.",
 "The second, he said every morning:", "\"My Lord, I ask You for the good of this day, and the good of what comes after it. And I seek refuge in You from the evil of this day, and the evil of what comes after it.\"",
 "One more year of your life has passed. Make these two du'as tonight, and ask Allah to make the year ahead better than the last.", "Send this to someone you want to pray for."]
CARDS = {3, 6}
WD = {int(k): v for k, v in json.load(open('words.json')).items()}
LD = [dur(f'vo/l{i}.mp3') for i in range(9)]
t = 0.3; LS = []
for i in range(9):
    LS.append(t); t += LD[i] + (0.9 if i in CARDS or i + 1 in CARDS else 0.45)
TOTAL = t + 0.6
# visuals per line group
E = '/home/claude/ep5/ep4v6.mp4'
SH = [(0, 'n', '/home/claude/ep5/new/dawn.mp4', 0, 8), (2, 'e', E, 396.3, 408.4), (3, 'n', '/home/claude/ep5/new/desert.mp4', 0, 7.9), (4, 'n', '/home/claude/ep5/new/arab.mp4', 0, 8),
      (6, 'e', E, 301.2, 305.0), (7, 'e', E, 367.4, 371.6), (8, 'n', '/home/claude/ep5/new/dawn.mp4', 2, 8)]
os.makedirs('s', exist_ok=True); outs = []
for k, (li, mode, f, s0, s1) in enumerate(SH):
    st = 0 if k == 0 else LS[li] - 0.25; en = (LS[SH[k + 1][0]] - 0.25) if k + 1 < len(SH) else TOTAL
    D = en - st; S = s1 - s0; pre = f'setpts={max(1.0, D / S):.4f}*PTS,' if D > S else ''
    crop = 'crop=1707:960:106:0,' if mode == 'e' else ''
    o = f's/{k}.mp4'
    sh(f"ffmpeg -v error -y -ss {s0} -t {S} -i {f} -vf \"{pre}fps={FPS},{crop}scale=-2:2000,crop=1080:1920:x='(iw-1080)/2+40*sin(t/3)':y=40,trim=duration={D:.3f},setpts=PTS-STARTPTS\" -an -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {o}")
    outs.append(o)
open('s/l.txt', 'w').write(''.join(f"file '/home/claude/ny/{o}'\n" for o in outs)); sh("ffmpeg -v error -y -f concat -safe 0 -i s/l.txt -c copy s/base.mp4")
# overlays
def tw(d, t, f, rtl=False):
    b = d.textbbox((0, 0), t, font=f, direction='rtl' if rtl else None); return b[2] - b[0]
def wrap(d, text, f, m, rtl=False):
    L = []; c = ''
    for w in text.split():
        x = (c + ' ' + w).strip()
        if tw(d, x, f, rtl) <= m or not c: c = x
        else: L.append(c); c = w
    return L + [c]
def c(d, t, y, f, col, st=8):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=col, stroke_width=st, stroke_fill=(5, 8, 20))
GOLD = (240, 198, 104); CR = (245, 240, 230); MINT = (142, 226, 196)
def card(path, ar, tr, en, lab):
    im = Image.new('RGBA', (W, H), (8, 14, 28, 160)); d = ImageDraw.Draw(im); y = 420
    fa = F = ImageFont.truetype(AR, 66, layout_engine=ImageFont.Layout.RAQM)
    for ln in wrap(d, ar, fa, 960, True):
        b = d.textbbox((0, 0), ln, font=fa, direction='rtl'); d.text(((W - (b[2] - b[0])) // 2 - b[0], y), ln, font=fa, fill=GOLD + (255,), direction='rtl'); y += 150
    y += 30; ft = ImageFont.truetype(PM, 38)
    for ln in wrap(d, tr, ft, 940): d.text(((W - tw(d, ln, ft)) // 2, y), ln, font=ft, fill=MINT + (255,)); y += 54
    y += 40; fe = ImageFont.truetype(LO, 48)
    for ln in wrap(d, en, fe, 940): d.text(((W - tw(d, ln, fe)) // 2, y), ln, font=fe, fill=CR + (255,)); y += 66
    y += 40; fl = ImageFont.truetype(PM, 40); d.text(((W - tw(d, lab, fl)) // 2, y), lab, font=fl, fill=MINT + (255,))
    im.save(path)
Q = json.load(open('/home/claude/dl/qj/package/dist/quran_en.json'))
_w = Q[1]['verses'][200]['text'].split(); ar201 = ' '.join(_w[3:])
for _a, _b in {'ٗ': 'ࣰ', 'ٞ': 'ࣱ', 'ٖ': 'ࣲ'}.items(): ar201 = ar201.replace(_a, _b)
card('s/c3.png', ar201, "Rabbana atina fid-dunya hasanatan wa fil-akhirati hasanatan wa qina 'adhaban-nar",
     "Our Lord, give us good in this world, and good in the Hereafter, and protect us from the punishment of the Fire.", "QURAN  ·  Al-Baqarah 2:201")
card('s/c6.png', 'رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَذَا الْيَوْمِ وَخَيْرَ مَا بَعْدَهُ، وَأَعُوذُ بِكَ مِنْ شَرِّ مَا فِي هَذَا الْيَوْمِ وَشَرِّ مَا بَعْدَهُ',
     "Rabbi as'aluka khayra ma fi hadhal-yawmi wa khayra ma ba'dah, wa a'udhu bika min sharri ma fi hadhal-yawmi wa sharri ma ba'dah",
     "My Lord, I ask You for the good of this day and the good of what comes after it, and I seek refuge in You from the evil of this day and the evil of what comes after it.", "HADITH  ·  Sahih Muslim 2723")
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
c(d, 'NEW YEAR?', 300, ImageFont.truetype(A, 170), (255, 255, 255)); c(d, 'SAY THESE 2 DU\'AS', 500, ImageFont.truetype(A, 120), (255, 214, 60)); im.save('s/hook.png')
# captions (script words timed by whisper), not on card lines
def norm(w): return re.sub(r'[^a-z0-9]', '', w.lower())
def ts(x): return f"0:{int(x // 60):02d}:{x % 60:05.2f}"
ev = []
for i, line in enumerate(LINES):
    if i in CARDS: continue
    sw = line.split(); ww = WD[i]; a = [norm(x) for x in sw]; b = [norm(x[0]) for x in ww]; tm = [None] * len(sw)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for q in range(blk.size): tm[blk.a + q] = (ww[blk.b + q][1], ww[blk.b + q][2])
    for q in range(len(sw)):
        if tm[q] is None:
            pv = next((tm[x] for x in range(q - 1, -1, -1) if tm[x]), (0, 0)); nx = next((tm[x] for x in range(q + 1, len(sw)) if tm[x]), (LD[i], LD[i]))
            tm[q] = (pv[1], max(pv[1] + 0.05, nx[0]))
    cur = []
    for q, w in enumerate(sw):
        cur.append((w, LS[i] + tm[q][0], LS[i] + tm[q][1]))
        if len(cur) >= 3 or w[-1] in '.,:?' or q == len(sw) - 1: ev.append(cur); cur = []
L = []
for k, e in enumerate(ev):
    s = e[0][1]; en = e[-1][2] + 0.2
    if k + 1 < len(ev): en = min(en, ev[k + 1][0][1] - 0.02)
    L.append(f"Dialogue: 0,{ts(s)},{ts(en)},Cap,,0,0,0,," + ' '.join(f"{{\\kf{max(1, int((b - a) * 100))}}}{w}" for w, a, b in e))
open('s/caps.ass', 'w').write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Cap,Poppins Medium,104,&H0068C6F0,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,6,2,2,60,60,560,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + '\n'.join(L) + '\n')
# audio
ains = ' '.join(f'-i vo/l{i}.mp3' for i in range(9))
af = ';'.join(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(LS[i]*1000)}|{int(LS[i]*1000)}[a{i}]" for i in range(9))
af += ';' + ''.join(f'[a{i}]' for i in range(9)) + f"[9:a]amix=inputs=10:normalize=0:duration=longest,atrim=0:{TOTAL:.3f},loudnorm=I=-14:TP=-1.5[a]"
sh(f"ffmpeg -v error -y {ains} -t {TOTAL:.3f} -i /home/claude/ep5/pad.wav -filter_complex \"{af}\" -map [a] -c:a pcm_s16le s/mix.wav")
c3s, c3e = LS[3] - 0.2, LS[3] + LD[3] + 0.6; c6s, c6e = LS[6] - 0.2, LS[6] + LD[6] + 0.6
fc = (f"[1:v]format=rgba,fade=t=out:st=2.6:d=0.4:alpha=1[h];[0:v][h]overlay=0:0:enable='lte(t,3)':shortest=1[v1];"
      f"[2:v]format=rgba,fade=t=in:st={c3s:.2f}:d=0.3:alpha=1,fade=t=out:st={c3e-0.3:.2f}:d=0.3:alpha=1[k3];[v1][k3]overlay=0:0:enable='between(t,{c3s:.2f},{c3e:.2f})':shortest=1[v2];"
      f"[3:v]format=rgba,fade=t=in:st={c6s:.2f}:d=0.3:alpha=1,fade=t=out:st={c6e-0.3:.2f}:d=0.3:alpha=1[k6];[v2][k6]overlay=0:0:enable='between(t,{c6s:.2f},{c6e:.2f})':shortest=1[v3];"
      f"[v3]ass=s/caps.ass:fontsdir=/usr/share/fonts/truetype/google-fonts/,fade=t=out:st={TOTAL-0.6:.2f}:d=0.6[v]")
sh(f"ffmpeg -v error -y -i s/base.mp4 -loop 1 -i s/hook.png -loop 1 -i s/c3.png -loop 1 -i s/c6.png -i s/mix.wav -filter_complex \"{fc}\" -map [v] -map 4:a -t {TOTAL:.3f} -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart s/tmp.mp4")
os.replace('s/tmp.mp4', 'New Year duas Short.mp4'); print('total', round(TOTAL, 2))
