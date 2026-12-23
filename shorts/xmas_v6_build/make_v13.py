import subprocess,sys
sys.path.insert(0,'.')
from cap import cap
from PIL import Image,ImageDraw,ImageFont
S='..'; V5=f'{S}/Christmas Invitation Short v5.mp4'; L=f'{S}/lines'; END='ending2.mp4'
OUT=sys.argv[1]
def run(c): subprocess.run(c,check=True)
ENC=['-c:v','libx264','-preset','veryfast','-crf','16','-r','24','-pix_fmt','yuv420p','-an']
cap(["Pa, can I go to Noah's","Christmas party?"],'c_noah.png')
cap(["We can be kind","to our friends."],'c_p1.png')
cap(["Let's ask about the gathering","and food first."],'c_p2.png')
cap(["Everything is halal,","don't worry!"],'c_e1.png'); cap(["Thank you."],'c_e2.png'); cap(["Next Eid,","you all come to our house!"],'c_e3.png')
F=ImageFont.truetype('/home/claude/qes-media/lib/fonts/Poppins-SemiBold.ttf',42); F2=ImageFont.truetype('/home/claude/qes-media/lib/fonts/Poppins-Regular.ttf',34)
txt=[("Good friends, good food,",F),("good neighbours.",F),("Kindness all year round.",F),("Scholars differ on festive gatherings.",F2)]
im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
w=max(d.textlength(t,font=f) for t,f in txt); top=1395; ys=[0,56,112,178]
d.rectangle([540-w/2-30,top-22,540+w/2+30,top+ys[-1]+52],fill=(14,74,91,235))
for (t,f),y in zip(txt,ys): d.text((540-d.textlength(t,font=f)/2,top+y-6),t,font=f,fill='white' if f is F else (215,235,240))
im.save('c_sch.png')
# segments: (src, start, end, patches[(png, t0, t1 local, delogo box or None)])
SEG=[(V5,0,10.125,[('c_noah.png',6.958,10.125,(250,1272,585,140))]),
     (V5,14.4167,18.6,[('c_p1.png',0,3.8,(270,1272,545,140))]),
     (V5,26.4583,28.7917,[]),
     (V5,28.7917,35.7,[('c_p2.png',32.917-28.7917,35.7-28.7917,(90,1330,900,82))]),
     (V5,40.2083,47.625,[]),
     (END,0,7.5,[('c_e1.png',0,2.55,None),('c_e2.png',3.06,3.95,None),('c_e3.png',4.46,7.1,None)]),
     (END,10.0,13.667,[('c_sch.png',0.3,4.7,None)]),
     (V5,57.583,61.221,[])]
files=[];offs=[];t=0
for i,(src,a,b,pat) in enumerate(SEG):
    offs.append(t)
    vf="[0:v]"+("scale=1097:1920,crop=1080:1920,setsar=1," if src==END else "")+"null"
    last=(i==6)
    if last: vf+=",tpad=stop_mode=clone:stop_duration=1"
    ins=['-ss',str(a),'-t',str(b-a),'-i',src]; chain=vf
    for j,(png,t0,t1,box) in enumerate(pat):
        ins+=['-i',png]
        if box: chain+=f",delogo=x={box[0]}:y={box[1]}:w={box[2]}:h={box[3]}:enable='between(t,{t0},{t1})'"
        chain+=f"[s{j}];[s{j}][{j+1}]overlay=enable='between(t,{t0},{t1})'"
    chain+="[v]"
    fn=f'seg{i}.mp4'; run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',chain,'-map','[v]',*ENC,fn]); files.append(fn)
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',fn],capture_output=True,text=True).stdout)
    t+=dur
total=t
open('list13.txt','w').write("".join(f"file '{f}'\n" for f in files))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list13.txt','-c','copy','video13.mp4'])
print('offsets',[round(o,3) for o in offs],'total',round(total,3))
def M(seg,orig): return offs[seg]+(orig-SEG[seg][1])
# voice chunks: (file,a,b,seg,orig_start,orig_end)
P=[('t00',0,2.4,0,0.00,2.78),('t00',2.45,3.45,0,3.40,4.36),('u00',0,0.55,0,6.70,7.38),('u00',0.7,2.55,0,7.82,9.86),
   ('p1',0,2.15,1,14.54,18.02),('t06',0,1.38,3,28.96,31.00),('p2',0,2.45,3,32.92,35.6),
   ('t09',0,1.26,4,42.94,44.94),('t09',1.42,2.58,4,45.58,46.94),
   ('t10',0,1.32,5,0.05,1.62),('t10',1.36,2.04,5,2.0,2.48),('w00',0,0.78,5,3.06,3.84),('w00',0.95,1.9,5,4.46,5.26),('w00',1.95,3.62,5,5.70,7.02)]
ins=[];fl=[]
for i,(f,a,b,sg,os_,oe) in enumerate(P):
    ins+=['-i',f'{L}/{f}.wav']
    tempo=max(0.96,min(1.08,(b-a)/(oe-os_)))
    at=M(sg,os_)+max(0,((oe-os_)-(b-a)/tempo))*0.25
    fl.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,rubberband=tempo={tempo:.3f}:formant=preserved,afade=t=in:d=0.02,areverse,afade=t=in:d=0.05,areverse,adelay={int(at*1000)}:all=1[v{i}]")
n=len(P)
fl.append("".join(f"[v{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0,aformat=channel_layouts=stereo[vo]")
B1=f'{S}/sep/htdemucs/v5_audio/no_vocals.wav'; B2=f'{S}/sep/htdemucs/end2_audio/no_vocals.wav'
bins=[]; bl=[]
for i,(src,a,b,pat) in enumerate(SEG[:7]):
    bf=B2 if src==END else B1
    ins+=['-i',bf]; k=n+i
    fl.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.06,areverse,afade=t=in:d=0.12,areverse,adelay={int(offs[i]*1000)}:all=1[b{i}]")
fl.append("".join(f"[b{i}]" for i in range(7))+"amix=inputs=7:normalize=0,volume=0.6[bed]")
fl.append(f"[vo][bed]amix=inputs=2:normalize=0,apad,atrim=0:{total},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',";".join(fl),'-map','[out]','-ar','48000','-c:a','pcm_s16le','audio13.wav'])
run(['ffmpeg','-v','error','-y','-i','video13.mp4','-i','audio13.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT])
print('done')
