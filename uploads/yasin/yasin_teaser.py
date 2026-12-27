import subprocess, os
from PIL import Image, ImageDraw, ImageFont
os.chdir('/home/claude/ys')
W, H, FPS = 1080, 1920, 30
A = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
PM = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
AR = '/home/claude/qes-media/lib/fonts/AmiriQuran.ttf'
MP3 = '/mnt/user-data/uploads/Chapter_36__Ya-Sin__Murattal__-_Recitation_of_the_Holy_Qur_an.mp3'
def sh(c): subprocess.run(c, shell=True, check=True)
# verse audio windows (from cards36.json, card time = 0.25 s before onset)
V9 = (77.85, 95.01 - 0.3); V20 = (270.77, 286.87 - 0.3)
d9 = V9[1] - V9[0]; d20 = V20[1] - V20[0]; END = 4.5
P1 = 0.3; P2 = P1 + d9 + 0.6; ES = P2 + d20 + 0.5; TOTAL = ES + END
def img(path, fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fn(d); im.save(path)
def c(d, t, y, f, col, st=8):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=col, stroke_width=st, stroke_fill=(5, 8, 20))
GOLD = (255, 214, 60); WH = (255, 255, 255); CR = (245, 240, 230); MINT = (142, 226, 196)
os.makedirs('yt', exist_ok=True)
img('yt/hook.png', lambda d: (c(d, 'NEXT SERIES', 260, ImageFont.truetype(A, 110), WH), c(d, 'SURAH YASIN', 390, ImageFont.truetype(A, 190), GOLD)))
img('yt/t1.png', lambda d: (c(d, 'THE NIGHT THEY PLOTTED', 300, ImageFont.truetype(A, 100), WH), c(d, 'AGAINST THE PROPHET', 420, ImageFont.truetype(A, 100), GOLD), c(d, '(peace be upon him)', 545, ImageFont.truetype(PM, 46), CR, 4),
     c(d, 'Recitation: Surah Yasin 36:9', 1600, ImageFont.truetype(PM, 42), MINT, 4)))
img('yt/t2.png', lambda d: (c(d, 'THE MAN WHO RAN', 300, ImageFont.truetype(A, 120), WH), c(d, 'ACROSS THE CITY', 440, ImageFont.truetype(A, 120), GOLD),
     c(d, '"O my people, follow the messengers."', 1480, ImageFont.truetype(PM, 46), CR, 4), c(d, 'Recitation: Surah Yasin 36:20', 1600, ImageFont.truetype(PM, 42), MINT, 4)))
def endd(d):
    d.rectangle([0, 0, W, H], fill=(5, 10, 24, 170))
    c(d, 'SURAH YASIN', 640, ImageFont.truetype(A, 170), GOLD); c(d, 'The stories behind the surah', 860, ImageFont.truetype(PM, 54), CR, 4)
    c(d, 'Coming after the Jesus series', 950, ImageFont.truetype(PM, 54), CR, 4); c(d, 'Quran Explained Simply', 1060, ImageFont.truetype(PM, 50), MINT, 4)
img('yt/end.png', endd)
# video: arab night clip for part 1 (incl. hook), dawn for part 2, desert night for end
def seg(src, s0, S, D, o):
    pre = f'setpts={max(1.0, D / S):.4f}*PTS,' if D > S else ''
    sh(f"ffmpeg -v error -y -ss {s0} -t {S} -i {src} -vf \"{pre}fps={FPS},scale=-2:2000,crop=1080:1920:x='(iw-1080)/2+40*sin(t/3)':y=40,trim=duration={D:.3f},setpts=PTS-STARTPTS\" -an -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {o}")
seg('/home/claude/ep5/new/arab.mp4', 0, 8, P2, 'yt/a.mp4'); seg('/home/claude/ep5/new/dawn.mp4', 0, 8, ES - P2, 'yt/b.mp4'); seg('/home/claude/ep5/new/desert.mp4', 0, 7.9, END, 'yt/c.mp4')
open('yt/l.txt', 'w').write(''.join(f"file '/home/claude/ys/yt/{x}.mp4'\n" for x in 'abc'))
sh("ffmpeg -v error -y -f concat -safe 0 -i yt/l.txt -c copy yt/base.mp4")
# audio: two verses, untouched, short fades only at the cut points; no music under recitation
sh(f"ffmpeg -v error -y -ss {V9[0]} -t {d9:.3f} -i {MP3} -ss {V20[0]} -t {d20:.3f} -i {MP3} -filter_complex "
   f"\"[0:a]aformat=channel_layouts=stereo,afade=t=in:d=0.05,afade=t=out:st={d9-0.25:.3f}:d=0.25,adelay={int(P1*1000)}|{int(P1*1000)}[x];"
   f"[1:a]aformat=channel_layouts=stereo,afade=t=in:d=0.05,afade=t=out:st={d20-0.25:.3f}:d=0.25,adelay={int(P2*1000)}|{int(P2*1000)}[y];"
   f"[x][y]amix=inputs=2:normalize=0:duration=longest,apad,atrim=0:{TOTAL:.3f},loudnorm=I=-14:TP=-1.5[a]\" -map [a] -ar 48000 -c:a pcm_s16le yt/mix.wav")
fc = (f"[1:v]format=rgba,fade=t=out:st=2.6:d=0.4:alpha=1[h];[0:v][h]overlay=0:0:enable='lte(t,3)':shortest=1[v1];"
      f"[2:v]format=rgba,fade=t=in:st=3.0:d=0.4:alpha=1,fade=t=out:st={P2-0.5:.2f}:d=0.4:alpha=1[o1];[v1][o1]overlay=0:0:enable='between(t,3,{P2:.2f})':shortest=1[v2];"
      f"[3:v]format=rgba,fade=t=in:st={P2:.2f}:d=0.4:alpha=1,fade=t=out:st={ES-0.5:.2f}:d=0.4:alpha=1[o2];[v2][o2]overlay=0:0:enable='between(t,{P2:.2f},{ES:.2f})':shortest=1[v3];"
      f"[4:v]format=rgba,fade=t=in:st={ES:.2f}:d=0.5:alpha=1[o3];[v3][o3]overlay=0:0:enable='gte(t,{ES:.2f})':shortest=1,fade=t=out:st={TOTAL-0.7:.2f}:d=0.7[v]")
sh(f"ffmpeg -v error -y -i yt/base.mp4 -loop 1 -i yt/hook.png -loop 1 -i yt/t1.png -loop 1 -i yt/t2.png -loop 1 -i yt/end.png -i yt/mix.wav -filter_complex \"{fc}\" -map [v] -map 5:a -t {TOTAL:.3f} -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart yt/tmp.mp4")
os.replace('yt/tmp.mp4', 'Yasin series teaser Short.mp4'); print('total', round(TOTAL, 2))
