from render import *
def tb(out,l1,l2):
    s,cr=surf(); ev=.25
    cr.save(); cam(cr,1.35,1180,470); lay(cr,'thbg',lambda c:(room(c,0.,ev),grade(c,ev)),blur=10); cr.restore()
    mul(cr,'D8C4C0'); add(cr,1400,420,900,'FFD890',.4)
    ray(cr,1010,560,2.5,12.,turn=.3,look=(.75,.15),smile=.5,brow=(-2,12),lid=.05,mo=0,tilt=.05)
    cr.save(); cr.translate(1560,560); cr.rotate(.07); phone(cr,0,0,.92,hand_=False,sent=9); cr.restore()
    sf=s; sf.flush(); f=np.ndarray((H,W,4),np.uint8,sf.get_data())[...,:3].astype(np.float32)
    g=np.clip((760-xx)/760,0,1)[...,None]; f=f*(1-.72*g)+np.array([34,20,12],np.float32)*.72*g
    im=new(); d=ImageDraw.Draw(im)
    for i,(tx,c,z) in enumerate(l1): d.text((60,z[1]),tx,font=F('b',z[0]),fill=c+(255,),anchor='ls',stroke_width=10,stroke_fill=(14,12,24,255))
    paste(f,arr(im),1); cv2.imwrite(out,cv2.resize(np.clip(f,0,255).astype(np.uint8),(1280,720),interpolation=cv2.INTER_AREA),[1,93])
tb('th1.jpg',[('ONE',(255,255,255),(196,330)),('WORD',(255,214,60),(196,545)),('He typed it.',(255,255,255),(88,700))],None)
