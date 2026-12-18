import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
def brand(src,dst,cx,cy,width,curve,rot=0,glow=1.0,char=.93,fill=.55,even=0):
    im=cv2.imread(src).astype(np.float32); H,W=im.shape[:2]
    S=4; f=ImageFont.truetype('lib/fonts/Amiri-Bold.ttf',600); t=Image.new('L',(2600,1400),0); ImageDraw.Draw(t).text((1300,700),'كافر',font=f,fill=255,anchor='mm',direction='rtl'); t=t.crop(t.getbbox())
    h=int(width*t.height/t.width*1.06); m=np.array(t.resize((width,h),Image.LANCZOS)).astype(np.float32)/255
    M=np.zeros((H,W),np.float32); x0,y0=int(cx-width/2),int(cy-h/2); M[y0:y0+h,x0:x0+width]=m
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=(xx-cx)/(width/2); my=yy-curve*(u**2)*1.0+curve*.4
    r=np.random.default_rng(3); j=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),5); j/=j.std(); j2=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),5); j2/=j2.std(); k=width/500*2.2
    M=cv2.remap(M,xx+j*k,my+j2*k,cv2.INTER_LINEAR); R=cv2.getRotationMatrix2D((cx,cy),rot,1); M=cv2.warpAffine(M,R,(W,H))
    s=width/500; core=cv2.GaussianBlur(M,(0,0),1.6*s); edge=np.clip(cv2.GaussianBlur(M,(0,0),5*s)-core*.75,0,1); halo=cv2.GaussianBlur(M,(0,0),22*s)
    gray=im.mean(2,keepdims=True); tex=np.clip(gray/(cv2.GaussianBlur(gray,(0,0),12*s)[...,None]+6),.5,1.6)
    n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),7*s); n=np.clip(.5+n/n.std()*.32,0,1); n=n*(1-even)+.92*even
    inner=cv2.GaussianBlur(cv2.erode(M,np.ones((3,3)),iterations=max(1,int(4.5*s))),(0,0),2.2*s); rim=np.clip(core-inner*.95,0,1)
    o=im*(1-char*core[...,None])
    o+=np.array([30,105,255],np.float32)*rim[...,None]*tex*1.0*glow+np.array([60,165,255],np.float32)*(rim**2)[...,None]*.35*glow
    o+=np.array([18,80,250],np.float32)*(inner*n)[...,None]*fill*tex
    o=o*(1-.5*edge[...,None])+np.array([8,40,185],np.float32)*halo[...,None]*.34*glow
    cv2.imwrite(dst,np.clip(o,0,255).astype(np.uint8))
brand('img/05.jpeg','img/05k.png',1046,219,240,8,glow=1.2,fill=1.15,even=.85)
brand('img/13.jpeg','img/13k.png',1030,395,520,16,fill=.30)
brand('img/07.jpeg','img/07k.png',1052,345,490,14,fill=.30)
