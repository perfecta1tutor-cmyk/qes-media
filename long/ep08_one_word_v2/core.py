import math,random,cairo,numpy as np,functools,cv2,os,sys
from PIL import Image,ImageFilter
import cast3 as C
from cast3 import *
import tl
from tl import at,en,ST,LEN,DUR
W,H,FPS=1920,1080,30
HERE=os.path.dirname(os.path.abspath(__file__))
hx=h
def surf(w=W,hh=H): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,hh); return s,cairo.Context(s)
def vg(cr,x,y0,w,y1,a,b,al=1):
    g=cairo.LinearGradient(0,y0,0,y1); a=h(a) if isinstance(a,str) else a; b=h(b) if isinstance(b,str) else b
    g.add_color_stop_rgba(0,*a,al); g.add_color_stop_rgba(1,*b,al); cr.set_source(g); cr.rectangle(x,y0,w,y1-y0); cr.fill()
def rect(cr,x,y,w,hh,c,a=1): cr.rectangle(x,y,w,hh); cr.set_source_rgba(*(h(c) if isinstance(c,str) else c),a); cr.fill()
def rr(cr,x,y,w,hh,r): cr.new_path(); cr.arc(x+w-r,y+r,r,-1.571,0); cr.arc(x+w-r,y+hh-r,r,0,1.571); cr.arc(x+r,y+hh-r,r,1.571,3.1416); cr.arc(x+r,y+r,r,3.1416,4.712); cr.close_path()
def poly(cr,P,c,lw=0,a=1,lo=.82):
    cr.new_path(); [cr.line_to(*p) for p in P]; cr.close_path(); c=h(c) if isinstance(c,str) else c
    if lw: paint(cr,c,lw=lw,lo=lo,a=a)
    else: cr.set_source_rgba(*c,a); cr.fill()
def cam(cr,k,cx=960,cy=540,dx=0,dy=0): cr.translate(960+dx,540+dy); cr.scale(k,k); cr.translate(-cx,-cy)
def mul(cr,c,a=1): cr.set_operator(cairo.OPERATOR_MULTIPLY); cr.set_source_rgba(*(h(c) if isinstance(c,str) else c),a); cr.paint(); cr.set_operator(cairo.OPERATOR_OVER)
def add(cr,x,y,r,c,a):
    cr.set_operator(cairo.OPERATOR_SCREEN); glow(cr,x,y,r,h(c) if isinstance(c,str) else c,a); cr.set_operator(cairo.OPERATOR_OVER)
