"""The Day the World Ends as an acted cartoon: cast, sets and scenes. Times = seconds of the episode voice track."""
import sys,os,math,json,numpy as np,cairo,cv2,random,subprocess
SHOW=os.path.dirname(os.path.abspath(__file__)); MV=SHOW+'/../../ep8/mv'; os.chdir(MV); sys.path.insert(0,MV)
from core import *
import cast3 as C3
from people import nh,sleeve
from home import text as htext
from past import ridge,sunball,stream2
os.chdir(SHOW+'/..'); sys.path.insert(0,SHOW+'/..')
from scipy.io import wavfile
_sr,_v=wavfile.read('w16.wav'); _v=_v.astype(np.float32); _v=_v if _v.ndim==1 else _v.mean(1); _v/=np.abs(_v).max()
_n=_sr//30; _e=np.sqrt((_v[:len(_v)//_n*_n].reshape(-1,_n)**2).mean(1)); _e=np.clip(np.convolve(_e,[.25,.5,.25],'same')/.2,0,1)
def vo(t,a,b): return float(_e[min(int(t*30),len(_e)-1)])*(.8+.2*math.sin(t*21)) if a<=t<b else 0.
SK=h('C98E62'); HAIR=h('241A16'); WRAP=h('C9B68E'); TUN=h('4F7C86'); INKC=h('10131C')
def blk(t,s=0.): return max(0,max(1-abs(t%3.4-x)/.1 for x in(.9+s,2.6+s)))
# ------------------------------------------------ cast
def sailor(cr,x,y,s,t,wind=.3,c=TUN,br=None,body=True,WRAP=WRAP,**f):
    """Our young sailor (fictional): head cloth, short beard"""
    br=.5+.5*math.sin(t*2) if br is None else br; tilt=f.pop('tilt',0)+.015*math.sin(t*1.3); turn=f.pop('turn',0); f['lid']=max(f.get('lid',.05),blk(t))
    w=lambda k,a=1: a*wind*(14*math.sin(t*5+k)+8*math.sin(t*8.3+k*2))
    cr.save(); cr.translate(x,y); cr.scale(s,s)
    # cloth tail behind
    q=-1 if turn>=0 else 1; path(cr,[(q*84,-40),(q*150+w(0),20+w(1,.5)),(q*(190+70*wind)+w(1),110-60*wind+w(2)),(q*(170+90*wind)+w(2,1.5),190-110*wind+w(3)),(q*110+w(1),130),(q*80,60)]); paint(cr,sh(WRAP,.8),lw=3.4)
    if body:
        b=-br*6; path(cr,[(-44,70),(-46,150),(0,186),(46,150),(44,70)]); paint(cr,sh(SK,.78),lw=3)
        path(cr,[(-50,134),(-134,166+b),(-186,240+b),(-198,480),(-204,1300),(204,1300),(198,480),(186,240+b),(134,166+b),(50,134),(26,190),(0,232),(-26,190)],ten=.45); paint(cr,c,lw=3.6,lo=.55)
        stroke(cr,[(-50,136),(-26,192),(0,232),(26,192),(50,136)],h('E3D3A6'),8); [stroke(cr,[(q2*136,260+b),(q2*128,420),(q2*142,680)],sh(c,.6),5,.7) for q2 in(-1,1)]; stroke(cr,[(-60,300+b),(-30,430),(-44,600)],sh(c,.7),5,.5); stroke(cr,[(70,330+b),(50,460),(62,620)],sh(c,.7),5,.5)
    cr.rotate(tilt); o=turn*14
    for q2 in(-1,1):
        if 1-abs(turn)*1.3*(q2*turn>0)>.2: ell(cr,q2*102-turn*12,20,16,24); paint(cr,SK,lw=3)
    path(cr,[(0,-112),(74,-94),(104,-26),(98,50),(60,108),(0,130),(-60,108),(-98,50),(-104,-26),(-74,-94)]); paint(cr,SK,lw=3.2,lo=.70)
    path(cr,[(-100+o*.3,10),(-88+o*.6,44),(-54+o,60),(-28+o*1.3,56),(0+o*1.5,60),(28+o*1.3,56),(54+o,60),(88+o*.6,44),(100+o*.3,10),(99,56),(66,118),(0,146),(-66,118),(-99,56)]); paint(cr,HAIR,lw=0,hi=1.6,lo=.8)
    ell(cr,o*1.7,82,33,21); cr.set_source_rgb(*sh(SK,.97)); cr.fill()
    face(cr,SK,turn,lashes=False,browc='1E1512',es=f.pop('es',1.04),blush=.12,**f)
    path(cr,[(-112,2),(-122,-50),(-92,-122),(-20,-158),(54,-148),(108,-104),(122,-44),(112,4),(72+o,-46),(0+o,-60),(-72+o,-46)]); paint(cr,WRAP,lw=3.4,lo=.62)
    for P in([(-112,-30),(-30,-96),(80,-112)],[(-118,-60),(-20,-124),(70,-134)],[(-84,-34),(20,-74),(112,-64)]): stroke(cr,P,sh(WRAP,.66),4,.75)
    cr.restore()
def man(cr,x,y,s,t,d=1,walk=0.,run=0.,c='3A4654',seed=0,lean=0.,arm=None,rim=(1,.62,.32),ra=.55,wind=.4,dark=1.,crouch=0.):
    """any other man, side view, face never shown. y = feet. arm: None swing | (dx,dy) hand target from shoulder"""
    c=sh(h(c) if isinstance(c,str) else c,dark); R=rnd(seed); sp=(3.1*walk+5.6*run); p=t*sp*1.9+seed*1.7; m=max(walk,run); L=lean+.20*run+.05*walk
    cr.save(); cr.translate(x,y); cr.scale(s*d,s); bob=abs(math.sin(p))*(7*walk+16*run); skin=sh(SK,.62*dark); leg=sh(c,.62)
    hip=(0,-190+bob*-1+crouch*70)
    for q in(1,-1):
        a=math.sin(p+(0 if q>0 else math.pi)); fx=a*(52*walk+96*run)+q*10*(1-m); fy=-max(0,math.cos(p+(0 if q>0 else math.pi)))*(22*walk+58*run); kx=(hip[0]+fx)/2+16+20*m; ky=(hip[1]+fy)/2-6
        limb(cr,(q*8,hip[1]),(kx,ky),(fx,fy-14),(58,44,28),sh(leg,.85 if q<0 else 1),3); path(cr,[(fx-16,fy-20),(fx+14,fy-20),(fx+40,fy-4),(fx+38,fy+2),(fx-18,fy+2)],ten=.3); paint(cr,h('2A2320'),lw=2.4)
    cr.translate(0,hip[1]); cr.rotate(L+crouch*.5); w=lambda k:wind*(10*math.sin(t*6+k+seed)+6*math.sin(t*9.7+k))
    path(cr,[(-30,-232),(-66,-150),(-64,0),(-84-40*run-20*walk+w(0),92+w(1)*.5),(-10,104),(64+18*m+w(2)*.5,88),(58,0),(54,-150),(30,-232)],ten=.45); paint(cr,c,lw=3.4,lo=.55)
    path(cr,[(-26,-236),(-78,-150),(-100-60*run+w(1),-20),(-130-110*run-30*walk+w(2)*2,70-60*run+w(3)),(-60,60),(-20,-90),(6,-228)]); paint(cr,sh(c,.74),lw=3.2,lo=.6)          # cloak
    stroke(cr,[(-58,-30),(0,-22),(58,-30)],h('8A6A3E'),9,.8)
    if arm: A=[arm]
    else: a=math.sin(p); A=[(34+a*(44*walk+80*run),128-abs(a)*40*run)]
    for (ax,ay) in A: limb(cr,(4,-196),(4+ax*.45-14,-196+ay*.55+18),(4+ax,-196+ay),(62,48,36),sh(c,1.12),3); ell(cr,4+ax,-196+ay+10,17,8); paint(cr,sh(c,.35),lw=2.6)
    cr.translate(6,-272); cr.rotate(-L*.6+.04*math.sin(t*1.7+seed)); path(cr,[(-16,10),(18,10),(20,50),(-20,50)]); paint(cr,sh(skin,.8),lw=0)
    path(cr,[(-40,-30),(0,-58),(40,-34),(48,-4),(38,24),(14,36),(-20,32),(-40,8)]); paint(cr,skin,lw=3,lo=.6); path(cr,[(4,6),(46,4),(40,32),(12,46),(-14,32)]); paint(cr,sh(HAIR,.9),lw=0)
    path(cr,[(-50,-2),(-54,-40),(-18,-72),(30,-66),(50,-36),(46,-14),(6,-22),(-22,-8),(-30,22),(-58+w(4)*.4,62),(-76+w(5),50),(-60,20)]); paint(cr,sh(WRAP,(.55+.25*R.random())*dark),lw=3,lo=.6); stroke(cr,[(-44,-28),(0,-44),(44,-34)],sh(WRAP,.4),4,.7)
    if ra: stroke(cr,[(28,-70),(50,-38),(48,-8)],rim,4,ra); 
    cr.restore()
