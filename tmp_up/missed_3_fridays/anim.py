import subprocess, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
S='/tmp/claude-0/-home-claude-qes-media/70b288dc-337b-530c-b07c-7655fb032d16/scratchpad'; O=S+'/fri'
W,H=1080,1920; FPS=30; VO=38.034; END=VO+2.0; N=int(END*FPS)
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
GOLD=(240,190,80); WHITE=(255,255,255); MINT=(150,225,200); RED=(220,50,55); NAVY=(12,22,44)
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
    if alpha<1: a=l.getchannel('A').point(lambda v:int(v*alpha)); l=l.copy(); l.putalpha(a)
    fr.alpha_composite(l,(int(cx-l.width/2),int(y-l.height/2)))
masjid=Image.open(O+'/bg_masjid.png').convert('RGBA').resize((1180,2098))
navy=Image.open(O+'/bg_navy.png').convert('RGBA')
random.seed(3); stars=[(random.randint(0,W),random.randint(0,900),random.random()*6.28,random.randint(2,5)) for _ in range(90)]
# window glow layer: approximate windows region of masjid (bottom middle)
glow=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(glow); g.ellipse([300,1200,780,1500],fill=(255,190,90,120)); glow=glow.filter(ImageFilter.GaussianBlur(60))
dawn=Image.new('RGBA',(W,H),(0,0,0,0)); dg=ImageDraw.Draw(dawn)
for y in range(0,1400,4):
    k=max(0,1-abs(y-1150)/700); dg.rectangle([0,y,W,y+4],fill=(255,150,70,int(150*k)))
def bgframe(t,kind):
    if kind=='navy':
        fr=navy.copy(); d=ImageDraw.Draw(fr)
        e=ease((t-7.3)/0.8); half=int(400*e)
        d.rectangle([540-half,470,540+half,476],fill=GOLD); d.rectangle([540-half,1300,540+half,1306],fill=GOLD)
        return fr
    z=1+0.0025*t; w=int(W*z*1.0926/1.0926); 
    crop=masjid.crop((int((1180-W/z*1.0926)/2),int((2098-H/z*1.0926)/2),int((1180+W/z*1.0926)/2),int((2098+H/z*1.0926)/2))).resize((W,H),Image.BILINEAR)
    fr=crop
    d=ImageDraw.Draw(fr)
    for (x,y,ph,r) in stars:
        a=int(140+110*math.sin(t*2.2+ph)); d.ellipse([x-r/2,y-r/2,x+r/2,y+r/2],fill=(255,255,240,max(0,a)))
    gl=glow.copy(); k=0.55+0.25*math.sin(t*3.0)
    if t>35.7: k+=ease((t-35.7)/1.5)*0.8
    gl.putalpha(gl.getchannel('A').point(lambda v:int(min(255,v*k)))); fr.alpha_composite(gl)
    if t>28.6:
        dw=dawn.copy(); a=ease((t-28.6)/6); dw.putalpha(dw.getchannel('A').point(lambda v:int(v*a))); fr.alpha_composite(dw)
    return fr
