import subprocess, os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
X='/tmp/claude-0/-home-claude-qes-media/70b288dc-337b-530c-b07c-7655fb032d16/scratchpad/x'
O='/tmp/claude-0/-home-claude-qes-media/70b288dc-337b-530c-b07c-7655fb032d16/scratchpad/xmas'
W,H=1080,1920; FPS=30
ANTON='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
POP='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
GOLD=(240,190,80); WHITE=(255,255,255); MINT=(150,225,200); NAVY=(12,22,44)
lines=[("Muslims love Jesus.",0),("So why don't we celebrate Christmas?",2.194),("Was he born on December 25?",4.702),("Did he die for our sins?",7.210),("Here is what the Quran says.",9.404),("Jesus, peace be upon him, was born miraculously to Mary.",11.442),("Muslims honour him as a messenger of Allah, not as God.",16.118),("We worship Allah alone, and Christmas is not an Islamic religious festival.",20.715),("When was Jesus born?",26.122),("Surah Maryam describes a palm tree and fresh dates, but gives no birth date.",27.847),("December 25 is a traditional date of celebration, not a confirmed birthday.",33.411),("Did he die for our sins?",38.975),("The Quran says they neither killed nor crucified him.",41.169),("Allah raised him up.",45.140),("No soul bears another's sins; we seek Allah's forgiveness directly.",46.864),("We can differ in belief and still respect our Christian neighbours.",52.010)]
VO=56.137; END=58.0
def font(p,s): return ImageFont.truetype(p,s)
def ctext(d,y,s,f,fill,stroke=7,sf=(8,10,20)):
    w=d.textlength(s,font=f); d.text(((W-w)/2,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=sf)
def fit(d,s,p,maxw,start):
    sz=start
    while d.textlength(s,font=font(p,sz))>maxw: sz-=4
    return font(p,sz)
def overlay(name,items,bg=None):
    im=bg.copy() if bg else Image.new('RGBA',(W,H),(0,0,0,0))
    d=ImageDraw.Draw(im)
    for (y,s,p,sz,fill) in items:
        f=fit(d,s,p,980,sz); ctext(d,y,s,f,fill)
    im.save(f'{O}/{name}.png'); return f'{O}/{name}.png'
# --- drawn backgrounds
def bokeh():
    random.seed(7); im=Image.new('RGB',(W,H),(10,14,30)); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    cols=[(255,190,90),(255,120,80),(120,200,140),(255,230,160),(200,80,80)]
    for i in range(70):
        x=random.randint(-50,W+50); y=random.randint(-50,H+50); r=random.randint(25,90); c=random.choice(cols)
        d.ellipse([x-r,y-r,x+r,y+r],fill=c+(random.randint(60,150),))
    L=L.filter(ImageFilter.GaussianBlur(22)); im.paste(L,(0,0),L)
    dark=Image.new('RGBA',(W,H),(0,0,0,110)); im.paste(dark,(0,0),dark); return im
def calendar(bg):
    im=bg.copy(); d=ImageDraw.Draw(im)
    x0,y0,x1,y1=240,560,840,1240
    d.rounded_rectangle([x0,y0,x1,y1],40,fill=(245,243,238))
    d.rounded_rectangle([x0,y0,x1,y0+170],40,fill=(190,40,45)); d.rectangle([x0,y0+120,x1,y0+170],fill=(190,40,45))
    ctext(d,y0+35,'DECEMBER',font(ANTON,100),WHITE,0)
    ctext(d,y0+200,'25',font(ANTON,380),(30,30,40),0)
    # big question mark
    d.text((x1-60,y0-110),'?',font=font(ANTON,330),fill=GOLD,stroke_width=10,stroke_fill=(10,10,20))
    return im
def navy():
    im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im)
    for r in range(900,0,-30):
        a=int(30*(1-r/900)); d.ellipse([W/2-r,H/2-r,W/2+r,H/2+r],fill=(12+a,22+a,44+a))
    d.rectangle([140,500,940,506],fill=GOLD); d.rectangle([140,1380,940,1386],fill=GOLD)
    return im
