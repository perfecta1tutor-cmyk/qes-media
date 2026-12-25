import sys, json, math, subprocess
sys.path.insert(0,'.')
from art import *
from PIL import Image, ImageDraw
exec(open('lines.py').read())
T=json.load(open('timing.json'))   # {'starts':[...], 'dur':total, 'intro_at':sec}
FPS=30; INTRO=7.5
OUT=sys.argv[1] if len(sys.argv)>1 else 'ep9.mp4'
# Build event list with absolute times (narration lines after INTRO shifted by INTRO)
ev=[]; k=0; shift=0.0
for i,(sc,tx) in enumerate(L):
    if sc=='INTRO':
        ev.append(('INTRO','',T['intro_at'],T['intro_at']+INTRO)); shift=INTRO; continue
    st=T['starts'][k]+shift; en=(T['starts'][k+1]+shift) if k+1<len(T['starts']) else T['dur']+shift+1.5
    ev.append((sc,tx,st,en)); k+=1
ev.append(('ENDSCREEN','',ev[-1][3],ev[-1][3]+25.0))
END=ev[-1][3]; N=int(END*FPS)
import os
if os.environ.get('LIMIT'): N=int(float(os.environ['LIMIT'])*FPS); END=N/FPS
MEANING={sc:tx for sc,tx in L}
# captions
CAP=[]
for sc,tx,st,en in ev:
    if sc in ('INTRO','ENDSCREEN') or sc.startswith('V:') or sc=='tafsir1': continue
    words=tx.split(); ch=[]; cur=[]
    for w_ in words:
        cur.append(w_)
        if len(cur)>=6 or (w_.endswith(('.','?',',',':')) and len(cur)>=3): ch.append(' '.join(cur)); cur=[]
    if cur:
        if ch and len(cur)<=2: ch[-1]+=' '+' '.join(cur)
        else: ch.append(' '.join(cur))
    tot=sum(len(c) for c in ch); t=st; dur=max(0.5,(en-st)-0.3)
    for c in ch: dd=dur*len(c)/tot; CAP.append((t,t+dd,c)); t+=dd
CF=F(P,46)
def caption(im,t):
    for a,b,c in CAP:
        if a<=t<b:
            d=ImageDraw.Draw(im); w=d.textlength(c,font=CF)
            d.rounded_rectangle([960-w/2-30,960,960+w/2+30,1035],22,fill=(0,0,0,150))
            d.text((960-w/2,968),c,font=CF,fill=(255,255,255)); return
def chip(im,text,lt,y=40,x=None):
    e=ease(lt/0.5)
    if e<=0: return
    d=ImageDraw.Draw(im); f=F(P,30); w=d.textlength(text,font=f); x0=(x if x is not None else 1880-w-40)+200*(1-e)
    d.rounded_rectangle([x0-20,y,x0+w+20,y+56],26,fill=(20,30,50,220)); d.text((x0,y+10),text,font=f,fill=MINT)
ROOMPH={f'room{i}':i for i in range(17)}
def scene_frame(sc,t,lt):
    if sc in ROOMPH: return room(t,ROOMPH[sc],lt)
    if sc=='town': im=town(t,lt); return im
    if sc=='town2': return town(t,lt,True)
    if sc.startswith('field'): return field(t,int(sc[-1]),lt)
    if sc.startswith('V:'): return verse_card(int(sc[2:]),MEANING[sc],lt)
    if sc=='tafsir1': return text_card('IBN KATHIR REPORTS FROM IBN ABBAS',"If they had taken any cow at the start, it would have been enough. They made it hard for themselves, so it was made hard for them.",'From Tafsir Ibn Kathir on 2:67-71, not from the verse itself',lt)
    if sc.startswith('door'): return door(t,lt+ (4 if sc=='door2' else 0))
    if sc=='rocks': return rocks(t,lt)
    if sc.startswith('outro') or sc=='lesson1': return outro(t,lt)
    if sc=='recap': return text_card('LAST TIME (EP 8): ONE WORD','People given one word at a gate turned it into a joke. This time it is not a word. It is an animal.','Episode 8: Quran 2:58-66',lt,bg=((40,30,60),(20,15,35)))
    if sc in ('explain67','explain67b'): return text_card('I SEEK REFUGE IN ALLAH','from being one of the ignorant.' if sc=='explain67' else 'The command was real. And it was simple.','Quran 2:67 (meaning)',lt,bg=((18,30,60),(10,18,40)))
    if sc=='explain68': im=field(t,1,9); return im
    if sc=='explain70': im=field(t,2,9); return im
    if sc=='door3': return outro(t,lt)
    if sc in ('stones1','stones2'): return rocks(t,lt+6)
    if sc=='ENDSCREEN': return endscreen(t,lt)
    return grad((20,20,30),(20,20,30))
