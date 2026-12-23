import subprocess,sys
sys.path.insert(0,'.')
from cap import cap
from PIL import Image,ImageDraw,ImageFont
S='..'; V5=f'{S}/Christmas Invitation Short v5.mp4'; L=f'{S}/lines'
ALLAH=sys.argv[1] if len(sys.argv)>1 else 'A'
OUT=sys.argv[2] if len(sys.argv)>2 else f'{S}/Christmas Invitation Short v6.mp4'
def run(c): subprocess.run(c,check=True)
E=47.625
# captions
cap(["Pa, can I go to Noah's","Christmas party?"],'c_noah.png')
cap(["Everything is halal,","don't worry!"],'c_e1.png')
cap(["Thank you."],'c_e2.png')
cap(["Next Hari Raya,","you all come to our house!"],'c_e3.png')
cap(["Can I wear","baju Melayu too?"],'c_e4.png')
# scholars card
F=ImageFont.truetype('/home/claude/qes-media/lib/fonts/Poppins-SemiBold.ttf',42)
txt=["Many scholars allow","joining a friend's meal:","halal food, no religious rites.","Some differ, so ask a trusted ustaz."]
im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
w=max(d.textlength(t,font=F) for t in txt); pitch=56; top=1395
d.rectangle([540-w/2-30,top-22,540+w/2+30,top+pitch*len(txt)+8],fill=(14,74,91,235))
for i,t in enumerate(txt): d.text((540-d.textlength(t,font=F)/2,top+i*pitch-6),t,font=F,fill='white')
im.save('c_sch.png')
# video: part1 v5 0-47.625 with caption patch; part2 ending; part3 end card
run(['ffmpeg','-v','error','-y','-i',V5,'-i','c_noah.png','-filter_complex',
 "[0:v]trim=0:47.625,setpts=PTS-STARTPTS,delogo=x=250:y=1272:w=585:h=140:enable='between(t,6.958,10.125)'[d];[d][1]overlay=enable='between(t,6.958,10.125)'[v]",
 '-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf','16','-r','24','-pix_fmt','yuv420p','p1.mp4'])
ov="[0:v]scale=1097:1920,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=1[b]"
caps=[('c_e1.png',0.1,2.6),('c_e2.png',3.04,3.9),('c_e3.png',4.66,7.7),('c_e4.png',8.02,10.15),('c_sch.png',10.4,14.67)]
inputs=[]; chain="[b]"
for i,(f,a,bb) in enumerate(caps):
    inputs+=['-i',f]; chain+=f"[{i+1}]overlay=enable='between(t,{a},{bb})'"+(f"[o{i}];[o{i}]" if i<len(caps)-1 else "[v]")
run(['ffmpeg','-v','error','-y','-i','ending.mp4',*inputs,'-filter_complex',ov+";"+chain,'-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf','16','-r','24','-pix_fmt','yuv420p','p2.mp4'])
run(['ffmpeg','-v','error','-y','-ss','57.583','-i',V5,'-an','-c:v','libx264','-preset','veryfast','-crf','16','-r','24','-pix_fmt','yuv420p','p3.mp4'])
open('list.txt','w').write("file 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n")
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','video.mp4'])
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','video.mp4'],capture_output=True,text=True).stdout)
# voice pieces: (file, start_in_file, end_in_file, place_at)
a4,a8,s4,s8={'A':('t04','t08',2.5,2.1),'B':('t14','t16',2.46,2.0),'C':('u01','u03',2.6,2.1),'D':('u05','u07',2.54,2.05)}[ALLAH]
P=[('t00',0,2.36,0.15),('t00',2.36,None,3.40),('u00',0,None,7.0),('t02',0,None,14.45),
   (a4,0,s4,19.45),(a4,s4,None,23.05),('t06',0,None,28.8),(a8,0,s8,33.0),(a8,s8,None,36.7),
   ('t09',0,1.33,43.2),('t09',1.33,None,45.65),
   ('t10',0,None,E+0.1),('t11',0,0.73,E+3.04),('t11',0.73,None,E+4.66),('t12',0,None,E+8.02)]
ins=[];fl=[]
for i,(f,a,b,at) in enumerate(P):
    ins+=['-i',f'{L}/{f}.wav']
    tr=f"atrim={a}"+(f":{b}" if b else "")
    fl.append(f"[{i}:a]{tr},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse,adelay={int(at*1000)}:all=1[v{i}]")
n=len(P)
bed1=f'{S}/sep/htdemucs/v5_audio/no_vocals.wav'; bed2=f'{S}/sep/htdemucs/end_audio/no_vocals.wav'
ins+=['-i',bed1,'-i',bed2]
fl.append("".join(f"[v{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0,aformat=channel_layouts=stereo[vo]")
fl.append(f"[{n}:a]atrim=0:{E},asetpts=PTS-STARTPTS,afade=t=out:st={E-0.4}:d=0.4,volume=1.0[m1]")
fl.append(f"[{n+1}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st=13.0:d=0.66,adelay={int(E*1000)}:all=1,volume=1.0[m2]")
fl.append(f"[m1][m2]amix=inputs=2:normalize=0[bed];[bed]volume=0.6[bedv];[vo][bedv]amix=inputs=2:normalize=0,apad,atrim=0:{dur},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',";".join(fl),'-map','[out]','-ar','48000','-c:a','pcm_s16le','audio.wav'])
run(['ffmpeg','-v','error','-y','-i','video.mp4','-i','audio.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT])
print('done',dur)
