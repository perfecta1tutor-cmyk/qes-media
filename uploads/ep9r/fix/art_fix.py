import math, random, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
AR='AmiriQuran.ttf'
GOLD=(240,190,80); WHITE=(255,255,255); MINT=(150,225,200); NAVY=(14,24,48)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def back(x):
    x=max(0,min(1,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def F(p,s): return ImageFont.truetype(p,s)
Q=json.load(open('quran.json'))[1]['verses']
_GC={}
def grad(top,bot):
    if (top,bot) in _GC: return _GC[(top,bot)].copy()
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
    for y in range(0,H,3):
        k=y/H; d.rectangle([0,y,W,y+3],fill=tuple(int(top[i]*(1-k)+bot[i]*k) for i in range(3))+(255,))
    _GC[(top,bot)]=im.copy(); return im
def glow(im,cx,cy,r,col):
    L=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse([cx-r,cy-r,cx+r,cy+r],fill=col); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(r*0.45)))
# ---------- characters
def person(d,x,y,body,skin=(224,172,122),kufi=False,beard=False,hijab=None,arms='down',t=0,k=1.0,talk=False,look=0,hold=None):
    def S(v): return v
    def limb(p,q,w,col):
        d.line([p[0],p[1],q[0],q[1]],fill=col,width=int(w))
        for (ux,uy) in (p,q): d.ellipse([ux-w/2,uy-w/2,ux+w/2,uy+w/2],fill=col)
    def hand(c,r=15): d.ellipse([c[0]-r*k,c[1]-r*k,c[0]+r*k,c[1]+r*k],fill=skin)
    d.rounded_rectangle([x-30*k,y+120*k,x-8*k,y+230*k],int(10*k),fill=(50,55,75)); d.rounded_rectangle([x+8*k,y+120*k,x+30*k,y+230*k],int(10*k),fill=(50,55,75))
    d.rounded_rectangle([x-14*k,y-20*k,x+14*k,y+10*k],int(6*k),fill=skin)
    if hijab: d.rounded_rectangle([x-62*k,y-10*k,x+62*k,y+150*k],int(45*k),fill=hijab)
    d.rounded_rectangle([x-55*k,y,x+55*k,y+140*k],int(40*k),fill=body)
    shl=(x-48*k,y+28*k); shr=(x+48*k,y+28*k); aw=24*k
    if arms=='down':
        for sh,sg in ((shl,-1),(shr,1)):
            e=(x+sg*62*k,y+75*k); hd=(x+sg*60*k,y+118*k); limb(sh,e,aw,body); limb(e,hd,aw,body); hand(hd)
    elif arms=='shrug':
        for sh,sg in ((shl,-1),(shr,1)):
            e=(x+sg*85*k,y+60*k); hd=(x+sg*95*k,y+20*k+6*math.sin(t*6)); limb(sh,e,aw,body); limb(e,hd,aw,body); hand(hd)
    elif arms=='carry':
        for sh,sg in ((shl,-1),(shr,1)):
            e=(x+sg*60*k,y+80*k); hd=(x+sg*30*k,y+70*k); limb(sh,e,aw,body); limb(e,hd,aw,body)
        if hold: d.rounded_rectangle([x-50*k,y+45*k,x+50*k,y+85*k],int(10*k),fill=hold)
        for sg in (-1,1): hand((x+sg*30*k,y+70*k))
    elif arms=='point':
        e=(x-62*k,y+75*k); hd=(x-60*k,y+118*k); limb(shl,e,aw,body); limb(e,hd,aw,body); hand(hd)
        e=(x+95*k,y+40*k); hd=(x+140*k,y+20*k); limb(shr,e,aw,body); limb(e,hd,aw,body); hand(hd)
    elif arms=='wave':
        e=(x-62*k,y+75*k); hd=(x-58*k,y+118*k); limb(shl,e,aw,body); limb(e,hd,aw,body); hand(hd)
        ang=0.35*math.sin(t*7); el=(x+85*k,y-5*k); hx=el[0]+55*k*math.sin(ang); hy=el[1]-55*k*math.cos(ang)
        limb(shr,el,aw,body); limb(el,(hx,hy),aw,body); hand((hx,hy),16)
    if hijab:
        d.ellipse([x-50*k,y-105*k,x+50*k,y-0*k],fill=hijab)
        d.ellipse([x-36*k,y-88*k,x+36*k,y-16*k],fill=skin)
        hx=0
    else:
        d.ellipse([x-42*k,y-95*k,x+42*k,y-10*k],fill=skin)
        if beard:
            bc=(92,62,44)
            # jaw beard hugging the chin, starts below the cheeks, leaves mouth area clear
            d.chord([x-43*k,y-80*k,x+43*k,y+2*k],10,170,fill=bc)
            d.ellipse([x-20*k,y-48*k,x+20*k,y-26*k],fill=skin)   # clear patch around mouth
            d.rounded_rectangle([x-17*k,y-47*k,x+17*k,y-40*k],int(3*k),fill=bc)  # moustache
        if kufi: d.chord([x-42*k,y-108*k,x+42*k,y-48*k],180,360,fill=(250,250,250))
        else: d.chord([x-43*k,y-100*k,x+43*k,y-40*k],180,360,fill=(70,45,30))
    ex=look*6*k; ey=-58 if not hijab else -56
    d.ellipse([x-18*k+ex,y+ey*k-4*k,x-10*k+ex,y+ey*k+4*k],fill=(30,30,30)); d.ellipse([x+10*k+ex,y+ey*k-4*k,x+18*k+ex,y+ey*k+4*k],fill=(30,30,30))
    my=(y-33*k if beard else y-36*k) if not hijab else y-34*k
    if talk and math.sin(t*14)>0: d.ellipse([x-8*k,my-4*k,x+8*k,my+8*k],fill=(110,40,40))
    else: d.arc([x-14*k,my-14*k,x+14*k,my+4*k],20,160,fill=(120,60,50),width=max(1,int(4*k)))
