import subprocess, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1080,1920; FPS=30; VO=56.137; END=58.0; N=int(END*FPS)
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
GOLD=(240,190,80); WHITE=(255,255,255); MINT=(150,225,200); RED=(200,45,50)
def F(p,s): return ImageFont.truetype(p,s)
def tl(s,p,sz,fill,stroke=7,maxw=980):
    d0=ImageDraw.Draw(Image.new('RGBA',(1,1)))
    while d0.textlength(s,font=F(p,sz))>maxw: sz-=4
    f=F(p,sz); w=int(d0.textlength(s,font=f))+2*stroke+10; h=int(sz*1.35)+2*stroke
    im=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(im).text((stroke+5,stroke),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(8,10,20)); return im
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def back(x):
    x=max(0,min(1,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def put(fr,lay,cx,y,scale=1.0,alpha=1.0,rot=0):
    if alpha<=0.01 or scale<=0.01: return
    l=lay
    if scale!=1.0: l=l.resize((max(1,int(l.width*scale)),max(1,int(l.height*scale))),Image.BILINEAR)
    if rot: l=l.rotate(rot,resample=Image.BILINEAR,expand=True)
    if alpha<1: l=l.copy(); l.putalpha(l.getchannel('A').point(lambda v:int(v*alpha)))
    fr.alpha_composite(l,(int(cx-l.width/2),int(y-l.height/2)))
# background: deep navy gradient + crisp drifting sparks
bg=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(bg)
for y in range(H):
    k=y/H; d.line([0,y,W,y],fill=(int(14+10*k),int(18+8*k),int(40+14*(1-k)),255))
random.seed(5); sparks=[(random.uniform(0,W),random.uniform(0,H),random.uniform(1.5,4),random.uniform(10,40),random.random()*6.28) for _ in range(120)]
def background(t,warm=0.0):
    fr=bg.copy(); d=ImageDraw.Draw(fr)
    for (x,y,r,sp,ph) in sparks:
        yy=(y-sp*t)%H; a=int(120+100*math.sin(t*2+ph)); c=(255,210,140) if ph>3 else (200,220,255)
        d.ellipse([x-r,yy-r,x+r,yy+r],fill=c+(max(0,a),))
    return fr
# string lights
def lights(fr,t,y0,sag,phase,swing=1.0):
    d=ImageDraw.Draw(fr); pts=[]
    off=math.sin(t*1.6+phase)*12*swing
    for i in range(61):
        x=-20+i*(W+40)/60; u=(x+20)/(W+40); y=y0+sag*4*u*(1-u)+off*4*u*(1-u); pts.append((x,y))
    d.line(pts,fill=(30,40,30),width=5)
    cols=[(255,80,70),(255,200,70),(90,220,120),(90,160,255),(255,240,200)]
    gl=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(gl)
    for k in range(0,61,4):
        x,y=pts[k]; c=cols[(k//4)%5]; on=0.6+0.4*math.sin(t*4+k+phase)
        g.ellipse([x-26,y-10,x+26,y+42],fill=c+(int(110*on),))
    gl=gl.filter(ImageFilter.GaussianBlur(10)); fr.alpha_composite(gl); d=ImageDraw.Draw(fr)
    for k in range(0,61,4):
        x,y=pts[k]; c=cols[(k//4)%5]; on=0.6+0.4*math.sin(t*4+k+phase)
        cc=tuple(int(v*(0.55+0.45*on)) for v in c)
        d.rectangle([x-6,y,x+6,y+10],fill=(60,60,60)); d.ellipse([x-11,y+8,x+11,y+34],fill=cc)
def calendar(day,q=0.0,flip=0.0):
    im=Image.new('RGBA',(560,620),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([10,10,550,610],40,fill=(245,243,238)); d.rounded_rectangle([10,10,550,170],40,fill=RED); d.rectangle([10,120,550,170],fill=RED)
    f=F(A,92); w=d.textlength('DECEMBER',font=f); d.text((280-w/2,32),'DECEMBER',font=f,fill=WHITE)
    f=F(A,360); s=str(day); w=d.textlength(s,font=f); d.text((280-w/2,150),s,font=f,fill=(30,30,40))
    for x in (150,410): d.ellipse([x-18,0,x+18,36],fill=(80,80,90))
    return im
CAL24=calendar(24); CAL25=calendar(25); QM=tl('?',A,330,GOLD,10)
# panels
from scenes2d import draw_scene
def reader(path,nf):
    pr=subprocess.Popen(['ffmpeg','-loglevel','error','-i',path,'-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE)
    last=None
    for i in range(nf):
        b=pr.stdout.read(1100*826*4)
        if len(b)==1100*826*4: last=Image.frombuffer('RGBA',(1100,826),b,'raw','RGBA',0,1)
        yield last
PW,PH=1000,750
mask=Image.new('L',(PW,PH),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,PW-1,PH-1],36,fill=255)
def panel(fr,img,t0,t,yc,enter=0.0):
    z=1.0+0.05*(t-t0)/6
    cw,ch=int(1100/z),int(826/z); x0=(1100-cw)//2; y0=(826-ch)//2
    im=img.crop((x0,y0,x0+cw,y0+ch)).resize((PW,PH),Image.BILINEAR); im.putalpha(mask)
    e=ease((t-t0)/0.45)
    sh=Image.new('RGBA',(PW+60,PH+60),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([30,30,PW+30,PH+30],40,fill=(0,0,0,150)); sh=sh.filter(ImageFilter.GaussianBlur(18))
    y=yc+260*(1-e)
    fr.alpha_composite(sh,(int(540-sh.width/2),int(y-sh.height/2+12)))
    put(fr,im,540,y,scale=0.9+0.1*e,alpha=e)
    d=ImageDraw.Draw(fr); 
    if e>0.99: d.rounded_rectangle([40,int(y-PH/2)-4,1040,int(y+PH/2)+4],40,outline=GOLD,width=4)
def dpanel(fr,im,t0,t,yc):
    e=ease((t-t0)/0.45); im=im.copy(); im.putalpha(ImageChops.multiply(im.getchannel('A'),mask))
    y=yc+220*(1-e)
    sh=Image.new('RGBA',(PW+60,PH+60),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([30,30,PW+30,PH+30],40,fill=(0,0,0,150)); sh=sh.filter(ImageFilter.GaussianBlur(18))
    fr.alpha_composite(sh,(int(540-sh.width/2),int(y-sh.height/2+12)))
    put(fr,im,540,y,scale=0.9+0.1*e,alpha=e)
    if e>0.99: ImageDraw.Draw(fr).rounded_rectangle([40,int(y-PH/2)-4,1040,int(y+PH/2)+4],40,outline=GOLD,width=5)
SEG=[(9.404,11.442,'p_lake.mp4'),(11.442,16.118,'p_cradle.mp4'),(16.118,20.715,'p_village.mp4'),(20.715,26.122,'p_window.mp4'),(26.122,30.6,'p_palm.mp4'),(30.6,33.411,'p_dates.mp4'),(46.864,52.010,'p_olive.mp4'),(52.010,END,'p_sunset.mp4')]
readers={}
TX={k:tl(*v) for k,v in {
 'i1':('MUSLIMS LOVE JESUS.',A,140,WHITE),'i2':('SO WHY NO CHRISTMAS?',A,140,GOLD),
 'i3':('BORN ON',A,170,WHITE),'i4':('DECEMBER 25?',A,170,GOLD),'i5':('DID HE DIE',A,170,WHITE),'i6':('FOR OUR SINS?',A,170,GOLD),
 'q1':('WHAT THE',A,160,WHITE),'q2':('QURAN SAYS',A,160,GOLD),
 'a1':('A MIRACULOUS BIRTH',A,130,WHITE),'a2':('Quran 19:20-21',P,54,MINT,4),
 'b1':('A MESSENGER OF ALLAH',A,120,GOLD),'b2':('NOT GOD',A,150,WHITE),'b3':('Quran 4:171',P,54,MINT,4),
 'c1':('WE WORSHIP',A,140,WHITE),'c2':('ALLAH ALONE',A,140,GOLD),'c3':('Quran 19:35-36',P,54,MINT,4),
 'd1':('A PALM TREE. FRESH DATES.',A,105,WHITE),'d0a':('WHEN WAS',A,160,WHITE),'d0b':('HE BORN?',A,160,GOLD),'c4':('Christmas is not an Islamic festival',P,50,(30,30,40),0),'d2':('NO BIRTH DATE.',A,140,GOLD),'d3':('Quran 19:23-25',P,54,MINT,4),
 'e1':('EXACT DATE UNKNOWN',A,130,GOLD),'e2':('A traditional date, not a confirmed birthday',P,44,WHITE,4),
 'f1':('DID HE DIE',A,170,WHITE),'f2':('FOR OUR SINS?',A,170,GOLD),'f3':('NEITHER KILLED',A,160,WHITE),'f4':('NOR CRUCIFIED',A,160,WHITE),'f5':('Quran 4:157',P,60,MINT,4),'f6':('ALLAH RAISED',A,170,GOLD),'f7':('HIM UP',A,170,GOLD),'f8':('Quran 4:158',P,60,MINT,4),
 'g1':('NO SOUL BEARS',A,140,WHITE),'g2':("ANOTHER'S SINS",A,140,GOLD),'g3':('Quran 6:164 · 39:53',P,54,MINT,4),
 'h1':('DIFFERENT BELIEFS.',A,130,WHITE),'h2':('MUTUAL RESPECT.',A,130,GOLD),'h3':('Full story: The 5 Miracles of Jesus',P,46,WHITE,4),'h4':('Quran Explained Simply',P,42,MINT,4),
 'mark':('QURAN EXPLAINED SIMPLY',P,34,(230,230,230),3)}.items()}
lines=[("Muslims love Jesus.",0),("So why don't we celebrate Christmas?",2.194),("Was he born on December 25?",4.702),("Did he die for our sins?",7.210),("Here is what the Quran says.",9.404),("Jesus, peace be upon him, was born miraculously to Mary.",11.442),("Muslims honour him as a messenger of Allah, not as God.",16.118),("We worship Allah alone, and Christmas is not an Islamic religious festival.",20.715),("When was Jesus born?",26.122),("Surah Maryam describes a palm tree and fresh dates, but gives no birth date.",27.847),("December 25 is a traditional date of celebration, not a confirmed birthday.",33.411),("Did he die for our sins?",38.975),("The Quran says they neither killed nor crucified him.",41.169),("Allah raised him up.",45.140),("No soul bears another's sins; we seek Allah's forgiveness directly.",46.864),("We can differ in belief and still respect our Christian neighbours.",52.010)]
bounds=[l[1] for l in lines]+[VO]; CAP=[]
for i,(s,st) in enumerate(lines):
    en=bounds[i+1]-0.05; words=s.split(); ch=[]; cur=[]
    for w_ in words:
        cur.append(w_)
        if len(cur)>=4 or (w_.endswith((',',';','.','?')) and len(cur)>=2): ch.append(' '.join(cur)); cur=[]
    if cur:
        if ch and len(cur)==1: ch[-1]+=' '+cur[0]
        else: ch.append(' '.join(cur))
    tot=sum(len(c) for c in ch); t=st
    for c in ch: dd=(en-st)*len(c)/tot; CAP.append((t,t+dd,tl(c,P,62,WHITE,6))); t+=dd
def title2(fr,t,t0,k1,k2,y1=330,y2=500):
    put(fr,TX[k1],540,y1-50*(1-ease((t-t0)/0.4)),alpha=ease((t-t0)/0.35))
    put(fr,TX[k2],540,y2,scale=back((t-t0-0.2)/0.45))
def ref(fr,t,t0,k,y=1400):
    put(fr,TX[k],540+300*(1-ease((t-t0)/0.5)),y,alpha=ease((t-t0)/0.5))
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','../x/vo.mp3','-i','pad.wav','-filter_complex','[1:a][2:a]amix=inputs=2:duration=longest:normalize=0[a]','-map','0:v','-map','[a]','-t',f'{END}','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','xmas_explainer_v9.mp4'],stdin=subprocess.PIPE)
cur_img={}
for n in range(N):
    t=n/FPS; fr=background(t)
    if t<9.404:
        lights(fr,t,150,120,0.0); lights(fr,t,1650,-90,1.7,0.6)
        if t<4.702:
            put(fr,TX['i1'],540,380,scale=1+0.03*math.sin(t*4))
            put(fr,TX['i2'],540,560,scale=back((t-2.1)/0.45))
            # calendar slides in on 2.2
            put(fr,CAL25,540,1000,scale=0.8*(0.7+0.3*back(t/0.5)),rot=-4*math.sin(t*1.5))
        else:
            if t<7.21: title2(fr,t,4.702,'i3','i4',360,560)
            else: title2(fr,t,7.21,'i5','i6',360,560)
            cc=CAL25
            s_=0.85 if t<7.21 else 0.85-0.25*ease((t-7.21)/0.6)
            shk=10*math.sin((t-4.702)*35)*max(0,1-(t-4.702)/0.5); put(fr,cc,540+shk,1000,scale=s_,rot=-4*math.sin(t*1.5))
            if t>5.3: put(fr,QM,800,830 if t<7.21 else 900,scale=back((t-5.3)/0.4)*(1 if t<7.21 else 0.8),rot=12)
        # flash transition
        if t>9.2: fr.alpha_composite(Image.new('RGBA',(W,H),(255,240,210,int(200*ease((t-9.2)/0.2)))))
    elif t<33.411:
        seg=[s for s in SEG if s[0]-0.001<=t<s[1]][0]
        dpanel(fr,draw_scene(seg[2],t-seg[0],t),seg[0],t,975)
        if t<11.442: title2(fr,t,9.404,'q1','q2'); 
        elif t<16.118: put(fr,TX['a1'],540,380,scale=back((t-11.442)/0.45)); ref(fr,t,11.9,'a2')
        elif t<20.715: put(fr,TX['b1'],540,330,alpha=ease((t-16.118)/0.4)); put(fr,TX['b2'],540,510,scale=back((t-17.6)/0.4)); ref(fr,t,16.6,'b3')
        elif t<26.122:
            title2(fr,t,20.715,'c1','c2')
            if t<22.9: ref(fr,t,21.2,'c3')
            if t>22.9:
                e=back((t-22.9)/0.45); chip=TX['c4']; bx=Image.new('RGBA',(chip.width+50,chip.height+24),(0,0,0,0)); ImageDraw.Draw(bx).rounded_rectangle([0,0,bx.width-1,bx.height-1],30,fill=GOLD); bx.alpha_composite(chip,(25,12))
                put(fr,bx,540,1400,scale=e)
        else:
            if t<27.85: title2(fr,t,26.122,'d0a','d0b')
            else: put(fr,TX['d1'],540,330,scale=back((t-27.85)/0.45)); put(fr,TX['d2'],540,500,scale=back((t-31.6)/0.45))
            ref(fr,t,28.3,'d3')
        if t<9.6: fr.alpha_composite(Image.new('RGBA',(W,H),(255,240,210,int(200*(1-ease((t-9.404)/0.2))))))
    elif t<38.975:
        put(fr,TX['e1'],540,350,scale=back((t-33.5)/0.45))
        fl=min(1,(t-33.411)/0.6); bob=8*math.sin(t*2)
        put(fr,CAL25,540,1000+bob,scale=0.8*ease(fl*1.2))
        if t>34.3:
            put(fr,QM,790,760,scale=back((t-34.3)/0.4)*(1+0.05*math.sin(t*5)),rot=12)
            d=ImageDraw.Draw(fr); k=ease((t-35.0)/0.5)
            d.line([330,1000+bob,330+420*k,1000+bob],fill=(220,50,55),width=0)
        put(fr,TX['e2'],540,1360,alpha=ease((t-35.5)/0.5))
    elif t<46.864:
        d=ImageDraw.Draw(fr); half=int(420*ease((t-38.975)/0.7))
        d.rectangle([540-half,560,540+half,566],fill=GOLD); d.rectangle([540-half,1340,540+half,1346],fill=GOLD)
        if t<41.169: title2(fr,t,38.975,'f1','f2',820,1010)
        elif t<45.14:
            put(fr,TX['f3'],540-600*(1-ease((t-41.17)/0.4)),760); put(fr,TX['f4'],540+600*(1-ease((t-41.9)/0.4)),940)
            put(fr,TX['f5'],540,1150,alpha=ease((t-42.6)/0.4))
        else:
            gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).ellipse([240,560,840,1160],fill=(240,190,80,int(70*ease((t-45.14)/0.5)))); fr.alpha_composite(gl.filter(ImageFilter.GaussianBlur(60)))
            put(fr,TX['f6'],540,820+80*(1-ease((t-45.14)/0.5)),alpha=ease((t-45.14)/0.4)); put(fr,TX['f7'],540,1020+80*(1-ease((t-45.3)/0.5)),alpha=ease((t-45.3)/0.4))
            put(fr,TX['f8'],540,1240,alpha=ease((t-45.6)/0.4))
    else:
        seg=[s for s in SEG if s[0]-0.001<=t<s[1]+0.05][0]
        dpanel(fr,draw_scene(seg[2],t-seg[0],t),seg[0],t,975)
        if t<52.01: title2(fr,t,46.864,'g1','g2'); ref(fr,t,47.4,'g3')
        else:
            title2(fr,t,52.01,'h1','h2')
            put(fr,TX['h3'],540,1395,alpha=ease((t-54.5)/0.5)); put(fr,TX['h4'],540,1450,alpha=ease((t-54.8)/0.5))
            if t>56.8: fr.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(255*ease((t-56.8)/1.2)))))
    for b in (33.411,38.975,46.864):
        if abs(t-b)<0.18: fr.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(180*(1-abs(t-b)/0.18)))))
    put(fr,TX['mark'],540,95)
    for (a0,b0,lay) in CAP:
        if a0<=t<b0: put(fr,lay,540,1520,scale=0.85+0.15*ease((t-a0)/0.12)); break
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('ok')
