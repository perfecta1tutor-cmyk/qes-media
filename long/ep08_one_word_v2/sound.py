import numpy as np,subprocess,tl
from words import cue as q
src=open('../../dwe/sfx.py').read(); i=src.index("SR=48000"); j=src.index("# cold open"); src=src[i:j]
src=src.replace("DUR=491.6",f"DUR={tl.DUR}")
a=src.index("r=subprocess.run"); b=src.index("bus=np.zeros"); 
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.io import wavfile
SR=48000; N=int(SR*tl.DUR)
# ---- voice: one gentle chain for every take, then placed on the timeline
V=np.zeros(N,np.float32)
for k in tl.ORDER:
    if k=='LOGO': continue
    r=subprocess.run(['ffmpeg','-v','error','-i',f'../tk/{k}.wav','-af','highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=12:release=180','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(r,np.float32).copy(); e=np.sqrt((x[:len(x)//2400*2400].reshape(-1,2400)**2).mean(1)); x*=.11/np.sqrt((e[e>.02]**2).mean()); n=240; x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
    p=int(tl.ST[k]*SR); V[p:p+len(x)]+=x[:N-p]
src=src[:a]+"voice=V\n"+src[b:]; exec(src)
S=tl.ST; DUR=tl.DUR; en=tl.en
# ---- music: one warm theme that changes with the evening (soft pads and plucked notes, all made here)
mus=np.zeros((N,2),np.float32); hz=lambda m:440*2**((m-69)/12)
def pluck(t,m,db,pan=0,d=2.6):
    n=int(d*SR); p=int(t*SR); 
    if p+n>N: n=N-p
    if n<100: return
    x=np.arange(n)/SR; f=hz(m); y=sum(a*np.sin(2*np.pi*f*k*x*(1+.0004*k*k)+k)*np.exp(-x*(1.7+1.1*k)*(f/300)**.3) for k,a in((1,1),(2,.42),(3,.16),(4,.07))); y*=np.minimum(1,x/.006)*np.minimum(1,(n/SR-x)/.15)*10**(db/20); mus[p:p+n,0]+=y*(1-.5*max(0,pan)); mus[p:p+n,1]+=y*(1+.5*min(0,pan))
def pad(a,b,ms,db,bright=900):
    p=int(max(0,a-.9)*SR); n=min(int((b-a+1.8)*SR),N-p); x=np.arange(n)/SR; y=np.zeros((n,2))
    for m in ms:
        for c in(0,1):
            for dt in(-.05,.06): f=hz(m+dt*(1 if c else -1)); y[:,c]+=np.sin(2*np.pi*f*x+rng.random()*6)+.35*np.sin(4*np.pi*f*x+rng.random()*6)*np.exp(-m/90)+.12*np.sin(6*np.pi*f*x)
    y=np.stack([lp(y[:,c],bright) for c in(0,1)],1)/len(ms); e=np.minimum(1,x/1.6)*np.minimum(1,(n/SR-x)/1.6); mus[p:p+n]+=(y*np.sin(np.pi/2*np.clip(e,0,1))[:,None]*10**(db/20)).astype(np.float32)
HOME=[(50,57,62,66,69),(47,54,62,66,69),(43,50,59,62,66),(45,52,57,62,64)]; WON=[(45,52,57,61,64),(50,57,62,66,69),(43,50,59,62,69),(45,52,59,62,64)]; DARK=[(38,50,57,62,65),(34,46,58,62,65),(43,50,55,58,62),(45,52,57,61,64)]; SAD=[(47,54,62,66,69),(43,50,59,62,66),(40,52,59,62,67),(45,52,57,62,64)]
def sect(a,b,ch,padb,plb,bar=5.2,dens=3):
    t=a; i=0
    while t<b-.5:
        e=min(b,t+bar); c=ch[i%len(ch)]; pad(t,e,c[:4],padb)
        if plb is not None:
            seq=[c[2]+12,c[3]+12,c[4]+12,c[3]+12,c[1]+24,c[4]+12][i%2:]
            for k in range(dens): 
                tt=t+bar*k/dens+.02*rng.random()
                if tt<e-.3: pluck(tt,seq[k%len(seq)],plb-1.5*(k%2),pan=.5*(-1)**k)
        t+=bar; i+=1
L0=S['LOGO']-.1; L1=S['LOGO']+tl.LEN['LOGO']
sect(0,L0-.8,HOME,-33,-27); sect(L1-.3,S['b1']+1,HOME,-32,-26)
sect(S['b1']+1,q('b1','Enter')-.6,WON,-34,-30); sect(q('b1','Enter')-.6,S['b2'],WON,-35,None); sect(S['b2'],S['b3']-.4,HOME,-34,-28)
sect(S['b3']-.4,S['b4'],DARK,-32,None); sect(S['b4'],S['c1']-.2,SAD,-34,-29)
sect(S['c1']-.2,q('c1','This was'),HOME,-34,-28); sect(q('c1','This was'),S['c2'],DARK,-36,None); sect(S['c2'],S['c3']-.3,WON,-34,None); sect(S['c3']-.3,S['d2']-.5,HOME,-34,-27)
sect(S['d2']-.5,q('d3','Disgrace')-.3,WON,-36,None); sect(q('d3','Disgrace')-.3,S['d5']-.4,DARK,-32,None); sect(S['d5']-.4,S['e2']-.5,SAD,-34,-29)
sect(S['e2']-.5,S['e3'],HOME,-32,None); sect(S['e3'],S['f2']-.5,HOME,-33,-27); sect(S['f2']-.5,q('f2','If it')-.2,DARK,-32,None); sect(q('f2','If it')-.2,S['f3'],HOME,-32,None); sect(S['f3'],S['g1'],SAD,-34,-29)
sect(S['g1'],S['g2'],HOME,-35,-29); sect(S['g2'],S['g3']-.6,SAD,-34,-30); sect(S['g3']-.6,S['g4'],DARK,-32,None); sect(S['g4'],q('h1','He knocked')-.2,SAD,-33,-28)
X=q('h1','She had')-.4; sect(q('h1','He lowered'),X,[HOME[2]],-33,None); sect(X,S['i1']-.3,HOME,-26,-21,bar=2.9,dens=4); sect(S['i1']-.3,S['j1'],HOME,-31,-26); sect(S['j1'],DUR-.4,HOME,-31,-25)
w=.35; R=rev(mus); mus=(mus*.8+R[:N]*.5).astype(np.float32)
# ---- sounds
def tick(): n=int(.05*SR); x=np.arange(n)/SR; return (np.sin(2*np.pi*2100*x)*np.exp(-x*190)+hp(nz(n),3500)*np.exp(-x*420)*.5)*.5
def tap(f=1500): n=int(.06*SR); x=np.arange(n)/SR; return (np.sin(2*np.pi*f*x)*np.exp(-x*150)+bp(nz(n),1500,5000)*np.exp(-x*260))*.5
def thud(f=120,d=.35,k=14): n=int(d*SR); x=np.arange(n)/SR; return np.sin(2*np.pi*(f*x-f*.35*x*x))*np.exp(-x*k)+lp(nz(n),900)*np.exp(-x*45)*.7
def swoosh(d=.5): n=int(d*SR); u=np.linspace(0,1,n); return norm(bp(nz(n),500,1800)*(1-u)+bp(nz(n),1800,6000)*u)*np.sin(np.pi*u)**2
def ping(): n=int(.7*SR); x=np.arange(n)/SR; return (np.sin(2*np.pi*880*x)*np.exp(-x*8)+np.where(x>.09,np.sin(2*np.pi*1318*(x-.09))*np.exp(-(x-.09).clip(0)*8),0))*.5
def brook(n): x=np.zeros(n); t=np.arange(n)/SR; b=norm(bp(nz(n),500,2600))*lfo(n,1.7,.5,1)*.4+norm(bp(nz(n),2600,7500))*.25; 
def stream_(n):
    b=norm(bp(nz(n),420,2400))*lfo(n,1.3,.55,1,rng.random()*6)*.42+norm(bp(nz(n),2400,8000))*.22*lfo(n,2.1,.5,1)
    for _ in range(int(n/SR*14)):
        i=rng.integers(0,n-5000); L=int(rng.uniform(.02,.08)*SR); x=np.arange(L)/SR; f=rng.uniform(420,1300); b[i:i+L]+=.5*rng.random()*np.sin(2*np.pi*(f*x+f*3*x*x))*np.sin(np.pi*np.arange(L)/L)
    return b
def splash(): n=int(.6*SR); x=np.arange(n)/SR; return bp(nz(n),700,6000)*np.exp(-x*9)*(1-np.exp(-x*90))
def bird(): 
    n=int(.5*SR); x=np.arange(n)/SR; f=2600+rng.random()*900; o=np.zeros(n)
    for k in range(3): a=.14*k; m=(x>a)&(x<a+.1); y=x-a; o+=m*np.sin(2*np.pi*(f*y+(1400-900*k)*y*y*4))*np.sin(np.pi*np.clip(y/.1,0,1))
    return o*.4
def creak(d=1.1): n=int(d*SR); x=np.arange(n)/SR; f=170+60*np.sin(2*np.pi*.8*x); ph=2*np.pi*np.cumsum(f)/SR; return bp(np.sign(np.sin(ph))*(.5+.5*rng.random(n)),400,2400)*np.sin(np.pi*x/d)*.5
# room: a quiet clock under every present-day scene, softly kept under the past so we never leave the table
t=1.; past=[(S['b1']+1,S['b2']+4.2),(S['b3'],q('b4','Rayyan')),(q('c1','This was'),S['c3']),(S['d2'],S['d5']),(S['e2'],q('e3','“So Allah')),(S['f2'],S['f3']),(S['g2'],q('g2','Rayyan')),(S['g3'],S['g4']),(q('h1','The hall'),DUR)]
while t<q('h1','The hall'):
    if not(L0-.5<t<L1): put(t,tick(),-39 if any(a<t<b for a,b in past) else -31,fi=0,fo=.01)
    t+=1.
z=q('a2','Soz'); 
for k in range(12): put(z-.1+k*.10,tap(1400+80*(k%3)),-31,fi=0,fo=.01)
put(q('a2','Laughing')+.1,tap(1200),-28,fi=0,fo=.01); put(q('a2','Send')+.10,swoosh(),-27,fi=0,fo=.05); put(q('a2','Send')+.5,ping(),-31,fi=0,fo=.1)
put(tl.ST['a2']+.65,thud(90,.4),-25,fi=0)
put(S['b1']+.6,swoosh(1.5),-31,fi=.1)
put(S['b1']+1.,st(wind,sec(S['b1']+1,S['b2'])),-33)
for x in(1.5,4.8,9.5,13.2): put(S['b1']+x,rev(bird()),-34,fi=0)
put(q('b1','lifted'),rev(ping()),-33,fi=0)
a=S['b3']; put(a,st(wind,sec(a,en('b3')+.9)),-20,fi=2.5,fo=1.2); put(q('b3','So We')-.2,rev(thunder(5)),-21,fi=0); put(q('b3','So We'),drone(5.6,41),-25,fi=.6,fo=.8); put(q('b3','on those')+.4,rev(thunder(4)),-25,fi=0)
put(S['b4'],st(wind,sec(S['b4'],q('b4','Rayyan'))),-34); put(q('b4','down')-.1,thud(160,.25,22),-21,fi=0)
g=q('c1','His dad')+.5; n=int(1.2*SR); put(g,bp(nz(n),900,3200)*np.sin(np.pi*np.arange(n)/n),-27,fi=.05,fo=.1); put(g+1.2,rev(tap(2300)),-27,fi=0)
a=q('c1','This was')-.3; put(a,st(wind,sec(a,S['c2']+6)),-25,fi=.6,fo=1)
put(q('c2','and We')+1.0,drone(3.2,45,True),-25,fo=.1); tw=q('c2','Twelve'); put(tw-.75,rev(thud(60,1.0,5)),-18,fi=0); put(tw-.1,st(stream_,sec(tw-.1,S['c3']-.1)),-22,fi=.3,fo=.8); put(tw-.1,splash(),-19,fi=0)
a=q('c3','“And every'); put(a,st(stream_,sec(a,en('c3')+.7)),-28); 
for x in(4.5,7,9.6): put(S['c2']+x+5,rev(bird()),-35,fi=0)
a=q('d1','Dinner'); put(a-.2,rev(tap(2700)),-27,fi=0); put(a+.2,rev(tap(2100)),-30,fi=0)
a=q('d1','They had')
for x in(0,.9,1.7,2.6,3.5,4.6): put(a+x,rev(bird()),-32,fi=0,pan=.6*(-1)**int(x*2))
for w_ in('greens','cucumbers','garlic*','lentils','onions'): put(q('d2',w_)-.06,thud(190,.2,24),-25,fi=0)
put(q('d2','So ask'),st(wind,sec(0,3.6)),-33); put(S['d3']+1.2,creak(.9),-32,fi=0)
a=q('d3','Disgrace'); put(a-.2,st(wind,sec(a,q('d3','That was'))),-21,fi=.6,fo=1)
a=q('d3','That was'); put(a-.3,drone(q('d3','That was',2)-a+1,39),-24,fi=.5,fo=1)
for k in range(6): n=int(.45*SR); x=np.arange(n)/SR; put(a+.6+k*.62,lp(nz(n),1400)*np.exp(-x*11),-24,fi=.01)
a=q('d3','That was',2)
for k in range(10): put(a+.2+k*.33,thud(70,.18,24),-27,fi=0)
put(q('d5','Rayyan picked')+.8,tap(3100),-26,fi=0); put(q('d5','Rayyan picked')+.86,rev(tap(3700)),-32,fi=0)
put(S['e2']-.4,st(sea,sec(S['e2'],en('e2')+1)),-29,fi=1)
for k in range(5): put(S['e3']+.4+k*.85,rev(tap(1000+90*k)),-31,fi=0)
put(S['f2']+1.2,rev(thud(38,2.6,1.6)),-17,fi=.2); put(S['f2']+1.,drone(7.5,38),-25,fi=1,fo=1); put(S['f2']+.5,st(wind,sec(0,11)),-28,fi=1)
a=q('f2','If it'); put(a,st(rain,sec(0,en('f2')-a+.8)),-33,fi=1); a=q('f3','If it'); put(a,st(rain,sec(0,5)),-35,fi=.6)
a=q('g1','“There',2); put(a-.2,st(sea,sec(a,S['g2']+0)),-25,fi=.4)
a=q('g1','And that')
for x in(.4,.8,1.1,1.6,2.0,2.3): put(a+x,splash(),-24,fi=0,pan=.7*(-1)**int(x*10))
a=S['g2']; put(a,st(sea,sec(a,q('g2','Rayyan')-.1)),-26); put(a+.5,swoosh(1.3),-31,fi=.1)
a=q('g2','The fish'); n=sec(0,2); put(a,np.stack([lp(x,700) for x in st(stream_,n).T],1),-22)
a=S['g3']-.5; put(a,st(sea,sec(a,S['g4'])),-24,fi=.8,fo=1); put(q('g3','We said')-.1,rev(boom(3.5)),-20,fi=0); put(q('g3','We said')-.1,drone(4.5,39),-25,fi=.5,fo=1)
a=q('g4','But Allah'); put(a,np.stack([lp(x,600) for x in st(stream_,sec(0,2.8)).T],1),-24)
put(q('h1','the phone')+.5,thud(170,.2,24),-23,fi=0); put(q('h1','and got')+.2,creak(.5),-33,fi=0)
for k in range(5): put(q('h1','The hall')+.1+k*.6,rev(thud(95,.2,22)),-24-k*.8,fi=0)
for d_ in(.05,.33,.61): put(q('h1','knocked')+d_,rev(thud(210,.16,30)),-11,fi=0)
put(X-.1,creak(1.),-29,fi=0)
put(S['i1']-.3,st(wind,sec(0,8)),-36,fi=1)
for x in(1,3.6,7.): put(S['i1']+x,rev(bird()),-35,fi=0)
put(q('j1','door')+1.4,creak(1.),-31,fi=0); a=q('j1','Next time')
for x in(.3,1.9,4.,6.2): put(a+x,rev(bird()),-32,fi=0)
put(a,st(wind,sec(0,7.5)),-34)
# ---- mix
e=np.sqrt(sosfiltfilt(butter(1,6,'low',fs=SR,output='sos'),bp(V,200,3500)**2).clip(0)); g=1-.38*np.clip(e/.05,0,1); g=sosfiltfilt(butter(1,2.2,'low',fs=SR,output='sos'),g)
lg=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','38.58','-t','5.36','-i','../../dwe/ep8.mp4','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); m=int(.45*SR); lg[:m]*=np.linspace(0,1,m)[:,None]; lg[-m:]*=np.linspace(1,0,m)[:,None]
amb=(bus*1.0+mus*.95)*g[:,None]; out=V[:,None]+amb; p=int(S['LOGO']*SR); out[p:p+len(lg)]+=lg*.9
f=int(.3*SR); out[:f]*=np.linspace(0,1,f)[:,None]; f=int(1.6*SR); out[-f:]*=np.linspace(1,0,f)[:,None]
wavfile.write('raw.wav',SR,out.astype(np.float32)); wavfile.write('amb.wav',SR,amb.astype(np.float32)); rm=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
print('voice',rm(V[V!=0]),'music',rm(mus*.95),'fx',rm(bus*1.0),'peak',np.abs(out).max(),'dur',DUR)
for k in tl.ORDER:
    i,j=int(S[k]*SR),int(en(k)*SR); print(k,rm(mus[i:j]*1.9),rm(bus[i:j]*1.5),end=' | ')
import json
r=subprocess.run(['ffmpeg','-hide_banner','-i','raw.wav','-af','loudnorm=I=-15:TP=-2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):]); print('\n',j['input_i'],j['input_tp'],j['input_lra'])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f"loudnorm=I=-15:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','mix.wav'],check=True)
