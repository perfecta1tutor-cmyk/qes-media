import numpy as np,cv2,json,math,sys,subprocess,functools,random
import motion as MO
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS,DUR=1920,1080,30,491.6
GOLD=(242,199,104);CREAM=(246,240,226);MINT=(126,222,190);RED=(232,92,76);WH=(255,255,255)
L='lib/fonts/'; PT=json.load(open('pts.json'))
@functools.lru_cache(None)
def F(n,s): return ImageFont.truetype({'b':L+'Poppins-Bold.ttf','s':L+'Poppins-SemiBold.ttf','r':L+'Poppins-Regular.ttf','q':L+'AmiriQuran.ttf','a':L+'Amiri-Bold.ttf'}[n] if n!='i' else '/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf',s)
ar=lambda s:any('\u0600'<=c<='\u06ff' or c=='ﷺ' for c in s)
def runs(txt,f,s):
    o=[]
    for w in txt.split(' '): o.append((w,F('a',int(s*1.35)) if ar(w) else F(f,s)))
    return o
def wrap(txt,f,s,maxw):
    sp=F(f,s).getlength(' '); ls=[[]];x=0
    for w,fo in runs(txt,f,s):
        l=fo.getlength(w)
        if x and x+sp+l>maxw: ls.append([]);x=0
        ls[-1].append((w,fo,l)); x+=(sp if x else 0)+l
    return ls,sp
def tdraw(d,cx,y,txt,f,s,c,maxw=1500,lh=1.36,align='c',sh=True):
    ls,sp=wrap(txt,f,s,maxw)
    for i,l in enumerate(ls):
        w=sum(a[2] for a in l)+sp*(len(l)-1); x=cx-w/2 if align=='c' else cx; b=y+i*s*lh+s
        for t,fo,wl in l:
            if sh: d.text((x+2,b+3),t,font=fo,fill=(0,0,0,170),anchor='ls')
            d.text((x,b),t,font=fo,fill=c+(255,),anchor='ls'); x+=wl+sp
    return y+len(ls)*s*lh
def tsize(txt,f,s,maxw): ls,sp=wrap(txt,f,s,maxw); return max(sum(a[2] for a in l)+sp*(len(l)-1) for l in ls),len(ls)
new=lambda:Image.new('RGBA',(W,H),(0,0,0,0))
def arr(im):
    a=np.array(im).astype(np.float32); bb=im.getbbox()
    if not bb: return None
    x0,y0,x1,y1=bb; a=a[y0:y1,x0:x1]; return x0,y0,a[...,:3],a[...,3:]/255
# ---------- overlay layer builders
@functools.lru_cache(400)
def L_cap(txt,quote):
    im=new(); d=ImageDraw.Draw(im); f,s=('i',46) if quote else ('s',41); mw=1520; w,n=tsize(txt,f,s,mw)
    while n>1 and mw>500 and tsize(txt,f,s,mw-20)[1]==n: mw-=20
    w,n=tsize(txt,f,s,mw); h=n*s*1.36+34; y=1012-h
    d.rounded_rectangle((W/2-w/2-32,y,W/2+w/2+32,y+h),16,fill=(6,7,12,196)); tdraw(d,W/2,y+10,txt,f,s,GOLD if quote else CREAM,mw,sh=False); return arr(im)
@functools.lru_cache(100)
def L_badge(txt):
    im=new(); d=ImageDraw.Draw(im); w=F('s',25).getlength(txt); d.rounded_rectangle((W-w-96,40,W-44,88),24,fill=(6,8,14,185),outline=MINT+(220,),width=2); d.text((W-70-w,73),txt,font=F('s',25),fill=MINT+(255,),anchor='ls'); return arr(im)
@functools.lru_cache(100)
def L_card(rows,cy,w,bg):
    # rows: (text,font,size,color)
    im=new(); d=ImageDraw.Draw(im); hs=[]
    for t,f,s,c in rows: hs.append(s*1.9 if f=='q' else tsize(t,f,s,w-120)[1]*s*1.36+8)
    h=sum(hs)+64; y=cy-h/2
    if bg: d.rounded_rectangle((W/2-w/2,y,W/2+w/2,y+h),26,fill=(8,10,18,212),outline=GOLD+(230,),width=3)
    y+=30
    for (t,f,s,c),k in zip(rows,hs):
        if f=='q': d.text((W/2,y+k*.66),t,font=F('q',s),fill=c+(255,),anchor='ms',direction='rtl')
        else: tdraw(d,W/2,y,t,f,s,c,w-120)
        y+=k
    return arr(im)
