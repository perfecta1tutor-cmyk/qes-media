from film import *
import functools
from PIL import ImageFont
GOLD,CREAM,MINT,NAVY=(255,214,130),(250,245,232),(140,226,196),(12,18,34)
FP=HERE+'/fonts/'; FN={'b':'Poppins-Bold','s':'Poppins-SemiBold','r':'Poppins-Regular','q':'AmiriQuran','a':'Amiri-Bold'}
LORA='/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf'
@functools.lru_cache(None)
def F(n,s):
    if n=='i': f=ImageFont.truetype(LORA,s); f.set_variation_by_axes([600]); return f
    return ImageFont.truetype(FP+FN[n]+'.ttf',s)
new=lambda:Image.new('RGBA',(W,H),(0,0,0,0))
def arr(im):
    bb=im.getbbox(); a=np.array(im).astype(np.float32)
    if not bb: return None
    x0,y0,x1,y1=bb; a=a[y0:y1,x0:x1]; return x0,y0,a[...,2::-1].copy(),a[...,3:]/255
isar=lambda w:'ﷺ' in w
def runs(txt,f,s): return [(w,F('a',int(s*1.35)) if isar(w) else F(f,s)) for w in txt.split(' ')]
def wrap(txt,f,s,mw):
    sp=F(f,s).getlength(' '); ls=[[]]; x=0
    for w,fo in runs(txt,f,s):
        l=fo.getlength(w)
        if x and x+sp+l>mw: ls.append([]); x=0
        ls[-1].append((w,fo,l)); x+=(sp if x else 0)+l
    return ls,sp
def tsize(txt,f,s,mw): ls,sp=wrap(txt,f,s,mw); return max(sum(a[2] for a in l)+sp*(len(l)-1) for l in ls),len(ls)
def tdraw(d,cx,y,txt,f,s,c,mw=1500,lh=1.36,sh_=0,al=255):
    ls,sp=wrap(txt,f,s,mw)
    for i,l in enumerate(ls):
        w=sum(a[2] for a in l)+sp*(len(l)-1); x=cx-w/2; b=y+i*s*lh+s
        for tx,fo,wl in l: d.text((x,b),tx,font=fo,fill=c+(al,),anchor='ls',stroke_width=sh_,stroke_fill=(18,16,28,int(al*.85))); x+=wl+sp
    return y+len(ls)*s*lh
@functools.lru_cache(400)
def L_cap(txt,verse):
    im=new(); d=ImageDraw.Draw(im); f,s=('i',50) if verse else ('s',43); mw=1540; w,n=tsize(txt,f,s,mw)
    while n>1 and mw>500 and tsize(txt,f,s,mw-20)[1]==n: mw-=20
    w,n=tsize(txt,f,s,mw); hh=n*s*1.34+34; y=1024-hh; d.rounded_rectangle((W/2-w/2-34,y,W/2+w/2+34,y+hh),18,fill=NAVY+(222 if verse else 205,),outline=GOLD+(150,) if verse else None,width=2); tdraw(d,W/2,y+10,txt,f,s,GOLD if verse else CREAM,mw,lh=1.34); return arr(im)
KF={"\u0657":"\u08F0","\u065E":"\u08F1","\u0656":"\u08F2"}
def fixar(x):
    for a,b in KF.items(): x=x.replace(a,b)
    return x
def lines(txt,n=2):
    w=txt.split(' ')
    if len(txt)<95: return [txt]
    m=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(' '.join(w[i:]))))
    if w[m-1][-2]=='ج' or w[m-1].rstrip('ۡۖ').endswith('ج'): m-=1
    return [' '.join(w[:m]),' '.join(w[m:])]
QJ=json.load(open(HERE+'/quran.json')); S2=QJ[1]['verses']; V={i:S2[i-1]['text'] for i in range(58,67)}; assert all(S2[i-1]['id']==i for i in V)
@functools.lru_cache(40)
def L_rib(ref,ar):
    L=[fixar(l) for l in lines(ar)]; sz=69
    while max(F('q',sz).getlength(l,direction='rtl',language='ar') for l in L)>1800: sz-=1
    y0=int(14+1.16*sz); p=int(2.1*sz); hh=int(y0+p*(len(L)-1)+1.22*sz+46); im=new(); d=ImageDraw.Draw(im); d.rectangle((0,0,W,hh),fill=NAVY+(236,)); d.rectangle((0,hh,W,hh+4),fill=(240,201,106,220))
    for i,l in enumerate(L): d.text((960,y0+i*p),l,font=F('q',sz),fill=(255,226,150,255),anchor='mm',direction='rtl',language='ar')
    d.text((960,hh-25),f'Al-Baqarah {ref}  ·  Meaning, in our own words',font=F('s',30),fill=MINT+(255,),anchor='mm'); return arr(im)
