from past import *
from words import CAPS,cue,AL
import words,json,subprocess
from PIL import ImageDraw
from durood import boy  # noqa
EVT=lambda t: cl((t-40)/245)
# ---------------------------------------------------------------- home shots
def bgroom(cr,t,ev,kx,ky,k,bl_=9,dx=0):
    """the same room, out of focus, behind a close-up"""
    e=round(ev*8)/8; key=f'rb{e}{bl_}'
    def f(c): room(c,0.,e); lampshade(c,0.); grade(c,e)
    cr.save(); cam(cr,k,kx,ky,dx); lay(cr,key,f,blur=bl_); cr.restore()
def light(cr,ev,k=.27): grade(cr,ev*k,lamp=(960,-60),k=.55)
def two(cr,t,u,rf={},df={},z=(1.,1.05),c=(960,560),items=True,food=False,ph=None,gl=None,extra=None,dk=True,part=1.,pre=None,low=None):
    ev=EVT(t); cr.save(); cam(cr,lerp(z[0],z[1],io(u)),c[0],c[1]); p=14*math.sin(t*.25); room(cr,t,ev,-p); grade(cr,ev)
    ray(cr,rf.pop('x',650) if False else 650,478,1.05,t,**rf); 
    if pre: pre(cr,ev)
    if dk: dad(cr,1235,402,1.12,t,**df)
    if low: low(cr,ev)
    table(cr,par=p*.4)
    gl=950 if gl is None else gl
    if items: glass(cr,gl,862,.95,t)
    if food: plate(cr,640,884,.92,part=part); plate(cr,1250,884,.92)
    if ph is not None: flatphone(cr,ph,880,t)
    if extra: extra(cr,ev)
    lampshade(cr,t); light(cr,ev); cr.restore(); dust(cr,t,16,.35)
def flatphone(cr,x,y,t,face_up=False):
    cr.save(); cr.translate(x,y); cr.scale(1,.42); cr.rotate(-.3); rr(cr,-44,-86,96,180,16); cr.set_source_rgba(0,0,0,.35); cr.fill(); rr(cr,-50,-92,96,180,16); paint(cr,h('2A2D38'),lw=4,hi=1.7)
    if face_up: rr(cr,-42,-82,80,160,10); cr.set_source_rgb(*h('DCE8E4')); cr.fill()
    else: rr(cr,-40,-82,32,44,10); cr.set_source_rgb(*h('12141C')); cr.fill()
    cr.restore()
def cu(who,cr,t,u,f={},z=(1.,1.07),table_=True,x=None,food=False,side=0,extra=None):
    """a close-up: the face, with the room soft behind it"""
    ev=EVT(t); k=lerp(z[0],z[1],io(u)); A={'ray':(560,470),'dad':(1260,420),'gran':(1260,420)}[who]; bgroom(cr,t,ev,A[0]+20*(u-.5),A[1]+40,1.55+.05*u); cr.save(); cam(cr,k,960,480); x=960 if x is None else x
    f=dict(f)
    if who=='ray': ray(cr,x,455,1.95,t,**f)
    elif who=='dad': dad(cr,x,440,1.9,t,**f)
    else: gran(cr,x,440,1.85,t,**f)
    if extra: extra(cr,ev)
    light(cr,ev); cr.restore(); dust(cr,t,16,.35)
def tableview(cr,t,u,ev,z=(1.,1.06)):
    """looking down at the table, soft"""
    cr.save(); cam(cr,lerp(*z,io(u)),960,540); lay(cr,'tb',lambda c:(vg(c,-300,-200,2520,1280,'A86E42','7C4A2C'),[stroke(c,[(-300,-160+i*96),(600,-150+i*96+20*math.sin(i)),(1300,-165+i*96),(2220,-155+i*96)],h('5E3822'),4,.35) for i in range(16)]),tex=.14)
def phoneshot(cr,t,u,f,hand_=True,z=(1.,1.05),y=500,s=.79,finger=None):
    ev=EVT(t); tableview(cr,t,u,ev,z); cr.save(); cr.translate(10*math.sin(t*.7),6*math.sin(t*.9)); phone(cr,960,y,s,rot=.02*math.sin(t*.6)-.03,hand_=hand_,**f); cr.restore(); finger and finger(cr,10*math.sin(t*.7)+960,6*math.sin(t*.9)+y,s); cr.restore(); grade(cr,ev*.42,lamp=(500,-100),k=.9)
# ---------------------------------------------------------------- shot list
SH=[]      # t0, function, transition into it ('cut' | ('x',seconds) | ('in',seconds,cx,cy) = push through a point of the previous picture)
def S(t0,fn,tr='cut'): SH.append([t0,fn,tr])
q=cue
# 1 the message
def a_point(cr,ev):
    k=2*math.sin(T_[0]*1.6); nh(cr,'palm-up-hand',1596,708+k,215,-.30,DSK,ax=8,ay=84); sleeve(cr,[(1390,730),(1510,810),(1592,716+k)],(150,124,88),sh(BAJU,.97),sh(BAJU,1.16)); pass
T_=[0]
S(0,lambda cr,t,u: two(cr,t,u,dict(turn=.45,look=(.7,-.1),smile=-.45,brow=(9,-2),lid=.16),dict(turn=.1+.35*io((t-3.4)/.6),look=(.1+.7*io((t-3.4)/.5),0),brow=(-3,2),smile=-.05),z=(1.0,1.07),c=(1000,540),pre=lambda c,ev:(T_.__setitem__(0,t),a_point(c,ev))))
S(q('a1','Go')-.12,lambda cr,t,u:(cr.save(),cam(cr,1+.22*io(u),960,520),hall(cr,t,.05),hallgrade(cr,.15,.7),cr.restore(),dust(cr,t,18,.4)),('x',.35))
S(q('a1','And say')-.05,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.3,look=(.6*(1-io((t-tS)/.5)),.8*io((t-tS)/.5)),brow=(11,-2),smile=-.4,lid=.2,pitch=.35*io((t-tS)/.5)),z=(1,1.08)))
tS=q('a1','sorry')
def shout(cr,t,u):
    cr.save(); cam(cr,1.04+.06*u+.004*math.sin(t*31),960,540); bgroom(cr,t,.1,900,420,1.4); e=io((t-q('a2','shouted'))/.18)*(1-.75*io((t-q('a2','her'))/.5)); gx=1340+26*e
    gran(cr,gx,520,1.45,t,turn=-.35,tilt=.05*e,brow=(13*io(e+u*.6),-3),smile=-.5*io(u*1.6),look=(-.7,.1+.5*u),lid=.18+.2*u,wet=.5*u); ray(cr,600-10*e,500,1.5,t,turn=.6,brow=(-16,6),smile=-.7,mo=.95*e,mw=1.25,look=(.7,-.1),lid=.05,tilt=.05*e,lean=14*e)
    mul(cr,(1,.82,.76),1); cr.restore()
S(tl.ST['a2']-.2,shout,('x',.25))
S(q('a2','He knew')-.05,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=-.25,pitch=.6,look=(-.2,.9),brow=(14,-4),lid=.34,smile=-.55,blush=.5),z=(1.03,1.1)))
S(q('a2','But her')-.05,lambda cr,t,u:(cr.save(),cam(cr,1.30-.28*io(u),960,520),hall(cr,t,.05),hallgrade(cr,.15,.7),cr.restore(),dust(cr,t,18,.4)),('x',.3))
t_s,t_g,t_l,t_e=q('a2','Soz'),q('a2','Grandma.”'),q('a2','Laughing'),q('a2','Send')
def pfinger(cr,x,y,size=560):
    """his pointing finger, tip at x,y, arm coming from the lower right"""
    nh(cr,'backhand-index-pointing-up',x,y,size,-.42,RSK,ax=43,ay=4); a=-.42; wx=(80-43)/128*size; wy=(122-4)/128*size; X=x+wx*math.cos(a)-wy*math.sin(a); Y=y+wx*math.sin(a)+wy*math.cos(a); sleeve(cr,[(X+520,Y+900),(X+190,Y+380),(X+8,Y+10)],(330,290,240),TEE,CUFF,5)
