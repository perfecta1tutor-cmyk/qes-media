# voice (with a deeper voice for the quoted speakers) + newly synthesised effects for the acted scenes, then cut into story order
import os,re,subprocess,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
src=open('sfx.py').read().replace('DUR=491.6','DUR=525.5'); exec(src[:src.index('# cold open')].replace("sec=lambda","sec=lambda"))
from scipy.io import wavfile
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)[:N].copy()
V=rd('mix_voice.wav'); V=np.pad(V,((0,N-len(V)),(0,0)))
def low_voice(a,b,k,wet):
    i,j=int(a*SR),int(b*SR); wavfile.write('show/q.wav',SR,V[i:j]); subprocess.run(['ffmpeg','-v','error','-y','-i','show/q.wav','-af',f'rubberband=pitch={k}:formant=shifted:pitchq=quality','-ar',str(SR),'show/q2.wav'],check=True)
    x=rd('show/q2.wav')[:j-i]; x=np.pad(x,((0,j-i-len(x)),(0,0))); y=np.stack([fftconvolve(x[:,c],ir[:,c])[:j-i] for c in(0,1)],1); g=np.sqrt((V[i:j]**2).mean()); x=x+y*wet; x*=g/np.sqrt((x**2).mean()); f=int(.06*SR); w=np.ones(j-i); w[:f]=np.linspace(0,1,f); w[-f:]=np.linspace(1,0,f); V[i:j]=V[i:j]*(1-w[:,None])+x*w[:,None]
low_voice(94.85,97.2,.90,.14)
for a,b in((125.5,129.95),(131.8,133.6),(138.9,143.25),(145.2,147.0),(147.7,154.05),(161.65,165.95),(170.5,172.8),(178.0,181.15)): low_voice(a,b,.80,.22)
def oar(): n=int(1.3*SR);t=np.arange(n)/SR; return norm(bp(nz(n),350,2600))*np.exp(-((t-.35)/.22)**2)*.6+norm(hp(nz(n),2500))*np.exp(-((t-.5)/.3)**2)*.15
def step(h_=1): n=int(.16*SR);t=np.arange(n)/SR; return (norm(lp(nz(n),420))*np.exp(-t*38)+norm(bp(nz(n),1200,4200))*np.exp(-t*55)*.35)*h_
def creak(d=.7): n=int(d*SR);t=np.arange(n)/SR; f=np.cumsum(90+50*np.sin(2*np.pi*1.3*t)+rng.normal(0,8,n))/SR; return bp(np.sign(np.sin(2*np.pi*f))*np.exp(-((t-d/2)/(d/3))**2),250,1800)*.8
def whoomp(): n=int(.9*SR);t=np.arange(n)/SR; return norm(lp(nz(n),700))*np.exp(-t*6)*(1-np.exp(-t*40))
def steps(a,b,gap,db,pan0=0,pan1=0):
    t=a
    while t<b: put(t,step(),db+rng.uniform(-2,1),pan0+(pan1-pan0)*(t-a)/(b-a),fi=.002,fo=.05); t+=gap*rng.uniform(.88,1.12)
