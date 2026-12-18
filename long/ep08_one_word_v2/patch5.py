"""cut the stray frames out of the logo: 69 frames shorter, the logo part drawn again"""
from render import *
a=int((tl.ST['LOGO']-.25)*30); b=int((tl.ST['t1']+.4)*30); print(a,b,tl.ST['LOGO'],tl.ST['t1'],DUR)
rd=subprocess.Popen(['ffmpeg','-v','error','-i','sg/m4.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','sg/m5.mp4'],stdin=subprocess.PIPE)
old=out=0
while True:
    x=rd.stdout.read(W*H*3)
    if len(x)<W*H*3: break
    if old<a: wr.stdin.write(x); out+=1
    elif old==a:
        for n in range(a,b): wr.stdin.write(frame(n/30).tobytes()); out+=1
    if old>=b+69: wr.stdin.write(x); out+=1
    old+=1
wr.stdin.close(); wr.wait(); print('old',old,'new',out,'want',old-69)