def typefinger(cr,t,x,y,s):
    ks=['s','o','z','sp','g','r','a','n','d','m','a']; span=t_g-t_s+.55; T=[(t_s-1.3,None)]+[(t_s-.1+span*(i+1)/12,k) for i,k in enumerate(ks)]+[(t_l+.1,':)'),(t_e+.06,'>'),(t_e+1.2,None)]
    P=lambda k:(1640,1150) if k is None else keypos(x,y,s,k)
    for (a,k),(b,k2) in zip(T,T[1:]):
        if a<=t<b: u=io((t-a)/(b-a)); p,r=P(k),P(k2); up=26*math.sin(math.pi*u); return pfinger(cr,lerp(p[0],r[0],u)+6,lerp(p[1],r[1],u)+6-up)
def typed(t):
    w='Soz, Grandma'; n=int(cl((t-t_s+.1)/(t_g-t_s+.55))*len(w)); return (w[:n],t>t_l+.1)
S(q('a2','and his phone')-.05,lambda cr,t,u:phoneshot(cr,t,u,dict(typed=typed(t) if t<t_e+.12 else None,sent=max(0,t-t_e-.12),kb=True),z=(1.0,1.06),finger=lambda c,x,y,s:typefinger(c,t,x,y,s)))
S(tl.ST['a3']-.25,lambda cr,t,u:two(cr,t,u,dict(turn=.35,look=(.5,-.2),smile=.55,brow=(6,8)),dict(turn=-.45,look=(-.7,.3),brow=(-2,3),smile=-.1),z=(1.12,1.18),c=(960,540),gl=1090,low=lambda c,ev:holdup(c,t)))
def holdup(cr,t): y=672+2*math.sin(t*2); nh(cr,'raised-hand',912,y+64,235,.08,RSK); phone(cr,902,y,.205,rot=.08,sent=3,hand_=False)
S(q('a3','His dad')-.05,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.3,look=(-.5,.75-1.*io((t-q('a3','screen'))/.8)*.6),pitch=.35*(1-io((t-q('a3','screen'))/.8)),brow=(5,-1),smile=-.15,lid=.24)))
S(q('a3','Then he')-.05,lambda cr,t,u:(lambda d:two_sit(cr,t,u,d))(io((t-q('a3','sat'))/.9)),('x',.3))
def two_sit(cr,t,u,d,ph=True,rf=None,df=None,z=(1.05,1.14),food=False,extra=None,sgl=None,part=1.,mid=None):
    """dad moved next to him: shoulder to shoulder"""
    ev=EVT(t); cr.save(); cam(cr,lerp(*z,io(u)),900,560); room(cr,t,ev,10*math.sin(t*.25)); grade(cr,ev)
    dad(cr,lerp(1235,1120,d),lerp(330,410,d) if d<1 else 410,1.14,t,**(df or dict(turn=-.4,look=(-.6,.1),smile=.12,brow=(3,2)))); ray(cr,720,486,1.07,t,**(rf or dict(turn=.35,look=(.6,-.3),smile=.05,brow=(4,2)))); table(cr)
    if mid: mid(cr,ev)
    glass(cr,960 if sgl is None else sgl,872,.95,t)
    if food: plate(cr,720,890,.92,part=part); plate(cr,1180,890,.92)
    if ph: flatphone(cr,480,880,t,ph=='up')
    if extra: extra(cr,ev)
    lampshade(cr,t); light(cr,ev); cr.restore(); dust(cr,t,16,.35)
S(q('a3','who were')+.2,lambda cr,t,u:phoneshot(cr,t,u,dict(sent=9,glowb=.6*u),hand_=False,z=(1.02,1.30),y=520,s=.8),('x',.5))
S(tl.ST['LOGO']-.15,'logo',('x',.4))
# title
def title(cr,t,u):
    u0=t-tl.ST['t1']; bgroom(cr,t,.08,480,330,1.25+.06*u,14); cr.set_source_rgba(.04,.07,.14,.50); cr.paint(); add(cr,700,260,900,'FFE0A0',.35); dust(cr,t,40,.6)
S(tl.ST['t1']-.12,title,('x',.35))
# 2 the gate: through the phone, which is shaped like a gate
def ph_gate(cr,t,u):
    k=io(cl((t-(tl.ST['b1']+.9))/1.5)); cr.save()
    cr.save(); cam(cr,lerp(1.,2.3,k),960,560); gate(cr,t,'morning',1,0,.25,lambda c:folkrow(c,1010,[640,770,900,1030,1160,1290],.60,t)); cr.restore()
    if k<1:
        cr.push_group(); cam(cr,lerp(1.,3.6,k),960,560); lay(cr,'tb2',lambda c:(vg(c,-300,-200,2520,1280,'A86E42','7C4A2C'),),tex=.14); cr.save(); cr.translate(960,560); cr.scale(.9,.9); rr(cr,-308,-540,616,1080,66); paint(cr,h('22242C'),lw=4,hi=1.6); cr.set_operator(cairo.OPERATOR_CLEAR); rr(cr,-284,-514,568,1028,48); cr.fill(); cr.set_operator(cairo.OPERATOR_OVER); cr.restore(); cr.pop_group_to_source(); cr.paint_with_alpha(1-cl((k-.75)/.25))
    cr.restore()
S(tl.ST['b1']-.35,ph_gate,('x',.35))
FO=lambda t,xs=(560,690,820,950,1080,1210,1340),s=.60,y=1000,**k: (lambda c:folkrow(c,y,list(xs),s,t,**k))
b1=q('b1','Enter')
S(b1-.5,lambda cr,t,u:(cr.save(),cam(cr,.96+.05*u,960,470),gate(cr,t,'morning',1,0,.25,FO(t)),cr.restore()),('x',.6))
def stall(cr,t,u):     # inside the town: plenty
    cr.save(); cam(cr,1+.07*u,960,620,dx=-40*u); sky(cr,'86BFE2','FFE9BE'); clouds(cr,t,'st','FFFFFF',y=150,a=.8); ridge(cr,520,40,'E2BE86',8)
    def f(c):
        r=rnd(4)
        for i in range(9): x=-260+i*270; hh=260+150*r.random(); rect(c,x,800-hh,256,hh+40,sh(h('E0B77E'),.86+.2*r.random())); rect(c,x-6,800-hh,268,14,sh(h('E0B77E'),1.1)); arch(c,x+80,800-hh+170,44,90); c.set_source_rgb(*h('6A4730')); c.fill(); arch(c,x+190,800-hh+170,44,90); c.fill()
        vg(c,-300,800,2520,1280,'E6C48C','B98650')
    lay(cr,'stall',f,tex=.2)
    for X,cc in((470,'C9664A'),(1420,'2F8F8B')):
        [rect(cr,X+d,520,16,400,'6E4329') for d in(-280,264)]; n=8
        for i in range(n): x=X-310+i*620/n; path(cr,[(x,470),(x+620/n,470),(x+620/n,560+8*math.sin(t*1.4+i)),(x+310/n,586+8*math.sin(t*1.4+i)),(x,560+8*math.sin(t*1.4+i))],ten=.15); paint(cr,h(cc) if i%2 else h('F8ECD4'),lw=2.6)
        rect(cr,X-300,800,600,26,'A36E48'); rect(cr,X-290,826,580,150,'7A5030')
    for i,(x,c_,f_) in enumerate(((280,'9A6238',f_manna),(650,'7A5638',f_lentil),(1240,'9A6238',lambda c:[(ell(c,-90+j*30,-12-14*math.sin(j*.6),20,15),paint(c,h('8A4A2A'),lw=2.5)) for j in range(7)]),(1600,'7A5638',lambda c:[(ell(c,-80+j*40,-14-10*math.sin(j*.7),28,24),paint(c,h('D9A04A'),lw=2.5)) for j in range(5)]))): bowlw(cr,x,742,.66,c_,f_)
    for x in(440,480,520): path(cr,[(x-30,798),(x-34,760),(x,742),(x+34,760),(x+30,798)]); paint(cr,h('D9A25E'),lw=3)
    greens(cr,1425,800,.62); palm(cr,960,880,1.3,t); folkrow(cr,1030,[820,1130],.72,t,ids=[4,0]); cr.restore(); mul(cr,'FFF1DC')
