import math, random, subprocess, sys, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
import os
F=os.environ.get('QES_FONTS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/')
GOLD=(240,198,104); CREAM=(245,240,230); MINT=(120,220,190); RED=(214,40,40); GREEN=(70,190,120)
def font(n,s): return ImageFont.truetype(F+n,s,layout_engine=ImageFont.Layout.RAQM)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
FB={s:font('Poppins-Bold.ttf',s) for s in (40,44,48,56,64,72,84,96,120,160,220)}
FS={s:font('Poppins-SemiBold.ttf',s) for s in (30,34,40,46,52)}
FL={s:font('Lora.ttf',s) for s in (40,44,48,52)}
FAM={}; AF={}
def ctext(d,y,t,f,col,shadow=True,x0=None,cx=None):
    sz=f.size
    if sz not in FAM: FAM[sz]=ImageFont.truetype(F+'Amiri-Bold.ttf',int(sz*1.15),layout_engine=ImageFont.Layout.RAQM)
    a=col[3] if len(col)>3 else 255
    if a<6: return
    fa=FAM[sz]; segs=[(p,fa if p in "ﷺﷻ" else f) for p in re.split("([ﷺﷻ])",t) if p]
    w=sum(d.textlength(p,font=ff) for p,ff in segs)
    x=((W if cx is None else 2*cx)-w)/2 if x0 is None else x0
    for p,ff in segs:
        dy=-sz*0.18 if ff is fa else 0
        if shadow: d.text((x+3,y+3+dy),p,font=ff,fill=(0,0,0,int(170*a/255)))
        d.text((x,y+dy),p,font=ff,fill=col); x+=d.textlength(p,font=ff)
def wrap(d,y,t,f,col,maxw=900,lh=None,shadow=True):
    words=t.split(); lines=[]; cur=""
    for w_ in words:
        tt=(cur+" "+w_).strip()
        if d.textlength(tt,font=f)>maxw and cur: lines.append(cur); cur=w_
        else: cur=tt
    if cur: lines.append(cur)
    lh=lh or int(f.size*1.3)
    for i,l in enumerate(lines): ctext(d,y+i*lh,l,f,col,shadow)
    return y+len(lines)*lh
def arab(d,y,ar,col,size=72,cx=W/2):
    if len(col)>3 and col[3]<6: return
    if size not in AF: AF[size]=font('AmiriQuran.ttf',size)
    f=AF[size]; w=d.textlength(ar,font=f,direction='rtl',language='ar')
    d.text((cx-w/2,y),ar,font=f,fill=col,direction='rtl',language='ar')
def sky(top,bot):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(0,H,4):
        k=y/H; d.rectangle((0,y,W,y+4),fill=tuple(int(top[i]*(1-k)+bot[i]*k) for i in range(3)))
    return im
random.seed(7); STARS=[(random.randint(0,W),random.randint(520,1420),random.random()*6,random.choice((2,2,3))) for _ in range(90)]
def stars(d,t,al=200):
    for x,y,ph,r in STARS: d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,int(al*(0.45+0.4*math.sin(t*2+ph)))))
def glow(im,cx,cy,r,col,al):
    g=Image.new('L',(W,H),0); ImageDraw.Draw(g).ellipse((cx-r,cy-r,cx+r,cy+r),fill=int(al)); g=g.filter(ImageFilter.GaussianBlur(r/2.5))
    im.paste(Image.new('RGB',(W,H),col),(0,0),g)
def heart(d,cx,cy,s,col):
    d.ellipse((cx-s,cy-s*0.8,cx,cy+s*0.2),fill=col); d.ellipse((cx,cy-s*0.8,cx+s,cy+s*0.2),fill=col)
    d.polygon([(cx-s*0.97,cy-0.1*s),(cx+s*0.97,cy-0.1*s),(cx,cy+s*1.05)],fill=col)
