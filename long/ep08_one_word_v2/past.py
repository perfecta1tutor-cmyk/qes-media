from home import *
import folk
from durood import arch
def palm(cr,x,y,s,t):
    cr.save(); cr.translate(x,y); cr.scale(s,s); sw=5*math.sin(t*.9+x); T=(10+sw,-400); soft(cr,0,4,90,12,a=.3)
    P=[(-20,0),(-30,-120),(-24,-260),(T[0]-13,-392),(T[0]+13,-392),(2,-260),(2,-120),(24,0)]; path(cr,P,ten=.4); paint(cr,h('9A7048'),lw=3,lo=.6)
    for i in range(15): yy=-18-i*25; k=-yy/400; xx=-6-14*math.sin(k*2.6)+k*(T[0]+4); stroke(cr,[(xx-17+6*k,yy),(xx,yy+7),(xx+17-6*k,yy)],h('6B4A2C'),3,.6)
    for i,(a,L) in enumerate(((-1.75,200),(1.8,205),(-1.25,235),(1.3,240),(-.75,225),(.8,230),(-.28,200),(.3,205),(-2.15,150),(2.2,150))):
        a+=.035*math.sin(t*1.2+i*1.7); c=h(('4E8A4C','5F9E56','72B060')[i%3]); dx,dy=math.sin(a),-math.cos(a); M=12; pts=[]
        for j in range(M+1): u=j/M; pts.append((T[0]+dx*L*u,T[1]+dy*L*u*.8+L*.75*u*u*(.5+.5*abs(dx))))
        for j in range(2,M+1):
            u=j/M; p=pts[j]; q=pts[j-1]; ax,ay=p[0]-q[0],p[1]-q[1]; n=math.hypot(ax,ay); ax/=n; ay/=n; l=62*math.sin(min(1,u*1.12)*math.pi*.86+.25)+8
            for sd in(-1,1): ex,ey=p[0]+(ax*.62-ay*sd*.62)*l,p[1]+(ay*.62+ax*sd*.62)*l+l*.30; poly(cr,[(q[0],q[1]),(p[0],p[1]),(ex,ey)],sh(c,.86 if sd>0 else 1.08))
        stroke(cr,pts[::3]+[pts[-1]],sh(c,.62),4)
    for k in range(7): ell(cr,T[0]-22+k*7,T[1]+10+6*(k%2),7,8); cr.set_source_rgb(*h('8A4A26')); cr.fill()
    cr.restore()
SAND,SAND2=h('E2BE87'),h('B98550')
def folkrow(cr,y,xs,s,t,bow=0,walk=0,off=0,ids=None):
    for i,x in enumerate(xs): folk.back(cr,x,y+(i%3)*14*s,s,ids[i] if ids else 3+(i*3+off)%8,bow,t+i*.7,walk=walk)
def sky(cr,a,b,y1=900): vg(cr,-400,-300,2720,y1,a,b)
def clouds(cr,t,key,c='FFFFFF',y=180,n=7,a=.8,sp=9,sc=1.):
    def f(c2):
        for i in range(n):
            r=rnd(i+9); x=-200+i*2300/n+r.random()*160; yy=y+r.random()*190-60
            for k in range(9): ell(c2,x+(k-4)*46*sc+r.random()*30,yy-26*math.sin(k/8*3.14)*sc*(1+r.random()),70*sc*(.6+r.random()*.6),30*sc*(.7+r.random()*.6)); c2.set_source_rgba(*(h(c)),.55); c2.fill()
    d=(t*sp)%600-300; lay(cr,'cl'+key,f,blur=13,dx=d,a=a)
def ridge(cr,y,amp,c,seed,c2=None,y1=1300):
    cr.new_path(); cr.move_to(-400,y1); r=rnd(seed); ph=[r.random()*6 for _ in range(4)]
    for i in range(0,137): x=-400+i*20; cr.line_to(x,y-amp*(.6*math.sin(x*.0031+ph[0])+.3*math.sin(x*.0083+ph[1])+.12*math.sin(x*.023+ph[2])+.05*math.sin(x*.061+ph[3])))
    cr.line_to(2400,y1); cr.close_path(); g=cairo.LinearGradient(0,y-amp,0,y+260); c=h(c); g.add_color_stop_rgb(0,*sh(c,1.1)); g.add_color_stop_rgb(1,*(h(c2) if c2 else sh(c,.78))); cr.set_source(g); cr.fill()
def sunball(cr,x,y,r=58,a=.8,c='FFE3A0'): glow(cr,x,y,r*9,h(c),a); ell(cr,x,y,r,r); cr.set_source_rgb(*h('FFF7DE')); cr.fill()
def rays(cr,x,y,n,L,a,t,c=(1,.9,.6),sp=1.):
    for i in range(n):
        an=i/n*2*math.pi*sp+.05*math.sin(t*.5+i*2); w=.05+.03*math.sin(i*3.1); g=cairo.RadialGradient(x,y,0,x,y,L); g.add_color_stop_rgba(0,*c,a*(.6+.4*math.sin(t*.8+i*1.7))); g.add_color_stop_rgba(1,*c,0); cr.new_path(); cr.move_to(x,y); cr.line_to(x+L*math.cos(an-w),y+L*math.sin(an-w)); cr.line_to(x+L*math.cos(an+w),y+L*math.sin(an+w)); cr.close_path(); cr.set_source(g); cr.fill()
# ------------------------------------------------ the gate
GX,GB=960,860
def garch(cr,g=0,w=300,hh=520): cr.new_path(); cr.move_to(GX-w/2-g,GB); cr.line_to(GX-w/2-g,GB-hh+w/2); cr.arc(GX,GB-hh+w/2,w/2+g,math.pi,2*math.pi); cr.line_to(GX+w/2+g,GB); cr.close_path()
def bricks(cr,x0,y0,x1,y1,c,seed,bw=92,bh=40):
    r=rnd(seed); y=y0; j=0
    while y<y1:
        x=x0-(bw/2 if j%2 else 0)
        while x<x1:
            a,b=max(x,x0),min(x+bw-4,x1)
            if b-a>6: rect(cr,a,y,b-a,bh-4,sh(c,.90+.16*r.random()))
            x+=bw
        y+=bh; j+=1
