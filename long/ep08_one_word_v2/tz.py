"""vertical teaser for Ep 8, cut from the film's own scenes and voice"""
from render import *
VW,VH=1080,1920; G=.28
SEG=[('a1',0,7.30),('a2',3.39,12.55),('a3',6.25,11.40),('b4',0,9.36),('b4',14.30,16.62),('h1',4.68,9.22)]
T=[];x=.12
for k,a,b in SEG: T.append((x,x+b-a,k,a)); x+=b-a+G
VEND=x-G; TD=round(VEND+2.6,2)
def glob(t):
    for a,b,k,s in T:
        if t<b+G/2: return tl.ST[k]+s+min(max(t-a,0),b-a)
    a,b,k,s=T[-1]; return tl.ST[k]+s+(b-a)+(t-b)
def fx(i,g):
    if i==0: return lerp(660,1335,io((g-1.3)/1.7))
    if abs(SH[i][0]-(cue('a3','Then he')-.05))<.02: return 985
    return 960
def vdraw(fn,g,u,f,sc=1.31,cy=540):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); cr=cairo.Context(s); cr.translate(VW/2,VH/2); cr.scale(sc,sc); cr.translate(-f,-cy); fn(cr,g,u); s.flush(); return np.ndarray((VH,VW,4),np.uint8,s.get_data())[...,:3].astype(np.float32)
def vpic(i,g):
    s=SH[i]; t1=SH[i+1][0] if i+1<len(SH) else DUR; return vdraw(s[1],g,cl((g-s[0])/(t1-s[0])),fx(i,g),cy=500 if tl.ST['b4']-1<s[0]<tl.ST['c1']-1 and s[1].__name__ in('drag','<lambda>') else 540)
def enddoor(cr,g,u): cr.save(); cam(cr,1.12+.10*u,960,500); hall(cr,g,.9); hallgrade(cr,.9); cr.restore()
def new(): return Image.new('RGBA',(VW,VH),(0,0,0,0))
def arrv(im):
    bb=im.getbbox(); a=np.array(im).astype(np.float32); x0,y0,x1,y1=bb; a=a[y0:y1,x0:x1]; return x0,y0,a[...,2::-1].copy(),a[...,3:]/255
@functools.lru_cache(8)
def band():
    im=new(); d=ImageDraw.Draw(im); d.rounded_rectangle((44,120,1036,360),34,fill=NAVY+(240,),outline=GOLD+(255,),width=4); d.text((540,200),'HE HAD TO SAY ONE WORD',font=F('b',62),fill=(255,255,255,255),anchor='mm'); d.text((540,290),'HE TYPED IT INSTEAD',font=F('b',62),fill=GOLD+(255,),anchor='mm'); return arrv(im)
@functools.lru_cache(300)
def vcap(words,now,Y=1330):
    f=F('b',58); fa=F('a',78); im=new(); d=ImageDraw.Draw(im); sp=f.getlength(' ')
    def wr(mw):
        ls=[[]]; x=0
        for i,w in enumerate(words):
            l=(fa if isar(w) else f).getlength(w)
            if x and x+sp+l>mw: ls.append([]); x=0
            ls[-1].append((i,w,l)); x+=(sp if x else 0)+l
        return ls
    mw=860; ls=wr(mw)
    while mw>300 and len(wr(mw-20))==len(ls): mw-=20
    ls=wr(mw)
    y=Y-(len(ls)-1)*44
    for L in ls:
        w=sum(a[2] for a in L)+sp*(len(L)-1); d.rounded_rectangle((540-w/2-30,y-44,540+w/2+30,y+46),24,fill=NAVY+(230,)); x=540-w/2
        for i,t,l in L: d.text((x,y+20),t,font=fa if isar(t) else f,fill=(GOLD if i==now else (255,255,255))+(255,),anchor='ls'); x+=l+sp
        y+=92
    return arrv(im)
