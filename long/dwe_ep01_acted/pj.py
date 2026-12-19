import subprocess,glob,os
N=1920*1080*3; rd=lambda a: subprocess.Popen(['ffmpeg','-v','error',*a,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
P=sorted((int(os.path.basename(f)[:-4]),f) for f in glob.glob('show/pt/*.mp4')); b=rd(['-f','concat','-safe','0','-i','show/pl.txt'])
e=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 30 -i - -i show/mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest out/dwe_ep01_v12b.mp4'.split(),stdin=subprocess.PIPE); cur=None;n=k=0
while True:
    f=b.stdout.read(N)
    if len(f)<N: break
    if cur is None and P and P[0][0]==n: cur=rd(['-i',P.pop(0)[1]])
    if cur is not None:
        g=cur.stdout.read(N)
        if len(g)==N: f=g;k+=1
        else: cur=None
    e.stdin.write(f);n+=1
e.stdin.close();e.wait();print(n,k,e.returncode)