S(q('b1','and eat')-.1,stall,('x',.5))
S(q('b1','Go in')-.15,lambda cr,t,u:(cr.save(),cam(cr,1.12+.10*u,960,600),gate(cr,t,'morning',1,0,.4,FO(t,(760,870,980,1090),.62,1010,bow=.9*io(u*2),walk=.0)),cr.restore()),('x',.5))
def lift(cr,t,u):      # a load comes off the shoulders
    cr.save(); cam(cr,1.5+.05*u,960,640); gate(cr,t,'morning',1,0,.5+.4*u); folk.back(cr,960,1000,.95,0,.25*(1-u),t); k=io((t-q('b1','lifted'))/1.6); y=690-330*k; a=1-.9*k; cr.push_group(); rr(cr,890,y-40,140,104,36); paint(cr,h('8A6E4E'),lw=4); stroke(cr,[(890,y+14),(1030,y+14)],h('5E4630'),7); stroke(cr,[(960,y-40),(960,y+62)],h('5E4630'),7); cr.pop_group_to_source(); cr.paint_with_alpha(a); glow(cr,960,y+10,190,h('FFF0B8'),.8*k*(1-.5*k)); cr.restore()
S(q('b1','and ask')-.1,lift,('x',.5))
S(q('b1','We will')-.15,lambda cr,t,u:(cr.save(),cam(cr,1.08+.16*io(u),960,600),gate(cr,t,'gold',1,0,io(u*1.6),FO(t,(760,870,1050,1160),.60,990)),cr.restore(),dust(cr,t,50,.7)),('x',.6))
# hittah
S(tl.ST['b2']-.2,lambda cr,t,u:(cr.save(),cam(cr,1.24+.05*u,960,600),gate(cr,t,'gold',1,0,1.),cr.restore(),dust(cr,t,40,.7)),('x',.4))
S(q('b2','Rayyan')-.1,lambda cr,t,u:two_sit(cr,t,u,1.,rf=dict(turn=.25,look=(.4,-.1),smile=.3,brow=(8,9),tilt=.06*math.sin(min(1,(t-q('b2','Rayyan'))/.7)*3.14))),('in',.5,.5,.62))
S(q('b2','It was')-.05,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25,look=(-.45,.1),smile=.25,brow=(4,4))))
S(q('b2','So…')-.12,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.3,look=(.6,-.2),smile=-.05,brow=(7,6))))
# 2:59
S(tl.ST['b3']-.35,lambda cr,t,u:(cr.save(),cam(cr,.97+.04*u,960,470),gate(cr,t,'quiet',1,0,0,FO(t,walk=.5)),mul(cr,mixc('FFFFFF','8E7A90',u)),cr.restore()),('in',.5,.5,.5))
S(q('b3','replaced')+1.9,lambda cr,t,u:(cr.save(),cam(cr,1.0+.12*u,960,520),gate(cr,t,'storm',1),cr.restore(),duststorm(cr,t,.45+.2*u)),('x',.8))
S(q('b3','So We')-.1,lambda cr,t,u:(cr.save(),cam(cr,1.02+.05*u+.003*math.sin(t*23),960,380),gate(cr,t,'storm',1),cr.restore(),duststorm(cr,t,1.),mul(cr,(.82,.70,.66),.8)),('x',.8))
# nobody on screen while the hadith is told
def drag(cr,t,u):
    cr.save(); cam(cr,1.16+.08*u,960,700); gate(cr,t,'quiet',1,0,0)
    for k,(x,a) in enumerate(((860,-.02),(960,.0),(1060,.03))): 
        for d in(-14,14): stroke(cr,[(x+d+a*200,1200),(x+d*.8+a*90,1050),(x+d*.55,940),(x+d*.3-(x-960)*.5,870)],h('7E5632'),15,.45*cl(u*2.2-.25*k))
    cr.restore(); dust(cr,t,24,.5)
S(tl.ST['b4']-.35,drag,('x',.7))
S(q('b4','a grain')-.35,lambda cr,t,u:grain(cr,t,t-(q('b4','a grain')-.35)),('x',.4))
S(q('b4','Rayyan')-.12,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.2,look=(.4,-.1),smile=.9,low=.28,brow=(8,9),mo=max(talk('ray',t),.30*max(0,math.sin((t-q('b4','Rayyan'))*9))*(t<q('b4','That')-.15)))))
S(q('b4','No')-.05,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25,look=(-.5,.1),smile=-.25,brow=(6,-2),lid=.2)))
S(q('b4','At the door')-.1,lambda cr,t,u:(cr.save(),cam(cr,1.2+.08*u,960,600),gate(cr,t,'quiet',1,0,.35),cr.restore(),mul(cr,'D8CCD6')),('x',.4))
def facedown(cr,t,u):
    tableview(cr,t,u,EVT(t),(1.05,1.12)); k=io((t-q('b4','turned'))/.8); w=math.cos(k*math.pi); cr.save(); cr.translate(960,560-70*math.sin(k*math.pi)); cr.rotate(-.12); soft(cr,0,40,380,400,a=.35); cr.scale(max(abs(w),.03),1)
    if w>0: cr.scale(.8,.8); rr(cr,-308,-540,616,1080,66); paint(cr,h('22242C'),lw=4,hi=1.6); cr.save(); rr(cr,-284,-514,568,1028,48); cr.clip(); cr.translate(-284,-514); chat(cr,568,1028,sent=9); cr.restore()
    else: cr.scale(.8,.8); rr(cr,-308,-540,616,1080,66); paint(cr,h('3A5A78'),lw=4,hi=1.3); rr(cr,-270,-500,190,250,44); paint(cr,h('22304A'),lw=4); [ (ell(cr,-176,-434+i*112,42,42),paint(cr,h('10131C'),lw=4),ell(cr,-188,-446+i*112,11,11),cr.set_source_rgba(1,1,1,.5),cr.fill()) for i in(0,1)]; star(cr,20,90,60,'F0C96A',.9)
    cr.restore(); hx_=960+lerp(330,70,math.sin(k*math.pi/2)) if t<q('b4','down') else 960+lerp(70,520,io((t-q('b4','down'))/.6)); nh(cr,'raised-back-of-hand',hx_+60,740,430,-.62,RSK,flip=1); sleeve(cr,[(hx_+620,1480),(hx_+430,1180),(hx_+190,908)],(330,290,235),TEE,CUFF,5); cr.restore(); grade(cr,EVT(t)*.8,lamp=(500,-100),k=.8)