def badge(d,cx,cy,n,al,col=GOLD,r=70):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col+(al,)); ctext(d,cy-r*0.92,str(n),FB[120] if r>=70 else FB[72],(20,20,30,al),False,cx=cx)
def chunks(t):
    w=t.split(); out=[]; cur=[]
    for x in w:
        cur.append(x)
        if len(cur)>=4 or len(" ".join(cur))>22 or x[-1] in ".,:;?!": out.append(" ".join(cur)); cur=[]
    if cur: out.append(" ".join(cur))
    return out
def make_caps(SENT):
    C=[]
    for s,e,t in SENT:
        ch=chunks(t); tot=sum(len(c)+2 for c in ch); acc=0
        for c in ch:
            a=s+(e-s)*acc/tot; acc+=len(c)+2; C.append((a,s+(e-s)*acc/tot,c))
    return C
def header(d,l1,l2,sub=None):
    d.rectangle((0,0,W,520),fill=(0,0,0,130))
    ctext(d,40,"QURAN EXPLAINED SIMPLY",FS[34],MINT,False)
    f=FB[84]; w=d.textlength(l1,font=f)
    if w>960: f=FB[72]; w=d.textlength(l1,font=f)
    d.rounded_rectangle(((W-w)/2-30,110,(W+w)/2+30,240),28,fill=RED+(255,))
    d.text(((W-w)/2,110+(130-f.size*1.15)/2+4),l1,font=f,fill=(255,255,255))
    f2=FB[84] if d.textlength(l2,font=FB[84])<1000 else FB[64]
    ctext(d,268,l2,f2,GOLD)
    if sub: ctext(d,400,sub,FS[40],CREAM,False)
def run(SENT,DUR,scene,base,H1,H2,out,footer,sub=None):
    CAPS=make_caps(SENT)
    def frame(t):
        i=max([j for j,s in enumerate(SENT) if s[0]<=t+0.15] or [0])
        im=base(i).copy(); scene(i,im,t,t-SENT[i][0]+0.15)
        d=ImageDraw.Draw(im,'RGBA')
        if t<DUR-1.4: header(d,H1,H2,sub)
        d.rectangle((0,H-12,int(W*t/DUR),H),fill=GOLD)
        cap=[c for a,b,c in CAPS if a<=t<b]
        if cap and t<DUR-1.4:
            f=FB[64]; tx=cap[0]; w=d.textlength(tx,font=f)
            if w>980: f=FB[48]; w=d.textlength(tx,font=f)
            d.rounded_rectangle(((W-w)/2-30,1520,(W+w)/2+30,1630),26,fill=(0,0,0,200))
            ctext(d,1530,tx,f,(255,255,255),False)
        ctext(d,1730,footer,FS[34],GOLD,True)
        if t>=DUR-1.4:
            a=ease((t-(DUR-1.4))/0.4); d.rectangle((0,0,W,H),fill=(8,10,24,int(235*a)))
            ctext(d,760,"QURAN EXPLAINED SIMPLY",FB[64],GOLD+(int(255*a),)); ctext(d,870,"Subscribe for more",FS[46],CREAM+(int(255*a),),False)
        return im
    if sys.argv[1]=='still':
        ts=list(map(float,sys.argv[2:]))
        ims=[frame(t).convert('RGB').resize((270,480)) for t in ts]
        s=Image.new('RGB',(270*min(7,len(ims)),480*((len(ims)+6)//7)))
        for k,m in enumerate(ims): s.paste(m,((k%7)*270,(k//7)*480))
        s.save('sheet.jpg',quality=85); frame(ts[0]).convert('RGB').save('header_still.jpg',quality=88)
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','vo.wav',
            '-filter_complex','[1:a]apad[a]','-map','0:v','-map','[a]','-t',str(DUR),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','tmp.mp4'],stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)): p.stdin.write(frame(n/FPS).convert('RGB').tobytes())
        p.stdin.close(); p.wait()
        import os; os.rename('tmp.mp4',out); print('done',p.returncode)
