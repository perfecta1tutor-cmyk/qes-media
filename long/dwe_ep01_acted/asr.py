import subprocess,numpy as np
from faster_whisper import WhisperModel
x=np.frombuffer(subprocess.run('ffmpeg -v error -i show/mix.wav -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True).stdout,np.float32)
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=1)
for s in m.transcribe(x,language='en',beam_size=3,condition_on_previous_text=False)[0]: print(round(s.start,1),s.text)