S(q('b4','Rayyan turned')-.1,facedown)
# 3 the water
S(tl.ST['c1']-.3,lambda cr,t,u:two_sit(cr,t,u,1.,rf=dict(turn=.2,look=(.2,.4),smile=-.2,brow=(9,0))),('x',.4))
tg=q('c1','His dad')
def dadarm(cr,x):
    w=(x+150,818)
    for top in(1,0): cr.save(); cr.rectangle(0,0 if top else 801,1920,801 if top else 400); cr.clip(); limb(cr,(1272,764),((1272+w[0]+38)/2,(764+w[1])/2+12),(w[0]+38,w[1]),(112,100,82),sh(BAJU,1.02),3.4,open_=.22 if top else 0); cr.restore()
    rr(cr,w[0]-14,w[1]-46,28,92,9); paint(cr,sh(BAJU,1.16),lw=3)
GXT=lambda t:lerp(1030,850,io((t-tg-.5)/1.2))
S(tg-.1,lambda cr,t,u:two_sit(cr,t,u,1.,rf=dict(turn=.3,look=(.6,.6),smile=0,brow=(6,3)),df=dict(turn=-.4,look=(-.6,.6),smile=.2,pitch=.2),z=(1.14,1.22),sgl=GXT(t),mid=lambda c,ev:nh(c,'leftwards-hand',GXT(t)-6,806,200,.05,DSK,ax=9,ay=68) if True else grip_back(c,GXT(t),812,1.0,DSK),extra=lambda c,ev:dadarm(c,GXT(t))))
def glasscu(cr,t,u):
    ev=EVT(t); bgroom(cr,t,ev,900,620,2.0+.1*u,12); cr.save(); cam(cr,1+.05*u,960,600); vg(cr,-400,930,2720,1300,'B67B49','6E4226'); glow(cr,960,700,620,h('FFF0C0'),.35); glass(cr,960,1010,5.4,t,.72,w=1.5*max(0,1-u*2)); cr.restore(); light(cr,ev)
S(q('c1','Drink')-.05,glasscu,('x',.25))
S(q('c1','This was')-.35,lambda cr,t,u:(cr.save(),cam(cr,1.08-.06*u,960,540,dx=-50*u),desert(cr,t,'d2',1,0),[stroke(cr,[(rnd(i).random()*2100-100,860+rnd(i+2).random()*240),(rnd(i).random()*2100-60,870+rnd(i+2).random()*240),(rnd(i).random()*2100-20,862+rnd(i+2).random()*240)],h('8E5E30'),4,.3) for i in range(0)],cr.restore(),add(cr,1420,190,900,'FFD890',.16+.05*math.sin(t*3))),('in',.7,.5,.56))
def dry(cr,t,u): # cracked ground and an empty jar
    cr.save(); cam(cr,1.02+.06*u,960,620); desert(cr,t,'d3',1); 
    for i in range(16):
        r=rnd(i+9); x=200+r.random()*1500; y=870+r.random()*190; P=[(x,y)]
        for j in range(5): P.append((P[-1][0]+(r.random()-.5)*150,P[-1][1]+14+r.random()*26))
    cr.save(); cr.translate(980,930); cr.rotate(1.35); cr.translate(-980,-930); pot(cr,980,930,1.5); cr.restore(); cr.restore(); add(cr,1420,190,900,'FFD890',.16)
S(q('c1','There was')-.1,dry,('x',.4))
c0=tl.ST['c2']; t_st,t_tw,t_ea=q('c2','and We'),q('c2','Twelve'),q('c2','“Eat')
S(c0-.4,lambda cr,t,u:(cr.save(),cam(cr,.94+.05*u,960,520),rockscene(cr,t,0,0,20*u),cr.restore()),('x',.7))
S(t_st-.1,lambda cr,t,u:(cr.save(),cam(cr,1.12+.10*u+(.004*math.sin(t*40) if t>t_tw-.9 else 0),960,620),rockscene(cr,t,io((t-t_st-1.0)/2.0),0),cr.restore()),('x',.5))
S(t_tw-.1,lambda cr,t,u:(cr.save(),cam(cr,1.14-.12*io(u),960,640),rockscene(cr,t,1,cl((t-t_tw)/2.4)*1.2,0,0),cr.restore()),('x',.15))
PEO=lambda t:(lambda c:folkrow(c,1030,[130,270,410,1480,1620,1760],.74,t,ids=[0,1,2,4,5,10]))
S(q('c2','and each')-.1,lambda cr,t,u:(cr.save(),cam(cr,.97+.03*u,960,560),rockscene(cr,t,1,1.2,0,io(u*1.4),PEO(t)),cr.restore()),('x',.5))
def drinkcu(cr,t,u):   # jars filling under one spring
    cr.save(); cam(cr,1.0+.06*u,960,600); lay(cr,'rockw',lambda c:(bricks(c,-300,-200,2220,1280,h('8E6E50'),3,320,190),),blur=2,tex=.4); mul(cr,'E8D2B8'); stream2(cr,[(1010,-200),(1004,120),(996,380),(990,640)],44,56,t,1,1); vg(cr,-400,880,2720,1300,'B98A58','7C5430')
    path(cr,[(300,900),(500,868),(1000,852),(1500,872),(1700,910),(1500,980),(1000,1004),(480,976)]); paint(cr,h('6BC0E0'),lw=3,lo=.8); pot(cr,620,960,2.2); pot(cr,1390,950,2.0,'A85C3A'); pot(cr,990,950,2.5,'D08A5C')
    for j in range(16): r=rnd(j); p=(t*1.7+r.random())%1; x=990+(r.random()-.5)*300*p; y=640-120*p*(1-p)*4*r.random()+60*p; ell(cr,x,y,7*(1-p)+2,7*(1-p)+2); cr.set_source_rgba(.85,.97,1,.9*(1-p)); cr.fill()
    cr.restore(); dust(cr,t,20,.4)
S(t_ea-.1,drinkcu,('x',.5))
S(q('c2','and do not')-.1,lambda cr,t,u:(cr.save(),cam(cr,1.06-.08*u,960,560),rockscene(cr,t,1,1.2,-30*u,1,PEO(t)),palm(cr,360,930,.9,t),palm(cr,1560,930,.95,t+1),cr.restore()),('x',.6))
S(tl.ST['c3']-.3,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.2,look=(.3,-.4),smile=.45,brow=(13,12),lid=.0)),('in',.5,.5,.6))
S(q('c3','“And every')-.15,lambda cr,t,u:(cr.save(),cam(cr,1.0+.05*u,960,600,dx=30-60*u),rockscene(cr,t,1,1.2,0,1,lambda c:folkrow(c,1040,[160,300,560,700,1240,1380,1640,1780],.66,t)),cr.restore()),('x',.4))
# 4 the food
S(tl.ST['d1']-.35,lambda cr,t,u:two_sit(cr,t,u,1.,rf=dict(turn=.35,look=(.6,-.2),smile=.35,brow=(7,6)),df=dict(turn=-.2,look=(-.3,.5 if t>q('d1','His dad') else 0),smile=.1),food=True),('x',.4))
def platecu(cr,t,u,part=1.,fork=0.):
    tableview(cr,t,u,EVT(t),(1.0,1.08)); glass(cr,1650,400,1.5,t); plate(cr,960,640,3.3,part=part)
    for i in range(4): x=930+i*60; y=420-((t*60+i*70)%260); a=.16*(1-((t*60+i*70)%260)/260); stroke(cr,[(x,y),(x+16*math.sin(t*2+i),y-50),(x-8,y-100)],(1,1,1),16,a)
    if fork>0:
        fx,fy=lerp(1500,1120,io(fork)),lerp(820,560,io(fork))+10*math.sin(t*3)*(fork>=1); a=math.atan2(.83,-.56)
        cr.save(); cr.translate(fx,fy); cr.rotate(a); rr(cr,-64,-15,60,30,10); paint(cr,h('C6CFD6'),lw=3); path(cr,[(-12,-14),(6,-27),(26,-28),(26,28),(6,27),(-12,14)]); paint(cr,h('D5DCE2'),lw=3); [(rr(cr,20,-28+i*16.5,62,8,4),paint(cr,h('E3E9ED'),lw=2)) for i in range(4)]; cr.restore()
        nh(cr,'writing-hand',fx+30,fy-44,500,0.,RSK,ax=15,ay=108,tool=1); sleeve(cr,[(fx+1150,fy+190),(fx+760,fy+10),(fx+470,fy-72)],(270,240,205),TEE,CUFF,5)
    cr.restore(); grade(cr,EVT(t)*.8,lamp=(500,-100),k=.8)
