import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/claude/ep5')
W, H, FPS = 1080, 1920, 30
A = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
PM = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
WD = json.load(open('words.json'))
# (vo line, source file, src start, src end, crop x-centre fraction)
SEQ = [(0, 'new/desert.mp4', 0, 7.9), (1, 'ep4v6.mp4', 409.3, 413.4), (4, '/home/claude/fm/s27.mp4', 0.3, 7.8), (23, 'new/dawn.mp4', 0, 8)]
GAP = 0.35; t = 0.3; parts = []; caps = []; segs = []
for k, (li, f, s0, s1) in enumerate(SEQ):
    d = dur(f'vo/l{li:02d}.mp3'); st = t; t += d + GAP
    parts.append((li, st));
    for w, a, b in WD[f'vo/l{li:02d}.mp3']: caps.append((w, st + a, st + b))
    D = (t - st) if k else t  # first segment starts at 0
    segs.append((f, s0, s1, D))
END = 3.2; TOTAL = t + END
# video segments: vertical full-screen crop
os.makedirs('tz', exist_ok=True); outs = []
for n, (f, s0, s1, D) in enumerate(segs + [('new/dawn.mp4', 4, 8, END)]):
    S = s1 - s0; pre = f'setpts={max(1.0, D / S):.4f}*PTS,' if D > S else ''
    crop = "crop=1707:960:106:0," if 'ep4v6' in f else ''
    o = f'tz/{n}.mp4'
    sh(f"ffmpeg -v error -y -ss {s0} -t {S:.3f} -i {f} -vf \"{pre}fps={FPS},{crop}scale=-2:2000,crop=1080:1920:x='(iw-1080)/2+40*sin(t/3)':y=40,trim=duration={D:.3f},setpts=PTS-STARTPTS\" -an -r {FPS} -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {o}")
    outs.append(o)
open('tz/l.txt', 'w').write(''.join(f"file '{os.path.abspath(o)}'\n" for o in outs))
sh("ffmpeg -v error -y -f concat -safe 0 -i tz/l.txt -c copy tz/base.mp4")
# overlays: hook (0-3.2 s), end CTA
def img(path, draw):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); draw(d); im.save(path)
def c(d, t, y, f, col, st=8):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=col, stroke_width=st, stroke_fill=(5, 8, 20))
img('tz/hook.png', lambda d: (c(d, 'ALLAH WILL ASK', 300, ImageFont.truetype(A, 130), (255, 255, 255)), c(d, 'JESUS', 450, ImageFont.truetype(A, 230), (255, 214, 60)), c(d, 'ONE QUESTION', 700, ImageFont.truetype(A, 130), (255, 255, 255))))
def endd(d):
    d.rectangle([0, 0, W, H], fill=(5, 10, 24, 150))
    c(d, 'HIS ANSWER?', 640, ImageFont.truetype(A, 150), (255, 214, 60)); c(d, 'Full episode on our channel', 860, ImageFont.truetype(PM, 58), (245, 240, 230), 4)
    c(d, 'Quran Explained Simply', 950, ImageFont.truetype(PM, 58), (142, 226, 196), 4); c(d, 'Jesus in the Quran  ·  Ep 5', 1060, ImageFont.truetype(PM, 44), (245, 240, 230), 3)
img('tz/end.png', endd)
# captions: big, 3-4 words per line, lower third
def ts(x): m = int(x // 60); s = x % 60; return f"0:{m:02d}:{s:05.2f}"
ev = []; cur = []
for i, (w, a, b) in enumerate(caps):
    cur.append((w, a, b))
    nxt = caps[i + 1][1] if i + 1 < len(caps) else 1e9
    if len(cur) >= 3 or w[-1] in '.?,!' or nxt - b > 0.3: ev.append(cur); cur = []
if cur: ev.append(cur)
L = []
for k, e in enumerate(ev):
    s = e[0][1]; en = e[-1][2] + 0.2
    if k + 1 < len(ev): en = min(en, ev[k + 1][0][1] - 0.02)
    txt = ''.join(f"{{\\kf{max(1, int((b - a) * 100))}}}{w} " for w, a, b in e)
    L.append(f"Dialogue: 0,{ts(s)},{ts(en)},Cap,,0,0,0,,{txt.strip()}")
open('tz/caps.ass', 'w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins Medium,112,&H0068C6F0,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,6,2,2,60,60,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(L) + '\n')
# audio
ains = ' '.join(f'-i vo/l{li:02d}.mp3' for li, _ in parts)
af = ';'.join(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(st*1000)}|{int(st*1000)}[a{i}]" for i, (li, st) in enumerate(parts))
af += ';' + ''.join(f'[a{i}]' for i in range(len(parts))) + f"[{len(parts)}:a]amix=inputs={len(parts)+1}:normalize=0:duration=longest,atrim=0:{TOTAL:.3f},loudnorm=I=-14:TP=-1.5[a]"
sh(f"ffmpeg -v error -y {ains} -t {TOTAL:.3f} -i pad.wav -filter_complex \"{af}\" -map [a] -c:a pcm_s16le tz/mix.wav")
hk = 3.2; es = TOTAL - END
fc = (f"[1:v]format=rgba,fade=t=out:st={hk-0.4:.2f}:d=0.4:alpha=1[h];[0:v][h]overlay=0:0:enable='lte(t,{hk})':shortest=1[b1];"
      f"[2:v]format=rgba,fade=t=in:st={es:.2f}:d=0.4:alpha=1[e];[b1][e]overlay=0:0:enable='gte(t,{es:.2f})':shortest=1[b2];"
      f"[b2]ass=tz/caps.ass:fontsdir=/usr/share/fonts/truetype/google-fonts/,fade=t=out:st={TOTAL-0.6:.2f}:d=0.6[v]")
sh(f"ffmpeg -v error -y -i tz/base.mp4 -loop 1 -i tz/hook.png -loop 1 -i tz/end.png -i tz/mix.wav -filter_complex \"{fc}\" -map [v] -map 3:a -t {TOTAL:.3f} -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart tz/tmp.mp4")
os.replace('tz/tmp.mp4', 'Jesus Ep5 teaser Short v2.mp4')
print('total', TOTAL)
