import subprocess, numpy as np, json, re, sys, difflib
from faster_whisper import WhisperModel
def norm(s):
    s=re.sub('[ً-ٰٟۖ-ۭـ࣓-ࣿ]','',s)
    s=s.replace('ٱ','ا').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    return re.sub('[^ء-ي ]','',s)
def audio(f,ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-t',str(t)] if t is not None else [])+['-i',f,'-ac','1','-ar','16000','-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
def verses(surah,a,b):
    q=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'data','quran.json')))
    s=[x for x in q if x.get('id')==surah][0]
    return {v['id']:v['text'] for v in s['verses'] if a<=v['id']<=b}
def check(f,surah,a,b,size='medium',ss=None,t=None):
    m=WhisperModel(size,compute_type='int8')
    segs,_=m.transcribe(audio(f,ss,t),language='ar',beam_size=5)
    tr=norm(' '.join(x.text for x in segs)); tw=tr.split()
    print('FILE',f,'words',len(tw))
    for vid,txt in verses(surah,a,b).items():
        vw=norm(txt).split(); hit=0; pos=0; miss=[]
        for w in vw:
            best=0;bi=None
            for j in range(pos,min(len(tw),pos+40)):
                r=difflib.SequenceMatcher(None,w,tw[j]).ratio()
                if r>best: best=r;bi=j
                if r>0.85: break
            if best>=0.6: hit+=1; pos=bi+1
            else: miss.append(w)
        print(f"  {surah}:{vid} {hit}/{len(vw)} words", 'MISSING: '+' '.join(miss) if miss else 'OK')
if __name__=='__main__':
    a=sys.argv; check(a[1],int(a[2]),int(a[3]),int(a[4]),a[5] if len(a)>5 else 'medium')