OT={'explain68':('SO DO WHAT','YOU ARE COMMANDED'),'explain70':('IF ALLAH WILLS,','WE WILL BE GUIDED'),'door3':('HE CAN RAISE','EVERY ONE OF US'),'lesson1':("DON'T HUNT FOR LOOPHOLES.","DON'T MAKE IT HEAVIER."),"outro1":("ASK TO UNDERSTAND,","NOT TO AVOID."),'outro2':("A heart stays soft","by acting on what it knows."),'outro3':("TONIGHT:","one thing, without one more question."),'outro4':("NEXT TIME:","the people who changed the words.")}
# intro frames reader
pr=subprocess.Popen(['ffmpeg','-loglevel','error','-i','intro.mp4','-vf','scale=1920:1080','-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE)
def intro_next():
    b=pr.stdout.read(1920*1080*4)
    return Image.frombuffer('RGBA',(1920,1080),b,'raw','RGBA',0,1) if len(b)==1920*1080*4 else None
last_intro=None
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r',str(FPS),'-i','-','-i','audio_full.wav','-map','0:v','-map','1:a','-t',f'{END}','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
prev=None
for n in range(N):
    t=n/FPS
    cur=[e for e in ev if e[2]<=t<e[3]]
    e=cur[0] if cur else ev[-1]
    sc,tx,st,en=e; lt=t-st
    if sc=='INTRO':
        im=intro_next(); im = im if im is not None else last_intro; last_intro=im; fr=im.copy()
    else:
        fr=scene_frame(sc,t,lt)
        if sc=='recap' and lt<3.5:
            d=ImageDraw.Draw(fr); a=min(1,0.2+ease(lt/0.4))*(1-ease((lt-2.9)/0.6))
            ov=Image.new('RGBA',(1920,1080),(12,18,40,int(250*a))); fr.alpha_composite(ov); d=ImageDraw.Draw(fr)
            f1=F(A,170); f2=F(P,54)
            d.text((960-d.textlength('THE COW',font=f1)/2,330),'THE COW',font=f1,fill=GOLD+(int(255*a),),stroke_width=8,stroke_fill=(10,10,20))
            s2='Quran 2:67-74 Explained  ·  Episode 9'; d.text((960-d.textlength(s2,font=f2)/2,560),s2,font=f2,fill=(255,255,255,int(255*a)))
        if sc in ('town','town2','field0'): chip(fr,'Tafsir Ibn Kathir 2:67-73',lt-0.5)
        if sc.startswith('door'): chip(fr,'Tafsir Ibn Kathir 2:72-73',lt-0.3)
        if sc=='door2':
            d=ImageDraw.Draw(fr); f1=F(A,120); s1='THE TRUTH CAME OUT'; ee=back(lt/0.5)
            if ee>0.02:
                L1=Image.new('RGBA',(1400,180),(0,0,0,0)); dl=ImageDraw.Draw(L1); dl.text((700-dl.textlength(s1,font=f1)/2,10),s1,font=f1,fill=GOLD,stroke_width=7,stroke_fill=(10,10,20))
                L1=L1.resize((max(1,int(1400*ee)),max(1,int(180*ee)))); fr.alpha_composite(L1,(int(960-L1.width/2),int(150-L1.height/2+60)))
        if sc=='room0': chip(fr,'Fictional family story. Verses shown with their meaning; tafsir points labelled.',lt,y=40,x=40)
        if sc in ('stones1','stones2'):
            d=ImageDraw.Draw(fr); lf=F(P,34)
            for (x,y,s_,t0) in ((400,560,'RIVERS BURST OUT',0.5),(1005,620,'IT SPLITS, WATER COMES',2.5),(1600,440,'IT FALLS, IN AWE',4.5)):
                if sc=='stones2' or lt>t0:
                    w=d.textlength(s_,font=lf); d.rounded_rectangle([x-w/2-18,y-60,x+w/2+18,y-8],22,fill=(20,30,50,220)); d.text((x-w/2,y-54),s_,font=lf,fill=(255,230,150))
            if sc=='stones2':
                f1=F(A,90); s1='WHAT WILL YOUR HEART LET OUT TODAY?'; d.text((960-d.textlength(s1,font=f1)/2,120),s1,font=f1,fill=WHITE,stroke_width=6,stroke_fill=(20,20,30))
        if sc in OT:
            d=ImageDraw.Draw(fr); a1,a2=OT[sc]; f1=F(A,110); f2=F(A,80)
            d.text((960-d.textlength(a1,font=f1)/2,200-40*(1-ease(lt/0.5))),a1,font=f1,fill=(255,255,255),stroke_width=7,stroke_fill=(20,20,30))
            d.text((960-d.textlength(a2,font=f2)/2,350),a2,font=f2,fill=GOLD+(int(255*ease((lt-0.6)/0.5)),),stroke_width=6,stroke_fill=(20,20,30))
        caption(fr,t)
        # crossfade at scene change
        if lt<0.25 and prev is not None and prev[0]!=sc:
            pass
        d=ImageDraw.Draw(fr); f=F(P,26); d.text((40,1030),'QURAN EXPLAINED SIMPLY',font=f,fill=(255,255,255,150))
    if t>END-1.2: fr.alpha_composite(Image.new('RGBA',(1920,1080),(0,0,0,int(255*ease((t-(END-1.2))/1.2)))))
    p.stdin.write(fr.tobytes()); prev=e
p.stdin.close(); p.wait(); print('ok',END)
