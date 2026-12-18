# living pictures: depth parallax + water, clouds, flames, breathing, rocking (all computed, no AI video)
import numpy as np,cv2,math,functools,os
Q=4                                                   # masks are kept at 1/4 size
ss=lambda x,a,b:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def G(X,Y,cx,cy,rx,ry): return np.exp(-((X-cx)/rx)**2-((Y-cy)/ry)**2)
@functools.lru_cache(40)
def data(src):
    p='dep/'+src.replace('/','_')+'.png'
    if not os.path.exists(p): return None
    d=cv2.imread(p,0).astype(np.float32)/255; h,w=d.shape; D=cv2.resize(d,(w//Q,h//Q),interpolation=cv2.INTER_AREA)
    D=cv2.GaussianBlur(cv2.dilate(D,np.ones((5,5),np.uint8)),(0,0),2.6)
    Y,X=np.mgrid[0:h//Q,0:w//Q].astype(np.float32)*Q; o=dict(D=D,w=w,h=h); n=os.path.basename(src); Z=np.zeros_like(D)
    far=1-ss(D,.015,.075); water=Z;sky=Z
    if n=='17.jpeg':
        o['rock']=(G(X,Y,960,500,620,430),980,640,17,1.9); water=ss(Y,600,760); sky=far*(1-ss(Y,470,600))*(1-.9*G(X,Y,900,400,420,330))
    if n=='beach.png': water=(1-ss(X,520,700))*ss(Y,470,540)*(1-ss(Y,640,760)); sky=far*(1-ss(Y,330,440))*(1-G(X,Y,1160,230,380,200)); o['haze']=1
    if n=='15.jpeg': sky=far*(1-ss(Y,420,620))
    if n=='o08.jpeg': water=ss(Y,425,520)*ss(X,760+(Y-430)*.0,1000); sky=1-ss(Y,330,430)
    if n=='o16.jpeg': water=ss(Y,560,760)*(1-np.clip(1.35*G(X,Y,690,1500,640,330)**.5,0,1)); o['wa']=.6; o['rock']=(G(X,Y,640,1450,620,360),620,1650,24,2.6); sky=1-ss(Y,380,560)
    if n=='o18.jpeg': water=ss(Y,1000,1130)*(1-ss(D,.28,.40))*ss(X,150,330)*(1-ss(X,560,760)); o['wa']=.26; sky=(1-ss(Y,420,640))*far; o['rock']=(ss(D,.28,.42)*ss(X,380,620),1000,1500,9,.9)
    if n in('o20.jpeg','o26.jpeg'): sky=far*(1-ss(Y,700,1100))*(.5 if n=='o20.jpeg' else 1)

    o['water']=water if water is not Z else None; o['sky']=sky if sky is not Z else None
    F={'05k.png':(215,330,75,300),'07k.png':(85,335,85,230),'13k.png':(125,390,80,260),'back.png':(371,255,75,220),'o32.jpeg':(150,640,60,200)}
    if n in F:
        fx,by,rw,fh=F[n]; up=np.clip((by-Y)/fh,0,1.4); o['flame']=(np.exp(-((X-fx)/rw)**4)*ss(up,0,.15)*(1-ss(up,1.1,1.4)),up,fh,fx,by)
    if n=='back.png': o['breath']=[(G(X,Y,1024,430,430,300),1024,560,.036),(G(X,Y,1024,160,170,170),1024,330,.0)]; o['nod']=(G(X,Y,1024,150,190,170),1024,330,2.0)
    if n in('07k.png','13k.png'): o['nod']=(ss(D,.18,.5),1024,1250,1.5); o['breath']=[(ss(D,.2,.5),1024,900,.018)]
    if n=='05k.png': o['breath']=[(G(X,Y,1024,900,760,330),1024,1150,.032)]; o['nod']=(G(X,Y,1040,330,330,380),1040,700,1.9)
    if n in('o01.jpeg','o02.jpeg','o31.jpeg'): o['breath']=[(G(X,Y,560,1150,420,500),560,1500,.013)]; o['nod']=(G(X,Y,480,480,300,320),480,800,1.1)
    if n=='o33.jpeg': o['nod']=(G(X,Y,640,700,230,330),640,1150,1.6); o['breath']=[(G(X,Y,640,1250,330,380),640,1500,.014)]
    if n=='o20.jpeg': o['sway']=(ss(D,.30,.45)*(1-ss(Y,1250,1700)),1700,17)
    if n=='o23.jpeg': o['sway']=((1-ss(Y,620,900)),900,11)
    if n=='o32.jpeg': o['sway']=(G(X,Y,800,850,230,360),1250,26)
    if n=='o21.jpeg': o['sway']=(G(X,Y,1000,700,170,600)+G(X,Y,520,600,90,600),100,9)
    return o
def warp(im,src,M,sc,t,u,seed,amp):
    """returns the moving picture. M maps source->screen; sc = scale"""
    o=data(src); H,W=1080,1920; sw,sh=W//Q,H//Q
    ys,xs=np.mgrid[0:sh,0:sw].astype(np.float32); px=(xs*Q-M[0,2])/sc; py=(ys*Q-M[1,2])/sc
    def S(m): return cv2.remap(m.astype(np.float32),px/Q,py/Q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    D=S(o['D']); a=amp/sc; v=2*u-1; dirx=1 if seed%2 else -1; cx=(W/2-M[0,2])/sc; cy=(H/2-M[1,2])/sc
    z=(D-.30)
    dx=a*dirx*v*z+ (px-cx)*-.085*(u-.2)*z*min(1.5,amp/34); dy=a*.22*math.sin(v*1.5+seed)*z+(py-cy)*-.085*(u-.2)*z*min(1.5,amp/34)
    dx+=a*.10*math.sin(t*1.15+seed)*z; dy+=a*.10*math.sin(t*1.6+seed*2)*z
    def rot(m,cx0,cy0,deg,hx=0,hy=0):
        nonlocal dx,dy
        r=math.radians(deg); X,Y=px-cx0,py-cy0; dx+=m*(X*(math.cos(r)-1)+Y*math.sin(r)-hx); dy+=m*(-X*math.sin(r)+Y*(math.cos(r)-1)-hy)
    if 'rock' in o: m,x0,y0,hv,dg=o['rock']; rot(S(m),x0,y0,dg*math.sin(t*1.25+.4),0,hv*math.sin(t*1.25+1.5))
    if o['water'] is not None:
        m=S(o['water'])*o.get('wa',1); k=.35+1.0*np.clip(D*1.3,0,1)
        ph=py*.018*(1.4-.6*np.clip(D,0,1)); dy+=m*k*(13*np.sin(px*.0125-t*1.9+ph*2)+6*np.sin(px*.027+t*2.5+ph*3)); dx+=m*k*(9*np.sin(py*.021+t*1.7+px*.004)+3*np.sin(px*.05+py*.03-t*3.3))
    for m,x0,y0,g in o.get('breath',()):
        if g: b=(.5+.5*math.sin(t*1.45+seed))**1.3; mm=S(m); dx-=mm*(px-x0)*g*b; dy-=mm*(py-y0)*g*1.35*b
    if 'nod' in o: m,x0,y0,dg=o['nod']; rot(S(m),x0,y0,dg*(.7*math.sin(t*.62+seed)+.3*math.sin(t*1.37)),0,5*math.sin(t*.9+seed))
    if 'sway' in o: m,y0,A=o['sway']; dx+=S(m)*A*(math.sin(t*1.1+seed)*.7+.4*np.sin(t*2.1+px*.012+py*.006))
    if 'flame' in o:
        m,up,fh,fx,by=o['flame']; m=S(m); U=S(up); dx+=m*fh*(.10*np.sin(t*9.5-U*6.5)+.06*np.sin(t*15.3-U*11+1)+.035*np.sin(t*23-U*17))*U; dy+=m*fh*(.10*np.sin(t*7.1-U*4)+.07*np.sin(t*12.7+px*.05))*U
    up_=lambda m:cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)
    mx=up_(px+dx).astype(np.float32); my=up_(py+dy).astype(np.float32); ip=cv2.INTER_CUBIC if sc>1 else cv2.INTER_LINEAR
    if o['sky'] is None: return cv2.remap(im,mx,my,ip,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    m=up_(S(o['sky'])); T=7.0; V=15.0; f=0
    for k in(0,.5): p=(t/T+k)%1; f=f+cv2.remap(im,(mx-m*(p-.5)*T*V).astype(np.float32),(my+m*(p-.5)*T*1.5).astype(np.float32),ip,borderMode=cv2.BORDER_REFLECT).astype(np.float32)*(1-abs(2*p-1))
    return f
