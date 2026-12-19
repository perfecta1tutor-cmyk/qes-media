"""vertical story Shorts cut from the film's own scenes. usage: vt.py A|B sheet out t.. | vt.py A|B render out | vt.py A|B audio"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from act2 import *
import ep as EP
from PIL import ImageDraw,ImageFont
VW,VH=1080,1920; K=1.30
WHICH=sys.argv[1]
S_={'A':[(0,20.15),(33.95,37.45),(404.45,413.86)],'B':[(33.95,37.45),(277.42,302.0),(262.81,266.72),(480.5,482.6)]}[WHICH]
HOOK={'A':('THE MAN CHAINED','ON AN ISLAND'),'B':('THE 2 CITIES','HE CAN NEVER ENTER')}[WHICH]
END=4.0
CX={'o_storm':900,'storm':900,'o_shore':960,'o_mon':1100,'o_him':960,'o_news':980,'o_warn':900,'comeout':980,'travel':1000,'towns':960,'roads_':960,'taybah':960,'book':960,'stillw':975}
NEW=[];x=0
for a,b in S_: NEW.append((x,a,b)); x+=b-a
TOT=x; LAST=S_[-1][1]
def old(n):
    for x,a,b in reversed(NEW):
        if n>=x: return min(a+n-x,b-1e-3)
SRC={'A':{'o_him':'SAHIH · Sahih Muslim 2942'},'B':{}}
def src(t): return 'Sahih al-Bukhari 7131 · Sahih Muslim 2933' if 33<t<38 else 'Sahih Muslim 809' if t>400 and t<420 else 'His words as reported · Sahih Muslim 2942' if 270<t<303 else 'Sahih Muslim 2942 · forehead word: Muslim 2933' if (11.2<t<21.1 or t>478) else 'Sahih Muslim 2942'
def scene(t,n):
    i=max([k for k,s in enumerate(SH2) if s[0]<=t] or [0]); e=SH2[i+1][0] if i+1<len(SH2) else t+5; nm=SH2[i][1].__name__; cx=CX.get(nm,960)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,VW,VH); cr=cairo.Context(s)
    if nm=='twocities':          # one city above the other
        cr.set_source_rgb(.03,.04,.08); cr.paint()
        for k,(c,y0) in enumerate(((540,130),(1390,760))):
            cr.save(); cr.rectangle(0,y0,VW,630 if k==0 else 1300); cr.clip(); cr.translate(VW/2,y0+360); cr.scale(1.15,1.15); cr.translate(-c,-640); SH2[i][1](cr,t,cl((t-SH2[i][0])/(e-SH2[i][0]))); cr.restore()
    elif nm=='o_warn':
        cr.translate(VW/2,VH/2); cr.scale(K,K)
        if WHICH=='B': cr.translate(-970,-560); cellg(cr,t,1.12+.10*n/3.5,970,540,seg(n,.2,1.6),lean=.5,d=(900,470,1150,.86),fb=1.3)
        else: cr.translate(-900,-600); lamps(cr,t,seg(t,33.4,37.2))
    else: cr.translate(VW/2,VH/2); cr.scale(K,K); cr.translate(-cx,-560); SH2[i][1](cr,t,cl((t-SH2[i][0])/(e-SH2[i][0])))
    s.flush(); return np.ndarray((VH,VW,4),np.uint8,s.get_data())[...,:3].astype(np.float32)
F=lambda z,b='Bold':ImageFont.truetype(f'lib/fonts/Poppins-{b}.ttf',z); AM=lambda z:ImageFont.truetype('lib/fonts/Amiri-Bold.ttf',z)
import functools
@functools.lru_cache(200)
def lay_(kind,tx):
    im=Image.new('RGBA',(VW,VH),(0,0,0,0)); d=ImageDraw.Draw(im)
    if kind=='hook':
        for k,l in enumerate(tx):
            z=112
            while F(z).getlength(l)>980: z-=2
            d.text((540,290+k*118),l,font=F(z),fill=(255,255,255) if k==0 else (255,200,80),anchor='mm',stroke_width=10,stroke_fill=(10,8,12))
    elif kind=='cap':
        z=56; ws=tx.split(' '); L=[[]]
        fo=lambda w:AM(74) if 'ﷺ' in w else F(z,'SemiBold')
        for w in ws:
            if sum(fo(q).getlength(q)+16 for q in L[-1]+[w])>900: L.append([])
            L[-1].append(w)
        h_=len(L)*76+44; W_=max(sum(fo(q).getlength(q)+16 for q in l) for l in L); y=1480-h_//2; d.rounded_rectangle((540-W_/2-30,y,540+W_/2+30,y+h_),26,fill=(8,10,18,215))
        for k,l in enumerate(L):
            x=540-sum(fo(q).getlength(q)+16 for q in l)/2+8
            for q in l: d.text((x,y+72+k*76),q,font=fo(q),fill=(250,245,232),anchor='ls'); x+=fo(q).getlength(q)+16
    elif kind=='src': w=F(28,'SemiBold').getlength(tx); d.rounded_rectangle((540-w/2-24,150,540+w/2+24,200),24,fill=(8,10,18,190),outline=(126,222,190,220),width=2); d.text((540,175),tx,font=F(28,'SemiBold'),fill=(126,222,190),anchor='mm')
    elif kind=='end':
        d.rectangle((0,0,VW,VH),fill=(6,8,14,150)); d.text((540,760),'Watch the full story',font=F(84),fill=(255,200,80),anchor='mm',stroke_width=6,stroke_fill=(10,8,12)); d.text((540,880),'The Day the World Ends · Episode 1',font=F(46,'SemiBold'),fill=(255,255,255),anchor='mm'); d.text((540,960),'Quran Explained Simply',font=F(40,'SemiBold'),fill=(126,222,190),anchor='mm')
    a=np.array(im).astype(np.float32); return a[...,2::-1].copy(),a[...,3:]/255
def put(f,l,al=1.): c,m=l; return f*(1-m*al)+c*m*al
yy,xx=np.mgrid[0:VH,0:VW].astype(np.float32); VIG=(1-.38*np.clip((((xx-540)/540)**2*.5+((yy-960)/960)**2)/1.5,0,1)**1.5)[...,None]
CAP=[]
for j,(a,tx) in enumerate(EP.CAP):
    b=EP.CAP[j+1][0] if j+1<len(EP.CAP) else 999
    if tx: CAP.append((a,b,tx.replace('...','')))
def frame(n):
    if n>=TOT: t=LAST-1e-3 if WHICH=='B' else 37.0; f=scene(t+(n-TOT)*.3 if WHICH=='B' else t,n)*VIG; return np.clip(put(f,lay_('end',''),min(1,(n-TOT)/.35)),0,255).astype(np.uint8)
    t=old(n); f=scene(t,n)*VIG
    if WHICH=='B' and 262<t<267: pass
    f=put(f,lay_('hook',HOOK),1 if n<3.1 else max(0,1-(n-3.1)/.3)) if n<3.4 else f
    f=put(f,lay_('src',src(t)+('' if t>400 and t<420 else ' · illustration')))
    for a,b,tx in CAP:
        if a<=t<b: f=put(f,lay_('cap',tx))
    return np.clip(f,0,255).astype(np.uint8)
if sys.argv[2]=='sheet':
    I=[cv2.resize(frame(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[4:]]
    while len(I)%6: I.append(I[0]*0)
    cv2.imwrite(sys.argv[3],np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)])); print(TOT+END)
elif sys.argv[2]=='audio':
    from scipy.io import wavfile
    sr,A=wavfile.read('show/film_old.wav'); X=int(.10*sr); r=None
    for a,b in S_:
        p=A[int(a*sr):int(b*sr)+X].astype(np.float32).copy()
        if r is None: r=p
        else: k=np.linspace(0,1,X)[:,None]; p[:X]=p[:X]*np.sqrt(k)+r[-X:]*np.sqrt(1-k); r=np.concatenate([r[:-X],p])
    tail=A[int(41*sr):int((41+END)*sr)].astype(np.float32)*.8; k=np.linspace(0,1,X)[:,None]; tail[:X]=tail[:X]*k+r[-X:]*(1-k); r=np.concatenate([r[:-X],tail]); n=int(1.2*sr); r[-n:]*=np.linspace(1,0,n)[:,None]
    wavfile.write(f'show/t{WHICH}_raw.wav',sr,r/max(1,np.abs(r).max()))
    subprocess.run(f'ffmpeg -nostdin -v error -y -i show/t{WHICH}_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000 show/t{WHICH}.wav'.split(),check=True)
else:
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {VW}x{VH} -r 30 -i - -i show/t{WHICH}.wav -c:v libx264 -preset fast -crf 21 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
    for n in range(int((TOT+END)*30)): p.stdin.write(frame(n/30).tobytes())
    p.stdin.close(); p.wait(); print('done',TOT+END)