def mixc(a,b,k): return mix(h(a),h(b),cl(k))
PADX,PADY=300,200
_L={}
def layer(key,fn,blur=0,tex=0,a=1):
    """draw once on a larger canvas (world -300..2220, -200..1280), keep as a picture"""
    if key not in _L:
        s,cr=surf(W+2*PADX,H+2*PADY); cr.translate(PADX,PADY); fn(cr)
        if blur or tex:
            s.flush(); A=np.ndarray((H+2*PADY,W+2*PADX,4),np.uint8,s.get_data()).copy()
            if blur: A=cv2.GaussianBlur(A,(0,0),blur)
            if tex:
                r=np.random.default_rng(3); n=sum(cv2.resize(r.normal(0,1,(A.shape[0]//q+1,A.shape[1]//q+1)).astype(np.float32),(A.shape[1],A.shape[0]),interpolation=cv2.INTER_CUBIC)*w for q,w in((3,.5),(9,.5),(40,.8),(140,.9)))
                A=np.clip(A*(1+np.dstack([n]*3+[n*0])*tex*.1),0,255); A[...,:3]=np.minimum(A[...,:3],A[...,3:]); A=A.astype(np.uint8)
            b=A.copy(order='C'); s=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,A.shape[1],A.shape[0]); _L[key+'#']=b
        if len(_L)>60: _L.clear()
        _L[key]=s
    return _L[key]
def lay(cr,key,fn,blur=0,tex=0,dx=0,dy=0,a=1):
    s=layer(key,fn,blur,tex); cr.set_source_surface(s,-PADX+dx,-PADY+dy); cr.paint_with_alpha(a) if a<1 else cr.paint()
def rnd(i): return random.Random(i)
def dust(cr,t,n=26,a=.5,c=(1,.9,.65)):
    for i in range(n):
        r=rnd(i*7); x=r.random()*1920+18*math.sin(t*.7+i); y=(r.random()*1080-t*(8+14*r.random()))%1080; ell(cr,x,y,1.6+2.4*r.random(),1.6+2.4*r.random()); cr.set_source_rgba(*c,a*(.35+.65*abs(math.sin(t*.9+i)))); cr.fill()
# ---- voice level, for mouths
_env={}
def envl(k):
    if k not in _env:
        sr,x=tl.wav(k); x=x.astype(np.float32); x=x/(np.abs(x).max()+1e-6); n=sr//30; e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); e=np.convolve(e,[.25,.5,.25],'same'); _env[k]=np.clip(e/.22,0,1)
    return _env[k]
DLG=[]      # (who,t0,t1,take)
def dlg(who,k,a,b): DLG.append((who,at(k,*a)-.05,at(k,*b,end=True) if len(b)==2 else at(k,b[0],end=True),k))
dlg('dad','a3',('Let',),('instead',)); 
dlg('ray','a3',('Done',),('Done',)); dlg('ray','a3',('I',),('it',))
dlg('dad','b2',('Ask',),('Hitta',)); dlg('ray','b2',("That's",2),('easy',)); dlg('dad','b2',('It',),('easy',2)); dlg('dad','b2',('walk',),('them',)); dlg('ray','b2',('So',),('do',))
dlg('ray','b4',('that',),('anything',)); dlg('dad','b4',('no',),('no',)); dlg('dad','b4',('it',),('forgiveness',))
dlg('ray','c1',('Maybe',),('angry',)); dlg('ray','c1',('Maybe',2),('anything',)); dlg('dad','c1',('Drink',),('drink',2))
dlg('ray','c3',('12',),('springs',)); dlg('ray','c3',('From',),('rock',)); dlg('dad','c3',('And',),('drink',))
dlg('ray','d1',('Then',),('thankful',)); dlg('ray','d1',('Chicken',),('again',)); dlg('dad','d1',("That's",),('home',))
dlg('ray','d5',('Is',),('onions',)); dlg('dad','d5',('No',),('No',)); dlg('dad','d5',('Nothing',),('limits',)); dlg('ray','d5',('The',2),('nice',))
dlg('ray','e1',('So',),('bad',)); dlg('dad','e1',('No',),('No',)); dlg('dad','e1',('Listen',),('next',))
dlg('dad','e3',('Every',),('faith',)); dlg('ray','e3',('So',),('ones',)); dlg('dad','e3',('Allah',4),('good',2))
dlg('ray','f1',('Dad',),('promise',)); dlg('dad','f1',('They',),('too',))
dlg('ray','f3',('They',),('end',)); dlg('dad','f3',('Think',),('there',))
dlg('ray','g1',('But',),('it',2)); dlg('dad','g1',('There',2),('came',))
dlg('dad','g2',('Ibn',),('afterwards',)); dlg('ray','g2',('So',),('fish',2)); dlg('dad','g2',('technically',2),('technically',2))
dlg('dad','g4',('They',),('refuse',)); dlg('dad','g4',('They',2),('for',))
def talk(who,t):
    for w,a,b,k in DLG:
        if w==who and a<=t<b+.1:
            e=envl(k); i=int((t-ST[k])*30); return float(e[min(max(i,0),len(e)-1)])*.62*(.75+.25*math.sin(t*19))
    return 0.
def bl(t,who): # natural blinking
    r=0
    for j in range(int(DUR/3.1)+1):
        x=j*3.1+(1.2 if who=='ray' else .1 if who=='dad' else 2)+.9*math.sin(j*2.7+len(who)); r=max(r,1-abs(t-x)/.1 if abs(t-x)<.1 else 0)
    return r