def wall_s(cr):
    c=h('CFA369'); y0=330
    for x0,x1,yy in((-300,GX-184,y0),(GX+184,2220,y0),(GX-184,GX+184,y0)):
        rect(cr,x0,yy,x1-x0,GB-yy+20,sh(c,.72)); bricks(cr,x0,yy,x1,GB+20,c,int(x0)+5)
    for i in range(20): rect(cr,-300+i*128,y0-52,80,54,sh(c,.98)); rect(cr,-300+i*128,y0-52,80,6,sh(c,1.15)); rect(cr,-300+i*128+74,y0-46,6,48,sh(c,.7))
    for tx in(GX-460,GX+250):
        rect(cr,tx-6,y0-160,222,GB-y0+180,sh(c,.6)); bricks(cr,tx,y0-150,tx+210,GB+20,sh(c,.95),int(tx)); vg(cr,tx+140,y0-150,70,GB+20,(0,0,0),(0,0,0),.16)
        rect(cr,tx-14,y0-166,238,20,sh(c,1.1)); [rect(cr,tx-10+i*62,y0-214,44,50,sh(c,1.02)) for i in range(4)]
        arch(cr,tx+105,y0+60,44,120); cr.set_source_rgb(*h('4A3222')); cr.fill()
    garch(cr,40); cr.set_source_rgb(*sh(c,.62)); cr.fill()
    for i in range(15): a=math.pi+i/14*math.pi; cr.save(); cr.translate(GX+172*math.cos(a),GB-370+172*math.sin(a)); cr.rotate(a+math.pi/2); rect(cr,-17,-20,32,40,sh(c,.98+.1*(i%2))); cr.restore()
    for i in range(9): [rect(cr,GX+q*172-20,GB-366+i*42,40,38,sh(c,.96+.1*(i%2))) for q in(-1,1)]
    cr.set_operator(cairo.OPERATOR_CLEAR); garch(cr); cr.fill(); cr.set_operator(cairo.OPERATOR_OVER)
def inner_s(cr):          # the town through the gate: houses, palms, food on a stall
    r=rnd(8)
    for i in range(7): x=GX-230+i*70; hh=150+130*r.random(); rect(cr,x,GB-120-hh,76,hh+130,sh(h('E6C08A'),.88+.2*r.random())); rect(cr,x+24,GB-90-hh,20,30,'7A5638')
    vg(cr,GX-260,GB-120,520,GB+30,'E9CB95','C89C62')
def doors(cr,op):
    cr.save(); garch(cr); cr.clip()
    for q in(-1,1):
        w=150*(1-.84*op); x=GX-150 if q<0 else GX+150-w; rect(cr,x,GB-530,w,540,'7A4D2C'); [rect(cr,x+w*i/4,GB-530,max(2,w*.03),540,'54331C') for i in range(5)]; [rect(cr,x,GB-530*k,w,16,'3A2E28') for k in(.25,.55,.85)]
    cr.restore()
def gate(cr,t,mood='morning',op=1.,par=0.,light=0.,people=None):
    S={'morning':('7FB9DE','FFE2AE','F2CE98'),'storm':('3B3A4E','8C6A5A','7C6658'),'quiet':('8FBCD6','F7DDB0','E8C48E'),'gold':('E9A35C','FFE9B8','F5CF92')}[mood]
    sky(cr,S[0],S[1]); 
    if mood!='storm': sunball(cr,1500,170,50,.7)
    clouds(cr,t,mood,'FFFFFF' if mood!='storm' else '4A4452',y=150,a=.8 if mood!='storm' else 1,sp=9 if mood!='storm' else 40,sc=1 if mood!='storm' else 1.7,n=7 if mood!='storm' else 12)
    cr.save(); cr.translate(par*.25,0); ridge(cr,420,70,S[2],3); ridge(cr,500,50,mix('a' and h(S[2]),h('B98A5C'),.4) and 'D9B07A' if mood!='storm' else '6E5A50',5); cr.restore()
    cr.save(); cr.translate(par*.6,0); lay(cr,'inner',inner_s,blur=1.2); palm(cr,GX+90,GB-60,.55,t)
    if light>0: glow(cr,GX,GB-260,520,h('FFF0B8'),.95*light)
    doors(cr,op); cr.restore()
    cr.save(); cr.translate(par,0); lay(cr,'wall',wall_s,tex=.2)
    if light>0: cr.save(); garch(cr); cr.clip(); rays(cr,GX,GB-300,18,900,.3*light,t); cr.restore(); add(cr,GX,GB-240,640,'FFE3A0',.55*light)
    lay(cr,'gground',lambda c:(vg(c,-300,GB-6,2520,1280,'E3BE86','B07C48'),[ell(c,rnd(i).random()*2400-250,GB+20+rnd(i+90).random()*380,40+rnd(i+7).random()*90,5+rnd(i).random()*7) or c.set_source_rgba(.45,.28,.14,.16) or c.fill() for i in range(60)]),tex=.22)
    if light>0: cr.save(); cr.new_path(); cr.move_to(GX-140,GB-4); cr.line_to(GX+140,GB-4); cr.line_to(GX+420,1300); cr.line_to(GX-420,1300); cr.close_path(); cr.set_source_rgba(1,.92,.65,.34*light); cr.fill(); cr.restore()
    cr.restore(); palm(cr,150+par*1.2,GB+70,1.15,t); palm(cr,1800+par*1.2,GB+110,1.3,t+2)
    if people: people(cr)
    if mood=='storm': mul(cr,'9A8AA0')
    else: mul(cr,'FFF1DC')
def duststorm(cr,t,a=1.):
    def f(c): [ (ell(c,rnd(i).random()*1500+210,rnd(i+5).random()*1200-60,140+rnd(i+9).random()*260,30+rnd(i+3).random()*60),c.set_source_rgba(.62,.46,.34,.22),c.fill()) for i in range(90)]
    for k in(0,1): d=((t*(260+90*k)+k*500)%1800)-900; lay(cr,'storm',f,blur=24,dx=d,dy=40*math.sin(t+k*2),a=a*(1-abs(d)/900)**.6)
    for i in range(70): r=rnd(i); x=(r.random()*2200+t*(700+500*r.random()))%2200-140; y=r.random()*1080+20*math.sin(t*3+i); stroke(cr,[(x,y),(x+20+22*r.random(),y+3)],h('E8C79A'),2+2*r.random(),.5*a)
# ------------------------------------------------ desert, rock, springs
def desert(cr,t,key='d',hot=1.,par=0.):
    sky(cr,'7DB6DA' if hot<.5 else 'E9B06A','FFE6B4'); sunball(cr,1420,190,56,.9 if hot>.5 else .6)
    for i,(y,a,c) in enumerate(((560,60,'E6BC82'),(650,56,'D9A668'),(760,44,'CB9356'))): cr.save(); cr.translate(par*(.3+.3*i),0); ridge(cr,y,a,c,11+i); cr.restore()
    cr.save(); cr.translate(par,0); lay(cr,key+'g',lambda c:(vg(c,-300,800,2520,1280,'DDAE70','AE7841'),[stroke(c,[(rnd(i).random()*2400-300,830+i*9),(rnd(i).random()*2400-100,838+i*9),(rnd(i).random()*2400+60,832+i*9)],h('8E5E30'),3,.22) for i in range(46)]),tex=.22); cr.restore()
