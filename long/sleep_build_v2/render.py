import json,subprocess,numpy as np,os
from scipy.signal import lfilter
FPS=15;SR=44100;SETS=6;PRE=.35
B=json.load(open('/home/claude/work/bounds.json')); O=['36','kursi','baq','112','113','114']
def load(w,a,b): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',w,'-ss',str(a),'-to',str(b),'-af','pan=mono|c0=0.5*c0+0.5*c1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def amb(sec,fi,fo,seed):
    n=int(sec*SR); wn=np.random.default_rng(seed).normal(0,1,n); br=lfilter([1],[1,-.995],wn); br/=abs(br).max(); hi=lfilter([1,-1],[1,-.9],wn); hi/=abs(hi).max(); t=np.arange(n)/SR
    return ((.16*br+.02*hi)*np.minimum(1,np.minimum((t+.05)/fi,(sec-t)/fo))).astype(np.float32)
S={}
for k in O:
    p=B[k]; x=load(p['wav'],p['start'],p['end']); n=int(.03*SR); r=np.linspace(0,1,n); x[:n]*=r; x[-n:]*=r[::-1]
    x=np.concatenate([np.zeros(int(PRE*SR),np.float32),x]); fr=int(np.ceil(len(x)/SR*FPS)); x=np.concatenate([x,np.zeros(fr*SR//FPS-len(x),np.float32)])
    S[k]=dict(a=x,frames=fr,cards=[0.0]+[c-p['start']+PRE for c in p['cards'][1:]])
S['intro']=dict(a=amb(20,1.0,1.0,1),frames=300,cards=[0.0]); S['end']=dict(a=amb(10,1.0,3.0,2),frames=150,cards=[0.0])
order=['intro']+O*SETS+['end']; full=np.concatenate([S[k]['a'] for k in order])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le','full_audio.wav'],input=np.clip(full,-1,1).tobytes())
T=0;tl=[]
for k in order: tl.append((k,round(T,3))); T+=S[k]['frames']/FPS
json.dump(dict(order=order,timeline=tl,total=T,segs={k:dict(frames=v['frames'],cards=v['cards']) for k,v in S.items()}),open('timeline.json','w'),indent=1); print('total',T,T/60,'peak',abs(full).max())