def back(cr,x,y,s,t,c='3A4654',seed=0,walk=0.,turn=0.,lean=0.,wind=.4,dark=1.,raise_=0.):
    """a man from behind, full figure"""
    c=sh(h(c),dark); cr.save(); cr.translate(x,y); cr.scale(s,s); p=t*5.6+seed; b=abs(math.sin(p))*8*walk; w=lambda k:wind*(12*math.sin(t*5+k+seed)+7*math.sin(t*8.7+k))
    soft(cr,0,4,130,18,a=.5)
    for q in(-1,1): up=max(0,q*math.sin(p))*30*walk; limb(cr,(q*30,-200),(q*34,-110-up*.4),(q*34,-20-up),(62,50,34),sh(c,.5),3); path(cr,[(q*34-22,-26-up),(q*34+22,-26-up),(q*34+25,2-up),(q*34-25,2-up)],ten=.3); paint(cr,h('241E1C'),lw=2.6)
    cr.translate(0,-b); cr.rotate(lean+.012*math.sin(t*1.4+seed))
    if raise_: limb(cr,(84,-430),(140,-470-40*raise_),(168,-540-80*raise_),(62,48,34),sh(c,1.1),3); ell(cr,169,-552-80*raise_,15,17); paint(cr,sh(SK,.6*dark),lw=3)
    path(cr,[(-34,-474),(-96,-444),(-116,-330),(-122,-200),(-142+w(0),-96+w(1)*.3),(-40,-84),(50+w(2)*.4,-88),(138+w(1),-100),(122,-200),(116,-330),(96,-444),(34,-474)],ten=.45); paint(cr,c,lw=3.6,lo=.5)
    for P in([(-52,-430),(-66,-280),(-84+w(0)*.5,-120)],[(10,-440),(2,-280),(8,-110)],[(66,-424),(70,-280),(86+w(1)*.5,-120)]): stroke(cr,P,sh(c,.62),5,.6)
    cr.translate(turn*8,-524); path(cr,[(0,-76),(52,-64),(72,-14),(62,36),(40,60),(0,66),(-40,60),(-62,36),(-72,-14),(-52,-64)]); k=.6+.3*rnd(seed).random(); paint(cr,sh(WRAP,k*dark),lw=3.4,lo=.55)
    for P in([(-66,-20),(0,-46),(62,-30)],[(-64,12),(0,-14),(68,0)]): stroke(cr,P,sh(WRAP,k*.62*dark),4.5,.8)
    path(cr,[(-10,40),(26,46),(34+w(2)*.6,110),(16+w(3),150),(-12+w(2)*.8,120)]); paint(cr,sh(WRAP,k*.85*dark),lw=3)
    cr.restore()
def jassasa(cr,x,y,s,t,lean=0.,up=1.,speak=0.,k=1.):
    """a great uneven mass of hair seen against the light; no front, no back, no face, no limbs: as far as the hadith goes"""
    br=math.sin(t*1.1); cr.save(); cr.translate(x,y); cr.scale(s,s*(.30+.70*up)); cr.rotate(lean); soft(cr,0,10,470,60,a=.75)
    O=[(-440,14),(-452,-80),(-420,-190),(-346,-282-4*br),(-244,-330-6*br),(-140,-338-8*br),(-56,-372-9*br),(14,-448-11*br),(98,-512-13*br),(190,-512-12*br),(266,-452-9*br),(312,-350),(330,-220),(356,-96),(388,14)]
    path(cr,O+[(0,26)],ten=.5); g=cairo.LinearGradient(0,-560,0,20); g.add_color_stop_rgb(0,*sh(h('2E201C'),k)); g.add_color_stop_rgb(1,*sh(h('0E0A0C'),k)); cr.set_source(g); cr.fill()
    def top(x0):
        for (a,b),(c,d) in zip(O,O[1:]):
            if min(a,c)<=x0<=max(a,c) and a!=c: return b+(d-b)*(x0-a)/(c-a)
        return 0
    for i in range(760):
        q=rnd(i*13+5); u=q.random(); x0=lerp(-444,384,u); yt=top(x0); v=q.random()**1.15; y0=lerp(yt+4,-20,v); L=70+150*q.random(); c0=x0/350; sw=(9*math.sin(t*1.6+x0*.012+v*3)+5*math.sin(t*2.7+i)+speak*8*math.sin(t*15+x0*.03))
        edge=cl(1-(y0-yt)/90); side=cl((c0+.2)*1.2); c=mix(h('150E0F'),h('7A4E36'),.06+.26*q.random()*(1-v)+.40*edge*side); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        path(cr,[(x0,y0),(x0+c0*26+sw*.5,y0+L*.5),(x0+c0*34+sw,min(18+26*q.random(),y0+L))],False); cr.set_source_rgba(*sh(c,k),.9); cr.set_line_width(2.2+3.2*q.random()); cr.stroke()
    for i in range(90): q=rnd(i+900); x0=lerp(-430,370,q.random()); yt=top(x0); a=-.5+q.random()*1.; stroke(cr,[(x0,yt+10),(x0+26*a+3*math.sin(t*2+i),yt-10-10*q.random()),(x0+(46+20*q.random())*a+8*math.sin(t*1.8+i),yt-4+26*q.random())],sh(mix(h('3A2820'),h('E08A55'),cl(.2+x0/500)),k),2.4,.8)      # stray hairs catch the light
    cr.restore()