def rock_s(cr):
    P=[(470,900),(500,700),(590,560),(690,470),(820,400),(960,372),(1100,396),(1240,470),(1340,580),(1420,710),(1460,900)]
    path(cr,P+[(960,930)],ten=.3); paint(cr,h('A8825E'),lw=5,hi=1.28,lo=.5)
    for Q,c,a in(([(690,470),(820,400),(860,620),(760,760),(590,700),(590,560)],1.14,.8),([(960,372),(1100,396),(1120,600),(980,700),(860,620),(820,400)],1.24,.8),([(1240,470),(1340,580),(1420,710),(1300,820),(1160,740),(1120,600)],.74,.8),([(760,760),(980,700),(1010,900),(720,905)],.92,.7),([(1120,600),(1160,740),(1140,900),(1010,900),(980,700)],.82,.8)): poly(cr,Q,sh(h('A8825E'),c),0,a)
    path(cr,P+[(960,930)],ten=.3); cr.clip()
    for i in range(40):
        r=rnd(i); x=560+r.random()*800; y=480+r.random()*400; stroke(cr,[(x,y),(x+14+20*r.random(),y+10),(x+24+30*r.random(),y+8+16*r.random())],h('5E4228'),3,.35)
SPR=[(560,700,-260),(640,620,-200),(720,700,-150),(790,560,-110),(850,690,-70),(920,600,-25),(990,700,25),(1060,580,70),(1130,690,115),(1200,600,165),(1280,690,215),(1350,740,285)]
def water_stream(cr,P,w0,w1,t,a=1.,seed=0):
    """a running stream along points, with moving highlights"""
    for c,k,al in((h('3E8FB8'),1.12,.9*a),(h('7CCBE6'),.9,a),(h('BDEBF7'),.45,.85*a)):
        n=len(P)-1
        for i in range(n*8):
            u=i/(n*8); j=min(int(u*n),n-1); f=u*n-j; x=lerp(P[j][0],P[j+1][0],f); y=lerp(P[j][1],P[j+1][1],f); ell(cr,x,y,lerp(w0,w1,u)*k,lerp(w0,w1,u)*k*.8)
        cr.set_source_rgba(*c,al); cr.fill()
def stream2(cr,P,w0,w1,t,a=1.,k=1.):
    """smooth ribbon; k = how far it has run"""
    n=len(P)-1; Q=[]; N=60
    for i in range(int(N*k)+1):
        u=i/N; j=min(int(u*n),n-1); f=u*n-j; p=[P[max(j-1,0)],P[j],P[j+1],P[min(j+2,n)]]; cm=lambda q:.5*((2*p[1][q])+(-p[0][q]+p[2][q])*f+(2*p[0][q]-5*p[1][q]+4*p[2][q]-p[3][q])*f*f+(-p[0][q]+3*p[1][q]-3*p[2][q]+p[3][q])*f**3); Q.append((cm(0)+2.5*math.sin(u*30-t*7),cm(1),lerp(w0,w1,u**1.4)))
    if len(Q)<2: return
    for c,m,al in((h('2F7FAE'),1.18,.85),(h('66BFE2'),1.,1),(h('C9F1FA'),.36,.9)):
        cr.new_path(); [cr.line_to(x-w*m,y) for x,y,w in Q]; [cr.line_to(x+w*m,y) for x,y,w in Q[::-1]]; cr.close_path(); cr.set_source_rgba(*c,al*a); cr.fill()
    for i in range(10):
        u=((i/10+t*.5)%1)*k; q=Q[min(int(u*N),len(Q)-1)]; stroke(cr,[(q[0]-q[2]*.5,q[1]),(q[0]+q[2]*.2,q[1]+5+q[2]*.5)],(1,1,1),2+q[2]*.16,.75*a)
def springs(cr,t,run):
    for i,(x,y,dx) in enumerate(SPR):
        k=cl(run*3.2-i*.16)
        if k<=0: continue
        yb=888; P=[(x,y),(x+dx*.04,lerp(y,yb,.45)),(x+dx*.12,yb-10),(x+dx*.9,yb+60),(x+dx*2.1,1010),(x+dx*3.4,1180)]
        stream2(cr,P,10,44+abs(dx)*.07,t+i*.37,1,io(k)); glow(cr,x,y,40,(1,1,1),.5*k)
        if k>.35: [ (ell(cr,x+dx*.12+(rnd(i*9+j).random()-.5)*46,yb-12-abs(math.sin(t*6+j*1.3))*22,4,4),cr.set_source_rgba(1,1,1,.7),cr.fill()) for j in range(6)]
def rockscene(cr,t,crack=0.,run=0.,par=0.,green=0.,people=None):
    desert(cr,t,'r',1-.7*green,par); cr.save(); cr.translate(par*.9,0); soft(cr,960,905,620,46,a=.45); lay(cr,'rock',rock_s,tex=.3)
    if crack>0:
        for x,y,dx in SPR: glow(cr,x,y,64*crack,h('FFF6D0'),.9*crack*(1-run)); 
        for P in([(960,372),(940,470),(975,560),(950,700)],[(940,470),(850,540),(790,560)],[(975,560),(1060,580),(1200,600)],[(950,700),(850,690),(720,700),(560,700)],[(950,700),(1130,690),(1280,690)]): n=max(2,int(len(P)*crack+.99)); stroke(cr,P[:n],h('4A3019'),7,.9*crack); stroke(cr,P[:n],h('FFF2C0'),2.6,.9*crack*(1-.6*run))
    springs(cr,t,run)
    if green>0:
        for i in range(60):
            r=rnd(i+400); x=r.random()*2300-200; y=905+r.random()*210; 
            if 620<x<1300 and y<960: continue
            for j in(-1,0,1): stroke(cr,[(x+j*7,y),(x+j*13+3*math.sin(t*1.6+i),y-(16+22*r.random())*green)],h('6FA552'),4,green)
    cr.restore()
    if people: people(cr)
    mul(cr,'FFF2DF')
def pot(cr,x,y,s,c='C66F45'): cr.save(); cr.translate(x,y); cr.scale(s,s); path(cr,[(-30,-120),(30,-120),(26,-92),(62,-44),(58,-8),(30,8),(-30,8),(-58,-8),(-62,-44),(-26,-92)]); paint(cr,h(c),lw=3.4); ell(cr,0,-120,31,8); cr.set_source_rgb(*sh(h(c),.45)); cr.fill(); cr.restore()
# ------------------------------------------------ food
def quail(cr,x,y,s,t,flip=1,peck=0.):
    cr.save(); cr.translate(x,y); cr.scale(s*flip,s); soft(cr,0,30,50,8,a=.35); [stroke(cr,[(q,18),(q+2,34)],h('C9803A'),4) for q in(-8,8)]; b=3*abs(math.sin(t*4)); path(cr,[(-58,-6),(-34,-30),(6,-34),(38,-14),(34,14),(0,26),(-34,16)]); paint(cr,h('A87B4E'),lw=3); [stroke(cr,[(-40+i*14,-14),(-30+i*14,-6)],h('F0DDB8'),4,.8) for i in range(5)]
    hx_,hy=lerp(44,60,peck),lerp(-36,14,peck)-b; ell(cr,hx_,hy,19,18); paint(cr,h('8C6038'),lw=3); stroke(cr,[(hx_-6,hy-10),(hx_+8,hy-8)],h('F4E6C6'),4); ell(cr,hx_+7,hy-2,3,3); cr.set_source_rgb(0,0,0); cr.fill(); poly(cr,[(hx_+17,hy-3),(hx_+30,hy+2),(hx_+16,hy+6)],'3E2C20'); cr.restore()
