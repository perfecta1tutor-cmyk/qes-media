import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
S='/tmp/claude-0/-home-claude-qes-media/70b288dc-337b-530c-b07c-7655fb032d16/scratchpad'
O=S+'/fri'; W,H=1080,1920; FPS=30
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
GOLD=(240,190,80); WHITE=(255,255,255); MINT=(150,225,200); RED=(220,50,55); NAVY=(12,22,44)
def F(p,s): return ImageFont.truetype(p,s)
def ct(d,y,s,p,sz,fill,stroke=7,maxw=980):
    while d.textlength(s,font=F(p,sz))>maxw: sz-=4
    f=F(p,sz); w=d.textlength(s,font=f); d.text(((W-w)/2,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(8,10,20)); return f.size
# masjid background from the Jumu'ah video, sky repainted
im=Image.open(S+'/jf_0.1.png').convert('RGB'); a=np.array(im).astype(float)
y0,y1=255,690; top=a[y0-5:y0].mean(0); bot=a[y1:y1+5].mean(0)
for y in range(y0,y1): t=(y-y0)/(y1-y0); a[y]=top*(1-t)+bot*t
a[95:150]=a[90:95].mean(0)
masjid=Image.fromarray(a.clip(0,255).astype('uint8')).resize((W,H),Image.LANCZOS); masjid.save(O+'/bg_masjid.png')
navy=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(navy)
for r in range(900,0,-30):
    k=int(30*(1-r/900)); d.ellipse([W/2-r,H/2-r,W/2+r,H/2+r],fill=(12+k,22+k,44+k))
navy.save(O+'/bg_navy.png')
def cal(n,q=False):
    im=masjid.copy(); dk=Image.new('RGBA',(W,H),(0,0,0,120)); im.paste(dk,(0,0),dk); d=ImageDraw.Draw(im)
    for i in range(3):
        x0=110+i*300; y0=760
        d.rounded_rectangle([x0,y0,x0+260,y0+320],28,fill=(245,243,238))
        d.rounded_rectangle([x0,y0,x0+260,y0+90],28,fill=(30,90,70)); d.rectangle([x0,y0+60,x0+260,y0+90],fill=(30,90,70))
        f=F(A,62); w=d.textlength('FRI',font=f); d.text((x0+130-w/2,y0+8),'FRI',font=f,fill=WHITE)
        f=F(A,150); s=str(i+1); w=d.textlength(s,font=f); d.text((x0+130-w/2,y0+110),s,font=f,fill=(40,40,50))
        if i<n:
            d.line([x0+30,y0+120,x0+230,y0+300],fill=RED,width=22); d.line([x0+230,y0+120,x0+30,y0+300],fill=RED,width=22)
        if q and i==2:
            f=F(A,220); w=d.textlength('?',font=f); d.text((x0+130-w/2,y0+60),'?',font=f,fill=GOLD,stroke_width=8,stroke_fill=(10,10,20))
    return im
for n,q,name in [(1,False,'c1'),(2,False,'c2'),(2,True,'c3')]: cal(n,q).save(f'{O}/bg_{name}.png')
VO=38.034
SC=[(0,2.508,'bg_c1.png'),(2.508,5.277,'bg_c2.png'),(5.277,7.314,'bg_c3.png'),(7.314,17.580,'bg_navy.png'),(17.580,28.578,'bg_masjid.png'),(28.578,VO+2.0,'bg_masjid.png')]
segs=[]
for i,(a0,b0,src) in enumerate(SC):
    NF=round(b0*FPS)-round(a0*FPS); out=f'{O}/seg{i}.mp4'
    vf=f"scale=1180:-1,zoompan=z='min(1+0.0007*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={NF+2}:s={W}x{H}:fps={FPS}"
    subprocess.run(['ffmpeg','-loglevel','error','-y','-loop','1','-i',f'{O}/{src}','-vf',vf,'-frames:v',str(NF),'-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','18',out],check=True); segs.append(out)
open(O+'/list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',O+'/list.txt','-c','copy',O+'/base.mp4'],check=True)
T=[]
def ov(name,a0,b0,items):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for (y,s,p,sz,fill) in items: ct(d,y,s,p,sz,fill)
    im.save(f'{O}/{name}.png'); T.append((a0,b0,f'{O}/{name}.png'))