bk=bokeh()
bk.save(f'{O}/bg_bokeh.png'); calendar(bk).save(f'{O}/bg_cal.png'); navy().save(f'{O}/bg_navy.png')
# --- scenes: (start,end,source,params)
SC=[
 (0,9.404,'raw',f'{O}/intro.mp4'),
 (9.404,11.442,'vid',(f'{X}/fm.mp4',12.0,700)),
 (11.442,16.118,'vid',(f'{X}/fm.mp4',30.2,-1)),
 (16.118,20.715,'vid',(f'{X}/maryam.mp4',0.3,900)),
 (20.715,26.122,'vid',(f'{X}/fm.mp4',6.2,640,1.25)),
 (26.122,30.6,'vid',(f'{X}/maryam.mp4',258.8,700)),
 (30.6,33.411,'vid',(f'{X}/maryam.mp4',255.0,800)),
 (33.411,38.975,'img',f'{O}/bg_cal.png'),
 (38.975,46.864,'img',f'{O}/bg_navy.png'),
 (46.864,52.010,'vid',(f'{X}/fm.mp4',188.6,690,1.18)),
 (52.010,END,'vid',(f'{X}/fm.mp4',163.0,690)),
]
segs=[]
for i,(a,b,kind,src) in enumerate(SC):
    dur=b-a; out=f'{O}/seg{i:02d}.mp4'; NF=round(b*FPS)-round(a*FPS)
    if kind=='raw':
        cmd=['ffmpeg','-loglevel','error','-y','-i',src,'-frames:v',str(NF),'-r',str(FPS),'-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','18',out]
    elif kind=='img':
        vf=f"scale=1180:-1,zoompan=z='min(1+0.0006*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(dur*FPS)+2}:s={W}x{H}:fps={FPS}"
        cmd=['ffmpeg','-loglevel','error','-y','-loop','1','-i',src,'-vf',vf,'-frames:v',str(NF),'-r',str(FPS),'-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','18',out]
    else:
        f,ss,x=src[:3]; sp=src[3] if len(src)>3 else 1.0
        vf=f"crop=490:870:{x+25}:0,scale={W}:{H}:flags=lanczos,setpts={sp}*PTS,fps={FPS}" if x>=0 else f"crop=1920:880:0:0,split[a][b];[a]scale=-2:{H},crop={W}:{H},boxblur=30:2,eq=brightness=-0.15[bg];[b]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2+120,fps={FPS}"
        cmd=['ffmpeg','-loglevel','error','-y','-ss',f'{ss}','-t',f'{dur/sp+0.15:.3f}','-i',f,'-an','-vf',vf,'-frames:v',str(NF),'-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','18',out]
    subprocess.run(cmd,check=True); segs.append(out)