DAD=dict(body=(40,110,150),kufi=True,beard=True)
RAY=dict(body=(230,150,40),skin=(220,165,115))
GRAN=dict(body=(120,80,140),hijab=(90,60,110),skin=(215,160,115))
def bubble(im,x,y,text,t0,t,w=None):
    e=back((t-t0)/0.35)
    if e<=0.01: return
    f=F(P,40); d0=ImageDraw.Draw(im); tw=d0.textlength(text,font=f); w=w or tw+60
    L=Image.new('RGBA',(int(w)+40,140),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle([0,0,w,90],40,fill=(255,255,255),outline=(40,40,60),width=4); d.polygon([(40,86),(70,86),(30,130)],fill=(255,255,255)); d.line([(40,88),(30,130),(70,88)],fill=(40,40,60),width=4)
    d.text(((w-tw)/2,18),text,font=f,fill=(30,30,40))
    L=L.resize((max(1,int(L.width*e)),max(1,int(L.height*e))))
    im.alpha_composite(L,(int(x),int(y+140*(1-e))))
# ---------- scenes
def room(t,phase,lt):
    im=grad((235,205,170),(215,180,145)); d=ImageDraw.Draw(im)
    # window evening
    sky=(255,170,110) if phase<14 else (60,70,130)
    d.rectangle([1350,160,1700,460],fill=(120,90,70)); d.rectangle([1370,180,1680,440],fill=sky); d.line([1525,180,1525,440],fill=(120,90,70),width=10); d.line([1370,310,1680,310],fill=(120,90,70),width=10)
    if phase>=14:
        d.ellipse([1580,210,1630,260],fill=(250,240,200))
    d.rectangle([0,820,W,H],fill=(170,120,85))
    # wardrobe with drawers
    d.rectangle([140,330,520,820],fill=(150,100,65)); 
    for i in range(3):
        y0=520+i*95; d.rectangle([165,y0,495,y0+80],fill=(175,120,80)); d.ellipse([320,y0+32,340,y0+52],fill=(90,60,40))
    d.rectangle([165,350,495,505],fill=(175,120,80)); d.line([175,380,485,380],fill=(90,60,40),width=6)
    # bed
    d.rounded_rectangle([700,600,1250,780],30,fill=(80,120,170)); d.rectangle([700,560,740,820],fill=(120,80,55)); d.rectangle([1210,620,1250,820],fill=(120,80,55)); d.rounded_rectangle([720,580,880,640],25,fill=(245,245,245))
    # pile of clothes (shrinks after phase 14)
    tidy=0
    if phase>=15: tidy=1
    if phase==14: tidy=ease((lt-3.0)/3)
    cols=[(220,60,60),(60,150,90),(240,200,60),(70,90,200),(240,240,240),(150,70,150)]
    random.seed(1)
    for i in range(12):
        if i/12<tidy: continue
        cx=950+random.randint(-140,140); cy=575-random.randint(0,60)+3*math.sin(t*3+i)*(1 if phase in (2,4,6) else 0)
        d.rounded_rectangle([cx-70,cy-22,cx+70,cy+22],12,fill=cols[i%6])
    if phase>=15:  # folded stacks on wardrobe shelf
        for j,c in enumerate(cols[:4]): d.rounded_rectangle([190+j*75,450,250+j*75,490],8,fill=c)
    # characters
    rx=1080 if phase<14 else (560 if phase==15 else 820); 
    if phase==14: rx=1080-260*ease((lt-2.5)/1.5)
    dad_talk=phase in (1,3,5,8,10,13)
    ray_talk=phase in (2,4,6,9,11,12)
    dadx=1480; dady=560
    if phase>=7 and phase<14: dadx,dady=1300,610
    person(d,rx,560,arms='shrug' if phase in (2,4,6,9) else ('carry' if phase in (14,15) and tidy<1 else 'down'),t=t,k=1.1,talk=ray_talk,hold=(60,150,90),look=1,**RAY)
    if phase<16: person(d,dadx,dady-40,arms='point' if phase==1 else 'down',t=t,k=1.25,talk=dad_talk,look=-1,**DAD)
    if phase==16:
        # door opens, grandma arrives
        o=ease((lt-1.0)/0.8)
        d.rectangle([1560,300,1800,820],fill=(110,75,50)); d.rectangle([1560,300,1560+240*(1-o*0.85),820],fill=(140,95,60))
        if o>0.2: person(d,1700,560,arms='wave',t=t,k=1.15,talk=False,look=-1,**GRAN)
        person(d,1380,520,arms='down',t=t,k=1.25,talk=False,look=-1,**DAD)
    if phase==2: bubble(im,rx-40,330,'Which clothes?',0.2,lt)
    if phase==4: bubble(im,rx-40,330,'Folded or hung up?',0.1,lt)
    if phase==6:
        bubble(im,rx-260,300,'Which drawer?',0.1,lt); bubble(im,rx+40,230,'Socks?',1.2,lt); bubble(im,rx-120,150,'Jumpers??',2.0,lt)
    if phase==9: bubble(im,rx-40,330,'A cow?!',0.1,lt)
    if phase==11: bubble(im,rx-60,330,'Either...',1.5,lt)
    if phase==16 and lt>2.5: bubble(im,rx-60,330,'Done!',2.5,lt)
    if phase==15:
        d=ImageDraw.Draw(im)
        for i,lab in enumerate(['SHIRTS','SOCKS','JUMPERS']):
            if lt>i*1.2: 
                f=F(A,46); d.text((190,345-0*i),'',font=f)
    return im
def town(t,lt,second=False):
    im=grad((250,150,90),(120,70,90)); d=ImageDraw.Draw(im)
    d.ellipse([1500,150,1640,290],fill=(255,220,150))
    d.rectangle([0,760,W,H],fill=(200,150,100))
    random.seed(3)
    for i in range(9):
        x=120+i*200; h=random.randint(160,300); d.rectangle([x,760-h,x+170,760],fill=(215,170,120)); d.rectangle([x+60,760-80,x+100,760],fill=(120,80,60)); d.rectangle([x+20,760-h+40,x+50,760-h+70],fill=(90,60,50))
    # distant silhouettes (tiny, faceless)
    for i in range(14):
        x=500+i*65+8*math.sin(t+i); y=880
        d.ellipse([x-12,y-70,x+12,y-46],fill=(60,40,50)); d.rounded_rectangle([x-18,y-48,x+18,y+10],12,fill=(60,40,50))
    if second:
        f=F(A,160); s='?'; e=back((lt-0.5)/0.4)
        if e>0: d.text((900,560-60*e),s,font=F(A,int(160*e)+1),fill=GOLD,stroke_width=6,stroke_fill=(30,20,20))
    return im
def cow(d,x,y,col,s=1.0,glowing=False,t=0):
    b=(int(x-90*s),int(y-50*s),int(x+90*s),int(y+50*s))
    for lx in (-60,-30,30,60): d.rounded_rectangle([x+lx*s-9*s,y+30*s,x+lx*s+9*s,y+95*s],int(6*s),fill=tuple(max(0,c-40) for c in col))
    d.rounded_rectangle(b,int(45*s),fill=col)
    hx=x+100*s; hy=y-40*s+4*math.sin(t*2+x)
    d.rounded_rectangle([hx-40*s,hy-35*s,hx+40*s,hy+35*s],int(30*s),fill=col)
    d.ellipse([hx+5*s,hy+5*s,hx+45*s,hy+35*s],fill=(240,180,170)); d.ellipse([hx-12*s,hy-15*s,hx-2*s,hy-5*s],fill=(20,20,20))
    d.polygon([(hx-30*s,hy-30*s),(hx-45*s,hy-60*s),(hx-15*s,hy-35*s)],fill=(240,230,210)); d.polygon([(hx+10*s,hy-30*s),(hx+25*s,hy-60*s),(hx+30*s,hy-30*s)],fill=(240,230,210))
    d.line([x-90*s,y-20*s,x-115*s,y+30*s],fill=tuple(max(0,c-40) for c in col),width=int(8*s))
COWS=[((330,560),(150,100,70),'young'),((700,520),(60,60,60),'ok'),((1080,560),(235,200,60),'yellow2'),((1450,520),(240,240,240),'old'),((480,820),(200,200,200),'ok'),((860,800),(250,205,50),'YELLOW'),((1250,830),(130,80,50),'old'),((1620,800),(90,60,40),'young')]
def field(t,stage,lt):
    im=grad((140,200,240),(200,230,170)); d=ImageDraw.Draw(im); d.rectangle([0,420,W,H],fill=(120,180,90))
    d.ellipse([1650,80,1790,220],fill=(255,240,160))
    for (pos,col,tag) in COWS:
        keep=True; fade=1.0
        if stage>=1 and tag in ('young','old'): fade=0 if stage>1 else 1-ease(lt/1.5)
        if stage>=2 and tag in ('ok',): fade=0 if stage>2 else 1-ease(lt/1.5)
        if stage>=3 and tag=='yellow2': fade=1-ease(lt/1.5)
        if fade<=0.02: continue
        if tag=='YELLOW' and stage>=3: glow(im,pos[0]+20,pos[1],260,(255,230,120,160)); d=ImageDraw.Draw(im)
        if fade<1:
            L=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(L); cow(dl,pos[0],pos[1],col,1.0,t=t); L.putalpha(L.getchannel('A').point(lambda v:int(v*fade))); im.alpha_composite(L); d=ImageDraw.Draw(im)
        else: cow(d,pos[0],pos[1],col,1.15 if (tag=='YELLOW' and stage>=3) else 1.0,t=t)
    return im
def door(t,lt):
    im=grad((40,40,70),(25,25,45)); d=ImageDraw.Draw(im)
    d.rectangle([0,860,W,H],fill=(60,45,40))
    d.rectangle([760,260,1160,860],fill=(110,75,50)); d.rectangle([790,290,1130,860],fill=(140,95,60)); d.ellipse([1090,560,1112,582],fill=(220,190,90))
    k=ease(lt/3)
    glow(im,1350,560,180+120*k,(255,210,120,int(60+150*k))); d=ImageDraw.Draw(im)
    d.rectangle([1330,620,1370,860],fill=(80,60,50)); d.polygon([(1300,520),(1400,520),(1380,620),(1320,620)],fill=(255,int(200+40*k),int(120+80*k)))
    return im
def rocks(t,lt):
    im=grad((150,190,230),(230,210,180)); d=ImageDraw.Draw(im)
    d.polygon([(0,1080),(0,600),(400,380),(800,560),(1200,300),(1650,520),(1920,420),(1920,1080)],fill=(140,120,105))
    # rock 1 with water bursting
    d.polygon([(250,820),(330,640),(480,620),(560,800)],fill=(110,95,85))
    if lt>0.5:
        pts=[(470+90*u+4*math.sin(t*8+u*6),640+u*u*260) for u in [i/20 for i in range(21)]]
        d.line(pts,fill=(110,180,240),width=34); d.line(pts,fill=(190,230,255),width=12)
        for i in range(8):
            ph=(t*1.5+i/8)%1; x=560+90*ph+20*math.sin(i); y=900; d.ellipse([x-8,y-8-30*ph,x+8,y+8-30*ph],fill=(150,210,250))
        d.ellipse([480,880,700,940],fill=(110,180,240))
    # rock 2 cracks
    d.polygon([(860,860),(930,690),(1080,680),(1150,860)],fill=(115,100,90))
    c=ease((lt-1.5)/1.0)
    if c>0:
        d.line([(1005,690),(985,750),(1015,800),(995,860)],fill=(60,50,45),width=8)
        for i in range(3): yy=800+((t*120+i*30)%60); d.ellipse([990,yy,1010,yy+18],fill=(120,190,240))
    # rock 3 tumbles
    f=ease((lt-3.0)/1.5); rx=1500+200*f; ry=560+300*f**2; ang=f*200
    R=Image.new('RGBA',(240,200),(0,0,0,0)); ImageDraw.Draw(R).polygon([(20,180),(60,40),(180,20),(220,170)],fill=(120,105,95)); R=R.rotate(-ang,expand=True)
    im.alpha_composite(R,(int(rx-R.width/2),int(ry-R.height/2)))
    return im
def outro(t,lt):
    im=field(t,3,9); glow(im,960,400,500,(255,230,150,90)); return im
# ---------- verse cards
def wrap(d,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w_ in words:
        s=(cur+' '+w_).strip()
        if d.textlength(s,font=font)>maxw and cur: lines.append(cur); cur=w_
        else: cur=s
    if cur: lines.append(cur)
    return lines
def verse_card(n,meaning,lt):
    im=grad((18,30,60),(10,18,40)); d=ImageDraw.Draw(im)
    e=ease(lt/0.6); half=int(780*e)
    d.rectangle([960-half,120,960+half,124],fill=GOLD); d.rectangle([960-half,1000,960+half,1004],fill=GOLD)
    hf=F(P,40); s=f'Surah Al-Baqarah 2:{n}'; d.text((960-d.textlength(s,font=hf)/2,60),s,font=hf,fill=MINT)
    ar=Q[n-1]['text'].replace('\u065e','\u08f1')+' ﴿'+''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(n))+'﴾'
    asz=64 if len(ar)<160 else 54 if len(ar)<260 else 46
    af=F(AR,asz)
    alines=wrap(d,ar,af,1640) ; y=170
    a_alpha=int(255*ease((lt-0.2)/0.6))
    for ln in alines:
        w=d.textlength(ln,font=af,direction='rtl',language='ar')
        d.text((960+w/2-w,y),ln,font=af,fill=(255,235,190,a_alpha),direction='rtl',language='ar'); y+=int(asz*1.95)
    y+=40; d.text((960-d.textlength('Meaning, in our own words',font=F(P,30))/2,y),'Meaning, in our own words',font=F(P,30),fill=MINT); y+=55
    mf=F(P,44 if len(meaning)<200 else 38)
    for ln in wrap(d,meaning,mf,1600):
        d.text((960-d.textlength(ln,font=mf)/2,y),ln,font=mf,fill=(255,255,255,int(255*ease((lt-0.5)/0.6)))); y+=int(mf.size*1.35)
    return im
def text_card(title,body,label,lt,bg=((30,50,40),(15,30,25))):
    im=grad(*bg); d=ImageDraw.Draw(im)
    s=title; f=F(A,80); d.text((960-d.textlength(s,font=f)/2,180-40*(1-ease(lt/0.5))),s,font=f,fill=GOLD)
    bf=F(P,52); y=380
    for ln in wrap(d,body,bf,1500): d.text((960-d.textlength(ln,font=bf)/2,y),ln,font=bf,fill=(255,255,255,int(255*ease((lt-0.4)/0.5)))); y+=72
    lf=F(P,32); d.text((960-d.textlength(label,font=lf)/2,900),label,font=lf,fill=MINT)
    return im

def endscreen(t,lt):
    im=grad((18,30,60),(10,18,40)); d=ImageDraw.Draw(im)
    f=F(A,110); s='THANK YOU FOR WATCHING'; d.text((960-d.textlength(s,font=f)/2,110),s,font=f,fill=GOLD,stroke_width=6,stroke_fill=(10,10,20))
    # two end-screen placeholders (YouTube elements go here)
    for (x0,lab) in ((260,'WATCH NEXT'),(1100,'PREVIOUS: EP 8')):
        d.rounded_rectangle([x0,360,x0+560,675],26,outline=(255,255,255),width=5); lf=F(P,40); d.text((x0+280-d.textlength(lab,font=lf)/2,700),lab,font=lf,fill=WHITE)
    e=0.5+0.5*math.sin(lt*3)
    d.ellipse([860,800,1060,1000],fill=(200,40,45)); sf=F(P,34); s2='SUBSCRIBE'; d.text((960-d.textlength(s2,font=sf)/2,880),s2,font=sf,fill=WHITE)
    return im