S(q('d1','Dinner')-.1,platecu)
S(q('d1','Rayyan')+.7,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.1,look=(0,.75) if t<q('d1','“Chicken') else (.6,-.1),pitch=.4 if t<q('d1','“Chicken') else 0,smile=-.45,brow=(4,-4),lid=.28)))
S(q('d1','His dad smiled')-.08,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25,look=(-.45,.1),smile=.85,low=.22,brow=(5,6))))
S(q('d1','They had')-.35,lambda cr,t,u:(cr.save(),cam(cr,1.10-.07*u,960,600,dx=40-70*u),manna(cr,t),cr.restore()),('in',.6,.5,.75))
# 2:61
d2=tl.ST['d2']
def cloth2(cr,t,u):
    cr.save(); cam(cr,1.04+.05*u,960,640); lay(cr,'cloth',cloth_s,tex=.16); k=1-.55*io((t-(q('d2','So ask')-.6))/.8); cr.save(); cr.translate(960,0); cr.scale(1,1); bowlw(cr,-210,820,1.55,'9A6238',f_manna); bowlw(cr,230,820,1.55,'7A5638',f_quail); cr.restore(); mul(cr,(k*.5+.5,)*3) if k<1 else None; cr.restore()
S(d2-.5,cloth2,('x',.6))
def soil(cr,t,u):      # what the earth grows
    cr.save(); cam(cr,1.02+.05*u,960,620); sky(cr,'9CC8E4','FFE9C0'); clouds(cr,t,'so','FFFFFF',y=200,a=.7); ridge(cr,600,40,'C9B27C',12)
    lay(cr,'soil',lambda c:(vg(c,-300,690,2520,1280,'8A5A36','54331E'),[path(c,[(-320,740+i*74),(600,726+i*74),(1300,744+i*74),(2240,730+i*74),(2240,762+i*74),(-320,772+i*74)],ten=.5) or c.set_source_rgba(.24,.13,.07,.35) or c.fill() for i in range(8)]),tex=.28)
    for j in range(4):
        for i in range(11):
            x=-40+i*200+(j%2)*100; y=760+j*92; g=io(cl(u*1.9-.10*i*.6-.12*j)); s=(.5+.16*j)*g
            if g>0: [stroke(cr,[(x,y),(x+26*s*a,y-60*s),(x+60*s*a+4*math.sin(t*1.5+i),y-(112-abs(a)*30)*s)],h('6FA552' if (i+j)%2 else '8CBF62'),11*s) for a in(-1,-.45,.1,.6,1.1)]
    cr.restore(); dust(cr,t,20,.4)
S(q('d2','So ask')-.1,soil,('x',.5))
TF=[q('d2','greens'),q('d2','cucumbers'),q('d2','garlic*'),q('d2','lentils'),q('d2','onions')]
S(TF[0]-.45,lambda cr,t,u:(cr.save(),cam(cr,1.0+.04*u,960,700),foods(cr,t,[x-.12 for x in TF]),cr.restore()),('x',.4))
S(tl.ST['d3']-.25,lambda cr,t,u:(cr.save(),cam(cr,.80+.04*u,960,410),scales(cr,t,spring(t-tl.ST['d3']-1.2,.6,1.4)),cr.restore()),('x',.4))
def town(cr,t,u):
    cr.save(); cam(cr,1.0+.12*u,960,560); sky(cr,'E0A66A','FBE0AE'); sunball(cr,1440,260,56,.8); clouds(cr,t,'tn','FFE9CC',y=170,a=.7); ridge(cr,560,50,'D9A86C',14)
    def f(c):
        vg(c,-300,700,2520,1280,'D3A468','9A6C3E'); path(c,[(880,700),(1010,700),(1200,900),(900,1290),(400,1290),(900,900)],ten=.5); c.set_source_rgb(*h('EBCB94')); c.fill(); r=rnd(6)
        for i in range(17): x=380+i*70+r.random()*20; hh=70+120*r.random()*(1-abs(i-8)/11); rect(c,x,704-hh,78,hh+10,sh(h('D9AE74'),.78+.3*r.random())); rect(c,x+28,720-hh,16,22,'5E3E28')
    lay(cr,'town',f,tex=.2); palm(cr,330,820,.8,t); palm(cr,1620,840,.9,t); cr.restore(); dust(cr,t,20,.4)
S(q('d3','Go down')-.1,town,('x',.5))
S(q('d3','Disgrace')-.2,lambda cr,t,u:(cr.save(),cam(cr,1.02+.07*u,960,600),ruin(cr,t),cr.restore(),duststorm(cr,t,.55)),('x',.8))
LO=[q('d3','That was')+.6+i*.62 for i in range(6)]
S(q('d3','That was')-.3,lambda cr,t,u:(cr.save(),cam(cr,1.02+.08*u,960,590),lampsout(cr,t,LO),cr.restore()),('x',.7))
S(q('d3','That was',2)-.2,lambda cr,t,u:(cr.save(),cam(cr,1.0+.05*u,960,560),limits(cr,t,u),cr.restore()),('x',.6))
S(tl.ST['d5']-.4,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=-.1,look=(-.1,.8) if t<q('d5','“Is')-.2 else (.6,-.15),pitch=.45 if t<q('d5','“Is')-.2 else 0,smile=-.2,brow=(10,2),lid=.22)),('x',.6))
S(q('d5','“No')-.05,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25,look=(-.45,.1),smile=.2,brow=(4,3))))
S(q('d5','But the')-.1,lambda cr,t,u:two_sit(cr,t,u,1.,rf=dict(turn=.4,look=(.7,-.3),smile=-.15,brow=(9,3)),df=dict(turn=-.35,look=(-.6,.2),smile=-.1,brow=(5,0)),food=True,z=(1.1,1.2)))
S(q('d5','Rayyan picked')-.12,lambda cr,t,u:platecu(cr,t,u,1.,cl((t-q('d5','Rayyan picked'))/.9)))
S(q('d5','“The chicken’s')-.08,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.2,look=(.3,.5),pitch=.25,smile=.3,brow=(9,3),lid=.2,blush=.45)))
# 5 the light
def windowcu(cr,t,u):
    ev=EVT(t); cr.save(); cam(cr,1.75+.10*u,470,340); room(cr,t,ev); grade(cr,ev,lamp=(960,200)); cr.restore()
S(tl.ST['e1']-.35,windowcu,('x',.5))
S(q('e1','His voice')-.1,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.25,look=(0,.6) if t<q('e1','“So')-.1 else (.6,-.2),pitch=.3 if t<q('e1','“So')-.1 else 0,smile=-.4,brow=(14,-2),lid=.22)),('x',.3))
S(q('e1','“No')-.05,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25,look=(-.45,.1),smile=.4,brow=(8,7),lid=.06)))
def lampcu(cr,t,u):
    ev=EVT(t); cr.save(); cam(cr,1.9+.5*io(u),960,190); room(cr,t,ev); grade(cr,ev); lampshade(cr,t); add(cr,960,200,700,'FFD890',.75); cr.restore()
