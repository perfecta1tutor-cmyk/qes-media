"""The chained man, second design. Sculpted from a height field and lit like a film set: key fire from the left, cold moon rim from the right."""
import numpy as np,cv2,math,cairo
G=1100            # working size (square); figure fills it
yy,xx=np.mgrid[0:G,0:G].astype(np.float32)
def el(cx,cy,rx,ry,a=0,p=2.):
    c,s=math.cos(a),math.sin(a); u=((xx-cx)*c+(yy-cy)*s)/rx; v=(-(xx-cx)*s+(yy-cy)*c)/ry; d=np.abs(u)**p+np.abs(v)**p; return np.sqrt(np.clip(1-d,0,1))
def smax(a,b,k): h_=np.clip(.5+.5*(a-b)/k,0,1); return b+(a-b)*h_+k*h_*(1-h_)
def cap(a,b,r0,r1,h0):
    ax,ay=a; bx,by=b; L=(bx-ax)**2+(by-ay)**2; t=np.clip(((xx-ax)*(bx-ax)+(yy-ay)*(by-ay))/L,0,1); d=np.hypot(xx-(ax+t*(bx-ax)),yy-(ay+t*(by-ay))); r=r0+(r1-r0)*t; return np.sqrt(np.clip(1-(d/r)**2,0,1))*r*h0
def sculpt(head=1.):
    """head 0 bowed .. 1 raised. Low camera: wide shoulders, small head, forearms bound up to the neck"""
    global _H,_M; C=550; _H=np.full((G,G),-70,np.float32); _M=np.zeros((G,G),bool); hy=lambda a,b:a+(b-a)*head
    def add(q,k=30,lo=-70):
        global _H,_M; _M|=q>2; _H=smax(_H,np.where(q>0,q,lo),k)
    add(el(C,720,262,360,0,2.5)*165)
    for q in(-1,1):
        add(el(C+q*215,600,92,210,q*.20)*150,50); add(el(C+q*128,352,185,80,q*.36)*172,40); add(el(C+q*128,486,168,118,q*.16,2.4)*214,22)
        add(el(C+q*62,700,74,60)*186,26); add(el(C+q*60,800,78,62)*182,26); add(el(C+q*176,720,60,120,q*.15)*168,34)
    cloth=el(C,1080,470,200,0,2.6)*190; add(cloth,40)
    for q in(-1,1): add(cap((C+q*200,1080),(C+q*480,930),130,128,1.55),36)
    legs=_H.copy(); up=_M.copy()
    for q in(-1,1):
        add(el(C+q*345,432,150,156,q*.22,2.2)*236,20); add(cap((C+q*385,520),(C+q*405,742),112,88,1.9),26); add(el(C+q*362,628,72,118,q*.06)*232,22)
        add(cap((C+q*404,778),(C+q*148,448),94,56,3.05),16); add(el(C+q*338,704,92,84,q*-.8)*300,24)
    add(el(C,352,124,112)*196,30)
    hx=hy(272,206); add(el(C,hx,104,hy(112,132),0,2.3)*262,14); add(el(C,hx-44,94,80)*268,20); add(el(C,hx-8+hy(20,0),94,20)*306,12)
    for q in(-1,1): add(el(C+q*56,hx+40,34,36)*274,14); add(el(C+q*74,hx+88,36,44)*262,16)
    add(el(C,hx+42,19,46)*318,10); add(el(C,hx+100,66,44,0,2.6)*284,14)
    h_=_H.copy()
    for q in(-1,1): h_-=np.exp(-(((xx-C-q*41)/30)**2+((yy-hx-18-hy(16,0))/16)**2))*60
    h_-=np.exp(-((xx-C)/16)**2)*np.clip((yy-420)/60,0,1)*np.clip((900-yy)/80,0,1)*9*(h_<230)
    cm=(np.abs(h_-legs)<3)&(yy>905+26*np.sin(xx*.03)+14*np.sin(xx*.011))
    return h_,hx,_M.copy(),cm
_c={}
def noise(s,seed,_n={}):
    if (s,seed) not in _n: _n[(s,seed)]=noise_(s,seed)
    return _n[(s,seed)]