# cold open
put(0,st(rain,sec(0,3.6)),-25); put(0,st(sea,sec(0,7.6)),-18); put(.25,rev(thunder()),-15,fi=0); put(2.1,rev(thunder(4)),-18,fi=0); put(4.6,rev(whoomp()),-17,fi=0)
put(7.3,st(wind,sec(7.3,11.6)),-21); put(11.1,st(fire,sec(11.1,21.2)),-24); put(11.5,rev(chain(1.8,8)),-27,fi=0); put(13.8,rev(chain(1.3,6)),-25,fi=0); put(15.9,rev(chain(1.6,8)),-24,fi=0); put(19.3,rev(chain(1.2,5)),-26,fi=0)
put(22.1,st(wind,sec(22.1,26.6)),-30); put(23.8,st(sea,sec(23.8,25.4)),-27); put(26.7,drone(6.2,41,True),-19,fo=.25); put(26.9,heart(5.4),-17,fo=.1); put(28.7,rev(boom(3)),-18,fi=0)
put(33.2,st(wind,sec(33.2,37.5)),-26)
for i in range(6): put(33.7+i*.55,rev(whoomp()),-29,.6-i*.2,fi=0)
put(37.5,st(fire,sec(37.5,40.6)),-26); put(39.0,rise(2.1),-25,fo=.04); put(40.8,rev(boom(4)),-16,fi=0); put(40.8,st(rain,sec(40.8,48.3)),-28); put(40.8,st(sea,sec(40.8,48.3)),-24)
# harbour and voyage
put(48.2,st(sea,sec(48.2,69.6)),-28); steps(55.4,61.0,.52,-25,-.6,.5); [put(a,creak(),-32,.3) for a in(50,52.4,58,63)]; put(63.8,low(),-24,fi=0); put(66.5,st(wind,sec(66.5,69.6)),-28)
put(69.3,st(rain,sec(69.3,72.4)),-25); put(69.3,st(sea,sec(69.3,74.6)),-20); put(69.9,rev(thunder(4)),-16,fi=0); put(71.2,rev(thunder(4)),-18,fi=0)
[put(a,creak(.45),-25,(-1)**i*.3) for i,a in enumerate((72.5,73.4,74.4,75.3,76.2,77.1))]; put(74.2,st(sea,sec(74.2,88.2)),-25); [put(a,oar(),-22,p) for a,p in((83.95,.2),(84.5,-.4),(85.1,.3),(85.7,-.4),(86.2,.2))]
put(86.6,st(sea,sec(86.6,101.8)),-29); put(86.7,drone(14.5,39,True),-20); put(88.5,rev(whoomp()),-20,fi=0); put(94.2,low(),-18,fi=0); put(93.4,st(wind,sec(93.4,102)),-25)
put(101.7,st(wind,sec(101.7,112.4)),-23); put(106.4,heart(2.9,96),-20); steps(109.2,112.1,.19,-24,-.5,.5); put(109.2,rise(3.0),-28,fo=.05)
# the cell
put(112.2,st(fire,sec(112.2,125.6)),-25); put(114.3,low(),-16,fi=0); put(116.4,rev(chain(1.8,11)),-21,fi=0); put(118.0,rev(chain(1.2,5)),-26,fi=0)
put(123.3,drone(58.2,41),-23,fi=2,fo=.8)
for a,b in((125.5,131.9),(138.7,143.5),(147.6,154.2),(158.8,166.1),(170.5,172.9),(177.9,184.2)): put(a,st(fire,sec(a,b)),-27)
for a in(127.5,141.5,150.4,171.8,179.6): put(a,rev(chain(1.2,6)),-27,fi=0)
put(131.8,low(),-17,fi=0); put(132.2,st(wind,sec(132.2,133.9)),-22); put(143.3,st(sea,sec(143.3,145.4)),-25); put(145.3,low(),-17,fi=0); put(145.4,st(wind,sec(145.4,147.6)),-23); put(154.1,st(sea,sec(154.1,158.8)),-31)
put(156.6,rise(2.45),-27,fo=.03); put(159.2,rev(boom(3)),-16,fi=0); put(159.9,heart(5.8,50),-17); put(166.1,st(wind,sec(166.1,170.5)),-27); put(172.9,st(wind,sec(172.9,178)),-30); put(181.3,rev(boom(3.5)),-19,fi=0)
put(185.5,st(wind,sec(185.5,189.2)),-26); put(189,st(fire,sec(189,195.8)),-26); put(191,drone(4.8,39,True),-21); put(192.5,rev(chain(1.4,7)),-25,fi=0)
put(272,drone(30.2,41),-22,fi=.6,fo=.6); put(272,st(fire,sec(272,280.1)),-26); put(275.5,rev(chain(1.2,5)),-27,fi=0); put(278.6,rev(chain(1.0,10)),-18,fi=0); put(278.7,rev(boom(2.6)),-17,fi=0)
put(280.1,st(wind,sec(280.1,287)),-23); [put(282.8+i*.62,rev(whoomp()),-25,-.7+i*.25,fi=0) for i in range(6)]; put(287.0,rev(boom(3)),-18,fi=0); put(293.4,rev(boom(3)),-17,fi=0); put(296,rev(boom(3)),-20,fi=0); put(298.9,st(wind,sec(298.9,302.3)),-28)
# Madinah
put(200.4,st(sea,sec(200.4,206.2)),-24); put(202,creak(),-31,.2); put(205.9,st(wind,sec(205.9,212.9)),-31); put(226.2,drone(5.5,41),-20); put(226.8,rev(boom(3)),-17,fi=0); put(226.5,st(fire,sec(226.5,231.6)),-27); put(231.8,st(wind,sec(231.8,240)),-32)
put(262.95,low(),-21,fi=0); put(264.4,low(),-21,fi=0); put(265.9,low(),-20,fi=0)
# the warning handed down
put(302.3,st(wind,sec(302.3,317.2)),-28); [put(302.8+i*.62,rev(whoomp()),-27,.7-i*.1,fi=0) for i in range(13)]; put(311.0,rev(boom(3.4)),-17,fi=0)
put(371.4,st(sea,sec(371.4,376.6)),-25)
put(313.3,rev(boom(3.4)),-15,fi=0); put(312.9,drone(4.3,41),-20,fi=.3,fo=.5)
# the beats after the warning
put(317.2,st(wind,sec(317.2,329.4)),-31); put(319.4,rev(whoomp()),-24,-.3,fi=0); put(320.7,rev(whoomp()),-24,.3,fi=0); put(322.8,low(),-20,fi=0); put(329.4,st(sea,sec(329.4,333.4)),-24)
put(350,drone(8.6,41),-24,fi=.4,fo=.8); put(354.5,st(sea,sec(354.5,358.8)),-25); put(358.6,st(fire,sec(358.6,362.7)),-26); put(359.5,rev(chain(1.2,5)),-26,fi=0)
put(376.8,rev(boom(3)),-17,fi=0); [put(377.2+i*.9,rev(thunder(2.2)),-25,(-1)**i*.5,fi=0) for i in range(4)]; put(380.8,rise(3.2),-27,fo=.1)
# scenes without words (the score carries on from the episode's own bed)
put(499.9,st(rain,sec(499.9,506.3)),-19); put(499.9,st(sea,sec(499.9,506.3)),-13); put(499.9,st(wind,sec(499.9,506.3)),-17); [put(a,rev(thunder(4)),-11,p_,fi=0) for a,p_ in((500.5,.4),(502.6,-.4),(504.5,.3))]; [put(a,whoomp(),-13,.2,fi=0) for a in(500.8,502.9,505.0)]; [put(a,creak(.8),-18) for a in(501.5,503.6)]; put(499.9,drone(6.4,41),-19,fo=.3)
put(509.9,st(wind,sec(509.9,515.3)),-20); put(510.7,rev(creak(2.4)),-13,fi=.05); put(511.9,rev(creak(1.3)),-17,fi=.05); put(513.0,rev(boom(3)),-14,fi=0); put(509.9,drone(5.4,39,True),-16,fo=.2); steps(512.5,515,.46,-19)
put(519.9,st(sea,sec(519.9,524.2)),-21); steps(520.2,523.2,.16,-17,.6,0); steps(520.8,523.1,.17,-19,-.6,0); put(520.6,whoomp(),-20,-.5,fi=0); put(519.9,drone(4.3,65),-22,fi=.5,fo=.6)
# home
put(384.9,st(sea,sec(384.9,402.3)),-27); [put(a,creak(),-29,-.2) for a in(385.6,388)]; steps(391.0,394.0,.155,-22,.5,-.3); put(396.75,whoomp(),-26,fi=0)
# again
put(468.6,st(fire,sec(468.6,470.4)),-27); put(468.7,rev(chain(1.3,6)),-26,fi=0); put(470.3,st(wind,sec(470.3,478.3)),-28); put(473.6,rise(3.6),-30,fo=.4); put(478.2,drone(4.6,39,True),-18,fo=.2); put(478.4,st(fire,sec(478.4,482.8)),-25); put(478.7,rev(chain(1.4,7)),-23,fi=0); put(482.1,rev(boom(4)),-15,fi=0); put(482.8,st(sea,sec(482.8,491.6)),-25); put(482.8,st(rain,sec(482.8,491.6)),-29)
e=np.sqrt(sosfiltfilt(butter(1,6,'low',fs=SR,output='sos'),bp(voice,200,3500)**2).clip(0)); g=1-.45*np.clip(e/.06,0,1); g=sosfiltfilt(butter(1,3,'low',fs=SR,output='sos'),g)
i,j=int(158.75*SR),int(159.18*SR); g[i:j]*=.12
out=V+bus*1.5*g[:,None]
wavfile.write('show/film_old.wav',SR,out.astype(np.float32))
if os.environ.get('OLDONLY'): raise SystemExit
EDL=[(0,71.9),(500,506),(71.9,112.2),(510,515),(112.2,184.2),(185.5,195.75),(272.08,302.3),(200.45,271.5),(302.3,333.2),(350.0,376.5),(384.95,393.95),(520,524),(393.95,491.6)]
X=int(.12*SR); res=np.zeros((0,2),np.float32)
for a,b in EDL:          # equal-length result: each piece fades into the next over 0.12 s taken from just after its end
    p=out[int(round(a*SR)):int(round(b*SR))+X].copy(); p=p if len(p)>=int(round((b-a)*SR))+X else np.pad(p,((0,int(round((b-a)*SR))+X-len(p)),(0,0)))
    if len(res): k=np.linspace(0,1,X)[:,None]; p[:X]=p[:X]*np.sqrt(k)+res[-X:]*np.sqrt(1-k); res=np.concatenate([res[:-X],p])
    else: res=p
res=res[:-X]; print(len(res)/SR,'peak',np.abs(res).max()); wavfile.write('show/raw.wav',SR,(res/max(1,np.abs(res).max())*.999).astype(np.float32))
subprocess.run(('ffmpeg -v error -y -i show/raw.wav -af loudnorm=I=-14.6:TP=-2:LRA=10,alimiter=limit=0.76:attack=3:release=70:level=disabled,aresample=48000,afade=t=out:st='+str(round(len(res)/SR-1.6,2))+':d=1.5 -c:a pcm_s24le show/mix.wav').split(),check=True)