@functools.lru_cache(60)
def L_pill(txt,y,c):
    im=new(); d=ImageDraw.Draw(im); f=F('s',30)
    for j,l in enumerate(txt.split('|')):
        w,_=tsize(l,'s',30,3000); yy=y+j*62; d.rounded_rectangle((960-w/2-28,yy-29,960+w/2+28,yy+29),28,fill=NAVY+(228,),outline=MINT+(120,),width=2); tdraw(d,960,yy-19.5,l,'s',30,c,3000)
    return arr(im)
@functools.lru_cache(60)
def L_big(rows):      # rows of (text, font, size, colour, y)
    im=new(); d=ImageDraw.Draw(im)
    for tx,f,s,c,y in rows:
        if f in 'qa' and not isar(tx): d.text((960,y),tx,font=F(f,s),fill=c+(255,),anchor='mm',direction='rtl',language='ar',stroke_width=5,stroke_fill=(18,16,28,200))
        else: tdraw(d,960,y-s*.68,tx,f,s,c,1700,sh_=4)
    return arr(im)
OV=[]
CAPS[:]=[c for c in CAPS if not(c[4]=='t1' and 'Surah' in c[2])]
def ov(a,b,l,fi=.35,fo=.3): OV.append((a,b,l,fi,fo))
def rib(a,b,ref,ar): ov(a,b,(L_rib,ref,ar),.5,.4)
def pill(a,b,tx,y=56,c=MINT): ov(a,b,(L_pill,tx,y,c))
def big(a,b,*rows): ov(a,b,(L_big,tuple(rows)),.45,.35)
E_=lambda k:en(k)+.35
pill(.5,6.6,'Fictional story. The verses and hadith are cited on screen.')
a=tl.ST['t1']; big(a-.0,a+2.85,('بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ','a',120,GOLD,470)); big(a+3.0,en('t1')+.55,('One Word','b',170,GOLD,430),('Episode 8  ·  Surah Al-Baqarah, verses 58–66','s',50,CREAM,610))
rib(q('b1','Enter')-.45,E_('b1'),'2:58',V[58]); rib(tl.ST['b3']-.25,E_('b3'),'2:59',V[59])
big(q('b2','In Arabic')-.1,q('b2','Rayyan')+.05,('حِطَّةٌ','a',250,GOLD,360),('hittah','s',64,CREAM,668)); pill(tl.ST['b2']+.3,q('b2','Rayyan')-.15,'Tafsir Ibn Kathir 2:58')
pill(tl.ST['b4'],q('b4','Rayyan')-.15,'Sahih al-Bukhari 3403  ·  Tafsir Ibn Kathir 2:58–59')
pill(q('c1','This was')-.2,en('c1')+.3,'Tafsir Ibn Kathir 2:57'); rib(tl.ST['c2']-.25,E_('c2'),'2:60',V[60]); pill(q('c3','“And every')-.1,E_('c3'),'Tafsir Ibn Kathir 2:60')
pill(q('d1','They had')-.2,E_('d1'),'Tafsir Ibn Kathir 2:57, 2:61')
w61=V[61].split(' '); i1_=next(i for i,w in enumerate(w61) if w.startswith('قَالَ')); i2_=next(i for i,w in enumerate(w61) if w.startswith('ذَٰلِكَ'))
rib(tl.ST['d2']-.25,en('d2')+.05,'2:61 (part 1 of 3)',' '.join(w61[:i1_])); rib(tl.ST['d3']-.1,q('d3','That was')-.35,'2:61 (part 2 of 3)',' '.join(w61[i1_:i2_])); rib(q('d3','That was')-.2,E_('d3'),'2:61 (part 3 of 3)',' '.join(w61[i2_:]))
pill(q('d2','garlic*')-.3,en('d2')+.1,'* Other early scholars say: wheat.',425,CREAM)
rib(tl.ST['e2']-.25,E_('e2'),'2:62',V[62])
pill(tl.ST['e3'],q('e3','“So Allah')-.2,'Tafsir Ibn Kathir 2:62, with Quran 3:85|Ibn Kathir explains: earlier communities were to follow the revelation of their own time.|After Muhammad ﷺ was sent, his message must be followed.')
rib(tl.ST['f2']-.25,q('f2','But after')-.35,'2:63',V[63]); rib(q('f2','But after')-.2,E_('f2'),'2:64',V[64]); pill(q('f3','If it')-.1,E_('f3'),'Al-Baqarah 2:64  ·  Tafsir Ibn Kathir 2:63–64')
pill(q('g1','“There',2)-.1,E_('g1'),'Quran 7:163'); pill(tl.ST['g2'],q('g2','Rayyan')-.2,'From Tafsir Ibn Kathir 2:65, not from the verse itself')
rib(tl.ST['g3']-.25,q('g3','So We')-.35,'2:65',V[65]); rib(q('g3','So We')-.2,E_('g3'),'2:66',V[66]); pill(q('g4','“They')-.1,q('g4','Rayyan')-.15,'From Tafsir Ibn Kathir 2:65–66')
pill(q('i1','The Prophet')-.1,q('i1','Astaghfirullah')-.85,'Sahih al-Bukhari 6307')
big(q('i1','Astaghfirullah')-.7,q('i1','Not typed')+.05,('أَسْتَغْفِرُ اللَّهَ','a',210,GOLD,400),('I ask Allah for forgiveness','s',52,CREAM,600))
big(q('j1','Next time')+.1,q('j1','Share')-.25,('Next: Episode 9','b',84,GOLD,130))
big(q('j1','Share')+.1,DUR-.2,('Quran Explained Simply','b',92,GOLD,170),('Episode 8  ·  Al-Baqarah 58–66','s',42,CREAM,270))
pill(q('g4','Rayyan')+.1,q('g4','He knew')-.15,'Rayyan’s mistake is small and everyday. It is not the same as theirs.')
# ---- frame
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.34*np.clip((((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2,0,1)**1.5)[...,None].astype(np.float32)
GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,3.6,(H,W)).astype(np.float32),(0,0),.8)[...,None] for i in range(6)]
def pic(i,t,ex=0):
    s=SH[i]; t1=SH[i+1][0] if i+1<len(SH) else DUR
    if s[1]=='logo':
        n=int((t-tl.ST['LOGO'])*30)+70; return cv2.resize(cv2.imread(f'{HERE}/logo/{min(max(n,70),214):04d}.jpg'),(W,H)).astype(np.float32)
    sf,cr=surf(); s[1](cr,t,cl((t-s[0])/(t1-s[0]))); sf.flush(); return np.ndarray((H,W,4),np.uint8,sf.get_data())[...,:3].astype(np.float32)
