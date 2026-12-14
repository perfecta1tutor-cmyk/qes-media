import sys, json, subprocess, numpy as np
def load(f):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32)
from faster_whisper import WhisperModel
model_name=sys.argv[1]; out=sys.argv[2]; files=sys.argv[3:]
m=WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=2)
res={}
for f in files:
    segs,_=m.transcribe(load(f), language="ar", word_timestamps=True, beam_size=5, vad_filter=False, condition_on_previous_text=False)
    words=[]
    for s in segs:
        for w in s.words: words.append([w.word.strip(), round(w.start,2), round(w.end,2)])
    res[f]=words
    print(f, len(words), flush=True)
    json.dump(res, open(out,"w"), ensure_ascii=False)
