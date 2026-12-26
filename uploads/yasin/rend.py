import json,subprocess,numpy as np
from scipy.signal import lfilter
FPS=15;SR=44100;PRE=.35
c=json.load(open('cards36.json'))
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/mnt/user-data/uploads/Chapter_36__Ya-Sin__Murattal__-_Recitation_of_the_Holy_Qur_an.mp3','-af','pan=mono|c0=0.5*c0+0.5*c1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
x=x[:int(1186.0*SR)]
def amb(sec,fi,fo,seed):
    n=int(sec*SR); wn=np.random.default_rng(seed).normal(0,1,n); br=lfilter([1],[1,-.995],wn); br/=abs(br).max(); hi=lfilter([1,-1],[1,-.9],wn); hi/=abs(hi).max(); t=np.arange(n)/SR
    return ((.10*br+.015*hi)*np.minimum(1,np.minimum((t+.05)/fi,(sec-t)/fo))).astype(np.float32)
IN=6.0; END=8.0
x=np.concatenate([np.zeros(int(PRE*SR),np.float32),x]); fr=int(np.ceil(len(x)/SR*FPS)); x=np.concatenate([x,np.zeros(fr*SR//FPS-len(x),np.float32)])
full=np.concatenate([amb(IN,1,1,1),x,amb(END,1,3,2)])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le','full_audio.wav'],input=np.clip(full,-1,1).tobytes())
# visual list
L=[('cards/intro_00.png',int(IN*FPS))]
st=[round((t+PRE)*FPS) for t in c]; st[0]=0; en=st[1:]+[fr]
for i,(a,b) in enumerate(zip(st,en)):
    p=f'cards/36_{i:02d}'; L+=[(p+'@50.png',1),(p+'.png',b-a-2),(p+'@50.png',1)]
L+=[('cards/end_00.png',int(END*FPS))]
N=sum(n for _,n in L); print('frames',N,N/FPS,'audio',len(full)/SR)
with open('list.txt','w') as f:
    for p,n in L: f.write(f"file '/home/claude/ys/{p}'\nduration {n/FPS:.6f}\n")
    f.write(f"file '/home/claude/ys/{L[-1][0]}'\n")
fc=f"[0:v][2:v]overlay=0:0[b];[1:v]fps={FPS},format=rgba[c];[b][c]overlay=0:0:eof_action=repeat,fade=t=in:st=0:d=0.6,fade=t=out:st={N/FPS-1:.3f}:d=1,format=yuv420p[v]"
subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','-1','-i','bg_sky.mp4','-f','concat','-safe','0','-i','list.txt','-loop','1','-framerate',str(FPS),'-i','static.png','-i','full_audio.wav','-filter_complex',fc,'-map','[v]','-map','3:a','-frames:v',str(N),'-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','28','-tune','stillimage','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','yasin_tmp.mp4'],check=True)