# calendar card layers
def card(i):
    im=Image.new('RGBA',(270,330),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([5,5,265,325],28,fill=(245,243,238)); d.rounded_rectangle([5,5,265,95],28,fill=(30,90,70)); d.rectangle([5,65,265,95],fill=(30,90,70))
    f=F(A,62); w=d.textlength('FRI',font=f); d.text((135-w/2,13),'FRI',font=f,fill=WHITE)
    f=F(A,150); s=str(i+1); w=d.textlength(s,font=f); d.text((135-w/2,115),s,font=f,fill=(40,40,50)); return im
cards=[card(i) for i in range(3)]
qmark=tl('?',A,230,GOLD,8)
L={k:tl(*v) for k,v in {
 'm1':('MISSED',A,190,WHITE),'m2':('3 FRIDAYS?',A,190,GOLD),
 'h0':('THE PROPHET (PBUH) WARNED',P,58,MINT,4),'h1':('"Whoever leaves three',A,120,WHITE),'h2':('Friday prayers out of',A,120,WHITE),'h3':('carelessness, Allah will',A,120,WHITE),'h4':('seal his heart."',A,120,GOLD),'h5':('Abu Dawud 1052 · Tirmidhi 500 (hasan)',P,46,MINT,4),
 's1':('SICK? TRAVELLING?',A,150,WHITE),'s2':('VALID EXCUSES COUNT',A,130,GOLD),
 'n1':('THE WARNING IS ABOUT',A,120,WHITE),'n2':('NEGLECT',A,200,GOLD),'n3':('without a valid reason',P,56,MINT,4),
 'g1':("DON'T GIVE UP",A,170,WHITE),'g2':('SEEK FORGIVENESS. RETURN.',A,110,GOLD),
 'e1':('MAKE TIME FOR',A,170,WHITE),'e2':('ALLAH TODAY',A,170,GOLD),'e3':('Quran Explained Simply',P,44,MINT,4),
 'mark':('QURAN EXPLAINED SIMPLY',P,34,(230,230,230),3)}.items()}
# icons
def suitcase():
    im=Image.new('RGBA',(220,200),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([20,60,200,190],22,fill=(170,110,60),outline=(60,35,20),width=6); d.rounded_rectangle([75,25,145,65],14,outline=(60,35,20),width=10)
    d.line([20,110,200,110],fill=(60,35,20),width=6); return im
def thermo():
    im=Image.new('RGBA',(120,260),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([40,10,80,190],20,fill=(240,240,245),outline=(60,60,70),width=5); d.ellipse([20,170,100,250],fill=(220,50,55),outline=(60,60,70),width=5); d.rectangle([52,90,68,200],fill=(220,50,55)); return im
SUIT=suitcase(); TH=thermo()
# captions
lines=[("Missed one Friday prayer because of work?",0),("Then another, because you were busy?",2.508),("What happens if you miss three?",5.277),("The Prophet Muhammad, peace be upon him, warned that whoever neglects three Friday prayers out of carelessness risks having their heart sealed by Allah.",7.314),("But what if you're genuinely sick or travelling?",17.580),("Islam recognises valid excuses.",20.976),("The warning is about neglecting your obligation without a valid reason.",23.902),("If you've missed Friday prayers before, don't give up.",28.578),("Seek Allah's forgiveness and return to your prayers.",31.974),("Make time for Allah today.",35.683)]
bounds=[l[1] for l in lines]+[VO]; CAP=[]
for i,(s,st) in enumerate(lines):
    en=bounds[i+1]-0.05; words=s.split(); ch=[]; cur=[]
    for w_ in words:
        cur.append(w_)
        if len(cur)>=4 or (w_.endswith((',','?','.')) and len(cur)>=2): ch.append(' '.join(cur)); cur=[]
    if cur:
        if ch and len(cur)==1: ch[-1]+=' '+cur[0]
        else: ch.append(' '.join(cur))
    tot=sum(len(c) for c in ch); t=st
    for c in ch: dd=(en-st)*len(c)/tot; CAP.append((t,t+dd,tl(c,P,64,WHITE,6))); t+=dd
def scene_of(t):
    if t<7.314: return 'cal'
    if t<17.58: return 'navy'
    return 'mas'
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',O+'/vo.mp3','-i',O+'/pad.wav','-filter_complex','[1:a][2:a]amix=inputs=2:duration=longest:normalize=0[a]','-map','0:v','-map','[a]','-t',f'{END}','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O+'/missed_3_fridays_v3.mp4'],stdin=subprocess.PIPE)
for n in range(N):
    t=n/FPS; sc=scene_of(t)
    fr=bgframe(t,'navy' if sc=='navy' else 'mas')
    if sc=='cal':
        dk=Image.new('RGBA',(W,H),(0,0,0,110)); fr.alpha_composite(dk)
        put(fr,L['m1'],540,380,alpha=1.0)
        put(fr,L['m2'],540,600,scale=1.0+0.04*math.sin(t*5))
        for i in range(3):
            st=0.1+i*0.2; e=back((t-st)/0.5); x=245+i*295; y=920+500*(1-ease((t-st)/0.5))
            if t>=st: 
                c=cards[i].copy()
                xs=[(0.9,2.6),(2.6,4.6)]
                if i<2 and t>xs[i][0]:
                    d=ImageDraw.Draw(c); k=ease((t-xs[i][0])/0.35)
                    d.line([30,120,30+200*min(1,k*2),120+180*min(1,k*2)],fill=RED,width=22)
                    if k>0.5: kk=(k-0.5)*2; d.line([230,120,230-200*kk,120+180*kk],fill=RED,width=22)
                sh=0
                if i==2 and t>5.3: sh=8*math.sin((t-5.3)*40)*max(0,1-(t-5.3)/0.6)
                put(fr,c,x+sh,y,scale=0.6+0.4*e if e<1 else 1.0)
                if i==2 and t>5.3: put(fr,qmark,x+sh,y+20,scale=back((t-5.3)/0.4))
    elif sc=='navy':
        put(fr,L['h0'],540,420,alpha=ease((t-7.4)/0.5))
        for j,(k_,st) in enumerate([('h1',8.0),('h2',9.6),('h3',11.6),('h4',13.6)]):
            put(fr,L[k_],540,600+j*165+30*(1-ease((t-st)/0.5)),alpha=ease((t-st)/0.5),scale=(1+0.06*math.sin((t-st)*4)) if k_=='h4' and t>st+0.5 else 1)
        put(fr,L['h5'],540,1250,alpha=ease((t-15.0)/0.6))
    else:
        if t<23.902:
            put(fr,L['s1'],540,380,scale=back((t-17.6)/0.45),alpha=ease((t-17.6)/0.3))
            put(fr,TH,300-500*(1-ease((t-18.4)/0.6)),800,rot=-8)
            put(fr,SUIT,780+500*(1-ease((t-19.6)/0.6)),820,rot=6)
            put(fr,L['s2'],540,1080,scale=(2.2-1.2*ease((t-21.0)/0.35)) if t>21.0 else 0,alpha=ease((t-21.0)/0.25),rot=-3)
        elif t<28.578:
            put(fr,L['n1'],540,380-50*(1-ease((t-23.9)/0.4)),alpha=ease((t-23.9)/0.4))
            put(fr,L['n2'],540,600,scale=back((t-24.6)/0.4)*(1+0.03*math.sin(t*6)))
            put(fr,L['n3'],540,800,alpha=ease((t-26.0)/0.5))
        elif t<35.683:
            put(fr,L['g1'],540,400,scale=back((t-28.6)/0.5),alpha=ease((t-28.6)/0.3))
            put(fr,L['g2'],540,600+40*(1-ease((t-32.0)/0.5)),alpha=ease((t-32.0)/0.5))
        else:
            put(fr,L['e1'],540,400-60*(1-ease((t-35.7)/0.5)),alpha=ease((t-35.7)/0.5))
            put(fr,L['e2'],540,610,scale=back((t-36.1)/0.5))
            put(fr,L['e3'],540,1750,alpha=ease((t-37.0)/0.6))
    # scene fades
    for b in (7.314,17.58):
        if abs(t-b)<0.2: k=1-abs(t-b)/0.2; fr.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(200*k))))
    put(fr,L['mark'],540,110)
    for (a0,b0,lay) in CAP:
        if a0<=t<b0: put(fr,lay,540,1530,scale=0.85+0.15*ease((t-a0)/0.12)); break
    p.stdin.write(fr.convert('RGBA').tobytes())
p.stdin.close(); p.wait(); print('ok')
