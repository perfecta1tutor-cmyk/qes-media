import sys, json, subprocess, math
sys.path.insert(0,'.')
from art import *
from PIL import Image, ImageDraw
exec(open('lines.py').read())
J=json.load(open('vo.json')); lines=J['lines']
names=[sc for sc,tx in L if sc!='INTRO']; texts=[tx for sc,tx in L if sc!='INTRO']
SEL=['room6','room8','field2','tafsir1']
segs=[]; t=0
for s in SEL:
    i=names.index(s); a=lines[i]['startSeconds']; dd=lines[i]['durationSeconds']; segs.append((s,a,dd,t,texts[i])); t+=dd+0.15
ENDCARD=3.5; END=t+ENDCARD; FPS=30; N=int(END*FPS)
fl=[]
for s,a,dd,t0,_ in segs: fl.append(f"[0:a]atrim={a}:{a+dd},asetpts=PTS-STARTPTS,apad=pad_dur=0.15[s{len(fl)}]")
cat=''.join(f'[s{i}]' for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1[vo]"
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','vo.mp3','-f','lavfi','-i',f'sine=f=110:d={END}','-f','lavfi','-i',f'sine=f=164.8:d={END}','-filter_complex',';'.join(fl)+';'+cat+f";[1][2]amix=inputs=2,tremolo=f=0.15:d=0.5,lowpass=f=900,volume=0.08[pad];[vo][pad]amix=inputs=2:duration=longest:normalize=0,atrim=0:{END}[out]",'-map','[out]','teaser_audio.wav'],check=True)
W2,H2=1080,1920
TOP={'room6':('ONE SIMPLE COMMAND.','WHY MAKE IT SO HARD?'),'room8':('THE STORY BEHIND','THE LONGEST SURAH'),'field2':('THEY KEPT ASKING','TO AVOID ACTING'),'tafsir1':('ANY COW','WOULD HAVE BEEN ENOUGH')}
# captions
CAP=[]
for s,a,dd,t0,tx in segs:
    w=tx.split(); ch=[' '.join(w[i:i+4]) for i in range(0,len(w),4)]; tot=sum(len(c) for c in ch); tt=t0
    for c in ch: d_=dd*len(c)/tot; CAP.append((tt,tt+d_,c)); tt+=d_
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W2}x{H2}','-r',str(FPS),'-i','-','-i','teaser_audio.wav','-map','0:v','-map','1:a','-t',f'{END}','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ep9_teaser_v2.mp4'],stdin=subprocess.PIPE)
bg=Image.new('RGBA',(W2,H2)); dbg=ImageDraw.Draw(bg)
for y in range(H2): k=y/H2; dbg.line([0,y,W2,y],fill=(int(14+10*k),int(20+8*k),int(44+10*(1-k)),255))
for n in range(N):
    t=n/FPS; fr=bg.copy(); d=ImageDraw.Draw(fr)
    cur=[s for s in segs if s[3]<=t<s[3]+s[2]+0.15]
    if cur:
        s,a,dd,t0,tx=cur[0]; lt=t-t0
        if s.startswith('room'): sc=room(t,6 if s=='room6' else 8,lt)
        elif s=='field2': sc=field(t,2 if lt<dd*0.5 else 3, lt if lt<dd*0.5 else lt-dd*0.5)
        else: sc=field(t,3,3)
        crop=sc.crop((560,0,1640,1080)) if s.startswith('room') else sc.crop((420,0,1500,1080))
        e=ease(lt/0.4); fr.alpha_composite(crop,(0,int(470+80*(1-e))))
        d=ImageDraw.Draw(fr); a1,a2=TOP[s]
        sz1=150
        while d.textlength(a1,font=F(A,sz1))>1000: sz1-=4
        f1=F(A,sz1); f2=F(A,96)
        d.text((540-d.textlength(a1,font=f1)/2,150+(150-sz1)//2),a1,font=f1,fill=WHITE,stroke_width=7,stroke_fill=(10,10,20))
        sz=96
        while d.textlength(a2,font=F(A,sz))>1000: sz-=4
        f2=F(A,sz); d.text((540-d.textlength(a2,font=f2)/2,330),a2,font=f2,fill=GOLD,stroke_width=6,stroke_fill=(10,10,20))
        if s=='tafsir1':
            lf=F(P,44); lab='TAFSIR IBN KATHIR (report from Ibn Abbas)'; w=d.textlength(lab,font=lf)
            d.rounded_rectangle([540-w/2-24,470,540+w/2+24,530],28,fill=(200,40,45)); d.text((540-w/2,476),lab,font=lf,fill=WHITE)
        for (ca,cb,c) in CAP:
            if ca<=t<cb:
                cf=F(P,58); w=d.textlength(c,font=cf); d.rounded_rectangle([540-w/2-26,1600,540+w/2+26,1690],26,fill=(0,0,0,170)); d.text((540-w/2,1610),c,font=cf,fill=WHITE); break
    else:
        lt=t-(END-ENDCARD); d=ImageDraw.Draw(fr)
        cw=field(t,3,3).crop((420,0,1500,1080)); fr.alpha_composite(cw,(0,520)); d=ImageDraw.Draw(fr)
        f1=F(A,170); s1='EPISODE 9'; d.text((540-d.textlength(s1,font=f1)/2,170),s1,font=f1,fill=WHITE,stroke_width=8,stroke_fill=(10,10,20))
        f2=F(A,140); s2='THE COW'; d.text((540-d.textlength(s2,font=f2)/2,370),s2,font=f2,fill=GOLD,stroke_width=8,stroke_fill=(10,10,20))
        e=back(lt/0.5); f3=F(A,96); s3='TONIGHT 8:30 PM SGT'
        L3=Image.new('RGBA',(1000,150),(0,0,0,0)); ImageDraw.Draw(L3).rounded_rectangle([0,0,999,149],60,fill=(200,40,45)); dl=ImageDraw.Draw(L3); dl.text((500-dl.textlength(s3,font=f3)/2,18),s3,font=f3,fill=WHITE)
        if e>0.01: L3=L3.resize((max(1,int(1000*e)),max(1,int(150*e)))); fr.alpha_composite(L3,(int(540-L3.width/2),int(1640-L3.height/2)))
    d=ImageDraw.Draw(fr); f=F(P,30); s='QURAN EXPLAINED SIMPLY'; d.text((540-d.textlength(s,font=f)/2,70),s,font=f,fill=(235,235,235))
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('teaser',END)