S(q('e1','“Listen')-.1,lampcu,('x',.35))
e2=tl.ST['e2']
S(e2-.45,lambda cr,t,u:(cr.save(),cam(cr,1.0+.06*u,960,560),lightwater(cr,t,u),cr.restore()),('in',.9,.5,.5))
S(tl.ST['e3']-.45,lambda cr,t,u:(cr.save(),cam(cr,1.08-.06*u,960,600),lanterns(cr,t,cl(u*1.35),0),cr.restore()),('x',.8))
S(q('e3','And when')-.2,lambda cr,t,u:(cr.save(),cam(cr,1.02+.05*u,960,600),lanterns(cr,t,1,io(u*1.25)),cr.restore()),('x',.5))
S(q('e3','“So Allah')-.15,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.25,look=(.5,-.2),smile=.4,brow=(9,8))),('x',.5))
S(q('e3','“Allah doesn’t')-.1,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25,look=(-.45,.1),smile=.6,low=.12,brow=(6,6))))
# 6 the promise
S(tl.ST['f1']-.3,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.3,look=(.6,-.25),smile=.1,brow=(12,4),lid=.02),z=(1.04,1.12)))
S(q('f1','His dad')-.1,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25,look=(-.45,.1),smile=.35,brow=(5,3),pitch=.35*abs(math.sin(min(1,(t-q('f1','His dad'))/1.1)*math.pi*2)) if t>q('f1','His dad') else 0)))
f2=tl.ST['f2']; t_tu=q('f2','But after')
S(f2-.45,lambda cr,t,u:(cr.save(),cam(cr,.82+.02*u,960,425),mountain(cr,t,(t-q('f2','and raised')+.2)/2.2,0,lambda c:folkrow(c,960,[560,690,820,1080,1210,1340],.50,t),ms=.5),cr.restore()),('in',.7,.5,.5))
S(q('f2','“Hold')-.1,lambda cr,t,u:(cr.save(),cam(cr,.92+.06*u,960,520),mountain(cr,t,1,.12*u,lambda c:folkrow(c,960,[640,780,920,1060,1200],.52,t),ms=.5),cr.restore()),('x',.5))
def turned(cr,t,u):    # they walk away
    cr.save(); cam(cr,.86-.03*u,960,440); mountain(cr,t,1,0,ms=.5); 
    for j in range(5): 
        x=960+(j-2)*150*(1+.9*u)+(j-2)*60*u; 
        for m in range(int(12*cl(u*1.6))): ell(cr,960+(j-2)*(150+16*m)+(8 if m%2 else -8),880+m*17,7+m*.5,12+m*.6); cr.set_source_rgba(.2,.12,.1,.45); cr.fill()
    cr.restore()
S(t_tu-.1,turned,('x',.6))
def mercy(cr,t,u,ms=.5):     # light, then gentle rain, on the same ground
    cr.save(); cam(cr,(.84 if ms==.5 else .98)+.04*u,960,440 if ms==.5 else 560); mountain(cr,t,1,io(u*1.6),ms=ms)
    for i in range(70): 
        r=rnd(i+700); x=r.random()*2000-40; y=870+r.random()*230; g=io(cl(u*2.2-r.random()*.8)); [stroke(cr,[(x,y),(x+j*7,y-(14+18*r.random())*g)],h('7DB45E'),4,g) for j in(-1,0,1)]
    cr.restore()
    for i in range(90): r=rnd(i+30); x=r.random()*2000; y=(r.random()*1200+t*(620+200*r.random()))%1200-80; stroke(cr,[(x,y),(x-5,y+26)],(1,1,1),2,.38*io(u*2)*(1-.6*u))
S(q('f2','If it')-.15,mercy,('x',.8))
S(tl.ST['f3']-.35,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.3,look=(.6,-.1),smile=-.35,brow=(14,0),lid=.06)),('x',.5))
S(q('f3','His dad')-.1,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25+.22*math.sin((t-q('f3','His dad'))*6)*(q('f3','His dad')<t<q('f3','His dad')+1.2),look=(-.45,.1),smile=.2,brow=(4,2))))
S(q('f3','If it')-.1,lambda cr,t,u:mercy(cr,t,u,.72),('x',.6))
S(q('f3','And His',2)-.15,lambda cr,t,u:two_sit(cr,t,u,1.,rf=dict(turn=.3,look=(.5,-.3),smile=.15,brow=(9,6)),df=dict(turn=-.35,look=(-.6,.1),smile=.45,brow=(5,4))),('x',.5))
# 7 the net
g1=tl.ST['g1']
def pickup(cr,t):
    k=io((t-q('g1','Then'))/.5); w=(lerp(600,548,k),lerp(870,838,k)); nh(cr,'raised-back-of-hand',w[0]-46,w[1]+30,128,-2.2,RSK,flip=-1)
    for top in(1,0): cr.save(); cr.rectangle(0,0 if top else 800,1920,800 if top else 400); cr.clip(); limb(cr,(590,748),(566,820),w,(118,98,66),TEE,3.2,open_=.22 if top else 0); cr.restore()
    cr.save(); cr.translate(*w); cr.rotate(2.4); rr(cr,-9,-36,20,72,7); paint(cr,CUFF,lw=2.8); cr.restore()
S(g1-.3,lambda cr,t,u:two_sit(cr,t,u,1.,rf=dict(turn=.1,look=(-.1,.5),smile=.05,brow=(3,5)),z=(1.02,1.07)),('x',.4))
def pick(cr,t,u):      # the phone comes up into view, held in his hand
    k=io((t-q('g1','Then')+.3)/.75); phoneshot(cr,t,u,dict(sent=9),z=(1.0,1.05),y=lerp(1620,500,k))
S(q('g1','Then')-.22,pick)
S(q('g1','“But')-.1,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.25,look=(.5,-.1),smile=.5,brow=(-3,11),tilt=.07)))
S(q('g1','It’s')-.1,lambda cr,t,u:phoneshot(cr,t,u,dict(sent=9,glowb=.4),z=(1.02,1.12),finger=lambda c,x,y,s:pfinger(c,lerp(1500,x+150,io(u*3)),lerp(900,y+8+5*math.sin(t*6),io(u*3)))))
S(q('g1','His dad')-.1,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.2,look=(-.35,.45),smile=-.1,brow=(5,-1),lid=.3)))
S(q('g1','“There',2)-.25,lambda cr,t,u:(cr.save(),cam(cr,1.08-.05*u,960,580,dx=30-60*u),shore(cr,t,'day',0),cr.restore()),('in',.6,.5,.5))
S(q('g1','And that')-.2,lambda cr,t,u:(cr.save(),cam(cr,1.14+.08*u,960,640),shore(cr,t,'day',io(u*2.2)),cr.restore()),('x',.4))
def bub_net(cr,t,u):   # the message becomes the net
    k=io(cl((t-g2-.5)/1.5)); cr.save(); cam(cr,1+.04*u,960,560); shore(cr,t,'dusk',0); cr.push_group(); tw=lerp(560,1080,k); hh=lerp(130,330,k); x=960-tw/2; y=lerp(430,560,k)
    if k<1: rr(cr,x,y,tw,hh,44*(1-k)+4); cr.set_source_rgba(*h('BFE8C9'),1-k); cr.fill(); text(cr,x+50,y+64,'Soz, Grandma',54,'23302E',max(0,1-k*2.2),'Poppins-Regular'); k<.45 and emoji(cr,x+tw-90,y+65,38)
    if k>.15: net(cr,(x,y,x+tw,hh),t,cl((k-.15)/.5),11)
    cr.pop_group_to_source(); cr.paint_with_alpha(1); cr.restore()
