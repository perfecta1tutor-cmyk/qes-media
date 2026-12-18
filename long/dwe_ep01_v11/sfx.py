# sound design under the locked narration: everything synthesised here, no samples, no music licence needed
import numpy as np,wave,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
SR=48000;DUR=491.6;N=int(SR*DUR);rng=np.random.default_rng(9)
r=subprocess.run(['ffmpeg','-v','error','-i','mix_voice.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; voice=np.frombuffer(r,np.float32)[:N].copy(); voice=np.pad(voice,(0,N-len(voice)))
bus=np.zeros((N,2),np.float32)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x); lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x); hp=lambda x,f,o=2:sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
nz=lambda n:rng.normal(0,1,n)
def lfo(n,f,lo,hi,ph=0): return lo+(hi-lo)*(.5+.5*np.sin(2*np.pi*f*np.arange(n)/SR+ph))
norm=lambda x:x/(np.sqrt((x**2).mean())+1e-9)
def env(n,a,b): e=np.ones(n);i=min(int(a*SR),n//2);j=min(int(b*SR),n//2);e[:i]=np.linspace(0,1,i)**1.5;e[n-j:]=np.linspace(1,0,j)**1.5;return e
def put(t,x,db,pan=0,fi=.4,fo=.6):
    i=int(t*SR); x=x[:N-i]; e_=env(len(x),fi,fo)*10**(db/20); x=x*(e_[:,None] if x.ndim==2 else e_)
    if x.ndim==1: x=np.stack([x*(1-max(0,pan)*.6),x*(1+min(0,pan)*.6)],1)
    bus[i:i+len(x)]+=x
st=lambda f,n:np.stack([f(n),f(n)],1)
ir=np.exp(-np.arange(int(2.6*SR))/SR*2.6)[:,None]*rng.normal(0,1,(int(2.6*SR),2)); ir=np.stack([lp(ir[:,k],3800) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
def rev(x,w=.5): x=x if x.ndim==2 else np.stack([x,x],1); y=np.stack([fftconvolve(x[:,k],ir[:,k]) for k in(0,1)],1); y[:len(x)]+=x/w*.6; return y
def sea(n,big=1): x=nz(n); a=norm(lp(x,650))*lfo(n,.16,.35,1,rng.random()*6)+norm(bp(nz(n),900,5200))*lfo(n,.16,.02,.42,rng.random()*6)**1.5; return a*.5
def rain(n): return norm(bp(nz(n),1800,9000))*.35+norm(lp(nz(n),380))*.35*lfo(n,.21,.4,1)
def wind(n):
    x=nz(n); o=np.zeros(n)
    for f,s in((260,.11),(430,.17),(720,.07)): o+=norm(bp(x,f*.85,f*1.15))*lfo(n,s,.08,1,rng.random()*6)**2
    return o*.4
def fire(n):
    b=norm(lp(nz(n),300))*.25; k=np.zeros(n)
    for _ in range(int(n/SR*9)): i=rng.integers(0,n-2500); L=rng.integers(200,1500); k[i:i+L]+=hp(nz(L),1400)*np.exp(-np.arange(L)/L*6)*rng.uniform(.2,1.5)
    return b+k*.55
def thunder(d=5.5): n=int(d*SR);t=np.arange(n)/SR; x=norm(lp(nz(n),150,3))*(np.exp(-t*.75)*(1-np.exp(-t*14)))*(1+.7*np.sin(2*np.pi*1.7*t+1)*np.exp(-t*.4)); c=norm(bp(nz(n),700,4500))*np.exp(-t*9)*.5; return (x*1.6+c)*.22
def chain(d=1.4,k=7):
    n=int(d*SR);o=np.zeros(n)
    for _ in range(k):
        i=int(rng.uniform(0,d*.65)*SR);L=min(n-i,int(.5*SR));t=np.arange(L)/SR;f0=rng.uniform(900,2300)
        for m,a,dc in((1,1,16),(1.83,.8,20),(2.71,.6,26),(3.9,.45,34),(5.3,.3,44)): o[i:i+L]+=a*np.sin(2*np.pi*f0*m*t+rng.random()*6)*np.exp(-t*dc)*rng.uniform(.4,1)
        o[i:i+L]+=hp(nz(L),3000)*np.exp(-t*160)*.8
    return norm(o)*.7
def boom(d=3.6): n=int(d*SR);t=np.arange(n)/SR; return np.sin(2*np.pi*(38*t+26*(1-np.exp(-t*7))/7*4))*np.exp(-t*1.5)*1.5+norm(lp(nz(n),220))*np.exp(-t*9)*.6
def drone(d,f=43,up=False):
    n=int(d*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for m,a in((1,1),(1.498,.45),(2.006,.35),(2.99,.14)):
        for c in(0,1): o[:,c]+=a*np.sin(2*np.pi*f*m*(1+(.0016 if c else -.0016))*t+rng.random()*6)*lfo(n,.13+m*.03,.5,1,c)
    if up: o*=(np.linspace(.15,1,n)**1.6)[:,None]
    return o*.5
def heart(d,bpm=56):
    n=int(d*SR);o=np.zeros(n);p=60/bpm
    for k in range(int(d/p)):
        for of,a in((0,1),(.27,.65)):
            i=int((k*p+of)*SR);L=min(n-i,int(.28*SR))
            if L>0: t=np.arange(L)/SR; o[i:i+L]+=a*np.sin(2*np.pi*(52*t-30*t*t))*np.exp(-t*17)
    return o*1.5
def rise(d): n=int(d*SR);u=np.linspace(0,1,n);x=nz(n);return (norm(bp(x,300,1400))*(1-u)+norm(bp(x,1500,6500))*u)*u**2.6
def low(): return boom(2.2)
sec=lambda a,b:int((b-a)*SR)
# cold open
put(0,st(rain,sec(0,5.3)),-25); put(0,st(sea,sec(0,7.6)),-19); put(.25,rev(thunder()),-15,fi=0); put(2.1,rev(thunder(4)),-18,fi=0); put(3.6,rev(thunder(4.6)),-16,fi=0)
put(7.3,st(wind,sec(7.3,11.6)),-21); put(11.1,st(fire,sec(11.1,21.2)),-24); put(11.3,rev(chain(1.8,8)),-27,fi=0); put(14.7,rev(chain(1.3,6)),-26,fi=0); put(17.5,rev(chain(1.6,8)),-25,fi=0)
put(19.0,drone(12.6,41,True),-19,fo=.25); put(22.2,low(),-21,fi=0); put(24.1,low(),-21,fi=0); put(25.4,low(),-20,fi=0); put(26.9,heart(4.6),-17,fo=.1)
put(33.2,st(wind,sec(33.2,40.5)),-25); put(39.0,rise(2.1),-25,fo=.04)
# voyage
put(48.2,st(sea,sec(48.2,55.6)),-29); put(55.2,st(sea,sec(55.2,69.6)),-27); put(69.4,st(rain,sec(69.4,74.4)),-25); put(69.4,st(sea,sec(69.4,74.6)),-20); put(70.5,rev(thunder(4)),-16,fi=0); put(71.4,rev(thunder(4)),-18,fi=0)
put(74.2,st(sea,sec(74.2,101.8)),-25); put(86.5,drone(14.5,39,True),-20); put(94.2,low(),-18,fi=0); put(93.4,st(wind,sec(93.4,102)),-24)
put(101.7,st(wind,sec(101.7,112.4)),-22); put(106.3,st(sea,sec(106.3,109.6)),-23); put(109.2,rise(3.0),-27,fo=.05)
# the cell
put(112.2,st(fire,sec(112.2,121.6)),-24); put(114.8,low(),-16,fi=0); put(117.3,rev(chain(1.8,9)),-25,fi=0); put(121.3,st(sea,sec(121.3,123.6)),-22); put(122.6,rev(thunder(3)),-21,fi=0)
put(123.3,drone(58.2,41),-23,fi=2,fo=.8)
for a,b in((123.4,127.4),(138.7,143.5),(147.6,150.4),(161.6,166.2),(177.9,181.4),(185.6,191)): put(a,st(fire,sec(a,b)),-26)
for a in(124.4,138.8,146.9,170.5,178.0,188.6): put(a,rev(chain(1.2,6)),-27,fi=0)
for a in(132.0,145.4): put(a,low(),-17,fi=0)
put(156.6,rise(2.45),-27,fo=.03); put(159.2,rev(boom(3)),-16,fi=0); put(159.9,heart(5.8,50),-17)
put(181.3,rev(boom(3.5)),-19,fi=0); put(190.7,st(wind,sec(190.7,195.7)),-24); put(195.4,st(sea,sec(195.4,205.6)),-24)
put(225.6,drone(5.6,41),-20); put(227.6,rev(boom(3)),-17,fi=0)
put(262.95,low(),-21,fi=0); put(264.4,low(),-21,fi=0); put(265.9,low(),-20,fi=0)
# his claim, the warning
put(272,drone(30,41),-22,fi=1.5,fo=1); put(272,st(fire,sec(272,280.3)),-26); put(277.6,rev(chain(1.6,8)),-25,fi=0); put(282.4,st(wind,sec(282.4,287)),-24); put(287.0,rev(boom(3)),-18,fi=0)
put(307.5,low(),-19,fi=0); put(311.4,rise(1.5),-26,fo=.03); put(312.95,rev(boom(3.6)),-15,fi=0); put(313,st(fire,sec(313,319.1)),-24); put(313.5,heart(5.4),-18)
put(329.4,st(sea,sec(329.4,333.5)),-24); put(338.4,low(),-19,fi=0); put(347,low(),-21,fi=0); put(371.1,st(sea,sec(371.1,377.3)),-25)
put(380.8,st(rain,sec(380.8,385.2)),-26); put(380.8,st(sea,sec(380.8,385.2)),-22); put(381.1,rev(thunder(4)),-16,fi=0); put(383.7,rev(thunder(3.5)),-19,fi=0)
put(385.0,st(sea,sec(385,398)),-27); put(473.0,st(wind,sec(473,479)),-25); put(478.2,drone(4.6,39,True),-18,fo=.2); put(478.4,st(fire,sec(478.4,482.8)),-25); put(479.9,rev(chain(1.4,7)),-24,fi=0); put(482.1,rev(boom(4)),-15,fi=0); put(482.8,st(sea,sec(482.8,491.6)),-25); put(482.8,st(rain,sec(482.8,491.6)),-31)
# keep the story clear: effects dip under the voice, and a short hush before the fourth question
e=np.sqrt(sosfiltfilt(butter(1,6,'low',fs=SR,output='sos'),bp(voice,200,3500)**2).clip(0)); g=1-.45*np.clip(e/.06,0,1); g=sosfiltfilt(butter(1,3,'low',fs=SR,output='sos'),g)
for a,b in((158.75,159.18),): i,j=int(a*SR),int(b*SR); g[i:j]*=.12
bus*=1.5*g[:,None]; out=voice[:,None]+bus
from scipy.io import wavfile
wavfile.write('m2raw.wav',SR,(out/max(1,np.abs(out).max())*.999).astype(np.float32)); wavfile.write('fxonly.wav',SR,bus.astype(np.float32)); print('peak',np.abs(out).max(),'fx rms dB',20*np.log10(np.sqrt((bus**2).mean())))