def paste(f,l,al):
    if l is None or al<=0: return
    x0,y0,c,m=l; hh,w=c.shape[:2]; r=f[y0:y0+hh,x0:x0+w]; m=m*al; f[y0:y0+hh,x0:x0+w]=r*(1-m)+c*m
def frame(t):
    i=max([k for k,s in enumerate(SH) if s[0]<=t] or [0]); s=SH[i]; f=pic(i,t); tr=s[2]
    if tr!='cut' and i and t-s[0]<tr[1]:
        a=io((t-s[0])/tr[1]); p=pic(i-1,t)
        if tr[0]=='in': k=1+2.2*a*a; M=np.float32([[k,0,W*tr[2]*(1-k)],[0,k,H*tr[3]*(1-k)]]); p=cv2.warpAffine(p,M,(W,H),borderMode=cv2.BORDER_REFLECT); k2=.82+.18*a; a=io((a-.25)/.75)
        f=f*a+p*(1-a)
    if s[1]!='logo': f*=VIG; f+=GR[int(t*FPS)%6]
    for a,b,l,fi,fo in OV:
        if a<=t<b: paste(f,l[0](*l[1:]),min(1,(t-a)/fi,(b-t)/fo))
    for a,b,tx,v,k in CAPS:
        if a<=t<b: paste(f,L_cap(tx.replace(' ﷺ','\u00a0ﷺ') if False else tx,v),1)
    if t<.35: f*=t/.35
    if t>DUR-.8: f*=max(0,(DUR-t)/.8)
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3:]]; c=4; I=[]
        for t in ts: g=cv2.resize(frame(t),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{t:.1f}',(6,350),0,.5,(0,255,255),2); I.append(g)
        while len(I)%c: I.append(I[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]))
    elif sys.argv[1]=='mids':      # one picture from every shot
        ts=[]
        for i,s in enumerate(SH): e=SH[i+1][0] if i+1<len(SH) else DUR; ts.append(round(lerp(s[0],e,float(sys.argv[3]) if len(sys.argv)>3 else .6),2))
        n=24
        for j in range(0,len(ts),n): os.system(f"cd {HERE} && python3 render.py sheet {sys.argv[2]}_{j//n}.jpg "+' '.join(map(str,ts[j:j+n])))
    elif sys.argv[1]=='one': cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n/FPS).tobytes())
        p.stdin.close(); p.wait()
