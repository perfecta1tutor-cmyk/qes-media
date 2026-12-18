import json,numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFilter
# --- beach plate without the figures (no people standing for the sailors)
im=cv2.imread('img/16.jpeg'); H,W=im.shape[:2]
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([[640,470],[830,455],[1290,455],[1370,700],[1320,800],[860,900],[690,895],[668,800],[625,790],[622,690]])],255)
sm=cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA); ms=cv2.dilate(cv2.resize(m,(W//8,H//8)),np.ones((5,5),np.uint8))
fill=cv2.inpaint(sm,ms,9,cv2.INPAINT_TELEA); fill=cv2.GaussianBlur(fill,(0,0),5); fill=cv2.resize(fill,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
# borrow real pebble texture for the ground part
tex=im.astype(np.float32)-cv2.GaussianBlur(im,(0,0),25).astype(np.float32)
src=np.roll(tex,-250,axis=0); g=np.clip((np.arange(H)-690)/120,0,1)[:,None,None]; fill=fill+src*g*.8
rng=np.random.default_rng(2); fill+=cv2.GaussianBlur(rng.normal(0,3,(H,W)).astype(np.float32),(0,0),1.2)[...,None]
a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),14)[...,None]; a=np.clip(a*1.5,0,1)
out=im*(1-a)+fill*a
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); hz=np.exp(-((xx-960)/560)**2-((yy-600)/165)**2)*.62+np.exp(-((xx-900)/700)**2-((yy-790)/70)**2)*.35; wob=cv2.GaussianBlur(cv2.resize(rng.normal(0,1,(9,16)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),20)
hz=np.clip(hz*(1+.28*wob),0,.8)[...,None]; base=cv2.GaussianBlur(out.astype(np.float32),(0,0),110); out=out*(1-hz)+base*1.04*hz; cv2.imwrite('img/beach.png',np.clip(out,0,255).astype(np.uint8))
# --- chained man: darken the stone cross at the right
im=cv2.imread('img/14.jpeg').astype(np.float32); yy,xx=np.mgrid[0:1152,0:2048]
d=np.exp(-(((xx-1715)/75)**2+((yy-610)/190)**2)**2); cv2.imwrite('img/back.png',(im*(1-.9*d[...,None])).astype(np.uint8))
# --- maps
T=json.load(open('package/land-10m.json')); sc,tr=T['transform']['scale'],T['transform']['translate']
arcs=[]
for A in T['arcs']:
    p=np.cumsum(np.array(A),0)*sc+tr; arcs.append(p)
def ring(r):
    o=[]
    for i in r: p=arcs[i] if i>=0 else arcs[~i][::-1]; o.append(p if not o else p[1:])
    return np.concatenate(o)
polys=[]
for g in T['objects']['land']['geometries']:
    for P in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]): polys+= [ring(P[0])]
def fbm(h,w,seed,base=4,octs=6):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1
    for k in range(octs):
        n=base*2**k; o+=a*cv2.resize(r.normal(0,1,(max(2,int(n*h/w))+2,n+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); a*=.52
    return (o-o.min())/(o.max()-o.min())
def mkmap(name,lon0,lon1,lat1,W=2400,H=1350,lakes=True,seed=3):
    k=math.cos(math.radians(lat1-(lon1-lon0)*.28)); s=W/(lon1-lon0); sy=s/k
    P=lambda lo,la:((lo-lon0)*s,(lat1-la)*sy)
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
    for p in polys:
        if p[:,0].max()<lon0-1 or p[:,0].min()>lon1+1: continue
        d.polygon([P(*q) for q in p],fill=255)
    land=np.array(im.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)/255
    h0=fbm(H,W,seed,5,8); rg=1-np.abs(fbm(H,W,seed+2,7,8)*2-1); h=.5*h0+.5*rg**2; b=cv2.GaussianBlur(h,(0,0),1.6); gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3)+cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3); gx/=gx.std(); sh=np.clip(.5+gx*.2,0,1.3)
    L=np.array([.34,.235,.14])*(.45+.75*sh[...,None])+np.array([.10,.065,.03])*h[...,None]
    S=np.array([.028,.075,.115])*(.75+.5*fbm(H,W,seed+9)[...,None])
    o=S*(1-land[...,None])+L*land[...,None]
    e=np.abs(cv2.GaussianBlur(land,(0,0),3)-cv2.GaussianBlur(land,(0,0),.8)); o+=e[...,None]*np.array([.9,.62,.28])*1.1
    o=np.clip(o*255,0,255).astype(np.uint8); I=Image.fromarray(o); 
    if lakes:
        gal=[(35.60,32.90),(35.64,32.86),(35.645,32.80),(35.62,32.74),(35.585,32.70),(35.55,32.74),(35.535,32.80),(35.52,32.86),(35.55,32.89)]
        dead=[(35.54,31.77),(35.59,31.70),(35.58,31.55),(35.565,31.42),(35.55,31.32),(35.47,31.35),(35.44,31.25),(35.40,31.22),(35.38,31.38),(35.42,31.55),(35.46,31.68)]
        riv=[(35.58,32.71)]+[(35.555+.018*math.sin(i*1.9),32.68-i*.03) for i in range(30)]+[(35.54,31.77)]
        o2=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o2)
        d.line([P(*q) for q in riv],fill=(60,130,165,255),width=5)
        for l in (gal,dead): d.polygon([P(*q) for q in l],fill=(30,92,128,255),outline=(150,200,215,255))
        o2=o2.filter(ImageFilter.GaussianBlur(1)); I=I.convert('RGBA'); I.alpha_composite(o2); I=I.convert('RGB')
    I.save(f'img/{name}.png'); return P
P1=mkmap('lev',32.3,37.95,33.3,H=1650); P2=mkmap('hij',29.6,50.1,29.4,lakes=False,seed=5)
pt=dict(tib=P1(35.585,32.80),bay=P1(35.50,32.50),zug=P1(35.47,31.02),dead=P1(35.49,31.5),med=P1(34.1,32.5),mak=P2(39.83,21.42),mad=P2(39.61,24.47),red=P2(37.2,22.2))
json.dump(pt,open('pts.json','w')); print(pt)
