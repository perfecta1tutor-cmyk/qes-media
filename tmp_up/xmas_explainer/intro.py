import subprocess, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
O='.'; W,H=1080,1920; FPS=30; NF=round(9.404*FPS)
base=Image.open('dates_tall.png').convert('RGB')
bw,bh=base.size; sc=max(W/bw,H/bh)*1.12
base=base.resize((int(bw*sc),int(bh*sc)),Image.LANCZOS)
base=ImageEnhance.Brightness(base).enhance(0.8).filter(ImageFilter.GaussianBlur(3)).convert('RGBA')
# top darkening gradient for text legibility
grad=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(grad)
for y in range(0,900): g.line([0,y,W,y],fill=(10,8,20,int(190*(1-y/900))))
random.seed(11)
cols=[(255,200,90),(255,140,70),(255,235,170),(230,70,60),(130,210,140)]
B=[dict(x=random.uniform(0,W),y=random.uniform(0,H),r=random.uniform(18,70),c=random.choice(cols),sp=random.uniform(15,45),ph=random.uniform(0,6.28)) for _ in range(55)]
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','intro.mp4'],stdin=subprocess.PIPE)
for n in range(NF):
    t=n/FPS; z=1+0.012*t
    cw,ch=int(W/z*1.0),int(H/z*1.0)
    x0=(base.width-cw)//2; y0=(base.height-ch)//2+int(20*t)
    fr=base.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.BILINEAR)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for b in B:
        y=(b['y']-b['sp']*t)%(H+200)-100; a=int(110+90*math.sin(t*2.5+b['ph']))
        r=b['r']; d.ellipse([b['x']-r,y-r,b['x']+r,y+r],fill=b['c']+(max(0,a),))
    L=L.filter(ImageFilter.GaussianBlur(14))
    fr.alpha_composite(grad); fr.alpha_composite(L)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