g2=tl.ST['g2']
S(g2-.35,bub_net,('x',.35))
S(q('g2','They put')-.1,lambda cr,t,u:(cr.save(),cam(cr,1.05+.05*u,960,600),shore(cr,t,'dusk',0,io(u*3)),cr.restore()),('x',.5))
S(q('g2','The fish')-.2,lambda cr,t,u:under(cr,t,cl(u*1.15)),('x',.4))
S(q('g2','And they')-.1,lambda cr,t,u:(cr.save(),cam(cr,1.02+.06*u,960,680),shore(cr,t,'day',0,.9,1),cr.restore()),('x',.5))
S(q('g2','Rayyan')-.15,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=.2,look=(.2,.1),smile=.2-.75*io((t-q('g2','his dad'))/.9),brow=(lerp(6,13,io((t-q('g2','his dad'))/.9)),4),lid=.0)),('in',.5,.5,.6))
S(q('g2','“Technically',2)-.1,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.2,look=(-.45,.1),smile=-.05,brow=(7,0),lid=.2)))
g3=tl.ST['g3']
S(g3-.6,lambda cr,t,u:(cr.save(),cam(cr,1.0+.05*u,960,560),shore(cr,t,'dusk',0,1),cr.restore()),('x',.8))
S(q('g3','We said')-.15,lambda cr,t,u:(cr.save(),cam(cr,1.0+.07*u,960,560),shore(cr,t,'night',0,1),cr.restore(),mul(cr,(.75,.75,.88))),('x',.9))
S(q('g3','So We')-.15,lambda cr,t,u:(cr.save(),cam(cr,1.04+.05*u,960,620),shore(cr,t,'night',0,0,0,1-.8*u),cr.restore()),('x',.9))
S(q('g3','and a lesson')-.2,lambda cr,t,u:(cr.save(),cam(cr,1.0+.05*u,960,600),shore(cr,t,'dusk',0,0,0,0),cr.restore()),('x',.8))
S(tl.ST['g4']-.35,lambda cr,t,u:two_sit(cr,t,u,1.,ph='up',rf=dict(turn=.05,look=(-.2,.7),smile=-.45,brow=(12,-2),lid=.24),df=dict(turn=-.3,look=(-.5,.1),smile=-.05,brow=(5,1))),('x',.7))
S(q('g4','“They found')-.1,lambda cr,t,u:cu('dad',cr,t,u,dict(turn=-.25,look=(-.45,.1),smile=0,brow=(6,1),lid=.18)))
S(q('g4','But Allah')-.15,lambda cr,t,u:(cr.save(),cam(cr,1.05+.07*u,960,560),under(cr,t,1,.75),cr.restore()),('x',.5))
S(q('g4','Rayyan')-.1,lambda cr,t,u:phoneshot(cr,t,u,dict(sent=9,glowb=0),z=(1.15,1.5),y=640),('x',.35))
S(q('g4','He knew')-.15,lambda cr,t,u:cu('ray',cr,t,u,dict(turn=-.15,look=(-.1,.75),pitch=.4,smile=-.6,brow=(15,-4),lid=.3,wet=.7,blush=.5),z=(1.04,1.14)))
# 8 the door
h1=tl.ST['h1']
def putdown(cr,t,u):
    ev=1.; cr.save(); cam(cr,1.04+.05*u,900,560); room(cr,t,ev); grade(cr,ev); k=io((t-q('h1','and got'))/.9)
    dad(cr,1120,410,1.14,t,turn=-.4+.5*k,look=(-.6+1.1*k,-.2),smile=.35,brow=(6,4)); ray(cr,720-20*k,486-150*k,1.07,t,turn=-.2+.6*k,look=(-.3+.9*k,.3*(1-k)),smile=-.15,brow=(11,0)); table(cr); flatphone(cr,480,880,t); glass(cr,960,872,.95,t); lampshade(cr,t); light(cr,ev); cr.restore()
S(h1-.35,putdown,('x',.4))
def walk(cr,t,u):
    cr.save(); cam(cr,1.0+.10*u,960,520); hall(cr,t,.9); hallgrade(cr,.9); k=io(u); s=lerp(1.35,.62,k); ray_back(cr,960-14*k,lerp(1190,800,k),s,t,1.); mul(cr,(1,.95,.93)); cr.restore()
S(q('h1','The hall')-.1,walk,('x',.4))
def doorlow(cr,t,u):
    cr.save(); cam(cr,2.3+.25*u,960,680); hall(cr,t,.9); hallgrade(cr,.9); cr.restore()
S(q('h1','There was')-.1,doorlow,('x',.4))
S(q('h1','Two things')-.15,lambda cr,t,u:(hallbg(cr,t,u),ray(cr,960,470,1.9,t,turn=.05,look=(0,-.15),smile=-.25,brow=(13,-1),lid=.08,br=.5+.9*math.sin(u*3.1)),mul(cr,'E6D2DA')),('x',.4))
def hallbg(cr,t,u):
    cr.save(); cam(cr,1.5+.06*u,600,420); lay(cr,'hbl',lambda c:(hall(c,0.,.9),hallgrade(c,.9)),blur=10); cr.restore()
def knock(cr,t,u):
    tk=q('h1','knocked'); cr.save(); cam(cr,1.02+.05*u,960,540); lay(cr,'doorcu',lambda c:(rect(c,-300,-200,2520,1480,'A36E48'),[vg(c,-300+i*170,-200,166,1280,sh(h('A36E48'),1.04-.03*(i%3)),sh(h('A36E48'),.82)) for i in range(15)],[stroke(c,[(rnd(i).random()*2500-300,rnd(i+3).random()*1300-150),(rnd(i).random()*2500-290,rnd(i+3).random()*1300)],h('6E4326'),3,.18) for i in range(70)],[(rr(c,300,y,1320,460,20),c.set_source_rgba(*h('6E4326'),.55),c.set_line_width(12),c.stroke()) for y in(-120,420)]),tex=.22)
    star(cr,960,236,74,'F0C96A',.95); star(cr,960,236,46,'A36E48'); d=t-tk; a=sum(math.exp(-((d-x)/.06)**2) for x in(.05,.33,.61)); hx_,hy=1010-40*a,560-6*a; nh(cr,'left-facing-fist',hx_-120,hy,520,0.,RSK,ax=6,ay=58); sleeve(cr,[(hx_+1000,hy+260),(hx_+660,hy+90),(hx_+382,hy-6)],(300,270,225),TEE,CUFF,5)
    if a>.2: [stroke(cr,[(hx_-150-20*a,hy-70+k*60),(hx_-190-50*a,hy-96+k*84)],h('FFF3DC'),7,.7*a) for k in(0,1,2)]
    cr.restore(); mul(cr,'C8AAA6'); add(cr,960,1150,900,'FFC870',.5)
S(q('h1','He knocked')-.12,knock)
def bowhead(cr,t,u):
    k=io((t-q('h1','He lowered'))/.9); hallbg(cr,t,u); add(cr,960,560,900,'FFE0A0',.6*io((t-q('h1','He lowered')-.9)/.9)); w=io((t-q('h1','“Sorry'))/.8); ray(cr,960,470+26*k,1.9,t,turn=.05,pitch=1.1*k,look=(0,.9*k-.2*w),smile=-.35,brow=(14,-4),lid=.10+.36*k-.14*w,wet=.8,tear=.0,blush=.5,mo=max(0,talk2(t))); mul(cr,mixc('E6D2DA','FFF2DC',io((t-q('h1','He lowered')-.9)/.9)))