with open(f'{O}/list.txt','w') as fh:
    for s in segs: fh.write(f"file '{s}'\n")
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{O}/list.txt','-c','copy',f'{O}/base.mp4'],check=True)
# --- title overlays (start,end,png)
T=[]
T.append((0,4.702,overlay('t0',[(330,'MUSLIMS LOVE JESUS.',ANTON,150,WHITE),(520,'SO WHY NO CHRISTMAS?',ANTON,150,GOLD)])))
T.append((4.702,7.210,overlay('t1',[(330,'BORN ON',ANTON,170,WHITE),(540,'DECEMBER 25?',ANTON,170,GOLD)])))
T.append((7.210,9.404,overlay('t2',[(330,'DID HE DIE',ANTON,170,WHITE),(540,'FOR OUR SINS?',ANTON,170,GOLD)])))
T.append((9.404,11.442,overlay('t3',[(300,'WHAT THE',ANTON,170,WHITE),(500,'QURAN SAYS',ANTON,170,GOLD)])))
T.append((11.442,16.118,overlay('t4',[(260,'A MIRACULOUS BIRTH',ANTON,130,WHITE),(430,'Quran 19:20-21',POP,60,MINT)])))
T.append((16.118,20.715,overlay('t5',[(260,'A MESSENGER OF ALLAH',ANTON,125,GOLD),(420,'NOT GOD',ANTON,125,WHITE),(580,'Quran 4:171',POP,60,MINT)])))
T.append((20.715,26.122,overlay('t6',[(260,'WE WORSHIP',ANTON,140,WHITE),(440,'ALLAH ALONE',ANTON,140,GOLD),(620,'Quran 19:35-36',POP,60,MINT)])))
T.append((26.122,33.411,overlay('t7',[(260,'A PALM TREE. FRESH DATES.',ANTON,110,WHITE),(410,'NO BIRTH DATE.',ANTON,140,GOLD),(590,'Quran 19:23-25',POP,60,MINT)])))
T.append((33.411,38.975,overlay('t8',[(260,'EXACT DATE UNKNOWN',ANTON,130,GOLD),(1300,'A traditional date, not a confirmed birthday',POP,46,WHITE)])))
T.append((38.975,41.169,overlay('t9',[(780,'DID HE DIE',ANTON,170,WHITE),(990,'FOR OUR SINS?',ANTON,170,GOLD)])))
T.append((41.169,45.140,overlay('t10',[(700,'NEITHER KILLED',ANTON,160,WHITE),(900,'NOR CRUCIFIED',ANTON,160,WHITE),(1130,'Quran 4:157',POP,64,MINT)])))
T.append((45.140,46.864,overlay('t11',[(800,'ALLAH RAISED',ANTON,170,GOLD),(1010,'HIM UP',ANTON,170,GOLD),(1250,'Quran 4:158',POP,64,MINT)])))
T.append((46.864,52.010,overlay('t12',[(260,"NO SOUL BEARS",ANTON,150,WHITE),(440,"ANOTHER'S SINS",ANTON,150,GOLD),(630,'Quran 6:164 · 39:53',POP,60,MINT)])))
T.append((52.010,END,overlay('t13',[(260,'DIFFERENT BELIEFS.',ANTON,140,WHITE),(440,'MUTUAL RESPECT.',ANTON,140,GOLD),(1640,'Full story: The 5 Miracles of Jesus',POP,48,WHITE),(1710,'Quran Explained Simply',POP,44,MINT)])))
# --- captions: chunk each line into ~4-word groups, proportional by chars
CAP=[]
bounds=[l[1] for l in lines]+[VO]
for i,(s,st) in enumerate(lines):
    en=bounds[i+1]-0.05; words=s.split(); chunks=[]; cur=[]
    for w in words:
        cur.append(w)
        if len(cur)>=4 or w.endswith((',',';','.','?')) and len(cur)>=2: chunks.append(' '.join(cur)); cur=[]
    if cur:
        if chunks and len(cur)==1: chunks[-1]+=' '+cur[0]
        else: chunks.append(' '.join(cur))
    tot=sum(len(c) for c in chunks); t=st
    for c in chunks:
        d=(en-st)*len(c)/tot; CAP.append((t,t+d,c)); t+=d
capfont=font(POP,64)
for k,(a,b,c) in enumerate(CAP):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    y=1480 if not (38.975<=a<46.864) else 1500
    ctext(d,y,c,capfont,WHITE,6,(0,0,0))
    p=f'{O}/c{k:02d}.png'; im.save(p); T.append((a,b,p))
# QES small mark always
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); ctext(d,90,'QURAN EXPLAINED SIMPLY',font(POP,34),(230,230,230),3,(0,0,0)); im.save(f'{O}/mark.png')
T.append((0,END,f'{O}/mark.png'))
# --- music: soft pad
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','lavfi','-i',f'sine=f=110:d={END}','-f','lavfi','-i',f'sine=f=164.8:d={END}','-f','lavfi','-i',f'sine=f=220:d={END}','-filter_complex',"[0][1][2]amix=inputs=3,tremolo=f=0.15:d=0.5,lowpass=f=900,volume=0.10,afade=t=in:d=2,afade=t=out:st=55.5:d=2.5",f'{O}/pad.wav'],check=True)
# --- composite
inp=['-i',f'{O}/base.mp4']
for _,_,p in T: inp+=['-i',p]
inp+=['-i',f'{X}/vo.mp3','-i',f'{O}/pad.wav']
fc=[]; last='[0:v]'
for j,(a,b,p) in enumerate(T):
    nl=f'[v{j}]'; fc.append(f"{last}[{j+1}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'{nl}"); last=nl
na=len(T)+1
fc.append(f"[{na}:a]volume=1.0[vo];[{na+1}:a]volume=1.0[m];[vo][m]amix=inputs=2:duration=longest:normalize=0[a]")
cmd=['ffmpeg','-loglevel','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',last,'-map','[a]','-t',f'{END}','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{O}/xmas_explainer_v2.mp4']
subprocess.run(cmd,check=True)
print('done',len(CAP),'captions')