def noise_(s,seed): r=np.random.default_rng(seed); return cv2.resize(r.normal(0,1,(G//s+2,G//s+2)).astype(np.float32),(G,G),interpolation=cv2.INTER_CUBIC)
def maps(head):
    k=head
    if k not in _c:
        _c.clear()
        h_,hx,M,cm=sculpt(k); m=cv2.GaussianBlur(cv2.erode(M.astype(np.float32),np.ones((5,5),np.uint8)),(0,0),1.3); cm=cv2.GaussianBlur(cm.astype(np.float32),(0,0),3); n=noise(7,1)*.7+noise(22,2)*1.5+noise(3,3)*.22; fold=np.sin(xx*.045+2.2*noise(120,9)+yy*.012)*5+np.sin(xx*.11+noise(90,8)*2)*2; n=n*(1-cm)+fold*cm; vein=np.abs(noise(34,4)+.3*noise(12,6)); n+=np.exp(-(vein/.05)**2)*0
        s=cv2.GaussianBlur(h_,(0,0),3.2)+n*.75; gx=cv2.Sobel(s,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(s,cv2.CV_32F,0,1,ksize=3)/8; nz=np.full_like(gx,.62); L=np.sqrt(gx*gx+gy*gy+nz*nz); N=np.dstack([-gx/L,-gy/L,nz/L]); ao=np.clip(1+(h_-cv2.GaussianBlur(h_,(0,0),34))/80,.25,1.15)
        _c[k]=(N,m,ao,hx,cm)
    return _c[k]
def legs():
    """knees to ankles"""
    global _H,_M; _H=np.full((G,G),-70,np.float32); _M=np.zeros((G,G),bool)
    def add(q,k=30): global _H,_M; _M|=q>2; _H=smax(_H,np.where(q>0,q,-70),k)
    for q in(0,1):
        x=300+q*480; add(cap((x-70,-60),(x,170),190,150,1.2)); add(el(x+6,200,118,104)*205,20); add(cap((x+4,250),(x+16,930),128,78,1.35),26); add(el(x-46,470,86,220,.06)*200,26); add(cap((x+10,300),(x+20,900),34,26,5.2),16); add(el(x+6,1060,130,110)*150,20)
    h_=_H.copy(); cm=(yy<120+30*np.sin(xx*.02)+14*np.sin(xx*.05)); return h_,-999,_M.copy(),cm
def comp(N,m,ao,hx,cm,face=.10):
    """two pictures: the cold part that is always there, and the fire that flickers"""
    u=lambda v:np.array(v,np.float32)/np.linalg.norm(v); d=lambda L:np.clip((N*u(L)).sum(2),0,1); w=cm[...,None]
    K=d((-.78,-.42,.46))**1.15; R=d((.93,-.28,.10))**2.2; T=d((-.97,-.2,.05))**4; sp=(d((-.5,-.32,.8))**26)*(1-cm); sk=np.array([.42,.27,.20],np.float32)*(1-w)+np.array([.10,.085,.10],np.float32)*w
    f=np.exp(-(((xx-550)/112)**2+((yy-hx-52)/88)**2)**2); dk=(1-.60*np.clip((yy-560)/560,0,1))*(1-(1-face)*f)*ao; dk=dk[...,None]
    cold=sk*(.05+R[...,None]*np.array([.20,.30,.52],np.float32)*.8)*dk; fire=(sk*K[...,None]*np.array([1.5,.82,.44],np.float32)+sp[...,None]*np.array([.24,.14,.08],np.float32)+T[...,None]*np.array([.5,.24,.09],np.float32)*(1-.6*w))*dk
    def pk(c,al): c=1-np.exp(-c*1.5); A=np.dstack([c[...,2],c[...,1],c[...,0],al])*np.dstack([m]*4); return (np.clip(A,0,1)*255).astype(np.uint8).copy(order='C')
    return pk(cold,np.ones_like(m)),pk(fire,np.zeros_like(m))
_s={}
def surfs(kind,head=0.):
    k=(kind,head)
    if k not in _s:
        if kind=='body': M=maps(k[1])
        else:
            h_,hx,mm,cm=legs(); globals()['sculpt_']=None; m=cv2.GaussianBlur(cv2.erode(mm.astype(np.float32),np.ones((5,5),np.uint8)),(0,0),1.3); cm=cv2.GaussianBlur(cm.astype(np.float32),(0,0),3); n=(noise(7,1)*.7+noise(22,2)*1.5)*(1-cm); s=cv2.GaussianBlur(h_,(0,0),3.2)+n*.75; gx=cv2.Sobel(s,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(s,cv2.CV_32F,0,1,ksize=3)/8; L=np.sqrt(gx*gx+gy*gy+.62**2); M=(np.dstack([-gx/L,-gy/L,.62/L]),m,np.clip(1+(h_-cv2.GaussianBlur(h_,(0,0),34))/80,.25,1.15),hx,cm)
        a,b=comp(*M); _s[k]=(cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,G,G),cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,G,G),a,b)
    return _s[k]
def draw(cr,kind,head,x,y,sc,fl):
    A,B,_,_=surfs(kind,head); cr.save(); cr.translate(x,y); cr.scale(sc,sc); cr.set_source_surface(A,-550,0); cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint(); cr.set_operator(cairo.OPERATOR_ADD); cr.set_source_surface(B,-550,0); cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint_with_alpha(max(0,min(1,fl*.92))); cr.restore()
