import numpy as np, subprocess, sys
SR=48000
def L(p,af=None): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p]+(["-af",af] if af else [])+["-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).copy()
def sp(x): # speech rms
    f=x[:len(x)//2400*2400].reshape(-1,2400); r=np.sqrt((f**2).mean(1)); return np.sqrt((r[r>.02]**2).mean())
def patch(src,new,a,b,at,out):
    x=L(src); n=L(new); nz=np.where(abs(n)>.01)[0]; n=n[max(0,nz[0]-960):nz[-1]+2400]; n*=sp(x)/sp(n)
    n=np.tanh(n/.8)*.8 if abs(n).max()>.8 else n
    bedsrc=x[int(a*SR):int(a*SR)+int(.12*SR)]; y=np.concatenate([x[:int(a*SR)], np.zeros(int((b-a)*SR),np.float32), x[int(at*SR):]]) 
    i=int(a*SR); fl=len(bedsrc); bed=np.concatenate([bedsrc,bedsrc[::-1]]); seg=np.resize(bed,int((b-a)*SR)); y[i:i+len(seg)]+=seg
    j=i+int(.1*SR); y[j:j+len(n)]+=n; assert j+len(n)<=i+len(seg), (len(n)/SR,(b-a))
    y.tofile("t.f32"); subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","t.f32","-af","loudnorm=I=-14:TP=-2:LRA=7","-ar","48000","-ac","2",out],check=True); print(out,len(y)/SR)
R="/home/claude/qes-media/shorts/"
patch(R+"taif_choose_hope.mp4","v2.bin",6.3,11.0,11.6,"sat_mix.wav")
n=L("v3.bin"); nz=np.where(abs(n)>.01)[0]; print("v3 len",(nz[-1]-nz[0])/SR)
patch(R+"guidance_17x_a_day_2d.mp4","v3.bin",7.88,10.28,9.78,"gui_mix.wav")

n=L("v4.bin"); nz=np.where(abs(n)>.01)[0]; print("v4",(nz[-1]-nz[0])/SR)
patch("sat_mix.wav","v4.bin",36.9,40.9,40.35,"sat_mix2.wav")