def manna(cr,t,par=0.):
    sky(cr,'8DB9E0','FFDDB6'); sunball(cr,420,430,60,.95,'FFD9A0'); clouds(cr,t,'m','FFF3E0',y=120,a=.6); cr.save(); cr.translate(par*.4,0); ridge(cr,560,60,'D9B48C',21); cr.restore(); cr.save(); cr.translate(par,0)
    lay(cr,'mg',lambda c:(ridge(c,690,36,'D8A86C',22),vg(c,-300,760,2520,1280,'D9AC70','AD7A45')),tex=.2)
    for i in range(13):
        r=rnd(i+30); x=-60+i*165+r.random()*60; y=740+r.random()*290; s=.6+(y-740)/330; soft(cr,x,y+4,100*s,14*s,a=.3)
        for j in range(9): a=-1.35+j*.34+.02*math.sin(t*1.4+j); stroke(cr,[(x,y),(x+60*s*math.sin(a),y-58*s*math.cos(a*.8)),(x+96*s*math.sin(a),y-88*s*math.cos(a*.8))],sh(h('8DA06A'),.9+.04*(j%4)),7*s)
        for j in range(16): q=rnd(i*40+j); a=-1.3+q.random()*2.6; d=.35+.65*q.random(); ell(cr,x+96*s*math.sin(a)*d,y-88*s*math.cos(a*.8)*d,7*s,6*s); cr.set_source_rgb(*h('FFFDF2')); cr.fill()
    for i in range(90): q=rnd(i+800); ell(cr,q.random()*2200-150,790+q.random()*290,4+3*q.random(),3+2*q.random()); cr.set_source_rgba(1,.99,.93,.95); cr.fill()
    for i,(x,y,s,f) in enumerate(((520,900,1.25,1),(760,850,.95,1),(1180,930,1.35,-1),(1420,860,1.,-1),(1010,820,.8,1),(300,990,1.4,1),(1640,980,1.4,-1))): quail(cr,x+12*math.sin(t*.5+i),y,s,t+i,f,io(abs(math.sin(t*.9+i*1.3))*1.6-.6))
    cr.restore(); add(cr,420,430,900,'FFD9A0',.5)
def bowlw(cr,x,y,s,c,fill):
    cr.save(); cr.translate(x,y); cr.scale(s,s); soft(cr,0,86,150,22,a=.4); ell(cr,0,0,130,32); paint(cr,sh(h(c),.6),lw=3.4); fill(cr); path(cr,[(-131,2),(-104,62),(-50,88),(50,88),(104,62),(131,2),(80,24),(0,32),(-80,24)]); paint(cr,h(c),lw=3.4,lo=.62); cr.restore()
def f_manna(cr): [ (ell(cr,-96+rnd(i).random()*192,-6-34*(1-abs(-96+rnd(i).random()*192)/110)*rnd(i+3).random()+6,14,12),paint(cr,h('FFFCEF'),lw=2,lo=.88)) for i in range(34)]
def f_quail(cr):
    for q in(-52,50): path(cr,[(q-56,6),(q-46,-34),(q-4,-52),(q+42,-32),(q+52,4),(q,18)]); paint(cr,h('B96A34'),lw=3,hi=1.3,lo=.6); stroke(cr,[(q+36,-12),(q+68,-32)],h('F6E6CB'),9); stroke(cr,[(q-24,-30),(q,-38),(q+20,-30)],h('F0B27A'),6,.7)
def f_lentil(cr): [ (ell(cr,-106+rnd(i).random()*212,-4+rnd(i+5).random()*22-12*(1-abs(rnd(i).random()-.5)*2),10,6,rnd(i).random()),paint(cr,h(('C2703A','A85A2E','D68B4C')[i%3]),lw=1.2)) for i in range(90)]
def greens(cr,x,y,s):
    cr.save(); cr.translate(x,y); cr.scale(s,s); soft(cr,0,8,120,18,a=.35)
    for i in range(9): a=-1.1+i*.275; path(cr,[(0,0),(60*math.sin(a)-18,-90*math.cos(a*.6)),(120*math.sin(a),-190*math.cos(a*.55)),(60*math.sin(a)+20,-84*math.cos(a*.6))]); paint(cr,h(('5FA052','74B55E','4C8C48')[i%3]),lw=3); stroke(cr,[(0,0),(112*math.sin(a),-176*math.cos(a*.55))],h('CFE6A8'),3,.7)
    rr(cr,-26,-18,52,26,10); paint(cr,h('C9A060'),lw=3); cr.restore()
def cucum(cr,x,y,s):
    cr.save(); cr.translate(x,y); cr.scale(s,s); soft(cr,0,16,140,16,a=.35)
    for dx,dy,r in((-6,-52,-.10),(10,-8,.06),(-20,-96,.05)): cr.save(); cr.translate(dx,dy); cr.rotate(r); path(cr,[(-128,0),(-96,-26),(0,-31),(98,-24),(128,2),(96,24),(0,29),(-96,23)]); paint(cr,h('5E9C4A'),lw=3.2,lo=.66); [stroke(cr,[(-96+i*34,-10+(i%2)*14),(-78+i*34,-10+(i%2)*14)],h('A5CF82'),5,.75) for i in range(6)]; cr.restore()
    cr.restore()
def bulb(cr,x,y,s,c,c2,cloves=False):
    cr.save(); cr.translate(x,y); cr.scale(s,s); soft(cr,0,6,66,12,a=.35); path(cr,[(-9,-150),(9,-150),(14,-112),(54,-78),(66,-34),(40,2),(0,10),(-40,2),(-66,-34),(-54,-78),(-14,-112)]); paint(cr,h(c),lw=3.4,lo=.7)
    for q in((-34,-14,14,34) if not cloves else(-24,24)): stroke(cr,[(q*.25,-116),(q*1.1,-54),(q*.5,2)],h(c2),3.6,.75)
    [stroke(cr,[(q,8),(q*1.6,18)],h('B99B72'),3) for q in(-8,0,8)]; cr.restore()
def cloth_s(cr):
    vg(cr,-300,-200,2520,700,'C99762','A9744A'); vg(cr,-300,560,2520,1280,'9A6238','6E4226')
    for i in range(60): r=rnd(i+60); stroke(cr,[(r.random()*2500-300,r.random()*760-190),(r.random()*2500-250,r.random()*760-190)],h('7A4E2C'),2,.10)
    poly(cr,[(150,640),(1770,640),(2160,1290),(-240,1290)],'F3E4C6'); 
    for i in range(9): a=150+i*200; b=-240+i*296; poly(cr,[(a,640),(a+66,640),(b+98,1290),(b,1290)],'B5523F' if i%2==0 else '2F7F7B',0,.85)
    rect(cr,-300,560,2520,6,'D9A870',.6)