def chain(cr,a,b,sag,t,n=14,s=1.,k=1.,amp=4):
    P=[]
    for i in range(n+1): u=i/n; P.append((lerp(a[0],b[0],u)+amp*math.sin(t*2.2+u*5)*math.sin(u*math.pi),lerp(a[1],b[1],u)+sag*4*u*(1-u)))
    for i in range(n):
        (x0,y0),(x1,y1)=P[i],P[i+1]; an=math.atan2(y1-y0,x1-x0); L=math.hypot(x1-x0,y1-y0); cr.save(); cr.translate((x0+x1)/2,(y0+y1)/2); cr.rotate(an)
        if i%2==0: ell(cr,0,0,L*.70,11*s); cr.set_source_rgb(*sh(h('14161C'),1)); cr.set_line_width(13*s); cr.stroke(); ell(cr,0,0,L*.70,11*s); cr.set_source_rgb(*sh(h('7E7F86'),k)); cr.set_line_width(7.5*s); cr.stroke(); cr.new_path(); cr.move_to(-L*.4,-12*s); cr.line_to(L*.3,-12*s); cr.set_source_rgba(1,.75,.45,.7*k); cr.set_line_width(2.4*s); cr.stroke()
        else: rr(cr,-L*.66,-5*s,L*1.32,10*s,5*s); cr.set_source_rgb(*h('14161C')); cr.fill_preserve(); cr.set_source_rgb(*sh(h('6A6B72'),k)); cr.fill()
        cr.restore()
GS=h('6A412E')
def giant(cr,x,y,s,t,head=0.,lean=0.,fl=1.,mo=0.,rimk=1.,word=0.):
    """the chained man: a huge bowed shape, almost all in the dark; only edges and iron take the light. No face."""
    b=7*math.sin(t*1.25); g=h('33231C'); hy=lerp(-196,-268,head)-b; cr.save(); cr.translate(x,y+24*lean); cr.scale(s*(1+.05*lean),s*(1+.05*lean)); soft(cr,0,330,620,60,a=.8)
    for q in(-1,1): path(cr,[(q*60,200),(q*210,120),(q*330,70),(q*372,120),(q*350,250),(q*366,340),(q*230,340),(q*210,250),(q*90,300)]); paint(cr,sh(g,.85),lw=0,hi=1.3,lo=.5)
    path(cr,[(-70,-220-b),(-190,-196-b),(-282,-120-b),(-300,-10),(-232,110),(-206,320),(206,320),(232,110),(300,-10),(282,-120-b),(190,-196-b),(70,-220-b)],ten=.48); paint(cr,g,lw=0,hi=1.5,lo=.5)
    L=(1,.60,.28); stroke(cr,[(-84,-216-b),(-192,-192-b),(-280,-116-b),(-298,-14)],L,7,.85*fl*rimk); stroke(cr,[(200,-190-b),(280,-118-b)],(.55,.66,1),4,.35)
    for q in(-1,1): limb(cr,(q*262,-96-b),(q*318,84),(q*96,-118-b),(120,104,74),sh(g,1.15 if q<0 else .8),0,open_=0)
    pass
    # head: wrapped in hair and darkness; only the forehead is bare, with the word on it
    S_=[(0,hy-128),(74,hy-112),(116,hy-54),(128,hy+30),(140,hy+120),(96,hy+176),(0,hy+190),(-96,hy+176),(-140,hy+120),(-128,hy+30),(-116,hy-54),(-74,hy-112)]
    path(cr,S_); cr.set_source_rgb(*h('0D0908')); cr.fill()
    cr.save(); path(cr,[(0,hy-112),(52,hy-98),(82,hy-58),(80,hy-14),(40,hy-4),(0,hy-1),(-40,hy-4),(-80,hy-14),(-82,hy-58),(-52,hy-98)],ten=.5); cr.clip(); gg=cairo.LinearGradient(-90,hy-100,96,hy-30); f_=.72+.28*fl; gg.add_color_stop_rgb(0,.60*f_,.36*f_,.22*f_); gg.add_color_stop_rgb(.5,.40*f_,.235*f_,.15*f_); gg.add_color_stop_rgb(1,.16,.105,.085); cr.set_source(gg); cr.paint()
    for yy_,w_ in((-92,40),(-80,58)): stroke(cr,[(-w_,hy+yy_+5),(0,hy+yy_),(w_,hy+yy_+5)],(.14,.07,.05),2.4,.45)
    gg=cairo.LinearGradient(0,hy-34,0,hy-2); gg.add_color_stop_rgba(0,.05,.035,.03,0); gg.add_color_stop_rgba(1,.05,.035,.03,1); cr.set_source(gg); cr.rectangle(-140,hy-34,280,60); cr.fill(); cr.restore()
    k_=.86+.14*math.sin(t*2.3); htext(cr,1.5,hy-52.5,'كافر',53,'1A0503',.9,'Amiri-Bold','mm',True); htext(cr,0,hy-54,'كافر',53,'FF7A30',k_,'Amiri-Bold','mm',True); cr.set_operator(cairo.OPERATOR_ADD); glow(cr,0,hy-54,92,h('FF5A1E'),.20*k_); cr.set_operator(cairo.OPERATOR_OVER)
    for i in range(240):          # hair: one parting, falling past the face and closing under the brow
        q=rnd(i+12); sd=1 if i%2 else -1; v=q.random(); x0=sd*(2+16*v); y0=hy-124+9*v; fr=q.random(); x1=sd*lerp(78,124,fr); y1=hy-46+20*q.random(); x2=sd*lerp(10 if fr<.42 else 74,142,fr**.8)+5*math.sin(t*1.2+i*.3); y2=hy+lerp(40,196,q.random()**.6); lit=cl(.05+.55*(sd<0)*fr*q.random()*fl); c=mix(mix(h('120C0B'),h('9A6240'),lit),h('44587C'),.30*(sd>0)*fr*q.random())
        stroke(cr,[(x0,y0),(x1,y1),(sd*lerp(66,132,fr),hy+22),(x2,y2)],c,2.4+2.6*q.random(),.97)
    for i in range(120):          # beard and loose hair close the lower face completely
        q=rnd(i+500); x0=lerp(-78,78,q.random()); y0=hy+4+24*q.random(); c=mix(h('0D0807'),h('7A4A30'),cl(.22*max(0,-x0/80)*q.random()*fl)); stroke(cr,[(x0,y0),(x0*1.08,y0+70),(x0*.86+5*math.sin(t*1.1+i),y0+130+70*q.random())],c,3+3*q.random(),.97)
    rr(cr,-92,-150-b,184,34,14); paint(cr,h('3C3D44'),lw=3,hi=1.9,lo=.4)
    for q in(-1,1):
        cr.save(); cr.translate(q*134,-92-b); cr.rotate(q*.75); rr(cr,-20,-44,40,88,12); paint(cr,h('3C3D44'),lw=3,hi=2.0,lo=.4); cr.restore(); chain(cr,(q*134,-60-b),(q*30,-132-b),50,t*1.3+q,12,.95,.75*fl+.25); chain(cr,(q*150,-70-b),(q*300,330),40+14*math.sin(t*.9+q),t+q,17,1.0,.7*fl+.2)
        rr(cr,q*296-60,250,120,34,12); paint(cr,h('3C3D44'),lw=3,hi=1.9,lo=.4)
    cr.restore()