@functools.lru_cache(60)
def L_txt(txt,f,s,c,cx,y,maxw,align): im=new(); tdraw(ImageDraw.Draw(im),cx,y,txt,f,s,c,maxw,align=align); return arr(im)
# ---------- clip overlays: (t0,t1,builder,args)
OV=[]
def ov(a,b,fn,*k): OV.append((a,b,fn,k))
def card(a,b,*rows,cy=470,w=1180,bg=True): ov(a,b,L_card,tuple(rows),cy,w,bg)
def badge(a,b,t): ov(a,b,L_badge,t)
def txt(a,b,t,f,s,c,cx,y,maxw=900,align='c'): ov(a,b,L_txt,t,f,s,c,cx,y,maxw,align)
# ---------- pictures
@functools.lru_cache(40)
def IM(n):
    p={'b':'img/','o':'old/','r':'r3/'}; import glob
    im=cv2.imread(glob.glob(n if '/' in n else n)[0]); return im
rng=np.random.default_rng(5)
def noise(h,w,b,s):
    r=np.random.default_rng(s); o=0
    for k in range(4): o=o+cv2.resize(r.normal(0,1,(b*2**k,2*b*2**k)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.55**k
    return np.clip((o-o.mean())/o.std()*.28+.4,0,1)
FOG=cv2.GaussianBlur(noise(540,3840,3,1),(0,0),6); FOG=np.concatenate([FOG,FOG[:,::-1]],1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.42*np.clip((((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2,0,1)**1.4)
VIG=VIG*(1-.30*np.clip((yy-760)/320,0,1)); VIG3=np.repeat((VIG[...,None]),3,2).astype(np.float32)
GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,5.2,(H,W)).astype(np.float32),(0,0),.8)[...,None] for i in range(8)]
PP=[(random.Random(i).random(),random.Random(i+99).random(),random.Random(i+999).random()) for i in range(130)]
def parts(f,t,kind):
    n=90 if kind=='dust' else 70
    lay=np.zeros((H//2,W//2),np.float32)
    for i,(a,b,c) in enumerate(PP[:n]):
        if kind=='ember': x=(a+.05*math.sin(t*(.6+c)+i))%1; y=(b-t*(.03+.05*c))%1; s=1.1+1.3*c; v=.55+.45*math.sin(t*5*c+i)
        else: x=(a+t*.006*(c-.5)+.01*math.sin(t*.4+i))%1; y=(b+t*.008*(c+.2))%1; s=.9+1.6*c; v=.22+.2*math.sin(t*.8+i)
        cv2.circle(lay,(int(x*W/2*8),int(y*H/2*8)),int(s*8),v,-1,cv2.LINE_AA,3)
    lay=cv2.resize(cv2.GaussianBlur(lay,(0,0),1.3),(W,H)); col=np.array([60,140,255],np.float32) if kind=='ember' else np.array([170,215,245],np.float32)
    return f+lay[...,None]*col*(1.2 if kind=='ember' else .8)
RAIN=np.zeros((H*2,W),np.float32)
for i in range(1500): x,y,l=rng.integers(0,W),rng.integers(0,H*2-60),rng.integers(18,52); cv2.line(RAIN,(int(x),int(y)),(int(x-l*.28),int(y+l)),float(rng.uniform(.12,.5)),1,cv2.LINE_AA)
ease=lambda u:u*u*(3-2*u)
def shot(s,t):
    t0,t1,src,A,B,o=s; u=min(1,max(0,(t-t0)/(t1-t0))); u=u*.75+ease(u)*.25
    im=IM(src); h,w=im.shape[:2]; cx,cy,k=[(1-u)*a+u*b for a,b in zip(A,B)]
    k=A[2]*(B[2]/A[2])**u; cw=k*w; ch=cw*9/16; X=min(max(cx*w,cw/2),w-cw/2); Y=min(max(cy*h,ch/2),h-ch/2)
    if 'shake' in o: X+=math.sin(t*2.3)*w*.004; Y+=math.sin(t*1.7+1)*w*.004
    sc=W/cw; M=np.array([[sc,0,W/2-X*sc],[0,sc,H/2-Y*sc]],np.float32)
    f=MO.warp(im,src,M,sc,t,u,int(t0*7),o.get('amp',46)) if MO.data(src) else cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC if sc>1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    g=o.get('g',1.0); g=g if not isinstance(g,tuple) else (1-u)*g[0]+u*g[1]
    if 'sat' in o: s_=o['sat']; s_=s_ if not isinstance(s_,tuple) else (1-u)*s_[0]+u*s_[1]; gray=f.mean(2,keepdims=True); f=gray+(f-gray)*s_
    f*=g
    if 'tint' in o: f*=np.array(o['tint'],np.float32)
    if 'fog' in o:
        off=int((t*26)%3840); fg=cv2.resize(FOG[:,off:off+960],(W,H)); f=f*(1-fg[...,None]*.30*o['fog'])+np.array([120,112,104],np.float32)*fg[...,None]*.30*o['fog']*(g**.7)
    if 'rain' in o: off=int((t*2300)%H); f+=RAIN[H-off:2*H-off][...,None]*95
    for fl in o.get('flash',()):
        d=t-fl
        if 0<=d<.5: f=f*(1+1.1*math.exp(-d*9)*(1 if d<.07 or d>.12 else .3))+18*math.exp(-d*9)
    if 'flick' in o: f*=1+.05*math.sin(t*11)+.035*math.sin(t*17.3+2)
    if 'p' in o: f=parts(f,t,o['p'])
    if 'fn' in o: f=o['fn'](f,t,lambda p:((p[0])*sc+M[0,2],(p[1])*sc+M[1,2]),sc)
    return f
SH=[]
def S(t0,src,A,B=None,**o): SH.append([t0,None,src,A,B or (A[0],A[1],A[2]*.93),o])
def blend(f,im):
    a=np.array(im).astype(np.float32); al=a[...,3:]/255; return f*(1-al)+a[...,2::-1]*al
def glow(d,x,y,r,c,a):
    for i in range(12): k=r*(1-i/12); d.ellipse((x-k,y-k,x+k,y+k),fill=c+(int(a*(i+1)/5),))
def pins(items):
    def fn(f,t,P,sc):
        im=new(); d=ImageDraw.Draw(im)
        for key,t0,name,sub,arabic,c in items:
            if t<t0: continue
            a=min(1,(t-t0)/.4); x,y=P(PT[key]); pu=(t-t0)%1.8/1.8
            r=26+90*pu; d.ellipse((x-r,y-r,x+r,y+r),outline=c+(int(200*(1-pu)*a),),width=4)
            g=new(); gd=ImageDraw.Draw(g); glow(gd,x,y,60,c,60*a); im.alpha_composite(g); d=ImageDraw.Draw(im)
            d.ellipse((x-13,y-13,x+13,y+13),fill=c+(int(255*a),),outline=WH+(int(255*a),),width=3)
            lx=x+62; nw=max(F('b',46).getlength(name),F('r',27).getlength(sub)); aw=F('a',50).getlength(arabic) if arabic else 0
            d.rounded_rectangle((lx,y-52,lx+nw+aw+76+(0 if arabic else -24),y+52),14,fill=(8,10,18,int(215*a)),outline=c+(int(230*a),),width=2); d.line((x+14,y,lx,y),fill=c+(int(230*a),),width=3)
            d.text((lx+24,y+2),name,font=F('b',46),fill=WH+(int(255*a),),anchor='ls'); d.text((lx+24,y+36),sub,font=F('r',27),fill=MINT+(int(255*a),),anchor='ls')
            if arabic: d.text((lx+nw+52,y+16),arabic,font=F('a',50),fill=GOLD+(int(255*a),),anchor='ls',direction='rtl')
        d.text((54,1046),'Places as identified by historians · terrain is illustrative',font=F('r',22),fill=CREAM+(150,),anchor='ls')
        return blend(f,im)
    return fn
BAY=lambda t:('bay',t,'BAYSAN','the palm trees','بيسان',GOLD); TIB=lambda t:('tib',t,'TIBERIAS','the lake','طبرية',GOLD); ZUG=lambda t:('zug',t,'ZUGHAR','the spring','زغر',GOLD)
def route(a,b,t0,t1,la=None,lb=None,guard=False,old=None):
    def fn(f,t,P,sc):
        im=new(); d=ImageDraw.Draw(im); xa,ya=P(a); xb,yb=P(b); u=ease(min(1,max(0,(t-t0)/max(1e-6,t1-t0))))
        if t1>t0:
            n=60; pts=[(xa+(xb-xa)*i/n-math.sin(i/n*math.pi)*70,ya+(yb-ya)*i/n) for i in range(n+1)]
            for i in range(0,int(n*u),2): d.line((pts[i],pts[min(i+1,n)]),fill=GOLD+(240,),width=7)
            q=pts[int(n*u)]; glow(d,*q,34,GOLD,50); d.ellipse((q[0]-9,q[1]-9,q[0]+9,q[1]+9),fill=WH+(255,))
        for (x,y),l,s in (((xa,ya),la,0),((xb,yb),lb,1)):
            if not l: continue
            if guard:
                pu=.5+.5*math.sin(t*2.4+s); g=new(); gd=ImageDraw.Draw(g); glow(gd,x,y,150,GOLD,34+14*pu); im.alpha_composite(g); d=ImageDraw.Draw(im)
                for r,wd in ((96,7),(122,3)): d.ellipse((x-r,y-r,x+r,y+r),outline=GOLD+(int(200+55*pu),),width=wd)
            d.ellipse((x-14,y-14,x+14,y+14),fill=GOLD+(255,),outline=WH+(255,),width=3); off=150 if guard else 44
            w=F('b',48).getlength(l); d.rounded_rectangle((x+off-16,y-40,x+off+w+18,y+28),12,fill=(8,10,18,205)); d.text((x+off,y+14),l,font=F('b',48),fill=WH+(255,),anchor='ls')
        d.text((54,1046),'Schematic map · terrain is illustrative',font=F('r',22),fill=CREAM+(150,),anchor='ls'); return blend(f,im)
    return fn
def roads(f,t,P,sc):
    f=route(PT['mak'],PT['mad'],0,0,'MAKKAH','MADINAH',True)(f,t,P,sc); im=new(); d=ImageDraw.Draw(im)
    for c in (PT['mak'],PT['mad']):
        x,y=P(c)
        for k in range(7):
            a=k*2*math.pi/7+.3
            if math.cos(a)<-.35: continue
            u=((t*.32+k*.37)%1); r=560-(560-128)*u; fade=min(1,(1-u)*3)
            for j in range(9): q=128+j*50; d.line((x+math.cos(a)*q,y+math.sin(a)*q,x+math.cos(a)*(q+26),y+math.sin(a)*(q+26)),fill=(200,90,70,110),width=4)
            d.ellipse((x+math.cos(a)*r-9,y+math.sin(a)*r-9,x+math.cos(a)*r+9,y+math.sin(a)*r+9),fill=RED+(int(255*fade),))
    return blend(f,im)
def word(f,t,P,sc):
    im=new(); x,y=P((1046,205)); d=ImageDraw.Draw(im); d.text((x,y),'كافر',font=F('a',max(10,int(56*sc))),fill=(255,170,80,235),anchor='mm',direction='rtl')
    g=im.filter(ImageFilter.GaussianBlur(9*sc)); a=.72+.28*math.sin(t*2.6); f=f+np.array(g).astype(np.float32)[...,3:]/255*np.array([30,110,255],np.float32)*1.1*a
    im.putalpha(im.getchannel('A').point(lambda v:int(v*.8))); return blend(f,im)
def fingers(f,t,P,sc):
    f[:]=np.array([26,16,11],np.float32)+np.array([30,22,14],np.float32)*(1-np.clip((((xx-960)/900)**2+((yy-480)/500)**2),0,1))[...,None]
    im=new(); a=ease(min(1,max(0,(t-319.6)/.8))); b=ease(min(1,max(0,(t-321.4)/.8))); near=ease(min(1,max(0,(t-322.6)/.9)))
    for k,h,nm,al in ((-1,500,'INDEX',a),(1,560,'MIDDLE',b)):
        if al<=0: continue
        g=new(); gd=ImageDraw.Draw(g); x=960+k*(230-163*near); gd.rounded_rectangle((x-58,800-h*al,x+58,800),58,fill=GOLD+(int(235*al),)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(34))); im.alpha_composite(g)
        d=ImageDraw.Draw(im); d.text((x+k*(0 if near<.5 else 120),(770-h) if near<.5 else 560),nm,font=F('s',32),fill=CREAM+(int(255*al),),anchor='ls' if near>=.5 and k>0 else ('rs' if near>=.5 else 'ms'))
    return blend(f,im)
LOGO=cv2.imread('logo/0200.jpg')
def title(f,t,P,sc):
    f[:]=np.array([24,14,8],np.float32); u=t-41.1
    if t<44.35:
        a=min(1,max(0,u/.5))*min(1,max(0,(44.35-t)/.4)); k=1.0+.02*u; M=np.float32([[k,0,960*(1-k)],[0,k,540*(1-k)]]); lg=cv2.warpAffine(LOGO,M,(W,H)).astype(np.float32); f=lg*a+f*(1-a)
    else:
        q=t-44.35; f=shot((44.35,48.6,'img/17.jpeg',(.5,.5,.9),(.5,.5,.82),dict(g=.34,rain=1)),t); a=min(1,q/.6); im=new(); d=ImageDraw.Draw(im)
        tdraw(d,960,330,'THE DAY THE WORLD ENDS','b',104,GOLD,1800); d.line((960-330*a,520,960+330*a,520),fill=GOLD+(255,),width=4); tdraw(d,960,545,'Episode 1 · The Man in Chains','s',48,MINT,1600); tdraw(d,960,640,'“When the dunya ends, the akhirah begins.”','i',44,CREAM,1600)
        im.putalpha(im.getchannel('A').point(lambda v:int(v*a))); f=blend(f,im)
    return f
DUA=[('اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ عَذَابِ جَهَنَّمَ',"Allahumma inni a'udhu bika min 'adhabi jahannam","O Allah, I seek refuge with You from the punishment of Hell",454.2),
('وَمِنْ عَذَابِ الْقَبْرِ',"wa min 'adhabil-qabr",'and from the punishment of the grave',457.95),
('وَمِنْ فِتْنَةِ الْمَحْيَا وَالْمَمَاتِ','wa min fitnatil-mahya wal-mamat','and from the trial of life and death',459.7),
('وَمِنْ شَرِّ فِتْنَةِ الْمَسِيحِ الدَّجَّالِ','wa min sharri fitnatil-masihid-dajjal','and from the evil of the trial of the False Messiah',461.5)]
@functools.lru_cache(8)
def duapage(n,allon):
    im=new(); d=ImageDraw.Draw(im); tdraw(d,960,30,'SAY IT AFTER THE LAST TASHAHHUD, BEFORE SALAAM','s',34,MINT,1700)
    for i,(a,tr,me,_) in enumerate(DUA):
        y=104+i*214; on=allon or i==n; k=255 if on else 92
        d.rounded_rectangle((70,y,1850,y+200),20,fill=(20,24,38,225) if on else (10,12,20,170),outline=GOLD+(235 if on else 60,),width=4 if (i==n and not allon) else 2)
        s=92
        while F('q',s).getlength(a,direction='rtl')>(860 if i==0 else 1000): s-=2
        d.text((1812,y+126),a,font=F('q',s),fill=(GOLD if on else (190,170,130))+(k,),anchor='rs',direction='rtl')
        lim=1760-F('q',s).getlength(a,direction='rtl')-90; 
        yy_=tdraw(d,106,y+(12 if i==0 else 22),tr,'i',33 if i==0 else 37,tuple(MINT),lim,align='l',sh=False,lh=1.2); tdraw(d,106,yy_+8,me,'s',30 if i==0 else 33,WH,lim,align='l',sh=False,lh=1.22)
        if not on:
            ov_=new(); ImageDraw.Draw(ov_).rounded_rectangle((72,y+2,1848,y+198),20,fill=(8,10,18,120)); im.alpha_composite(ov_); d=ImageDraw.Draw(im)
    tdraw(d,960,974,'Sahih Muslim 588 · meaning, in our own words','r',29,CREAM,1700)
    return im
def dua(f,t,P,sc):
    n=-1
    for i,r in enumerate(DUA):
        if t>=r[3]: n=i
    allon=t>=464.5 or t<454.2; im=duapage(n if not allon else -1,allon)
    a=min(1,(t-449.3)/.5); 
    if a<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*max(0,a))))
    return blend(f,im)
