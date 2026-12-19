import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from act2 import *
import ep as EP
EDL=[(0,71.9),(500,506),(71.9,112.2),(510,515),(112.2,184.2),(185.5,195.75),(272.08,302.3),(200.45,271.5),(302.3,333.2),(350.0,376.5),(384.95,393.95),(520,524),(393.95,491.6)]
NEW=[]; _x=0
for a,b in EDL: NEW.append((_x,a,b)); _x+=b-a
TOT=_x
def old(n):
    for x,a,b in reversed(NEW):
        if n>=x: return min(a+n-x,b-1e-3),(x,a,b)
def segof(t): return next(i for i,(a,b) in enumerate(EDL) if a<=t<b)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.36*np.clip((((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2,0,1)**1.4)[...,None].astype(np.float32)
EP.OV.clear(); B=EP.badge; IL='Illustration · our fictional sailor is added to the scene'; M=' · Source: Sahih Muslim 2942'; W_='Artist’s impression · the word on his forehead: Bukhari 7131, Muslim 2933'
B(.2,11.1,'Illustration only'+M); B(11.3,33.0,'Illustration · scene: Sahih Muslim 2942 · word on the forehead: Sahih Muslim 2933'); B(33.3,37.4,'Sahih al-Bukhari 7131 · Sahih Muslim 2933'); B(37.6,40.4,'Illustration · scene: Sahih Muslim 2942 · word on the forehead: Sahih Muslim 2933')
B(48.4,55.0,'In our retelling, the sailor, his brother and the rope are fictional'); B(55.3,83.6,'Our own story: fictional sailor and knots · the hadith says a month'); B(83.8,97.6,IL+M); B(97.8,101.4,'al-Jassasa: “the one who seeks out news” · Sahih Muslim 2942'); B(101.6,112.1,IL+M); B(112.3,133.7,'Illustration, fictional sailor added · Sahih Muslim 2942 · forehead word: Muslim 2933'); B(133.9,138.6,'Our own story · fictional sailor and brother'); B(138.8,184.1,'Illustration, paraphrased, fictional sailor added · Muslim 2942 · forehead word: Muslim 2933'); B(185.6,195.6,'Illustration · scene: Sahih Muslim 2942 · word on the forehead: Sahih Muslim 2933')
B(272.2,277.2,'His words as reported, paraphrased · Muslim 2942 · forehead word: Muslim 2933'); B(277.4,302.2,'His words as the sailors reported them · paraphrased'+M); B(200.5,226.3,'Places only · Companions are never shown'+M); B(231.8,262.7,'Places only · Companions are never shown'+M); B(267.7,271.4,'Places only · Companions are never shown'+M); B(302.5,312.7,'Sahih al-Bukhari 7131 · Sahih Muslim 2933'); B(312.9,317.1,'“Written between his eyes” · Sahih Muslim 2933 · artist’s impression'); B(324.2,333.1,'Sahih al-Bukhari 6504'); B(350.2,351.5,'Muslim 2942 · forehead word: Muslim 2933'); B(351.7,358.5,'Sahih Muslim 2942'); B(358.7,362.5,'Muslim 2942 · forehead word: Muslim 2933'); B(362.7,371.2,'Sahih Muslim 2942'); B(381.1,384.9,'Sahih al-Bukhari 7131 · Sahih Muslim 2933'); B(500.2,505.9,'Our own story: fictional sailor and knots · the hadith says a month'); B(510.2,514.9,IL+M); B(520.2,523.9,'Our own story · fictional sailor and brother')
B(385.0,402.1,'Our own story · fictional sailor and brother'); B(404.7,417.0,'Sahih Muslim 809'); B(423.0,449.0,'Sahih Muslim 588'); B(478.5,482.4,'Illustration · scene: Sahih Muslim 2942 · word on the forehead: Sahih Muslim 2933')
GO,MI,WH,CR=EP.GOLD,EP.MINT,EP.WH,EP.CREAM; X=EP.txt
X(41.2,47.9,'THE DAY THE WORLD ENDS','b',104,GO,960,360,1800); X(42.2,47.9,'Episode 1  ·  The Man in Chains','s',50,MI,960,540,1600); X(43.4,47.9,'Quran Explained Simply','s',36,CR,960,640,1600)
for a,b,n in((72.2,73.2,'DAY 1'),(73.3,74.2,'DAY 10'),(77.0,78.0,'30 KNOTS')): X(a,b,n,'b',72,GO,960,110,1600)
X(159.2,161.5,'THE FOURTH QUESTION','b',84,GO,960,90,1700)
EP.card(227.5,231.4,('الْمَسِيحُ الدَّجَّال','q',96,GO),('al-Masih ad-Dajjal · “the false messiah”','s',38,WH),cy=190,w=1000)
EP.card(263.0,267.5,('هَذِهِ طَيْبَةُ','q',120,GO),('“This is Taybah” × 3','b',56,WH),cy=230,w=900)
X(282.8,286.8,'WITHIN 40 NIGHTS: EVERY TOWN BUT TWO','b',72,GO,960,110,1700); X(311.2,312.7,'EVERY PROPHET','b',92,GO,960,110,1700)
X(324.4,329.4,'“I and the Hour are like these two.”','i',58,GO,960,100,1700); X(404.9,416.9,'Surah Al-Kahf: the first 10 verses','b',68,GO,960,100,1700)
for a,n,s_ in((431.7,1,'The punishment of Hell'),(433.5,2,'The punishment of the grave'),(435.7,3,'The trial of life and death'),(437.4,4,'The trial of the false messiah')): X(a,443.0,f'{n}   {s_}','b',52,GO if n<4 else WH,960,110+(n-1)*86,1500)
X(443.2,449.0,'10 verses of Al-Kahf  +  4 refuges before salaam','b',56,GO,960,110,1700)
X(473.6,478.0,'Next week: the signs that have already happened','b',56,GO,960,100,1700)
X(483.2,491.6,'THE DAY THE WORLD ENDS','b',92,GO,960,330,1800); X(483.2,491.6,'Episode 2  ·  next Sunday','s',50,MI,960,480,1500); X(483.2,491.6,'Subscribe so you don’t miss it  ·  Sources in the description','s',36,CR,960,600,1600)
EP.txt(226.6,231.5,'Illustration · forehead word: Sahih Muslim 2933','s',28,MI,960,1032,1500)
CAP=[]
for j,(a,tx) in enumerate(EP.CAP):
    b=EP.CAP[j+1][0] if j+1<len(EP.CAP) else 999
    for e0,e1 in EDL:
        if a>=e0-.15 and a<e1-.2 and tx: CAP.append((a,min(b,e1),tx))
CAP=[(a,b,'And what did the chained man say he would do?' if 272<a<273 else tx) for a,b,tx in CAP if not 47.9<a<48.2]
SOFT={'told','toMad','pulpit','matsrow','gather','taybah','call','nodate','h_knots','h_run','kahf','sit','duabg','nextw','endc','o_mon','o_title','v_rope','pointup','inside','warnings','still','g','two','close_','why','lampsb','noguess','itgives','cinema','realday','book','rugs','alone'}
def pic(i,t):
    s,cr=surf(); e=SH2[i+1][0] if i+1<len(SH2) else 524; seg_=EDL[segof(t)] if any(a<=t<b for a,b in EDL) else (0,999); e=min(e,seg_[1]); SH2[i][1](cr,t,cl((t-SH2[i][0])/(e-SH2[i][0]))); s.flush(); return np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3].astype(np.float32)
def shotat(t): return max([k for k,s in enumerate(SH2) if s[0]<=t] or [0])
def put(f,l,al=1.):
    x0,y0,c,m=l; hh,w=c.shape[:2]; r=f[y0:y0+hh,x0:x0+w]; m=m*al; f[y0:y0+hh,x0:x0+w]=r*(1-m)+c[...,::-1]*m
def frame(n):
    t,(x,a,b)=old(n); i=shotat(t); f=pic(i,t); st=max(SH2[i][0],a); d=t-st; nm=SH2[i][1].__name__
    if n>.1:
        if st==a and x>0 and d<.7 and a not in(185.5,500,71.9,510,520,393.95):          # new part of the story: short dissolve from the old one
            p=[q for q in NEW if q[0]<x][-1]; k=io(d/.7); tp=p[2]-.02; f=f*k+pic(shotat(tp),tp)*(1-k)
        elif nm in SOFT and d<.5 and i: k=io(d/.5); f=f*k+pic(i-1,t)*(1-k)
    f=f*VIG+EP.GR[int(n*30)%8]*.7
    if 449.2<=t<468.6: f=EP.dua(f,t,None,1)
    for q0,q1,fn,k in EP.OV:
        if q0<=t<q1:
            l=fn(*k); al=min(1,(t-q0)/.3,(q1-t)/.25)
            if l: put(f,l,al)
    for q0,q1,tx in CAP:
        if q0<=t<q1: put(f,EP.L_cap(tx,tx.startswith('“')))
    if n<.3: f*=n/.3
    if TOT-n<1.2: f*=max(0,(TOT-n)/1.2)
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='sheet':      # old times
        I=[]
        for x in sys.argv[3:]:
            o=float(x); n=next(q+o-a for q,a,b in NEW if a<=o<b); g=cv2.resize(frame(n),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{x}',(6,262),0,.45,(0,255,255),1); I.append(g)
        while len(I)%4: I.append(I[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+4]) for i in range(0,len(I),4)]))
    elif sys.argv[1]=='info': print(TOT,NEW,len(CAP))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n/30).tobytes())
        p.stdin.close(); sys.exit(p.wait())