NHK=json.load(open(MV+'/noto_hands.json'))
# ------------------------------------------------ weather, water, fire
_FG=None; _L={}
def fog(cr,t,y,hh,a,c=(.62,.55,.52),sp=24,seed=0):
    global _FG
    if _FG is None:
        r=np.random.default_rng(2); n=sum(cv2.resize(r.normal(0,1,(5*2**k,20*2**k)).astype(np.float32),(1920,300),interpolation=cv2.INTER_CUBIC)*.55**k for k in range(4)); n=np.clip(n*.32+.45,0,1); n=np.concatenate([n,n[:,::-1]],1); e=np.sin(np.linspace(0,math.pi,300))[:,None]**1.3; _FG=(n*e).astype(np.float32)
    A=np.zeros((300,3840,4),np.uint8); m=_FG*255; 
    for i in range(3): A[...,i]=m*c[2-i]
    A[...,3]=m; key=('fog',c)
    if key not in _L: _L[key]=A.copy(order='C'); _L[(key,'s')]=cairo.ImageSurface.create_for_data(_L[key],cairo.FORMAT_ARGB32,3840,300)
    off=(t*sp+seed*700)%3840
    for k in(0,1): cr.save(); cr.translate(-off+k*3840,y); cr.scale(1,hh/300); cr.set_source_surface(_L[(key,'s')],0,0); cr.paint_with_alpha(a); cr.restore()
def waves(cr,t,y,amp,c,k=1.,sp=1.,foam=.5,seed=0,y1=1400):
    f=lambda x: y-amp*(.62*math.sin(x*.0052*k+t*1.5*sp+seed)+.28*math.sin(x*.0117*k-t*1.1*sp+seed*2)+.10*math.sin(x*.031*k+t*2.6*sp))
    X=range(-340,2300,16); cr.new_path(); cr.move_to(-340,y1); [cr.line_to(x,f(x)) for x in X]; cr.line_to(2300,y1); cr.close_path(); c=h(c) if isinstance(c,str) else c
    g=cairo.LinearGradient(0,y-amp,0,y+amp+260); g.add_color_stop_rgb(0,*sh(c,1.5)); g.add_color_stop_rgb(.3,*c); g.add_color_stop_rgb(1,*sh(c,.45)); cr.set_source(g); cr.fill()
    cr.new_path(); [cr.line_to(x,f(x)) for x in X]; cr.set_source_rgba(*sh(mix(c,(1,1,1),.55),1),foam); cr.set_line_width(5); cr.stroke()
    for i in range(34):
        r=rnd(i+seed*50); x=(r.random()*2700+t*40*sp*(1 if seed%2 else -1))%2700-340; d=20+90*r.random(); yy=f(x)+d; L=40+90*r.random(); stroke(cr,[(x,yy),(x+L*.5,yy-6-amp*.05),(x+L,yy+3)],mix(c,(1,1,1),.35),3+3*r.random(),foam*.55)
    return f
def rain(cr,t,a=.5,n=170):
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): r=rnd(i+900); v=1900+900*r.random(); x=(r.random()*2500-t*v*.28)%2500-200; y=(r.random()*1300+t*v)%1300-100; L=34+50*r.random(); cr.new_path(); cr.move_to(x,y); cr.line_to(x-L*.28,y+L); cr.set_source_rgba(.8,.92,1,a*(.3+.7*r.random())); cr.set_line_width(1.6+1.6*r.random()); cr.stroke()
def flash(t,T): return max([0]+[math.exp(-(t-x)*7)*(1 if not .09<t-x<.15 else .25) for x in T if 0<=t-x<.8])
def bolt(cr,x,y,t,T,seed=1):
    k=flash(t,T)
    if k<.05: return
    r=rnd(seed); P=[(x,y)]
    for i in range(9): P.append((P[-1][0]+(r.random()-.45)*110,P[-1][1]+40+34*r.random()))
    for w,c,a in((26,(.6,.8,1),.25),(9,(.85,.93,1),.8),(4,(1,1,1),1)): cr.new_path(); [cr.line_to(*p) for p in P]; cr.set_source_rgba(*c,a*k); cr.set_line_width(w); cr.stroke(); cr.new_path(); [cr.line_to(*p) for p in [P[4],(P[4][0]+70,P[4][1]+60),(P[4][0]+96,P[4][1]+130)]]; cr.set_line_width(w*.6); cr.stroke()
    glow(cr,x,y+160,900,(.7,.85,1),.35*k)
def cloudbank(cr,t,key,c,y,n=16,sp=20,sc=1.4,a=1.):
    def f(c2):
        for i in range(n):
            r=rnd(i+31); x=-300+i*2520/n; yy=y+r.random()*120
            for j in range(9): q=rnd(i*20+j); ell(c2,x+(q.random()-.5)*340*sc,yy+(q.random()-.5)*90*sc,(70+80*q.random())*sc,(34+36*q.random())*sc); c2.set_source_rgba(*sh(h(c),.75+.5*q.random()),.75); c2.fill()
    d=40*math.sin(t*sp*.004)+((t*sp)%200-100)*.0; lay(cr,key,f,blur=14,dx=d+t%60*sp*.12-40,a=a)
def fire(cr,x,y,s,t):
    fl=1+.12*math.sin(t*13)+.08*math.sin(t*23.7); glow(cr,x,y-40*s,520*s*fl,h('FF9A3C'),.55)
    for c,k,a in(('D9481C',1,.95),('FF9030',.74,1),('FFD76A',.46,1),('FFF6CF',.22,1)):
        w=34*s*k; H_=130*s*k*fl; d=8*s*math.sin(t*9); path(cr,[(x-w,y),(x-w*1.1,y-H_*.4),(x-w*.3+d*.5,y-H_*.72),(x+d,y-H_),(x+w*.5+d*.4,y-H_*.66),(x+w*1.1,y-H_*.34),(x+w,y)]); cr.set_source_rgba(*h(c),a); cr.fill()
    return fl
def embers(cr,t,x,y,n=24,sp=520,c=(1,.6,.25)):
    for i in range(n): r=rnd(i+60); u=(r.random()+t*(.10+.14*r.random()))%1; ell(cr,x+(r.random()-.5)*sp+40*math.sin(t*1.3+i),y-u*760,2+3*r.random(),2+3*r.random()); cr.set_source_rgba(*c,.9*(1-u)*(.5+.5*math.sin(t*6+i))); cr.fill()
