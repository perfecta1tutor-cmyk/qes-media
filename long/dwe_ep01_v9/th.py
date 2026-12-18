import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
im=cv2.imread('img/05.jpeg'); H,W=im.shape[:2]
M=np.float32([[1280/1500,0,1280-1280/1500*1890],[0,1280/1500,-40]]); M=np.float32([[.80,0,-160],[0,.80,-20]])
f=cv2.warpAffine(im,np.float32([[.80,0,40],[0,.80,-30]]),(1280,720),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
x=np.linspace(0,1,1280)[None,:,None]; f=f*1.25; f*=np.clip(.10+1.25*(x-.18)/.45,.10,1)
p=Image.fromarray(np.clip(f,0,255).astype(np.uint8)[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(p); B='lib/fonts/Poppins-Bold.ttf'
sh=Image.new('RGBA',p.size,(0,0,0,0)); s=ImageDraw.Draw(sh); T=ImageFont.truetype(B,118); K=ImageFont.truetype(B,60)
for dr,c,o in ((s,(0,0,0,255),6),(None,None,0)):
    if dr: dr.text((44+o,330+o),'COMING.',font=T,fill=c); dr.text((48+o,250+o),'HE IS CHAINED.',font=K,fill=c)
p.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); d=ImageDraw.Draw(p); d.text((48,250),'HE IS CHAINED.',font=K,fill='white'); d.text((44,330),'COMING.',font=T,fill=(242,199,104))
S=ImageFont.truetype(B,32); d.rounded_rectangle((48,560,48+S.getlength('THE DAY THE WORLD ENDS')+44,622),12,fill=(200,40,40)); d.text((70,570),'THE DAY THE WORLD ENDS',font=S,fill='white')
p.convert('RGB').save('out/dwe_ep01_thumb_coming.jpg',quality=93)