def talk2(t):
    a,b=q('h1','“Sorry'),q('h1','Grandma',1,True); 
    if a<=t<=b: e=envl('h1'); return float(e[min(int((t-tl.ST['h1'])*30),len(e)-1)])*.5
    return 0
S(q('h1','He lowered')-.1,bowhead,('x',.25))
def groom(cr,t): # grandma's room
    def f(c):
        vg(c,-300,-200,2520,860,'F0CFA8','E4B98C'); [star(c,-200+i*160+(j%2)*80,-120+j*150,20,'E9C496',.7) for i in range(16) for j in range(7)]; vg(c,-300,860,2520,1280,'A87648','7C4E30')
        rr(c,1330,470,470,330,30); paint(c,h('C98FA0'),lw=3); rr(c,1290,640,560,260,30); paint(c,h('E7C6CC'),lw=3); rect(c,240,560,250,310,'8A5A38'); rect(c,224,544,282,22,'A8714A'); rect(c,352,446,18,100,'B68D45'); path(c,[(310,450),(414,450),(452,330),(270,330)],ten=.1); paint(c,h('FFE3A0'),lw=3); rr(c,700,170,240,300,8); paint(c,h('8A5A38'),lw=3); rect(c,718,188,204,264,'F8ECD4'); star(c,820,320,62,'2F8F8B'); star(c,820,320,34,'F0C96A')
    lay(cr,'groom',f,blur=5,tex=.1); add(cr,361,400,900,'FFC870',.55); add(cr,361,390,260,'FFF0C0',.6)
def arms_open(cr,t,u):
    k=spring(t-q('h1','She had')+.5,1.0,4); cr.save(); cam(cr,1.02+.06*u,960,560); groom(cr,t); x,y,s=960,430,1.62
    C.DRS,_d=GD,C.DRS; C.mum_body(cr,x,y,s,.5); C.DRS=_d
    for qq in(-1,1):
        a=(x+qq*210,y+560); b=(x+qq*lerp(250,560,k),y+lerp(760,440,k)); e=(x+qq*lerp(380,480,k),y+lerp(720,640,k)); nh(cr,'palm-up-hand',b[0],b[1],300,-.42*qq,GS,ax=8,ay=84,flip=qq); sleeve(cr,[a,e,(b[0]-qq*4,b[1]+14)],(190,172,134),sh(GD,1.04),sh(GD,1.2),4)
    gran(cr,x,y,s,t,body=False,smile=.85,low=.22,lid=.14,brow=(9,5),look=(0,.35),tilt=.03,wet=.5)
    cr.restore(); mul(cr,'FFEBD6')
S(q('h1','She had')-.35,arms_open,('x',.3))
def hug(cr,t,u):
    t0=h1_h; c=spring(t-t0,1.1,4.6); rock=.018*math.sin((t-t0)*2.2); cr.save(); cam(cr,1.04+.05*u,960,560); groom(cr,t); cr.translate(960,1400); cr.rotate(rock); cr.translate(-960,-1400); x,y,s=820,400,1.6
    C_=(C.HIJ,C.DRS); gran(cr,x+30*c,y+10*c,s,t,turn=.5,tilt=.06+.12*c,smile=.75,lid=max(.14,io((t-t0-.3)/.4)),brow=(9,3),look=(.5,.4),pitch=.3,glass=True)
    kx,ky=lerp(1400,1120,c),lerp(640,596,c); tee(cr,kx+30,ky+20,1.5,.5,lean=20); ray_head(cr,kx,ky,1.42,tilt=-.12-.12*c,turn=-.5,lid=io((t-t0-.2)/.4),smile=.55,brow=(10,2),blush=.55,look=(-.6,-.2),wet=.0)
    pat=12*max(0,math.sin((t-t0)*4.2))*io((t-t0-1.)/.4); hb=(kx+110+pat*.6,ky+380-pat); nh(cr,'rightwards-hand',hb[0]-30,hb[1]+6,300,-.22,GS,ax=22,ay=66); sleeve(cr,[(x+10,y+720),(x+180,y+710),(hb[0]-12,hb[1]+6)],(196,178,134),sh(GD,1.07),sh(GD,1.2),4); cr.restore(); add(cr,700,400,1100,'FFD890',.28); mul(cr,'FFEEDC'); dust(cr,t,30,.6)
h1_h=q('h1','her arms',1,True)+.05
S(h1_h,hug,('x',.3))
# the word is still ours
i1=tl.ST['i1']
S(i1-.5,lambda cr,t,u:(cr.save(),cam(cr,1.02+.14*u,960,580),gate(cr,t,'gold',1,0,1),cr.restore(),dust(cr,t,46,.7)),('x',1.0))
S(q('i1','Astaghfirullah')-.95,lambda cr,t,u:(cr.save(),cam(cr,1.5+.05*u,960,600),gate(cr,t,'gold',1,0,1),cr.restore(),cr.set_source_rgba(.06,.08,.16,.45),cr.paint(),dust(cr,t,60,.8)),('x',.5))
S(q('i1','Not typed')-.1,lambda cr,t,u:phoneshot(cr,t,u,dict(sent=0,typed=('',False),kb=True),z=(1.0,1.05),finger=lambda c,x,y,s:pfinger(c,*[lerp(a,b,io(u*1.6)) for a,b in zip(keypos(x,y,s,'g'),(1700,1250))])),('x',.35))
S(q('i1','Said',2)-.12,lambda cr,t,u:(hallbg(cr,t,u),add(cr,960,560,900,'FFE0A0',.5),ray(cr,960,470,1.9,t,turn=0,pitch=.35,look=(0,.3),smile=.18,brow=(8,3),lid=1 if t>q('i1','and meant') else .3),mul(cr,'F6E4D6')),('x',.35))
S(q('i1','So when')-.15,lambda cr,t,u:(cr.save(),cam(cr,1.0+.18*io(u),960,580),gate(cr,t,'gold',1,0,1,lambda c:ray_back(c,960,1000,.62,t,0.)),cr.restore(),dust(cr,t,46,.7)),('x',.5))
# tonight
def night(cr,t,u):
    cr.save(); cam(cr,1.03+.05*u,960,560); groom(cr,t); gran(cr,770,430,1.45,t,turn=.3,smile=.6,low=.15,look=(.5,.3)); ray(cr,1200,560,1.36,t,turn=-.35,look=(-.6,-.2),smile=.6,low=.12,brow=(7,6))
    cr.restore(); mul(cr,'FFEBD6'); dust(cr,t,20,.4)
S(tl.ST['j1']-.4,night,('x',.7))
S(q('j1','And if')-.1,lambda cr,t,u:(cr.save(),cam(cr,1.05+.22*io(u),960,500),hall(cr,t,.9,io((u-.45)*2.4)),hallgrade(cr,.9),cr.restore()),('x',.5))
S(q('j1','Next time')-.15,lambda cr,t,u:(cr.save(),cam(cr,1.02+.10*u,1000,620),hills(cr,t,u),cr.restore()),('x',.5))
S(q('j1','Share')-.2,lambda cr,t,u:(cr.save(),cam(cr,1.0+.03*u,960,540),lay(cr,'endbg',lambda c:(room(c,0.,1.),lampshade(c,0.),grade(c,1.)),blur=12),cr.restore(),cr.set_source_rgba(.04,.06,.13,.55),cr.paint(),dust(cr,t,40,.6)),('x',.6))
SH.sort(key=lambda s:s[0])
