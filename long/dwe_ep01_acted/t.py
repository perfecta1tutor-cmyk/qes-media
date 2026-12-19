import subprocess,numpy as np,sys
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for a,d in((99,6),(134,8)):
    x=np.frombuffer(subprocess.run(f'ffmpeg -nostdin -v error -ss {a} -t {d} -i out/dwe_ep01_v12.mp4 -vn -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True).stdout,np.float32); print(a,[s.text for s in m.transcribe(x,language='en')[0]],flush=True)