def foods(cr,t,n,hushed=0.):
    """n = list of appear times for greens, cucumbers, garlic, lentils, onions"""
    lay(cr,'cloth',cloth_s,tex=.16)
    def pop(t0): return spring(t-t0,1.6,6)
    for (x,f),t0 in zip(((330,lambda:greens(cr,0,0,1.15)),(650,lambda:cucum(cr,0,0,1.02)),(960,lambda:(bulb(cr,-64,0,.86,'FBF5EA','CDBBA0',True),bulb(cr,56,16,.92,'FBF5EA','CDBBA0',True))),(1270,lambda:bowlw(cr,0,-70,.98,'9A6238',f_lentil)),(1590,lambda:(bulb(cr,-66,0,1.06,'A0476A','D98CA8'),bulb(cr,62,14,1.12,'A0476A','D98CA8')))),n):
        k=pop(t0)
        if k>0: cr.save(); cr.translate(x,880-30*(1-min(k,1))); cr.scale(k,k); f(); cr.restore()
def scales(cr,t,k):
    """what is better against what is less"""
    sky(cr,'D99A5C','F7D9A2',1300); glow(cr,960,420,900,h('FFF0C0'),.8); dust(cr,t,30,.5); a=.17*k+.012*math.sin(t*1.7); X,Y=960,330
    rect(cr,X-11,Y,22,600,'7A5230'); path(cr,[(X-180,960),(X-120,915),(X+120,915),(X+180,960)],ten=.2); paint(cr,h('8A5C36'),lw=4); cr.save(); cr.translate(X,Y); cr.rotate(-a); rr(cr,-460,-12,920,24,12); paint(cr,h('B98A45'),lw=4); cr.restore(); ell(cr,X,Y,26,26); paint(cr,h('E2B552'),lw=4)
    for q in(-1,1):
        px,py=X+q*450*math.cos(a),Y-q*450*math.sin(a)*1; sw=8*math.sin(t*1.3+q); [stroke(cr,[(px,py),(px+sw+d*150,py+250)],h('6B4A2A'),4) for d in(-1,0,1)]; cr.save(); cr.translate(px+sw,py+250); 
        if q<0: cr.save(); cr.translate(-64,-40); cr.scale(.55,.55); bowlw(cr,0,-16,1,'9A6238',f_manna); cr.restore(); cr.save(); cr.translate(70,-40); cr.scale(.55,.55); bowlw(cr,0,-16,1,'7A5638',f_quail); cr.restore()
        else: cucum(cr,-40,-6,.55); bulb(cr,52,0,.62,'A0476A','D98CA8'); bulb(cr,104,0,.5,'FBF5EA','CDBBA0',True)
        path(cr,[(-176,0),(-110,40),(0,56),(110,40),(176,0)],ten=.4); paint(cr,h('C9973F'),lw=4); cr.restore()
def ruin(cr,t,par=0.):
    sky(cr,'3E3B4C','8E6E62'); clouds(cr,t,'rn','544C58',y=170,a=1,sp=26,sc=1.8,n=12); ridge(cr,560,60,'6E5A54',31); cr.save(); cr.translate(par,0)
    def f(c):
        vg(c,-300,760,2520,1280,'8A6C56','4E3A30')
        for i,(x,w_,hh) in enumerate(((200,220,250),(470,160,150),(1080,260,320),(1400,170,200),(1640,210,130))):
            r=rnd(i); P=[(x,800),(x,800-hh)]; n=7; P+=[(x+w_*(j+1)/n,800-hh+ (r.random()*70 if j%2 else -20*r.random())+j*10) for j in range(n)]; P+=[(x+w_,800)]; poly(c,P,sh(h('9A7A5C'),.8+.1*(i%2)),4); arch(c,x+w_*.45,800,54,110); c.set_source_rgb(*h('3A2A24')); c.fill()
        for i in range(40): r=rnd(i+70); x=r.random()*2200-150; y=820+r.random()*260; poly(c,[(x,y),(x+16,y-14),(x+36,y-8),(x+44,y+6),(x+12,y+12)],'6E5442',2)
    lay(cr,'ruin',f,tex=.25); cr.restore()
def lampsout(cr,t,outs):
    """a row of oil lamps; each one goes out at its time. Nobody is shown."""
    vg(cr,-400,-300,2720,1400,'2A2438','14101E'); lay(cr,'shelf',lambda c:(bricks(c,-300,-200,2220,1280,h('4A3A40'),5,150,70),vg(c,-300,700,2520,760,'7A5638','4E3424'),vg(c,-300,760,2520,1280,'2E2028','140E16')),tex=.25); mul(cr,'6A5A78')
    for i in range(7):
        x=300+i*220; on=1-cl((t-outs[i])/.25) if i<len(outs) else 1.; fl=1+.12*math.sin(t*11+i*2)
        path(cr,[(x-70,664),(x-30,648),(x+30,650),(x+84,636),(x+92,650),(x+40,690),(x-20,702),(x-62,692)]); paint(cr,h('B5714A'),lw=3.4)
        if on>0: add(cr,x+86,600,330*fl,'FFB050',.75*on); path(cr,[(x+86,642),(x+74,616),(x+86+4*math.sin(t*9+i),574-8*fl),(x+98,614)]); cr.set_source_rgba(*h('FFD982'),on); cr.fill(); ell(cr,x+86,622,6,14); cr.set_source_rgba(1,1,.9,on); cr.fill()
        else:
            u=t-outs[i]; [ (ell(cr,x+86+10*math.sin(u*2+j),630-((u*50+j*26)%150),7+j*2,10+j*2),cr.set_source_rgba(.75,.72,.8,.25*max(0,1-u/4)),cr.fill()) for j in range(5)]
def limits(cr,t,u):
    """a line in the sand, and footprints that keep crossing it"""
    sky(cr,'4A4458','A07C66',500); lay(cr,'lim',lambda c:(vg(c,-300,-200,2520,1280,'A98662','7C5A3E'),[stroke(c,[(rnd(i).random()*2500-300,-180+i*24),(rnd(i+1).random()*2500-300,-172+i*24)],h('5E422C'),4,.14) for i in range(60)]),tex=.3)
    stroke(cr,[(-200,640),(500,620),(1100,650),(2100,618)],h('F6E3BE'),20,.9); stroke(cr,[(-200,652),(500,632),(1100,662),(2100,630)],h('5E422C'),6,.5)
    for k,(x0,a) in enumerate(((420,.10),(980,-.06),(1480,.05))):
        for j in range(12):
            if u*14-k*2.2<j: break
            y=1050-j*86; x=x0+(1050-y)*a+(26 if j%2 else -26); cr.save(); cr.translate(x,y); cr.rotate(a+(.12 if j%2 else -.12)); ell(cr,0,0,17,32); cr.set_source_rgba(.22,.13,.08,.55); cr.fill(); ell(cr,0,36,13,14); cr.fill(); cr.restore()