# ------------------------------------------------ sets
def ship(cr,x,y,s,t,rock,men=1,torn=False,oars=False):
    cr.save(); cr.translate(x,y); cr.rotate(rock); cr.scale(s,s); w=h('5E4330'); sw=math.sin(t*2.1)*14
    limb(cr,(20,-40),(22,-330),(20,-620),(26,22,16),h('3E2C20'),4)
    path(cr,[(-330+sw,-570),(-60,-640),(330+sw*.4,-560),(372+sw*2,-380),(300+sw*1.4,-170),(60+sw*2,-120),(-250+sw*1.6,-170),(-330+sw*2,-360)],ten=.5); paint(cr,h('A58A63'),lw=5,hi=1.1,lo=.45)
    for i in range(7): xx=-270+i*96; stroke(cr,[(xx,-580+abs(i-3)*6),(xx+26+sw*2,-370),(xx+6+sw*1.5,-156)],h('5C4630'),5,.5)
    for i in range(2): stroke(cr,[(-330+sw*1.5,-440+i*130),(10+sw*2,-400+i*130),(370+sw*1.8,-430+i*130)],h('5C4630'),5,.4)
    stroke(cr,[(-350+sw,-570),(0,-640),(350+sw*.4,-560)],h('3A281C'),16); [stroke(cr,[(20,-620),(q*300,-250),(q*(470 if q>0 else 440),-70)],h('1E1714'),4) for q in(-1,1)]
    for i in range(men):
        xx=(-150 if men==1 else -330)+i*104+14*math.sin(i*5); man(cr,xx,-6,.40,t+i*.5,d=1 if i%2 else -1,seed=i+3,lean=-rock*1.2+.08*math.sin(t*2+i),arm=((60,20) if i%3==0 else (80,-70) if i%3==1 else (40,90)),c=('4F7C86' if men==1 else ('3E4A56','54423A','3A4A40')[i%3]),wind=1.6,rim=(.7,.9,1),ra=.5)
    path(cr,[(-560,-150),(-480,-60),(-300,-30),(200,-30),(420,-60),(580,-190),(600,-170),(500,20),(330,120),(0,150),(-330,120),(-500,10)],ten=.45); paint(cr,w,lw=6,hi=1.15,lo=.40)
    for i in range(4): stroke(cr,[(-505+i*28,-30+i*36),(0,0+i*36),(500-i*32,-38+i*36)],sh(w,.55),5,.8)
    for i in range(11): ell(cr,-380+i*76,6+6*abs(i-5)*-.4,7,7); cr.set_source_rgb(*sh(w,.4)); cr.fill()
    fl=.8+.2*math.sin(t*11); glow(cr,-520,-190,150,h('FFB050'),.8*fl); rr(cr,-534,-214,28,44,8); cr.set_source_rgb(*h('FFD98A')); cr.fill()
    cr.restore()
def storm(cr,t,u):
    T=(69.9,71.2,72.3); fl=flash(t,T); vg(cr,-400,-300,2720,900,mix(h('0C1420'),h('9FC3E0'),fl*.6),mix(h('27424E'),h('CFE4F0'),fl*.5)); cloudbank(cr,t,'stc','22303C',60,18,60,1.7); bolt(cr,1430,-10,t,T,3); bolt(cr,420,-40,t,T[1:2],8)
    waves(cr,t,640,44,'1C4450',1.1,1.3,.3,1); fy=waves(cr,t,700,60,'1E5462',.9,1.5,.35,2)
    y=700-60*math.sin(960*.0047+t*2.25+2); r=.13*math.sin(t*1.7); ship(cr,930+30*math.sin(t*.8),lerp(y,720,.4),.92,t,r); waves(cr,t,850,84,'16505E',.8,1.7,.6,3)
    for i in range(26): q=rnd(i); v=(t*1.6+q.random())%1; ell(cr,560+i*30+160*v*(q.random()-.5),810-260*v*(1-v)*4*q.random(),3+7*q.random(),3+7*q.random()); cr.set_source_rgba(.9,.97,1,.8*(1-v)); cr.fill()
    waves(cr,t,1010,90,'0F3844',.65,1.9,.6,4); rain(cr,t,.6)
    if fl: add(cr,1100,100,1800,'BFE0FF',.35*fl)
def deckset(cr,t,a,b,sea,roll):
    vg(cr,-400,-300,2720,800,a,b); waves(cr,t,640,26,sea,1.2,.9,.4,5); waves(cr,t,720,30,sh(h(sea),.8),1,.9,.4,6)
    cr.save(); cr.translate(960,900); cr.rotate(roll); cr.translate(-960,-900)
    for xx in(330,1500): limb(cr,(xx,700),(xx+6,200),(xx+10,-300),(40,38,34),h('3E2C20'),4); [stroke(cr,[(xx+4,-200),(xx+q*170,300),(xx+q*260,760)],h('1C1512'),7) for q in(-1,1)]
    for i in range(3): rect(cr,-300,742+i*112,2600,108,sh(h('5E4330'),1.1-.16*i)); rect(cr,-300,742+i*112,2600,7,sh(h('5E4330'),1.5-.2*i)); rect(cr,-300,846+i*112,2600,6,'1C1410')
    cr.restore()
def knots(cr,t,n,y=872,tie=0.):
    """the counting rope across the front, n knots so far"""
    f=lambda x:y+26*math.sin((x-200)/1520*math.pi)+5*math.sin(t*1.6+x*.004); c=h('B4935E'); P=[(x,f(x)) for x in range(-60,2000,60)]; stroke(cr,[(x,yy+9) for x,yy in P],(0,0,0),34,.4); stroke(cr,P,sh(c,.4),36); stroke(cr,P,c,28)
    for x in range(-50,1980,24): yy=f(x); stroke(cr,[(x-7,yy+12),(x+1,yy),(x+9,yy-12)],sh(c,.62),5,.9)
    for i in range(int(n)):
        x=160+i*(1600/29) if n>12 else 330+i*130; yy=f(x); pk=spring((n-int(n))*2) if i==int(n)-1 and n!=int(n) else 1; r=(22 if n>12 else 30)
        ell(cr,x,yy,r*1.0,r*1.12,.3); paint(cr,c,lw=4,lo=.55); [stroke(cr,[(x-r*.75,yy+k*r*.5-5),(x,yy+k*r*.5+6),(x+r*.75,yy+k*r*.5-5)],sh(c,.55),4.5,.9) for k in(-.8,0,.8)]
def count(cr,t,u):
    """he looks out to sea; then only the rope: one knot after another pulls tight while the light runs over the deck"""
    n=1 if t<73.2 else lerp(2,10,seg(t,73.2,74.2)) if t<74.3 else lerp(10,29.6,cl((t-74.3)/2.3)) if t<76.7 else 30
    d=.5+.5*math.sin((t-72.1)*2.1-.6); a=mix(h('101A34'),h('5E93B4'),d); b=mix(h('33324E'),h('E8B67C'),d); cr.save(); pull=abs(math.sin(t*5.2))**.6
    if t<74.2:
        cam(cr,1.0+.03*(t-72.1),960,560); deckset(cr,t,a,b,'2C6472' if d>.5 else '1C4252',.035*math.sin(t*1.4)); sailor(cr,960+10*math.sin(t*1.7),420,1.28,t,wind=.8,turn=-.55+.1*math.sin(t*.7),pitch=.15,look=(-.8,.15),lid=.26,brow=(-5,-2),smile=-.2); knots(cr,t,n,900)
    else:
        u2=(t-74.2)/3.8; cam(cr,2.0,lerp(560,1380,io(u2)),880); deckset(cr,t,a,b,'2C6472' if d>.5 else '1C4252',.02*math.sin(t*1.4)); knots(cr,t,n,884-9*pull); x=min(1760,160+int(n)*(1600/29)); y=890+5*math.sin(t*1.6+x*.004)
        if pull>.6: [stroke(cr,[(x+q*(34+8*k),y-30-8*k),(x+q*(46+12*k),y-40-9*k)],(1,.93,.75),3,.6*(pull-.6)/.4) for q in(-1,1) for k in range(2)]
    cr.restore(); mul(cr,mix(h('6E79AE'),h('FFECD2'),d))
