import json,subprocess,sys,os,time
FPS=15; T=json.load(open('timeline.json')); CRF=sys.argv[2]; LIM=sys.argv[3] if len(sys.argv)>3 else None
BG={'36':'sky','kursi':'lantern','baq':'sea','112':'sky','113':'sky','114':'sky','intro':'sky','end':'sky'}; os.makedirs('seg',exist_ok=True)
def build(k):
    s=T['segs'][k]; N=s['frames']; st=[round(c*FPS) for c in s['cards']]; en=st[1:]+[N]; L=[]
    for i,(a,b) in enumerate(zip(st,en)):
        p=f'cards/{k}_{i:02d}'; n=b-a
        if k=='intro': L+=[(p+'.png',n)]; continue
        assert n>=10,(k,i,n); L+=[(p+'@50.png',1),(p+'.png',n-2),(p+'@50.png',1)]
    assert sum(n for _,n in L)==N
    with open(f'seg/{k}.txt','w') as f:
        for p,n in L: f.write(f"file '/home/claude/render/{p}'\nduration {n/FPS:.6f}\n")
        f.write(f"file '/home/claude/render/{L[-1][0]}'\n")
    D=N/FPS; fin='' if k=='intro' else 'fade=t=in:st=0:d=0.4,'
    fc=f"[0:v][2:v]overlay=0:0[b];[1:v]fps={FPS},format=rgba[c];[b][c]overlay=0:0:eof_action=repeat,{fin}fade=t=out:st={D-.4:.3f}:d=0.4,format=yuv420p[v]"
    out=f'seg/{k}.mp4'; t=time.time()
    subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','-1','-i',f'bg_{BG[k]}.mp4','-f','concat','-safe','0','-i',f'seg/{k}.txt','-loop','1','-framerate',str(FPS),'-i','static.png','-filter_complex',fc,'-map','[v]','-frames:v',LIM or str(N),'-r',str(FPS),'-c:v','libx264','-preset','slow','-crf',CRF,'-profile:v','high','-x264-params','keyint=900:min-keyint=15:bframes=16:b-adapt=2:ref=6:rc-lookahead=120:aq-mode=3:aq-strength=0.8','-pix_fmt','yuv420p','-video_track_timescale','15360',out],check=True)
    d=(int(LIM) if LIM else N)/FPS; z=os.path.getsize(out); print(k,N,f'{time.time()-t:.0f}s {z*8/d/1000:.0f} kbps {z/1e6:.2f}MB',flush=True)
for k in sys.argv[1].split(','): build(k)