# ------------------------------------------------ light on water, lanterns
def seaw(cr,y0,t,c1,c2,hl='FFFFFF',a=.35,n=40,amp=1.):
    vg(cr,-400,y0,2720,1300,c1,c2)
    for i in range(n):
        r=rnd(i+200); d=i/n; y=y0+8+(d**1.7)*(1080-y0); L=40+260*d; x=((r.random()*2500+t*(10+40*d)*(1 if i%2 else -1))%2700)-400; stroke(cr,[(x,y),(x+L*.5,y-(2+7*d)*amp*math.sin(t*1.2+i)),(x+L,y)],h(hl),1.5+3.5*d,a*(.4+.6*r.random()))
def lightwater(cr,t,u,par=0.):
    """night turning to dawn over still water: a path of light"""
    k=io(u); sky(cr,mixc('141C40','5A7FB8',k),mixc('5A4478','FFD9A0',k),560); 
    for i in range(60): r=rnd(i); ell(cr,r.random()*1920,r.random()*460,2.3,2.3); cr.set_source_rgba(1,1,1,(1-k)*(.5+.4*math.sin(t*2+i))); cr.fill()
    sy=lerp(600,430,k); glow(cr,960,sy,760,h('FFD890'),.55+.45*k); ell(cr,960,sy,64,64); cr.set_source_rgb(*h('FFF6D8')); cr.fill(); clouds(cr,t,'lw','FFD9B8',y=230,a=.5*k+.1); ridge(cr,560,34,'4A4468' ,41); seaw(cr,560,t,mixc('2A3468','7FA6C8',k),mixc('0E1430','2E5C86',k),'FFE9BE',.35)
    for i in range(46): d=i/46; y=566+d**1.6*520; w=(26+150*d)*(1+.25*math.sin(t*2.2+i*1.7)); ell(cr,960+10*math.sin(t*1.6+i)*d*3,y,w,2+5*d); cr.set_source_rgba(1,.90,.62,.5*(.5+.5*k)); cr.fill()
def lantern(cr,x,y,s,on,t):
    cr.save(); cr.translate(x,y); cr.scale(s,s); on>0 and glow(cr,0,0,240,h('FFD27A'),.85*on); path(cr,[(-30,-70),(30,-70),(50,0),(30,70),(-30,70),(-50,0)]); paint(cr,mix(h('4B5470'),h('FFE7A6'),cl(on)),lw=5); rr(cr,-34,-92,68,24,8); paint(cr,h('C9A054'),lw=4); rr(cr,-34,66,68,22,8); paint(cr,h('C9A054'),lw=4); [stroke(cr,[(q*10,-68),(q*22,0),(q*10,68)],h('C9A054'),4,.8) for q in(-1,1)]; stroke(cr,[(0,-92),(0,-120)],h('C9A054'),5)
    if on>0: ell(cr,0,10,12,24+3*math.sin(t*9+x)); cr.set_source_rgba(1,1,.92,on); cr.fill()
    cr.restore()
def lanterns(cr,t,u,last=0.):
    """one road through time, each stretch lit by its own lantern; then a dawn that reaches everyone"""
    k=io(last); sky(cr,mixc('131B3E','6FA3D0',k),mixc('4A3F74','FFE3A8',k),700)
    for i in range(70): r=rnd(i); ell(cr,r.random()*1920,r.random()*560,2.3,2.3); cr.set_source_rgba(1,1,1,(1-k)*(.5+.4*math.sin(t*2+i))); cr.fill()
    if k>0: sunball(cr,1500,lerp(620,360,k),70,.95*k); rays(cr,1500,lerp(620,360,k),20,1500,.22*k,t)
    ridge(cr,600,50,'5A5078',51) if k<.5 else ridge(cr,600,50,'B99A80',51); c=mixc('3A3558','D9B07A',k); vg(cr,-400,690,2720,1300,c,sh(c,.6)); P=[(-200,1010),(300,960),(760,900),(1150,820),(1420,740),(1500,690)]
    for w_,cc in((150,sh(c,1.25)),): 
        Q=[(P[i],P[i+1]) for i in range(5)]; L=[(x,y-w_*(y-680)/330*.5) for x,y in P]; R=[(x,y+w_*(y-680)/330*.5) for x,y in P]; path(cr,L+R[::-1],ten=.5); cr.set_source_rgb(*cc); cr.fill()
    for i,(x,y) in enumerate(((190,860),(560,800),(890,748),(1160,694),(1340,652))): s=1.25-.18*i; on=cl(u*6-i); stroke(cr,[(x,y+190*s*.9),(x,y-110*s)],h('6B4A2E'),9*s); lantern(cr,x+36*s,y-20*s,s,on,t); on>0 and (cr.save(),cr.translate(x+36*s,y+165*s),cr.scale(1,.28),glow(cr,0,0,230*s,h('FFD27A'),.55*on*(1-.6*k)),cr.restore())
# ------------------------------------------------ the mountain
def mountain(cr,t,rise=1.,light=0.,people=None,par=0.,ms=.8):
    sky(cr,mixc('4E5878','8FB9D8',light),mixc('B99A90','FFE7BE',light)); clouds(cr,t,'mt','E8DCE0' if light>.5 else '8A8498',y=140,a=.8,sp=14,sc=1.5,n=9)
    light>0 and (sunball(cr,1560,150,50,.9*light),rays(cr,1560,150,16,1500,.16*light,t)); ridge(cr,700,40,'9A8478',61)
    def f(c):
        P=[(250,640),(420,480),(560,330),(700,190),(820,60),(930,-40),(1040,40),(1150,150),(1300,290),(1480,440),(1680,640),(1420,730),(1150,700),(960,760),(700,705),(470,730)]
        path(c,P,ten=.15); paint(c,h('6E6478'),lw=5,hi=1.35,lo=.42)
        for Q,k in(([(930,-40),(1040,40),(1010,260),(1120,460),(960,700),(860,420),(880,180)],1.22),([(700,190),(820,60),(880,180),(860,420),(700,640),(620,440)],1.02),([(1150,150),(1300,290),(1480,440),(1400,640),(1120,460),(1010,260)],.70),([(560,330),(620,440),(560,690),(350,640)],.9)): poly(c,Q,sh(h('6E6478'),k),0,.72)
        c.save(); path(c,P,ten=.15); c.clip()
        for i in range(60): r=rnd(i+3); x=420+r.random()*1080; y=200+r.random()*460; stroke(c,[(x,y),(x+20*r.random()+8,y+22),(x+14+30*r.random(),y+46)],h('3A3244'),3,.3)
        c.restore(); poly(c,[(930,-40),(1040,40),(1060,120),(1000,90),(950,150),(900,80),(850,120),(820,60)],'F4F1F6')
    dy=lerp(300,-6,io(rise))+7*math.sin(t*.8); cr.save(); cr.translate(par+960*(1-ms),dy+30+700*(.8-ms)); cr.scale(ms,ms); lay(cr,'mount',f,tex=.25); cr.restore()
    soft(cr,960+par,860,760,70,a=.5*rise); lay(cr,'mtg',lambda c:vg(c,-300,790,2520,1280,'B08E6E','6E5340'),tex=.25,dx=par*1.2)
    for i in range(5): r=rnd(i+20); x=260+i*350+60*r.random(); y=812+20*r.random(); poly(cr,[(x-90,y+46),(x,y-34),(x+90,y+46)],sh(h('A5703F'),.75+.1*(i%3)),3); poly(cr,[(x-20,y+46),(x,y-4),(x+20,y+46)],'3E2A20')
    if people: people(cr)
    if light<1: mul(cr,mixc('B8B0C8','FFF4E0',light))