def seaisle(cr,t,k,dusk=1.):
    vg(cr,-400,-300,2720,690,'5A2A44','F58A3C'); sunball(cr,520,560,74,.95,'FFB860'); cloudbank(cr,t,'duskc','A84A3E',130,12,16,1.2,.75)
    cr.save(); cr.translate(1230,640); cr.scale(k,k); path(cr,[(-420,20),(-330,-60),(-210,-110),(-120,-230),(-30,-290),(70,-210),(160,-190),(250,-90),(390,-30),(460,20)],ten=.35); paint(cr,h('2E1D30'),lw=0,hi=1.5,lo=.6); rect(cr,-44,-352,40,80,'241726'); rect(cr,-4,-322,52,50,'241726'); glow(cr,-18,-296,70,h('FFB050'),.9); rect(cr,-24,-306,10,18,'FFD98A'); cr.restore()
    waves(cr,t,650,12,'8A3E4A',1.6,.7,.5,7); waves(cr,t,720,18,'5C2E46',1.3,.8,.45,8)
    for i in range(22): q=rnd(i+11); yy=660+i*17; w=(30+60*q.random())*(1+i*.05); stroke(cr,[(520-w+14*math.sin(t*3+i),yy),(520+w+14*math.sin(t*3+i),yy+1)],(1,.78,.45),5,.5)
def land(cr,t,u):
    seaisle(cr,t,lerp(.62,.86,u)); fog(cr,t,470,260,.5,(.9,.55,.45))
    cr.save(); cr.translate(960,980); cr.rotate(.02*math.sin(t*1.3)); cr.translate(-960,-980)
    path(cr,[(-200,900),(400,860),(960,846),(1500,860),(2120,900),(2120,1300),(-200,1300)],ten=.4); paint(cr,h('4A3226'),lw=6,lo=.5); stroke(cr,[(-200,896),(960,842),(2120,896)],h('A8683E'),9,.8); [stroke(cr,[(-200,950+i*50),(960,900+i*50),(2120,950+i*50)],h('2A1B16'),5,.8) for i in range(4)]
    k=seg(t,79.2,79.9); 
    back(cr,800,1290,1.6,t,'4F7C86',1,turn=.4,dark=.72); cr.restore()
    mul(cr,'FFE0D0')
def face_land(cr,t,u):
    """side on: he lifts his head from the rope and sees it"""
    vg(cr,-400,-300,2720,900,'4A2440','E87E38'); cloudbank(cr,t,'duskc','A84A3E',130,12,16,1.2,.75); waves(cr,t,760,20,'6A3448',1.2,.8,.4,8); k=seg(t,78.4,79.1)
    cr.save(); cr.translate(1680,770); cr.scale(.34,.34); path(cr,[(-420,20),(-330,-60),(-210,-110),(-120,-230),(-30,-290),(70,-210),(160,-190),(250,-90),(390,-30),(460,20)],ten=.35); cr.set_source_rgba(*h('3A2036'),.95*k); cr.fill(); cr.restore()
    sailor(cr,700+40*k,lerp(510,430,k),1.6+.05*u,t,wind=1.1,turn=lerp(.35,.82,k),pitch=lerp(.75,-.12,k),look=(lerp(.2,.95,k),lerp(.7,-.1,k)),lid=.35*(1-k),es=1.0+.12*k,brow=(5*k,8*k),smile=-.05+.1*k,mo=.16*seg(t,79.0,79.5)); add(cr,1640,560,900,'FF9A50',.4); mul(cr,'F2CFC0')
def rowing(cr,t,u):
    """from inside the boat: our sailor at the bow, the oars dipping on both sides, the island growing"""
    seaisle(cr,t,1.15+.35*u); W0=2.7; cr.save(); cr.translate(960,900); cr.rotate(.022*math.sin(t*1.5)); cr.translate(-960,-900+8*math.sin(t*1.9))
    for row,(y,k) in enumerate(((800,.8),(905,1.05),(1010,1.3))):
        for q in(-1,1):
            p=t*W0+(.0,.42,-.3)[row]+(0 if q>0 else .22); dip=max(0,math.cos(p)); st=math.sin(p); gx=960+q*(250+row*105); ex=gx+q*(330*k+50*st); ey=y+lerp(-46,74,dip)*k; hx_=gx-q*80; hy=y-34*k-14*dip
            for w,c in((19*k,h('20140F')),(12*k,h('8A5E3C'))): stroke(cr,[(hx_,hy),(ex,ey)],c,w)
            an=math.atan2(ey-hy,ex-hx_); ell(cr,ex+30*k*math.cos(an),ey+30*k*math.sin(an),56*k,15*k,an); paint(cr,h('8A5E3C'),lw=4)
            if dip>.15: ell(cr,ex+q*20,ey+16,(80*dip+20)*k,(10*dip+3)*k); cr.set_source_rgba(1,.82,.68,.75*dip); cr.fill(); [(ell(cr,ex+(j-4)*17*k,ey-40*dip*abs(math.sin(j*2.3+t*5)),5,6),cr.set_source_rgba(1,.9,.8,.85*dip),cr.fill()) for j in range(9)]
            else: [(ell(cr,ex+q*j*10,ey+24+((t*3+j*.37)%1)*80,3,6),cr.set_source_rgba(1,.9,.8,.7*(1-((t*3+j*.37)%1))),cr.fill()) for j in range(5)]
    path(cr,[(960,690),(1120,790),(1300,960),(1430,1300),(490,1300),(620,960),(800,790)],ten=.45); paint(cr,h('3A261C'),lw=8,hi=1.6,lo=.5); path(cr,[(960,752),(1080,830),(1230,990),(1330,1300),(590,1300),(690,990),(840,830)],ten=.45); cr.set_source_rgb(*h('1E1310')); cr.fill()
    for y,w in((850,230),(965,470)): rect(cr,960-w/2,y,w,26,'5A3E2A'); rect(cr,960-w/2,y,w,5,'9A6A44')
    back(cr,960,1330,1.35,t,'4F7C86',1,dark=.62,lean=.03*math.sin(t*1.5)); cr.restore(); fog(cr,t,520,300,.45,(.95,.6,.5)); mul(cr,'F6D4C4')
def beachset(cr,t,k=1.,mon=False):
    vg(cr,-400,-300,2720,800,'3A2340','D8693E'); sunball(cr,360,520,66,.8,'FF9A50'); cloudbank(cr,t,'bc','7E3A40',120,12,14,1.3,.8)
    ridge(cr,600,170,'4A2C42',13); fog(cr,t,400,330,.8,(.78,.46,.42)); ridge(cr,700,90,'38243A',17)
    vg(cr,-400,700,2720,1400,'5A3A3C','1E1420'); waves(cr,t*.7,790,8,'7E3E48',2,.6,.8,12,y1=880); rect(cr,-400,815,2720,600,'4A3036'); vg(cr,-400,815,2720,1300,'5E3E3E','22161F')
    for i in range(46): q=rnd(i+3); x=q.random()*2300-200; y=840+q.random()*250; ell(cr,x,y,10+34*q.random(),5+10*q.random()); cr.set_source_rgba(*h('1C121A'),.6); cr.fill()