ov('t0',0,7.314,[(300,'MISSED',A,190,WHITE),(510,'3 FRIDAYS?',A,190,GOLD)])
ov('t1',7.314,17.580,[(380,'THE PROPHET ﷺ WARNED',P,58,MINT) if False else (380,'THE PROPHET (PBUH) WARNED',P,58,MINT),(520,'"Whoever leaves three',A,120,WHITE),(680,'Friday prayers out of',A,120,WHITE),(840,'carelessness, Allah will',A,120,WHITE),(1000,'seal his heart."',A,120,GOLD),(1200,'Abu Dawud 1052 · Tirmidhi 500 (hasan)',P,46,MINT)])
ov('t2',17.580,23.902,[(300,'SICK? TRAVELLING?',A,150,WHITE),(500,'VALID EXCUSES COUNT',A,130,GOLD)])
ov('t3',23.902,28.578,[(300,'THE WARNING IS ABOUT',A,120,WHITE),(460,'NEGLECT',A,190,GOLD),(680,'without a valid reason',P,56,MINT)])
ov('t4',28.578,35.683,[(300,"DON'T GIVE UP",A,170,WHITE),(510,'SEEK FORGIVENESS. RETURN.',A,110,GOLD)])
ov('t5',35.683,VO+2.0,[(300,'MAKE TIME FOR',A,170,WHITE),(510,'ALLAH TODAY',A,170,GOLD),(1720,'Quran Explained Simply',P,44,MINT)])
lines=[("Missed one Friday prayer because of work?",0),("Then another, because you were busy?",2.508),("What happens if you miss three?",5.277),("The Prophet Muhammad, peace be upon him, warned that whoever neglects three Friday prayers out of carelessness risks having their heart sealed by Allah.",7.314),("But what if you're genuinely sick or travelling?",17.580),("Islam recognises valid excuses.",20.976),("The warning is about neglecting your obligation without a valid reason.",23.902),("If you've missed Friday prayers before, don't give up.",28.578),("Seek Allah's forgiveness and return to your prayers.",31.974),("Make time for Allah today.",35.683)]
bounds=[l[1] for l in lines]+[VO]; k=0
for i,(s,st) in enumerate(lines):
    en=bounds[i+1]-0.05; words=s.split(); ch=[]; cur=[]
    for w in words:
        cur.append(w)
        if len(cur)>=4 or (w.endswith((',','?','.')) and len(cur)>=2): ch.append(' '.join(cur)); cur=[]
    if cur:
        if ch and len(cur)==1: ch[-1]+=' '+cur[0]
        else: ch.append(' '.join(cur))
    tot=sum(len(c) for c in ch); t=st
    for c in ch:
        dd=(en-st)*len(c)/tot
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); ct(d,1480,c,P,64,WHITE,6)
        p=f'{O}/c{k:02d}.png'; im.save(p); T.append((t,t+dd,p)); t+=dd; k+=1
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); ct(d,90,'QURAN EXPLAINED SIMPLY',P,34,(230,230,230),3); im.save(O+'/mark.png'); T.append((0,VO+2,O+'/mark.png'))
END=VO+2.0
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','lavfi','-i',f'sine=f=110:d={END}','-f','lavfi','-i',f'sine=f=164.8:d={END}','-filter_complex',f"[0][1]amix=inputs=2,tremolo=f=0.15:d=0.5,lowpass=f=800,volume=0.09,afade=t=in:d=1.5,afade=t=out:st={END-2}:d=2",O+'/pad.wav'],check=True)
inp=['-i',O+'/base.mp4']
for _,_,p in T: inp+=['-i',p]
inp+=['-i',O+'/vo.mp3','-i',O+'/pad.wav']
fc=[]; last='[0:v]'
for j,(a0,b0,p) in enumerate(T):
    nl=f'[v{j}]'; fc.append(f"{last}[{j+1}:v]overlay=0:0:enable='between(t,{a0:.3f},{b0:.3f})'{nl}"); last=nl
na=len(T)+1; fc.append(f"[{na}:a][{na+1}:a]amix=inputs=2:duration=longest:normalize=0[a]")
subprocess.run(['ffmpeg','-loglevel','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',last,'-map','[a]','-t',f'{END}','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O+'/missed_3_fridays_v1.mp4'],check=True)
# thumbnail
th=cal(2,True); d=ImageDraw.Draw(th); ct(d,250,'MISSED',A,220,WHITE); ct(d,490,'3 FRIDAYS?',A,220,GOLD); ct(d,1300,'What the Prophet (PBUH) warned',P,60,MINT); th.save(O+'/thumb.jpg',quality=92)
print('ok')
