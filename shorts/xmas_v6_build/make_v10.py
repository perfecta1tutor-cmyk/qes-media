import subprocess,sys
sys.path.insert(0,'.')
from cap import cap
from PIL import Image,ImageDraw,ImageFont
S='..'; V5=f'{S}/Christmas Invitation Short v5.mp4'; L=f'{S}/lines'
ALLAH=sys.argv[1] if len(sys.argv)>1 else 'A'
OUT=sys.argv[2] if len(sys.argv)>2 else f'{S}/Christmas Invitation Short v6.mp4'
def run(c): subprocess.run(c,check=True)
CA=10.125; CB=14.4167; D=CB-CA; E=47.625-D
# captions
cap(["Pa, can I go to Noah's","Christmas party?"],'c_noah.png')
cap(["Everything is halal,","don't worry!"],'c_e1.png')
cap(["Thank you."],'c_e2.png')
cap(["Next Eid,","you all come to our house!"],'c_e3.png')
cap(["Can we eat biryani","at your house?"],'c_e4.png')
# scholars card
F=ImageFont.truetype('/home/claude/qes-media/lib/fonts/Poppins-SemiBold.ttf',42)
txt=["Good friends, good food,","good neighbours.","Halal food, no religious rites,","and kindness all year round.","Scholars differ on the details:","ask your local imam."]
im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
w=max(d.textlength(t,font=F) for t in txt); pitch=56; top=1395
d.rectangle([540-w/2-30,top-22,540+w/2+30,top+pitch*len(txt)+8],fill=(14,74,91,235))
for i,t in enumerate(txt): d.text((540-d.textlength(t,font=F)/2,top+i*pitch-6),t,font=F,fill='white')
im.save('c_sch.png')
# video: part1 v5 0-47.625 with caption patch; part2 ending; part3 end card
run(['ffmpeg','-v','error','-y','-i',V5,'-i','c_noah.png','-filter_complex',
 "[0:v]split[x][y];[x]trim=0:10.125,setpts=PTS-STARTPTS[xa];[y]trim=14.4167:47.625,setpts=PTS-STARTPTS[ya];[xa][ya]concat=n=2:v=1:a=0,delogo=x=250:y=1272:w=585:h=140:enable='between(t,6.958,10.125)'[d];[d][1]overlay=enable='between(t,6.958,10.125)'[v]",
 '-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf','16','-r','24','-pix_fmt','yuv420p','p1.mp4'])
ov="[0:v]scale=1097:1920,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=1[b]"
caps=[('c_e1.png',0.0,2.55),('c_e2.png',3.06,3.95),('c_e3.png',4.46,7.1),('c_e4.png',7.5,9.65),('c_sch.png',10.4,14.67)]
inputs=[]; chain="[b]"
for i,(f,a,bb) in enumerate(caps):
    inputs+=['-i',f]; chain+=f"[{i+1}]overlay=enable='between(t,{a},{bb})'"+(f"[o{i}];[o{i}]" if i<len(caps)-1 else "[v]")
run(['ffmpeg','-v','error','-y','-i','ending2.mp4',*inputs,'-filter_complex',ov+";"+chain,'-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf','16','-r','24','-pix_fmt','yuv420p','p2.mp4'])
run(['ffmpeg','-v','error','-y','-ss','57.583','-i',V5,'-an','-c:v','libx264','-preset','veryfast','-crf','16','-r','24','-pix_fmt','yuv420p','p3.mp4'])
open('list.txt','w').write("file 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n")
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','video.mp4'])
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','video.mp4'],capture_output=True,text=True).stdout)
# voice pieces: (file, start_in_file, end_in_file, place_at)
P=[('t00',0,2.4,0.000,2.780),('t00',2.45,3.45,3.400,4.360),('u00',0,0.55,6.700,7.380),('u00',0.7,2.55,7.820,9.860),
 ('t02',0,1.27,10.248,11.888),('t02',1.27,2.52,11.888,13.728),('u01',0,2.62,14.888,18.448),('u01',2.62,4.3,18.448,21.288),
 ('t06',0,1.38,24.668,26.708),('u03',0,2.0,28.628,31.688),('u03',2.2,3.92,32.528,34.728),('t09',0,1.26,38.648,40.648),('t09',1.42,2.58,41.288,42.648),
 ('t10',0,1.32,E+0.05,E+1.62),('t10',1.36,2.04,E+2.0,E+2.48),('w00',0,0.78,E+3.06,E+3.84),('w00',0.95,1.9,E+4.46,E+5.26),('w00',1.95,3.62,E+5.70,E+7.02),('x00',0,1.84,E+7.50,E+9.56)]
ins=[];fl=[]
for i,(f,a,b,os_,oe) in enumerate(P):
    ins+=['-i',f'{L}/{f}.wav']
    tempo=max(0.96,min(1.08,(b-a)/(oe-os_)))
    print(f,a,b,os_,oe,round(tempo,2))
    fl.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,rubberband=tempo={tempo:.3f}:formant=preserved,afade=t=in:d=0.02,areverse,afade=t=in:d=0.05,areverse,adelay={int((os_+max(0,((oe-os_)-(b-a)/tempo))*0.25)*1000)}:all=1[v{i}]")
n=len(P)
bed1=f'{S}/sep/htdemucs/v5_audio/no_vocals.wav'; bed2=f'{S}/sep/htdemucs/end2_audio/no_vocals.wav'
ins+=['-i',bed1,'-i',bed2]
fl.append("".join(f"[v{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0,aformat=channel_layouts=stereo[vo]")
fl.append(f"[{n}:a]asplit[ba][bb];[ba]atrim=0:{CA},asetpts=PTS-STARTPTS,afade=t=out:st={CA-0.08}:d=0.08[b1];[bb]atrim={CB}:47.625,asetpts=PTS-STARTPTS,afade=t=in:d=0.08[b2];[b1][b2]concat=n=2:v=0:a=1,afade=t=out:st={E-0.4}:d=0.4[m1]")
fl.append(f"[{n+1}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st=13.0:d=0.66,adelay={int(E*1000)}:all=1,volume=1.0[m2]")
fl.append(f"[m1][m2]amix=inputs=2:normalize=0[bed];[bed]volume=0.6[bedv];[vo][bedv]amix=inputs=2:normalize=0,apad,atrim=0:{dur},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',";".join(fl),'-map','[out]','-ar','48000','-c:a','pcm_s16le','audio.wav'])
run(['ffmpeg','-v','error','-y','-i','video.mp4','-i','audio.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT])
print('done',dur)