# ------------------------------------------------ the shore
def fish(cr,x,y,s,f,t,c='E58A6A',ph=0.):
    cr.save(); cr.translate(x,y); cr.scale(s*f,s); w=math.sin(t*8+ph)*10; path(cr,[(-46,0),(-84,-26+w),(-76,w*.5),(-84,26+w)],ten=.2); paint(cr,sh(h(c),.85),lw=2.6); path(cr,[(-52,0),(-18,-26),(26,-25),(58,-2),(26,21),(-18,23)]); paint(cr,h(c),lw=3,hi=1.3,lo=.72); path(cr,[(-8,-24),(8,-42),(22,-24)]); paint(cr,sh(h(c),.85),lw=2.4); ell(cr,36,-6,6.5,6.5); cr.set_source_rgb(1,1,1); cr.fill(); ell(cr,37.5,-6,3.4,3.4); cr.set_source_rgb(.1,.07,.07); cr.fill(); stroke(cr,[(14,-14),(8,0),(14,12)],sh(h(c),.6),3,.8); [stroke(cr,[(-26+i*14,-8),(-20+i*14,0),(-26+i*14,8)],sh(h(c),1.3),2.6,.6) for i in range(3)]; cr.restore()
FC=('E58A6A','F0C05E','7FB6D6','E5738A','9AC48A')
def net(cr,pts,t,a=1.,n=9,c='F0DDB4',m=7):
    """a net hanging between floats: pts = (x0,y0,x1,y1) top line, drop"""
    x0,y0,x1,dp=pts; f=lambda u,v:(lerp(x0,x1,u)+10*math.sin(t*1.1+v*3+u*4)*v,y0+14*math.sin(u*math.pi*3+t*1.4)*(1-v)*.4+dp*v*(.82+.18*math.sin(u*math.pi)))
    for i in range(n+m):
        for d in(0,1):
            P=[]; 
            for j in range(m+1):
                u=(i-m+j if d==0 else i-j)/n
                if -1e-6<=u<=1+1e-6: P.append(f(u,j/m))
            if len(P)>1: stroke(cr,P,h(c),3,a*.85)
    stroke(cr,[f(i/12,0) for i in range(13)],h('8A6238'),6,a); [ (ell(cr,*f(i/6,0),17,13),paint(cr,h('D9663E'),lw=3,a=a)) for i in range(7)]; stroke(cr,[f(i/12,1) for i in range(13)],h('8A6238'),5,a)
def shore(cr,t,mood='day',jump=0.,nets=0.,baskets=0.,foot=0.,par=0.):
    S={'day':('6DB4E0','FFE9C4','4FA3C8','1F6E9C','FFFFFF'),'dusk':('4A4470','F0A070','5A5E8E','232A52','FFD3A0'),'night':('10183A','3E3A6A','24305E','0C1430','C9D4F4')}[mood]
    sky(cr,S[0],S[1],470); 
    if mood=='day': sunball(cr,380,150,48,.7); clouds(cr,t,'sh','FFFFFF',y=150,a=.8)
    elif mood=='dusk': sunball(cr,960,440,70,.95,'FFC07A'); clouds(cr,t,'shd','8A5A78',y=180,a=.8)
    else: [ (ell(cr,rnd(i).random()*1920,rnd(i+3).random()*420,2.3,2.3),cr.set_source_rgba(1,1,1,.5+.4*math.sin(t*2+i)),cr.fill()) for i in range(60)]; glow(cr,1400,170,300,h('FFF2C4'),.6); ell(cr,1400,170,42,42); cr.set_source_rgb(*h('FFF6DC')); cr.fill()
    ridge(cr,470,26,{'day':'8FB3B8','dusk':'5E4A6E','night':'1E2648'}[mood],71,y1=520); seaw(cr,470,t,S[2],S[3],S[4],.4,46)
    if mood!='day': [ (ell(cr,(960 if mood=='dusk' else 1400)+8*math.sin(t*2+i),476+(i/30)**1.5*340,(16+80*i/30)*(1+.3*math.sin(t*2+i*1.7)),2+3*i/30),cr.set_source_rgba(1,.85,.6,.5),cr.fill()) for i in range(30)]
    # fish leaping close to land
    if jump>0:
        for i in range(11):
            r=rnd(i+40); T=1.5+r.random()*.7; p=((t+r.random()*9)%(T*1.35))/T; x0=240+i*145; y0=640+r.random()*110; f=1 if i%2 else -1
            if p<1 and i<jump*11: cr.save(); x=x0+f*(p-.5)*190; y=y0-150*4*p*(1-p)*(.6+.5*r.random()); cr.translate(x,y); cr.rotate(f*(p-.5)*1.9); fish(cr,0,0,.75+.25*r.random(),f,t*1.5,FC[i%5],i); cr.restore()
            for e in(0,1):
                q=p-e*.96
                if 0<q<.30: ell(cr,x0+f*(e-.5)*190,y0+6,110*q+14,24*q+4); cr.set_source_rgba(1,1,1,.8*(1-q/.3)); cr.set_line_width(4); cr.stroke(); [ (ell(cr,x0+f*(e-.5)*190+(j-2)*18*q*5,y0-70*q*(1-q*2.6)*abs(math.cos(j)),5,5),cr.set_source_rgba(1,1,1,.85),cr.fill()) for j in range(5)]
    if nets>0:
        for x0,x1 in((330,820),(1080,1560)):
            for x in(x0,x1): stroke(cr,[(x,560),(x+4,740)],h('5E3E24'),13,nets)
            net(cr,(x0,600,x1,150),t,nets)
    lay(cr,'sand'+mood,lambda c:(path(c,[(-320,850),(200,800),(700,846),(1200,806),(1700,850),(2260,800),(2260,1300),(-320,1300)],ten=.6),paint(c,h({'day':'EBCB92','dusk':'B98A78','night':'4A4A6E'}[mood]),lw=0,lo=.72),[(ell(c,rnd(i).random()*2500-280,880+rnd(i+4).random()*380,3,2),c.set_source_rgba(.4,.25,.12,.35),c.fill()) for i in range(160)]),tex=.2,dx=par)
    k=.5+.5*math.sin(t*.9); P=[(-320,838-16*k),(200,790-18*k),(700,836-14*k),(1200,796-20*k),(1700,840-14*k),(2260,790)]; stroke(cr,P,(1,1,1),13,.75 if mood=='day' else .35); stroke(cr,[(x,y+22) for x,y in P],(1,1,1),5,.35 if mood=='day' else .15)
    if foot>0:
        for j in range(13):
            y=1060-j*21; x=700+j*34; a=foot*cl((y-860+60*(1-foot))/120+.4)
            cr.save(); cr.translate(x+(12 if j%2 else -12),y); cr.rotate(.75); ell(cr,0,0,12,21); cr.set_source_rgba(.2,.12,.08,.5*a); cr.fill(); cr.restore()
    if baskets>0:
        for x in(560,1330):
            cr.save(); cr.translate(x,980); cr.scale(1.1,1.1); soft(cr,0,60,150,20,a=.4); [ (cr.save(),cr.translate(-70+j*34,-14-(j%2)*10),cr.rotate(-1.2+j*.35),fish(cr,0,0,.8,1,0,FC[(j+int(x))%5]),cr.restore()) for j in range(5)]
            path(cr,[(-124,-10),(-100,60),(100,60),(124,-10)],ten=.2); paint(cr,h('B07B45'),lw=4); [stroke(cr,[(-118+j*4,4+j*14),(118-j*4,4+j*14)],h('7A5228'),4,.8) for j in range(4)]; cr.restore()
