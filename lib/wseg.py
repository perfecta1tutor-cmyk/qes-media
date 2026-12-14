import subprocess, numpy as np, sys, json
from faster_whisper import WhisperModel
f=sys.argv[1]; size=sys.argv[2] if len(sys.argv)>2 else 'medium'
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.float32)
m=WhisperModel(size,compute_type='int8')
s,_=m.transcribe(a,language='en',word_timestamps=True)
out=[]
for x in s:
    print(f"{x.start:6.2f}-{x.end:6.2f} {x.text}")
    out+= [(w.start,w.end,w.word) for w in x.words]
json.dump(out,open(f+'.words.json','w'))
