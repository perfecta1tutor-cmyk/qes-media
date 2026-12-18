"""copy the film, drawing the listed seconds again"""
from render import *
R=[]; 
def shot_rng(t): 
    i=max(k for k,s in enumerate(SH) if s[0]<=t); e=SH[i+1][0] if i+1<len(SH) else DUR; n=SH[i+1][2] if i+1<len(SH) else 'cut'; R.append((int(SH[i][0]*30)-1,int((e+(n[1] if n!='cut' else 0))*30)+2))
for t in (2,16,22.6,114.2,121,226,316,320.3,375,388.6,394.4,396.6,408): shot_rng(t)
print([(round(a/30,1),round(b/30,1)) for a,b in R],sum(b-a for a,b in R))
rd=subprocess.Popen(['ffmpeg','-v','error','-i','sg/m2.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','sg/m3.mp4'],stdin=subprocess.PIPE)
n=0
while True:
    b=rd.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    wr.stdin.write(frame(n/30).tobytes() if any(a<=n<e for a,e in R) else b); n+=1
wr.stdin.close(); wr.wait(); print('frames',n)