def under(cr,t,caught=0.,hush=0.,par=0.):
    """below the surface: light shafts, fish, and the net"""
    vg(cr,-400,-300,2720,1300,mixc('5FBEE0','3E5A8A',hush),mixc('0F4A78','0E1636',hush)); rays(cr,700,-260,26,1700,.20*(1-.5*hush),t,(.8,.97,1),.5)
    lay(cr,'bed',lambda c:(ridge(c,980,40,'1F5F7E',81),[stroke(c,[(60+i*150,1060),(70+i*150,980),(54+i*150,900)],h('2E8A7A'),16,.7) for i in range(14)]),blur=3)
    net(cr,(300+par,250,1620+par,620),t,1.,13,m=9)
    for i in range(18):
        r=rnd(i+300); f=1 if i%2 else -1; tx=430+r.random()*1060; ty=360+r.random()*400; k=io(cl(caught*1.7-.5*r.random())); sp=70+60*r.random(); x=((r.random()*2400+f*t*sp)%2500)-300; y=ty+18*math.sin(t*1.2+i); X=lerp(x,tx+22*math.sin(t*2.2+i*2),k); Y=lerp(y,ty+12*math.sin(t*3+i),k); fish(cr,X,Y,.8+.5*r.random(),f,t*(1+.6*k),FC[i%5],i)
    for i in range(26): r=rnd(i+60); ell(cr,r.random()*1920+8*math.sin(t*2+i),(r.random()*1200-t*(40+40*r.random()))%1200-60,3+7*r.random(),3+7*r.random()); cr.set_source_rgba(1,1,1,.45); cr.set_line_width(2.4); cr.stroke()
def grain(cr,t,u):
    """a single grain, caught on a single hair"""
    vg(cr,-400,-300,2720,1400,'E8C48C','B5824C'); glow(cr,960,480,900,h('FFF0C4'),.9); dust(cr,t,36,.6); sw=14*math.sin(t*1.3); y=lerp(200,520,spring(u,1.1,3.5)); path_=[(-100,430),(400,500+sw*.4),(960,y+46),(1500,470-sw*.5),(2050,380)]
    stroke(cr,path_,h('3A261A'),5); cr.save(); cr.translate(960,y); cr.rotate(.25+.10*math.sin(t*1.3)); soft(cr,30,210,120,24,a=.18); path(cr,[(0,-128),(40,-76),(54,0),(38,78),(0,124),(-38,78),(-54,0),(-40,-76)]); paint(cr,h('D9A04A'),lw=5,hi=1.35,lo=.62); stroke(cr,[(4,-108),(12,0),(2,108)],h('7E5320'),7,.8); [stroke(cr,[(q*22,-84),(q*34,0),(q*20,80)],h('F3CF8A'),5,.6) for q in(-1,1)]; stroke(cr,[(0,-126),(14,-250),(50,-350)],h('C9924A'),6); cr.restore()
def hills(cr,t,u):      # next time
    sky(cr,'7FC0E6','FFEFCB'); sunball(cr,420,220,54,.8); clouds(cr,t,'h','FFFFFF',y=150,a=.85); ridge(cr,600,60,'A9CF8E',91); ridge(cr,700,50,'8DBE74',92); lay(cr,'hg',lambda c:vg(c,-300,800,2520,1280,'7FB566','4E8448'),tex=.2); palm(cr,300,900,1.1,t)
    cr.save(); cr.translate(1120+6*math.sin(t*.6),800); cr.scale(1.25,1.25); c=h('F2C04A'); soft(cr,0,140,260,30,a=.35)
    for i,x in enumerate((-130,-84,90,134)): limb(cr,(x,30),(x+4,84),(x+2*math.sin(t+i),136),(50,40,32),sh(c,.86 if i%2 else 1),3.2); path(cr,[(x-18,130),(x+18,130),(x+20,148),(x-20,148)],ten=.2); paint(cr,h('5E4028'),lw=2.6)
    stroke(cr,[(-186,-40),(-214,20+6*math.sin(t*2)),(-206+10*math.sin(t*2),84)],sh(c,.6),12); ell(cr,-206+10*math.sin(t*2),92,14,20); cr.set_source_rgb(*h('7A5228')); cr.fill()
    path(cr,[(-190,-50),(-120,-92),(0,-84),(110,-100),(176,-56),(178,24),(110,58),(-110,62),(-182,30)]); paint(cr,c,lw=3.6,lo=.72); cr.save(); cr.translate(214,-96+5*math.sin(t*1.1)); cr.rotate(.04*math.sin(t*1.1))
    for q in(-1,1): stroke(cr,[(q*26,-56),(q*44,-86),(q*34,-112)],h('FFF3DC'),14); path(cr,[(q*40,-40),(q*92,-56),(q*86,-26),(q*46,-18)]); paint(cr,c,lw=3)
    path(cr,[(-50,-50),(0,-66),(50,-50),(48,14),(34,64),(-34,64),(-48,14)]); paint(cr,c,lw=3.6); path(cr,[(-40,34),(0,24),(40,34),(38,72),(0,84),(-38,72)]); paint(cr,h('FFE3B8'),lw=3); [ (ell(cr,q*14,54,5,7),cr.set_source_rgb(*h('7A5228')),cr.fill()) for q in(-1,1)]
    for q in(-1,1): eye(cr,q*25,-12,11,14,(0,.1),max(.1,bl(t,'cow')),0,h('3A261A'),c,h('2B1A16'),0)
    cr.restore(); cr.restore()