def timeline(f,t,P,sc):
    im=new(); d=ImageDraw.Draw(im); u=min(1,(t-181.3)/2.6); tdraw(d,960,330,'THE DAY THE WORLD ENDS','b',60,GOLD,1600); x0,x1=300,1620; d.line((x0,540,x0+(x1-x0)*u,540),fill=GOLD+(255,),width=5)
    for i,n in enumerate(('NOW','THE SIGNS','THE END','THE DAY')):
        x=x0+(x1-x0)*i/3
        if x0+(x1-x0)*u>=x-2: d.ellipse((x-15,525,x+15,555),fill=GOLD+(255,)); d.text((x,615),n,font=F('b',36),fill=WH+(255,),anchor='ms')
    return blend(f,im)
I='img/';O='old/';R='r3/'
DR='Our retelling · fictional sailor'; M42='SAHIH · Sahih Muslim 2942'; PA='Dialogue paraphrased · Sahih Muslim 2942'; RP='Reported words, paraphrased · Sahih Muslim 2942'
ISL=I+'beach.png'; BK=I+'back.png'; MON=I+'15.jpeg'; STO=I+'17.jpeg'; EY=I+'13k.png'; EY2=I+'07k.png'; FR=I+'05k.png'; LV=I+'lev.png'; HJ=I+'hij.png'
exec(open('edit.py').read())
for i,s in enumerate(SH): s[1]=SH[i+1][0] if i+1<len(SH) else DUR
def frame(t):
    i=max(k for k,s in enumerate(SH) if s[0]<=t); s=SH[i]; s2=(s[0]-.4,s[1]+.4,*s[2:]); f=shot(s2,t)
    x=s[5].get('x',.35)
    if i and t-s[0]<x:
        p=SH[i-1]; a=ease((t-s[0])/x); f=f*a+shot((p[0]-.4,p[1]+.4,*p[2:]),t)*(1-a)
    f*=VIG3; f+=GR[int(t*FPS)%8]
    for a,b,fn,k in OV:
        if a<=t<b:
            l=fn(*k)
            if fn is L_badge and s[2] in (EY,EY2): l=(44,)+l[1:]
            al=min(1,(t-a)/.3,(b-t)/.25); 
            if l: x0,y0,c,m=l; h,w=c.shape[:2]; r=f[y0:y0+h,x0:x0+w]; m=m*al; f[y0:y0+h,x0:x0+w]=r*(1-m)+c[...,::-1]*m
    for j,(a,tx) in enumerate(CAP):
        b=CAP[j+1][0] if j+1<len(CAP) else DUR
        if a<=t<b and tx:
            l=L_cap(tx,tx.startswith('“') and not tx.startswith('““')); x0,y0,c,m=l; h,w=c.shape[:2]; r=f[y0:y0+h,x0:x0+w]; f[y0:y0+h,x0:x0+w]=r*(1-m)+c[...,::-1]*m
    for a,b in FADE:
        if a<=t<b: f*=1-(t-a)/(b-a)
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3:]]; ims=[]
        for t in ts: g=cv2.resize(frame(t),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{t:.1f}',(6,18),0,.55,(0,255,255),2); ims.append(g)
        c=4
        while len(ims)%c: ims.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)]))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n/FPS).tobytes())
        p.stdin.close(); p.wait()
