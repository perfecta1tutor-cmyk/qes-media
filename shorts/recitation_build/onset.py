import subprocess,numpy as np
def env(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    hop=160;n=len(x)//hop;e=20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1)+1e-12))
    return np.convolve(e,np.ones(5)/5,'same')
def onset(e,t,back=2.5,fwd=0.4):
    a=max(0,int((t-back)*100)); b=int((t+fwd)*100); seg=e[a:b]
    j=int(np.argmin(seg)); mn=seg[j]
    k=j
    while k<len(seg)-1 and seg[k]<max(mn+15,-38): k+=1
    return round((a+k)/100,2), round((a+j)/100,2), round(float(mn),1)
