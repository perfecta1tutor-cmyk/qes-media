import sys,subprocess,json
from PIL import Image
key=sys.argv[1]; times=[float(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
ims=[]
for t in times:
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'/home/claude/rs/out/{key}/final.mp4','-frames:v','1','/tmp/_f.png'])
    ims.append(Image.open('/tmp/_f.png').convert('RGB').resize((432,768)))
cols=min(5,len(ims)); rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(432*cols,768*rows))
for i,im in enumerate(ims): S.paste(im,(432*(i%cols),768*(i//cols)))
S.save(out)