def beach(cr,t,u):
    """their own boat, pulled up; footprints; then the dark heap ahead breathes and rises"""
    r=seg(t,88.4,90.6); beachset(cr,t); cam_=1+.10*io(u); cr.save(); cam(cr,cam_,1250,760)
    for i in range(13): x=120+i*62; y=1000-i*9+(i%2)*26; a=cl((t-86.75)*5-i*.45); ell(cr,x,y,19,8,-.15); cr.set_source_rgba(.07,.04,.07,.75*a); cr.fill()
    cr.save(); cr.translate(150,960); cr.rotate(-.10); path(cr,[(-330,-90),(-250,0),(0,24),(230,0),(330,-110),(346,-90),(250,90),(0,130),(-240,90)],ten=.45); paint(cr,h('3A2620'),lw=6,hi=1.6,lo=.35); [stroke(cr,[(-260,24+i*32),(0,52+i*32),(256,20+i*32)],h('1C1210'),5,.8) for i in range(2)]; cr.restore()
    jassasa(cr,1290,915,.98+.02*math.sin(t*1.1),t,lean=.03*math.sin(t*.8),up=.16+.03*math.sin(t*2.4)+.84*r); fog(cr,t,610,330,.9,(.62,.38,.40),30); fog(cr,t,810,200,.55,(.5,.33,.38),50,1); cr.restore()
    k=seg(t,90.2,90.7); 
    if t>89.6: back(cr,lerp(120,330,seg(t,89.6,90.3))-34*k,1330,1.75,t,'3E6670',1,turn=1.2,lean=-.06*k,dark=.5,wind=.7)
    fog(cr,t,900,260,.55,(.45,.3,.38),70,2); mul(cr,'E4C6D0')
def speaks(cr,t,u):
    sp=vo(t,95.0,97.0); beachset(cr,t); sh_=2.5*sp*math.sin(t*40)
    if t<94.9:          # his face first, the thing only as a shadow falling over him
        k=seg(t,93.6,94.6); sailor(cr,960+2*math.sin(t*33)*k,500,1.72,t,wind=.5,turn=.5,look=(.8,-.75*k),es=1.0+.2*k,brow=(10*k,4*k),smile=-.3,pitch=-.22*k,mo=.10*k); g=cairo.LinearGradient(1920,0,500,0); g.add_color_stop_rgba(0,.03,.01,.03,.92*k); g.add_color_stop_rgba(1,.03,.01,.03,0); cr.set_source(g); cr.paint()
        for i in range(30): q=rnd(i+3); x=1500+q.random()*460-120*k; stroke(cr,[(x,-40),(x+20*math.sin(t*2+i),260+200*q.random()),(x-30+26*math.sin(t*1.7+i),480+360*q.random())],h('140D0E'),5+6*q.random(),.95*k)
    else:
        cam(cr,1.04+.10*u+.01*sp,960,560); cr.translate(sh_,0); jassasa(cr,980,1180,1.62,t,lean=.03*math.sin(t*.9),up=1+.02*sp,speak=.2+sp,k=.8); fog(cr,t,560,300,.5,(.66,.42,.42),40); fog(cr,t,900,300,.85,(.36,.25,.32),60,1)
    mul(cr,'E4C6D0')
def ask(cr,t,u):
    beachset(cr,t); fog(cr,t,640,300,.6,(.7,.45,.44))
    k=seg(t,99.9,100.5); sailor(cr,900,490,1.5+.05*u,t,wind=.5,turn=.62-.9*k,look=(.8-1.5*k,-.35+.3*k),es=1.1,brow=(9,2),smile=-.25,mo=.12*(1-k),pitch=-.1); fog(cr,t,930,220,.6,(.45,.32,.38),60,1); add(cr,200,500,800,'FF8A50',.22); mul(cr,'F2D6DC')
def monastery(cr,x,y,s,t,door=1.):
    cr.save(); cr.translate(x,y); cr.scale(s,s); c=h('343044'); path(cr,[(-760,420),(-560,200),(-470,60),(-330,0),(330,0),(460,70),(560,220),(800,420)],ten=.25); paint(cr,h('1E1C2A'),lw=5,hi=1.6,lo=.5)
    def blk_(x0,w,hh,k): rect(cr,x0,-hh,w,hh+6,sh(c,k)); vg(cr,x0,-hh,w*.35,0,(0,0,0),(0,0,0),.25); [rect(cr,x0+j*w/5,-hh-22,w/9,24,sh(c,k)) for j in range(5)]
    blk_(-300,600,250,1.0); blk_(-340,130,400,1.12); blk_(210,120,520,1.2); poly(cr,[(190,-520),(270,-640),(350,-520)],sh(c,.8))
    for i,xx in enumerate((-150,-60,60,150)): arch_(cr,xx,-160,30,74); cr.set_source_rgb(*h('14121E')); cr.fill()
    glow(cr,0,-50,230,h('FF9A3C'),.75*door); arch_(cr,0,0,92,128); cr.set_source_rgb(*mix(h('14121E'),h('FFB050'),door)); cr.fill(); arch_(cr,0,0,92,128); cr.set_source_rgb(*h('12101A')); cr.set_line_width(9); cr.stroke(); arch_(cr,270,-400,26,60); cr.set_source_rgb(*h('FFB050')); cr.fill()
    for i in range(7): w=100+i*44; rect(cr,-w/2+i*10*math.sin(i),6+i*26,w,24,sh(h('4A4458'),1-.07*i)); rect(cr,-w/2+i*10*math.sin(i),6+i*26,w,5,sh(h('C07A4A'),1-.08*i),.7*door)
    cr.restore()
def arch_(cr,x,y,w,hh): cr.new_path(); cr.move_to(x-w/2,y); cr.line_to(x-w/2,y-hh+w/2); cr.arc(x,y-hh+w/2,w/2,math.pi,2*math.pi); cr.line_to(x+w/2,y); cr.close_path()
def night(cr,t):
    vg(cr,-400,-600,2720,900,'0E1428','4A3A5A'); 
    for i in range(80): q=rnd(i+3); ell(cr,q.random()*2200-100,q.random()*520-60,1.4+1.6*q.random(),1.4+1.6*q.random()); cr.set_source_rgba(1,1,1,.4+.4*math.sin(t*2+i)); cr.fill()
    glow(cr,1520,190,420,(.8,.85,1),.35); cr.save(); cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.new_path(); cr.rectangle(1400,60,260,260); cr.new_sub_path(); cr.arc(1498,178,50,0,7); cr.clip(); ell(cr,1520,190,54,54); cr.set_source_rgb(.93,.94,1); cr.fill(); cr.restore()
def pointup(cr,t,u):
    """it tells them where to go; the picture climbs to the lit door"""
    k=seg(t,102.6,104.8); cr.save(); cr.translate(0,lerp(-330,60,k)); night(cr,t); ridge(cr,700,120,'221F36',19); monastery(cr,1100,620,.95,t,.6+.4*math.sin(t*7)*.15+.3*k); fog(cr,t,640,300,.7,(.35,.33,.5),40); vg(cr,-400,1010,2720,1800,'2E2436','120E18')
    jassasa(cr,470,1450,.82,t,lean=.12*seg(t,101.9,102.8),speak=.2+vo(t,101.7,106.2)); man(cr,1350,1420,1.05,t,-1,seed=6,c='4F7C86',arm=(30,100)); fog(cr,t,1250,300,.7,(.4,.33,.46),60,1); cr.restore(); mul(cr,'DCDCF4')
def afraid(cr,t,u):
    night(cr,t); ridge(cr,760,60,'221F36',19); m=0
    sh_x=3*math.sin(t*31); sailor(cr,960+sh_x*.6,490,1.55+.05*u,t,wind=.5,turn=-.3+.5*seg(t,107.5,107.9),look=(-.7+1.3*seg(t,107.5,107.9),0),es=1.18,brow=(13,4),smile=-.4,mo=.12,mw=.8,wob=.6,tt=t); fog(cr,t,900,260,.6,(.35,.33,.5),60,1); add(cr,1700,300,900,'FFA050',.16); mul(cr,'C4CBF0')
