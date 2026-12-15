# v2 low-bitrate night-navy scenes: static plates + a few slow twinkles / slow glow, loopable
import numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS=1920,1080,15
rng=np.random.default_rng(7)
def grad(top,bot,h=H):
    t=np.linspace(0,1,h)[:,None,None]; return (np.array(top)[None,None]*(1-t)+np.array(bot)[None,None]*t)*np.ones((1,W,1))
def blur(a,r): return np.asarray(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
def glow(cx,cy,rad,color,power=2.0):
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt((xx-cx)**2+(yy-cy)**2)/rad; return (1/(1+d**power))[:,:,None]*np.array(color)[None,None]
def moon(cx,cy,r,color=(228,224,200)):
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt((xx-cx)**2+(yy-cy)**2); a=np.clip(r+1.5-d,0,1)
    tex=blur(rng.normal(0,1,(H,W,1)).repeat(3,2)*40+128,7)[:,:,0]/40-3.2
    sh=1-0.10*np.clip(tex,-1,1)-0.06*((xx-cx)/r); return a[:,:,None]*np.array(color)[None,None]*sh[:,:,None],a
def stars(n,ymax,seed):
    r=np.random.default_rng(seed); return r.integers(2,W-2,n),(r.random(n)**1.4*ymax).astype(int)+2,r.random(n)**3*150+30
def put(f,xs,ys,v):
    for dx,dy,w in ((0,0,1),(1,0,.4),(-1,0,.4),(0,1,.4),(0,-1,.4)): np.add.at(f,(ys+dy,xs+dx),(v*w)[:,None]*np.array([.9,.94,1.]))
def hills(seed,base,amp):
    r=np.random.default_rng(seed); x=np.arange(W)
    y=base+sum(amp/(i+1)*np.sin(x/W*2*np.pi*(i+1)*r.uniform(.6,1.4)+r.uniform(0,6)) for i in range(5)); return (np.arange(H)[:,None]>y[None]).astype(np.float32)
def scene(name):
    tw=None; fl=None
    if name in('sky','sea'):
        cx,cy,r=(1752,205,52) if name=='sky' else (960,150,48)
        f=grad((6,11,32),(17,29,62)); f+=glow(cx,cy,260,(20,24,36),1.6); m,a=moon(cx,cy,r)
        ymax=800 if name=='sky' else 660
        mask=1-a
        if name=='sky': mask=mask*(1-hills(3,900,50))
        xs,ys,b=stars(520,ymax,11 if name=='sky' else 41); put(f,xs,ys,b*mask[ys,xs]); f=f*(1-a[:,:,None])+m
        if name=='sky':
            for s,bs,am,c in ((3,900,50,(8,13,30)),(5,970,36,(4,7,18))): h=hills(s,bs,am)[:,:,None]; f=f*(1-h)+h*np.array(c)
        else:
            hz=700; f[hz:]=grad((13,21,46),(4,7,18),H-hz)
            r2=np.random.default_rng(9); L=np.zeros((H,W),np.float32)
            for y in range(hz+4,H,6):
                dep=(y-hz)/(H-hz); wd=50+dep*230
                for _ in range(5): x=960+r2.normal(0,wd*.5); l=r2.uniform(12,50)*(0.6+dep); L[y:y+2,int(max(0,x-l)):int(min(W,x+l))]+=r2.uniform(25,75)
            f+=blur(np.repeat(L[:,:,None],3,2),1.6)*np.array([.95,.93,.82])
        x2,y2,b2=stars(16,ymax-60,77); k=mask[y2,x2]>0; tw=(x2[k],y2[k],b2[k]*.6+55)
    if name=='lantern':
        f=grad((6,10,28),(9,13,30)); win=np.zeros((H,W),np.float32); win[70:600,150:760]=1
        s=grad((8,15,42),(18,31,66)); xs,ys,b=stars(230,590,31); put(s,xs,ys,b); f=f*(1-win[:,:,None])+s*win[:,:,None]
        for x in (150,452,760): f[70:600,x-5:x+5]=(5,7,17)
        for y in (70,335,600): f[y-5:y+5,145:765]=(5,7,17)
        lx,ly=1822,800; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
        d.rectangle([lx-62,ly-135,lx+62,ly+62],fill=255); d.polygon([(lx-80,ly-135),(lx+80,ly-135),(lx,ly-205)],fill=255); d.ellipse([lx-16,ly-234,lx+16,ly-202],outline=255,width=6); d.rectangle([lx-84,ly+62,lx+84,ly+82],fill=255)
        body=np.asarray(im).astype(np.float32)[:,:,None]/255; g=Image.new('L',(W,H),0); gd=ImageDraw.Draw(g); gd.rectangle([lx-50,ly-122,lx+50,ly+50],fill=255)
        glass=np.asarray(g).astype(np.float32)[:,:,None]/255; fm=Image.new('L',(W,H),0); ImageDraw.Draw(fm).ellipse([lx-13,ly-54,lx+13,ly+12],fill=255)
        flame=np.asarray(fm.filter(ImageFilter.GaussianBlur(6))).astype(np.float32)[:,:,None]/255
        f[ly+82:]=grad((20,17,24),(9,10,20),H-ly-82); G=glow(lx,ly-25,170,(105,66,28),1.8); f+=G; f=f*(1-body)+body*np.array([14,12,16]); f=f*(1-glass)+glass*np.array([122,74,30])+flame*np.array([255,190,110])*.8
        x2,y2,b2=stars(10,500,78); x2=180+(x2%540); y2=90+y2; tw=(x2,y2,b2*.6+45); fl=(slice(ly-122,ly+50),slice(lx-50,lx+50))
    base=f.astype(np.float32); r=np.random.default_rng(3); n=len(tw[0]); ph=r.random(n)*6.28; kk=r.integers(1,3,n)
    dith=0 # static dither stops banding, costs bits only in the I-frame
    def fr(t):
        g=base.copy(); put(g,tw[0],tw[1],tw[2]*(.45+.55*np.sin(2*np.pi*kk*t+ph))*1.0)
        if fl: g[fl]=g[fl]*(1+.05*np.sin(2*np.pi*3*t)+.03*np.sin(2*np.pi*5*t+1))
        return g+dith
    return fr
def enc(name,Ls=40):
    fr=scene(name); n=Ls*FPS
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-qp','0','-pix_fmt','yuv420p',f'/home/claude/render/bg_{name}.mp4'],stdin=subprocess.PIPE)
    last=None
    for i in range(n):
        if i%15==0: last=np.clip(fr(i/n),0,255).astype(np.uint8).tobytes()   # scene moves at 5 fps
        p.stdin.write(last)
    p.stdin.close(); p.wait(); print(name,flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]: enc(k)