@functools.lru_cache(20)
def vpill(txt,y,sz=34):
    im=new(); d=ImageDraw.Draw(im); L=txt.split('|'); f=F('s',sz); w=max(f.getlength(l) for l in L); h_=len(L)*sz*1.4+26; d.rounded_rectangle((540-w/2-30,y,540+w/2+30,y+h_),24,fill=NAVY+(236,),outline=MINT+(140,),width=2)
    for i,l in enumerate(L): d.text((540,y+13+sz*.7+i*sz*1.4),l,font=f,fill=(MINT if i==len(L)-1 and len(L)>1 else CREAM)+(255,),anchor='mm')
    return arrv(im)
@functools.lru_cache(4)
def endc():
    im=new(); d=ImageDraw.Draw(im); d.text((540,1180),'Does he say it?',font=F('b',104),fill=GOLD+(255,),anchor='mm',stroke_width=9,stroke_fill=(14,12,24,255)); d.rounded_rectangle((110,1270,970,1410),30,fill=NAVY+(240,),outline=GOLD+(230,),width=3); d.text((540,1316),'Watch the full story on our channel',font=F('s',40),fill=(255,255,255,255),anchor='mm'); d.text((540,1370),'Quran 2:58–66 Explained · Episode 8',font=F('s',34),fill=MINT+(255,),anchor='mm'); return arrv(im)
yy,xx=np.mgrid[0:VH,0:VW].astype(np.float32); VV=(1-.34*np.clip((((xx-540)/540)**2+((yy-960)/960)**2)/2,0,1)**1.5)[...,None]
GV=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,3.4,(VH,VW)).astype(np.float32),(0,0),.8)[...,None] for i in range(6)]
P0=[a for a,b,k,s in T]
def pasteV(f,l,al):
    x0,y0,c,m=l; hh,w=c.shape[:2]; r=f[y0:y0+hh,x0:x0+w]; m=m*al; f[y0:y0+hh,x0:x0+w]=r*(1-m)+c*m
def vframe(t):
    g=glob(t)
    if t>=VEND+.12: f=vdraw(enddoor,g,cl((t-VEND)/2.6),960)
    else:
        n=[i for i,(a,b,k,s) in enumerate(T) if t>=a-G/2] or [0]; ga=tl.ST[T[n[-1]][2]]+T[n[-1]][3]
        i=max([k for k,s in enumerate(SH) if s[0]<=g] or [0]); f=vpic(i,g); tr=SH[i][2]
        if tr!='cut' and i and g-SH[i][0]<tr[1] and SH[i][0]>ga+.05: a=io((g-SH[i][0])/tr[1]); f=f*a+vpic(i-1,g)*(1-a)
    f*=VV; f+=GV[int(t*30)%6]; pasteV(f,band(),1)
    if t<VEND+.1:
        for a,b,tx,v,k in CAPS:
            if a<=g<b and any(a0-.1<=t<b0+.2 and k==kk_ for a0,b0,kk_,s in T):
                W_=[(w,x,y) for w,x,y,ci in AL[k] if a+.06-.02<=x<b+.3]; C_=[w for w in tx.split(' ')]; nt=[x for w,x,y in W_][:len(C_)]
                if 'It was a joke' in tx: C_=C_[-4:]; nt=nt[-4:]
                now=max([j for j,x in enumerate(nt) if x-.04<=g] or [0]); pasteV(f,vcap(tuple(C_),now,1560 if (k=='a2' and g>cue('a2','and his phone')-.05) or (k=='a3' and g>cue('a3','who were')+.4) else 1330),1)
    q1=T[3][0]
    for a,b,tx,y in((.0,3.4,'Fictional story',386),(q1+.1,T[3][1]-.1,'They were told: go in humbly, ask for forgiveness|Quran 2:58 · Sahih al-Bukhari 3403',392)):
        if a<=t<b: pasteV(f,vpill(tx,y),min(1,(t-a)/.3,(b-t)/.3) if a>0 else min(1,(b-t)/.3))
    if t>VEND+.35: pasteV(f,endc(),min(1,(t-VEND-.35)/.3))
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        I=[cv2.resize(vframe(float(x)),(270,480),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
        while len(I)%7: I.append(I[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+7]) for i in range(0,len(I),7)]))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{VW}x{VH}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(vframe(n/30).tobytes())
        p.stdin.close(); p.wait()