def runup(cr,t,u):
    night(cr,t); ridge(cr,700,90,'221F36',23); monastery(cr,1400,560,1.03,t,1); fog(cr,t,560,300,.6,(.35,.33,.5),60)
    path(cr,[(-300,1000),(300,930),(800,860),(1250,770),(2300,740),(2300,1400),(-300,1400)],ten=.3); paint(cr,h('1D1928'),lw=5,hi=1.7,lo=.5)
    x=200+430*(t-109.2); g=lerp(1000,790,cl((x+100)/1500)); man(cr,x,g+10,.72,t,1,run=1,seed=3,c='4F7C86',wind=1.4,rim=(1,.7,.4),ra=.8,dark=.75)
    fog(cr,t,900,300,.8,(.3,.28,.42),120,1); mul(cr,'D4D8F4')
def cell(cr,t,fl):
    vg(cr,-400,-300,2720,1400,'241A1C','120D12')
    def f(c):
        y=-200; j=0
        while y<900:
            x=-300-(70 if j%2 else 0)
            while x<2240: q=rnd(int(x*7+j*131)); w=130+40*q.random(); rr(c,x,y,w-8,72,10); paint(c,sh(h('5A443A'),.62+.4*q.random()),lw=3,hi=1.2,lo=.6); x+=w
            y+=80; j+=1
        vg(c,-300,880,2520,1290,'4A382F','1A1214')
        for i in range(8): stroke(c,[(-300,900+i*i*8),(2220,900+i*i*8)],h('1A1214'),4,.7)
    lay(cr,'cell',f,tex=.35); arch_(cr,1560,470,150,330); cr.set_source_rgb(*h('1A2440')); cr.fill(); arch_(cr,1560,470,150,330); cr.set_source_rgb(*h('1E1614')); cr.set_line_width(20); cr.stroke(); [stroke(cr,[(1560+q,150),(1560+q,468)],h('1E1614'),10) for q in(-36,0,36)]
    cr.new_path(); cr.move_to(1490,470); cr.line_to(1630,470); cr.line_to(1330,1080); cr.line_to(900,1080); cr.close_path(); cr.set_source_rgba(.5,.62,1,.07); cr.fill()
def torch(cr,x,y,s,t): rr(cr,x-12*s,y,24*s,150*s,8*s); paint(cr,h('3E2A1E'),lw=4); path(cr,[(x-34*s,y-6*s),(x+34*s,y-6*s),(x+20*s,y+36*s),(x-20*s,y+36*s)],ten=.2); paint(cr,h('55565E'),lw=4); return fire(cr,x,y,s,t)
def dark(cr,x,y,r,a=.8):
    g=cairo.RadialGradient(x,y,r*.25,x,y,r); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,.02,.01,.03,a); cr.set_source(g); cr.paint()
def inside(cr,t,u):
    """one torch finds the wall, then the iron, then him"""
    if t<114.15:
        cr.save(); cam(cr,1.15+.06*u,700,480); cell(cr,t,1); fl=torch(cr,420+260*seg(t,112.3,114.1),400,1.15,t); add(cr,420+260*seg(t,112.3,114.1),340,900,'FF9A3C',.4); cr.restore(); dark(cr,560+260*seg(t,112.3,114.1),470,820,.96); embers(cr,t,620,760); return
    k=seg(t,114.2,115.6); cr.save(); cam(cr,1.02+.10*k,960,600); cell(cr,t,1); fl=torch(cr,330,360,1.1,t); cr.set_source_rgba(.02,.015,.03,.62); cr.paint(); giant(cr,1000,700,1.04,t,head=0,fl=fl*k); add(cr,330,320,800,'FF9A3C',.30); cr.restore(); dark(cr,760,560,1180,.9); embers(cr,t,420,700)
def raise_(cr,t,u):
    """iron first: the links drag and go tight. Then the head comes up."""
    if t<117.6:
        cell(cr,t,1); cr.set_source_rgba(.02,.015,.03,.70); cr.paint(); k=seg(t,116.5,117.2); path(cr,[(1180,1200),(1120,760),(1200,420),(1420,250),(2100,160),(2100,1200)]); cr.set_source_rgb(*h('140E0D')); cr.fill(); stroke(cr,[(1126,800),(1140,640),(1204,430),(1420,256),(1900,180)],(1,.6,.28),9,.7)
        chain(cr,(120,980),(1330,600),lerp(150,10,spring(t-116.5,1.6,5) if t>116.5 else 0),t*(1+3*k),21,3.2,1,amp=5+14*k*math.exp(-(t-116.5)*2) if t>116.5 else 5); rr(cr,1270,480,150,230,40); paint(cr,h('44454C'),lw=6,hi=2,lo=.4)
        for i in range(26): q=rnd(i); v=cl((t-116.6)*1.3-q.random()*.3); ell(cr,200+1100*q.random(),lerp(960,620,q.random())+420*v*v,4,4); cr.set_source_rgba(.95,.7,.45,.8*(1-v) if v>0 else 0); cr.fill()
        add(cr,250,300,900,'FF9A3C',.32); dark(cr,820,640,1000,.9); return
    k=seg(t,117.6,118.9); cr.save(); cam(cr,1.30+.10*k,960,480); cell(cr,t,1); fl=torch(cr,340,330,1.0,t); cr.set_source_rgba(.02,.015,.03,.60); cr.paint(); giant(cr,980,690,1.14,t,head=k,lean=.5*k,fl=fl); add(cr,340,300,800,'FF9A3C',.30); cr.restore(); dark(cr,780,470,1120,.9); embers(cr,t,380,760)
def answer(cr,t,u):
    cell(cr,t,1); fl=torch(cr,1640,340,1.2,t); k=seg(t,121.9,122.4); sailor(cr,820,500+10*k,1.56,t,wind=.06,turn=.62,look=(.85,-.65+.5*k),pitch=-.2+.22*k,es=1.1,brow=(9,3),smile=-.2,mo=.10*(1-k),lid=.05+.15*k)
    cr.save(); cr.translate(1930,1010); cr.scale(-1,1); path(cr,[(-120,200),(-60,-120),(40,-330),(260,-420),(420,-380),(600,200)]); cr.set_source_rgba(.05,.03,.05,.96); cr.fill(); cr.restore()
    add(cr,1640,300,1000,'FF9A3C',.42*fl); dark(cr,1050,480,1200,.7); embers(cr,t,1500,700)
def begins(cr,t,u):
    cr.save(); cam(cr,1.75+.20*io(u),960,440); cell(cr,t,1); fl=torch(cr,560,250,.8,t); cr.set_source_rgba(.02,.015,.03,.62); cr.paint(); giant(cr,990,690,1.14,t,head=1,lean=1.2*io(u),fl=1.2*fl); add(cr,560,250,600,'FF9A3C',.30); cr.restore(); dark(cr,820,430,1050,.9); embers(cr,t,500,760)
SH=[(69.3,storm),(72.1,count),(78.0,face_land),(79.9,land),(83.85,rowing),(86.75,beach),(93.4,speaks),(97.6,ask),(101.65,pointup),(106.35,afraid),(109.2,runup),(112.25,inside),(116.0,raise_),(119.8,answer),(123.2,begins)]
END=125.5
