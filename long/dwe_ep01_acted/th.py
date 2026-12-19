from act2 import *
import sys; WD=float(sys.argv[1])
from PIL import ImageDraw,ImageFont
s,cr=surf(); t=30.2; cr.save(); cam(cr,1.0,960,540); cell(cr,t,1); fl=torch(cr,1010,300,1.1,t); cr.set_source_rgba(.02,.015,.03,.45); cr.paint(); giant(cr,1370,640,1.5,t,head=1,lean=.5,fl=1.5,word=WD); add(cr,1010,280,800,'FF9A3C',.45); WD and add(cr,1370,330,360,'FF6A2A',.45); cr.restore(); dark(cr,1200,480,1350,.78); embers(cr,t,1100,900,50,900); s.flush()
im=Image.fromarray(np.ndarray((H,W,4),np.uint8,s.get_data())[...,2::-1].copy()); d=ImageDraw.Draw(im); F=lambda z:ImageFont.truetype('lib/fonts/Poppins-Bold.ttf',z)
for y,tx,c in((150,'CHAINED.',(255,255,255)),(400,'WAITING.',(255,255,255)),(650,'COMING.',(255,196,70))): d.text((70,y),tx,font=F(190 if c[2]!=70 else 205),fill=c,stroke_width=10,stroke_fill=(12,8,8))
im.resize((1280,720),Image.LANCZOS).save(sys.argv[2],quality=92)
