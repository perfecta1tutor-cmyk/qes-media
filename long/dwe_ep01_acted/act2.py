"""The rest of the episode as acted scenes. All times are the old voice-track times; show/rs2.py puts them in story order."""
from act import *
from past import palm
from home import room,table,grade
from people import ray,dad
BW=h('A86A54'); BT=h('5E7A4E')          # the brother: rust head cloth, green tunic
def bro(cr,x,y,s,t,**k): sailor(cr,x,y,s,t,c=BT,WRAP=BW,**k)
# ---------------- cold open
def o_storm(cr,t,u):
    T=(.25,2.1); fl=flash(t,T); vg(cr,-400,-300,2720,900,mix(h('0A111C'),h('9FC3E0'),fl*.6),mix(h('22404C'),h('CFE4F0'),fl*.5)); cloudbank(cr,t,'stc','22303C',60,18,60,1.7); bolt(cr,1480,-10,t,T,3); cr.save(); cam(cr,1.0+.12*u,960,640)
    waves(cr,t,640,44,'1C4450',1.1,1.3,.3,1); waves(cr,t,700,60,'1E5462',.9,1.5,.35,2); ship(cr,930+30*math.sin(t*.8),715+26*math.sin(t*1.9),.92,t,.15*math.sin(t*1.7)); waves(cr,t,850,84,'16505E',.8,1.7,.6,3); waves(cr,t,1010,90,'0F3844',.65,1.9,.6,4); cr.restore(); rain(cr,t,.6)
    if fl: add(cr,1100,100,1800,'BFE0FF',.35*fl)
def o_shore(cr,t,u):
    """a wave carries an empty boat onto the sand"""
    beachset(cr,t); k=io((t-3.3)/2.2); cr.save(); cr.translate(lerp(1350,820,k),lerp(800,930,k)); cr.rotate(lerp(.16,-.08,k)+.03*math.sin(t*3)*(1-k)); cr.scale(lerp(.7,1.15,k),lerp(.7,1.15,k)); path(cr,[(-330,-90),(-250,0),(0,24),(230,0),(330,-110),(346,-90),(250,90),(0,130),(-240,90)],ten=.45); paint(cr,h('3A2620'),lw=6,hi=1.6,lo=.35); [stroke(cr,[(-260,24+i*32),(0,52+i*32),(256,20+i*32)],h('1C1210'),5,.8) for i in range(2)]; stroke(cr,[(-40,0),(200,-120)],h('8A5E3C'),12); cr.restore()
    y=lerp(820,1010,k)-60*seg(t,5.6,7.2); waves(cr,t*1.3,y,14,'6A3A48',1.2,1.2,.9,12); 
    for i in range(30): q=rnd(i); v=(t*.9+q.random())%1; ell(cr,q.random()*1920,y-50*v*q.random(),4,4); cr.set_source_rgba(1,.85,.8,.7*(1-v)); cr.fill()
    fog(cr,t,560,320,.7,(.7,.45,.44),30); mul(cr,'E8CCD2')
def o_mon(cr,t,u):
    cr.save(); cam(cr,1.0+.75*io(u),1100,580); night(cr,t); ridge(cr,700,120,'221F36',19); monastery(cr,1100,620,.95,t,1); cr.restore(); fog(cr,t,640,320,.8,(.35,.33,.5),60); fog(cr,t,900,300,.9,(.28,.26,.42),90,1); mul(cr,'D4D8F4')
def cellg(cr,t,k,cx,cy,head,word=0.,lean=0.,fire_=(340,330,1.0),dim=.62,gx=980,gy=690,d=(820,460,1080,.9),par=0.,fb=1.):
    """the cell with him in it; k = camera"""
    cr.save(); cam(cr,k,cx,cy); cell(cr,t,1); fl=torch(cr,*fire_,t)*fb; cr.set_source_rgba(.02,.015,.03,dim); cr.paint(); giant(cr,gx,gy,1.14,t,head=head,lean=lean,fl=fl*1.1,word=word); add(cr,fire_[0],fire_[1]-30,760,'FF9A3C',.30*fb); cr.restore(); dark(cr,*d); embers(cr,t,fire_[0]+60,760)
def o_him(cr,t,u):
    if t<13.7: cellg(cr,t,1.02+.05*(t-11.3),960,600,0,d=(760,560,1180,.9))
    elif t<15.8:           # hands chained to his neck
        cellg(cr,t,2.2+.08*(t-13.7),985,545,0,fire_=(720,330,.5),d=(900,520,1000,.85))
    else:                  # iron from the knees to the ankles
        cell(cr,t,1); cr.set_source_rgba(.02,.015,.03,.68); cr.paint(); g=h('33231C'); dx=-40*(t-15.8)
        for q in(0,1): x=560+q*620+dx; limb(cr,(x-60,120),(x+60,330),(x,980),(330,270,170),sh(g,1.1-.3*q),0,open_=0); stroke(cr,[(x-215,160),(x-130,420),(x-92,900)],(1,.6,.28),8,.6-.3*q); rr(cr,x-110,250,290,74,26); paint(cr,h('44454C'),lw=5,hi=2,lo=.4); rr(cr,x-110,880,220,66,24); paint(cr,h('44454C'),lw=5,hi=2,lo=.4); chain(cr,(x+30,320),(x+10,890),0,t*1.2+q,13,2.4,1,amp=16)
        add(cr,160,300,900,'FF9A3C',.32); dark(cr,800,560,1100,.88)
def o_news(cr,t,u): k=seg(t,19.2,20.4); cellg(cr,t,1.32+.06*u,960,480,k,lean=.4*k)
def grove(cr,t,dry=0.,night_=0.):
    """the palms of Baysan, heavy with fruit; dry 1 = bare and brown"""
    sky_=(mixc('6FA6C8','8A7A6A',dry),mixc('F6D9A0','C9AE86',dry)); vg(cr,-400,-300,2720,900,*sky_); sunball(cr,1500,260,50,.6); ridge(cr,600,60,'B9A070' if dry<.5 else 'A58C66',3); vg(cr,-400,700,2720,1400,mixc('8FA25A','A88A5C',dry),mixc('5A6E3A','6E5638',dry))
    for x,y,s in((260,820,1.0),(620,780,.8),(960,840,1.05),(1330,790,.85),(1680,850,1.15)): palm(cr,x,y,s*1.35,t+x)
    for i in range(26): q=rnd(i+3); x=(260,620,960,1330,1680)[i%5]; v=cl(dry*2.2-q.random()); ell(cr,x+(q.random()-.5)*110,lerp(300+80*q.random(),860+60*q.random(),v*v),9,12); cr.set_source_rgba(*mix(h('B5602A'),h('4A3020'),dry),1); cr.fill()
    if dry>0: cr.set_operator(cairo.OPERATOR_HSL_SATURATION); cr.set_source_rgba(.5,.5,.5,.75*dry); cr.paint(); cr.set_operator(cairo.OPERATOR_OVER); mul(cr,mix((1,1,1),h('C8A276'),dry)); dust(cr,t,60,.8*dry,(.9,.78,.6))
def lake(cr,t,d=0.):
    """the lake of Tiberias; d 1 = only cracked mud"""
    vg(cr,-400,-300,2720,800,mixc('4A7FA6','8E8172',d),mixc('F2CFA0','CDB48E',d)); ridge(cr,560,120,'6E7C8A' if d<.5 else '857866',41); ridge(cr,640,60,'5A7060' if d<.5 else '7A6A54',43); vg(cr,-400,690,2720,1400,'8A7050','4A3826')
    if d>0:
        for i in range(60): q=rnd(i+5); x=q.random()*2100-90; y=780+300*q.random(); L=60+90*q.random(); stroke(cr,[(x,y),(x+L*.4,y+14-28*q.random()),(x+L,y+20-40*q.random())],h('2E2018'),4,.8*d)
    if d<1: waves(cr,t,lerp(710,1120,d),7+6*(1-d),'2F7090',1.6,.9,.6,21)
    if d<.6: [stroke(cr,[(1100-60*i*.2+20*math.sin(t*2+i),760+i*22),(1300+60*i*.2+20*math.sin(t*2+i),761+i*22)],(1,.9,.7),4,.5*(1-d*1.6)) for i in range(12)]
def spring_(cr,t):
    """Zughar: the spring runs out between green rows"""
    vg(cr,-400,-300,2720,800,'79A8C4','F4DDAE'); ridge(cr,520,150,'B08A66',51); ridge(cr,640,50,'9A7A50',53); vg(cr,-400,690,2720,1400,'8FA05A','4E6234')
    for r_ in range(6):
        y=760+r_*62
        for i in range(34): x=-60+i*62+(r_%2)*30; s=.6+r_*.16; [stroke(cr,[(x+j*7*s,y),(x+j*12*s+4*math.sin(t*2+i+r_),y-34*s)],h('5F9A48' if j else '7DB75C'),6*s) for j in(-1,0,1)]
    P=[(1500,600),(1420,680),(1180,740),(1020,820),(860,940),(640,1180)]; stream2(cr,P,10,70,t); path(cr,[(1380,640),(1420,560),(1500,520),(1600,540),(1660,640)],ten=.4); paint(cr,h('8A6A4C'),lw=5,lo=.5); palm(cr,1720,800,1.2,t); palm(cr,180,780,1.0,t+2)
def o_places(cr,t,u):
    if t<22.0: cellg(cr,t,1.45,960,470,1,lean=.4)
    elif t<23.75: cr.save(); cam(cr,1.02+.05*(t-22),960,540); grove(cr,t); cr.restore()
    elif t<25.25: cr.save(); cam(cr,1.02+.05*(t-23.7),960,540); lake(cr,t); cr.restore()
    else: cr.save(); cam(cr,1.02+.05*(t-25.2),960,540); spring_(cr,t); cr.restore()
    if t>=22.0: mul(cr,'E8C8A0'); dark(cr,960,520,1300,.75); 
def o_fourth(cr,t,u): cellg(cr,t,1.7+.35*io(u),985,430,1,lean=.8*u,fire_=(560,250,.8),d=(960,430,900,.92))
def lamps(cr,t,k,close=0.):
    """one warning handed down: lamp after lamp across the dark land"""
    night(cr,t); ridge(cr,620,90,'1E1B30',61); ridge(cr,720,70,'171426',63); vg(cr,-400,740,2720,1400,'151222','08070E'); N=13
    for i in range(N):
        v=i/(N-1); x=lerp(1560,300,v**1.15)+46*math.sin(v*9); y=lerp(650,985,v**1.5); s=lerp(.16,1.05,v**1.3); on=cl(k*(N+1)-i)
        rect(cr,x-5*s,y-92*s,10*s,96*s,'2A211E'); ell(cr,x,y-104*s,26*s,30*s); cr.set_source_rgb(*h('2E2622')); cr.fill()
        if on>0: f=on*(.9+.1*math.sin(t*9+i*2)); glow(cr,x,y-104*s,210*s,h('FFB050'),.8*f); ell(cr,x,y-104*s,17*s,21*s); cr.set_source_rgba(*h('FFE6A8'),f); cr.fill(); soft(cr,x,y+4*s,150*s,24*s,h('FFB050'),.35*f)
def o_warn(cr,t,u): cr.save(); cam(cr,1.0+.06*u,960,700); lamps(cr,t,seg(t,33.4,37.2)*1.0); cr.restore()
def o_three(cr,t,u): k=1-seg(t,39.2,40.5); cellg(cr,t,1.02,960,600,0,fb=.25+.75*k,d=(760,560,1180,.9+.08*(1-k)))
def o_title(cr,t,u):
    storm(cr,71.2+(t-40.7)*.6+20,0); cr.set_source_rgba(.02,.03,.06,.62); cr.paint()
# ---------------- before the voyage
def harbour(cr,t,c0='F0A25A',ship_=1,gone=0.):
    vg(cr,-400,-300,2720,760,'5E7FA6',c0); sunball(cr,420,520,62,.8,'FFD08A'); cloudbank(cr,t,'hbc','E8A878',120,10,14,1.1,.6); waves(cr,t,640,12,'3E7480',1.6,.8,.5,31)
    if ship_: cr.save(); ship(cr,1330+760*gone,600-70*gone,.62-.34*gone,t,.025*math.sin(t*1.2),men=0); cr.restore()
    waves(cr,t,735,14,'2E5E6C',1.3,.9,.5,32); vg(cr,-400,800,2720,1400,'8A6A48','4A3424'); rect(cr,-400,796,2720,12,'B48A5C')
    for i in range(16): rect(cr,-200+i*150,808,5,280,'4A3424',.7)
    for x in(170,900,1750): rr(cr,x,700,60,130,16); paint(cr,h('5A4230'),lw=4); stroke(cr,[(x-6,744),(x+30,752),(x+66,744)],h('C9A66C'),12)
def v_rope(cr,t,u):
    """dawn at the quay: the rope he will count with, coiled in front of him"""
    harbour(cr,t); sailor(cr,900,440,1.38,t,wind=.4,turn=-.35+.5*seg(t,50.6,52.4),pitch=.30-.25*seg(t,50.6,52.4),look=(-.3+.9*seg(t,50.6,52.4),.6-.5*seg(t,50.6,52.4)),lid=.25,smile=.05); rr(cr,560,960,680,260,16); paint(cr,h('7A5C3A'),lw=6,lo=.5); stroke(cr,[(560,1040),(1240,1040)],h('4A3424'),6)
    for i in range(6):
        for w,c in((30,sh(h('B4935E'),.42)),(22,sh(h('B4935E'),.84+.05*i))): ell(cr,900,960-i*19,236-9*i,44); cr.set_source_rgb(*c); cr.set_line_width(w); cr.stroke()
        for k in range(26): a=k/26*2*math.pi; x=900+(236-9*i)*math.cos(a); y=960-i*19+44*math.sin(a); math.sin(a)>-.2 and stroke(cr,[(x-6,y+8),(x+6,y-8)],sh(h('B4935E'),.55),3,.8)
    mul(cr,'FFE6CC')
def v_leave(cr,t,u):
    """loading at first light: crates swing over the side, the sail comes up, he walks to the ship alone"""
    harbour(cr,t); a=.10*math.sin(t*1.6); x=lerp(760,1330,io((t-56.5)/2.6)); y=lerp(560,250,math.sin(min(1,max(0,(t-56.2)/3.2))*math.pi)); stroke(cr,[(1180,-60),(1180,120)],h('3E2C20'),16); stroke(cr,[(1180,110),(x,y-40)],h('C9A66C'),6); cr.save(); cr.translate(x,y); cr.rotate(a); rr(cr,-58,-44,116,88,10); paint(cr,h('8A6A42'),lw=4); stroke(cr,[(-58,0),(58,0)],h('5A4228'),5); stroke(cr,[(0,-44),(0,44)],h('5A4228'),5); cr.restore()
    for i,(cx,cy,s_) in enumerate(((1560,900,1.1),(1690,910,.95),(1620,812,.9),(260,905,1.0))): cr.save(); cr.translate(cx,cy); cr.scale(s_,s_); soft(cr,0,46,80,12,a=.4); rr(cr,-62,-46,124,92,10); paint(cr,h(('8A6A42','9A7448','7A5C3A','8A6A42')[i]),lw=4); stroke(cr,[(-62,0),(62,0)],h('5A4228'),5); cr.restore()
    xx=-120+190*(t-55.25); man(cr,xx,965,1.12,t,1,walk=1,seed=1,c='4F7C86',rim=(1,.8,.5),dark=.95); ell(cr,xx-26,760,44,26); cr.set_source_rgb(*h('B4935E')); cr.set_line_width(13); cr.stroke()
    mul(cr,'FFE2C4')
def v_quarrel(cr,t,u):
    """no words needed: he turns his back on his brother"""
    harbour(cr,t); a=seg(t,63.6,64.2); b=seg(t,65.2,65.9); sh_=4*math.sin(t*17)*a*(1-b)
    bro(cr,1330+30*a,500,1.35,t,wind=.3,turn=-.65+.35*b,look=(-.8,0),brow=(-9*a+16*b,2),smile=-.35,es=1.05,pitch=.15*b,lid=.1+.2*b,tilt=.03*b)
    sailor(cr,600-40*a+sh_-60*b,480,1.45,t,wind=.4,turn=lerp(.6,-.8,b),look=(lerp(.8,-.8,b),.1*b),brow=(-10*a-2*b,-2),smile=-.4,lid=.12+.15*b,tilt=-.04*a+.02*b)
    mul(cr,'F6DCC8')
def v_later(cr,t,u):
    """the ship pulls away; the brother is left small on the quay"""
    g=io(u); vg(cr,-400,-300,2720,760,'5E7FA6','F0A25A'); waves(cr,t,560,10,'3E7480',1.8,.8,.5,31); k=lerp(1,.6,g); cr.save(); cr.translate(1420,600); cr.scale(k,k); rect(cr,-240,-20,1200,90,'6A5038'); rect(cr,-240,-24,1200,10,'B48A5C'); man(cr,0,-18,.52,t,-1,seed=9,c='5E7A4E',arm=(70*math.cos(1)-10,-60-12*math.sin(t*4)) if t>67.6 else (30,110),rim=(1,.8,.5)); cr.restore(); waves(cr,t,650,16,'2E5E6C',1.3,.9,.5,32)
    cr.save(); cr.translate(960,900); cr.rotate(.015*math.sin(t*1.3)); cr.translate(-960,-900); rect(cr,-300,820,2600,500,'5E4330'); rect(cr,-300,816,2600,16,'8A6444'); cr.restore(); n=seg(t,68.2,68.9)
    sailor(cr,640,450,1.5,t,wind=.9,turn=lerp(-.75,.45,n),look=(lerp(-.8,.85,n),.05),brow=(lerp(-6,8,n),0),smile=-.2-.1*n,lid=.2,pitch=.05); mul(cr,'F6DCC8')
# ---------------- the questions
def ask_(cr,t,u): cellg(cr,t,1.40+.16*io(u),970,470,.85+.15*math.sin(t*.9),lean=.5+.4*u,d=(820,460,1060,.9))
def listen(cr,t,u,look=-.5,nod=0.,brow=(9,3),smile=-.2):
    cell(cr,t,1); fl=torch(cr,1640,340,1.2,t); n=nod*math.sin(min(1,u*2)*math.pi*2)*18; sailor(cr,820,500+n,1.56,t,wind=.06,turn=.62,look=(.85,look),pitch=-.1+abs(n)*.012,es=1.08,brow=brow,smile=smile,lid=.06); cr.save(); cr.translate(1930,1010); cr.scale(-1,1); path(cr,[(-120,200),(-60,-120),(40,-330),(260,-420),(420,-380),(600,200)]); cr.set_source_rgba(.05,.03,.05,.96); cr.fill(); cr.restore(); add(cr,1640,300,1000,'FF9A3C',.42*fl); dark(cr,1050,480,1200,.72); embers(cr,t,1500,700)
def vis(f,k0=1.02,k1=1.10,c='F0D8B4'):
    def g(cr,t,u): cr.save(); cam(cr,lerp(k0,k1,u),960,560); f(cr,t,u); cr.restore(); mul(cr,c); dark(cr,960,540,1400,.55)
    return g
def home_(cr,t,u):
    """what he keeps thinking of: the two of them, last harvest"""
    grove(cr,t); bro(cr,1200,560,1.3,t,turn=-.45,look=(-.7,-.1),smile=.7,lid=.15,tilt=.05*math.sin(t*2),brow=(6,4)); sailor(cr,690,545,1.36,t,turn=.45,look=(.7,0),smile=.65,lid=.15,tilt=-.04*math.sin(t*2+1),brow=(5,4))
    path(cr,[(700,960),(740,1130),(1180,1130),(1220,960)],ten=.2); paint(cr,h('A87A46'),lw=5,lo=.5); [stroke(cr,[(706+i*8,990+i*34),(960,1000+i*34),(1214-i*8,990+i*34)],h('6E4A26'),5,.7) for i in range(4)]
    for i in range(46): q=rnd(i+9); ell(cr,720+480*q.random(),958-40*q.random()*(1-abs(q.random()-.5)),15,19); paint(cr,sh(h('9A4A22'),.8+.5*q.random()),lw=2)
def fourth(cr,t,u):
    """the torch almost dies"""
    k=1-.8*seg(t,158.95,159.6); cellg(cr,t,1.05+.05*u,960,600,.3,fb=k,d=(760,560,1150,.94))
def ask4(cr,t,u): cellg(cr,t,1.7+.35*io(u),985,430,1,lean=.9*u,fire_=(560,250,.8),d=(960,430,900,.92))
def road(cr,t,u,dawn=1.):
    """the road from Makkah to Yathrib: empty, with two lights"""
    vg(cr,-400,-300,2720,800,'27325A','F0A468'); [ (ell(cr,rnd(i).random()*2000,rnd(i+1).random()*360,1.8,1.8),cr.set_source_rgba(1,1,1,.5),cr.fill()) for i in range(50)]; ridge(cr,600,150,'6E5262',71); ridge(cr,700,80,'5A4250',73); vg(cr,-400,720,2720,1400,'8A664E','3E2C2A')
    P=[(330,880),(620,856),(900,826),(1180,784),(1420,742),(1600,716)]; stroke(cr,P,h('D8B080'),46,.35); stroke(cr,P,h('E8C490'),20,.5); k=io((t-166.3)/3.4)*(len(P)-1)
    for i in range(int(k*12)): j=i/12; a=int(j); f=j-a; x=lerp(P[a][0],P[min(a+1,5)][0],f); y=lerp(P[a][1],P[min(a+1,5)][1],f); ell(cr,x,y,9-4*j/5,6-2.5*j/5); cr.set_source_rgba(1,.88,.6,.95); cr.fill()
    for x,y,nm,on in((330,880,'Makkah',1),(1600,716,'Yathrib',seg(t,169,169.6))): glow(cr,x,y-20,200,h('FFC870'),.8*on); htext(cr,x,y-96,nm,44,'FFF1D0',on,'Poppins-SemiBold','mm')
def oasis(cr,t,u,night_=0.,glow_=0.):
    """the city among its palms, seen from far; nobody in it"""
    vg(cr,-400,-300,2720,820,mixc('5E86AE','1A2348',night_),mixc('F8D49A','5A4A6E',night_)); sunball(cr,1380,470,56,.8*(1-night_)+.05); ridge(cr,600,150,'8A6656' if night_<.5 else '3A3048',81); 
    if glow_: glow(cr,960,700,900,h('FFE0A0'),.6*glow_)
    vg(cr,-400,700,2720,1400,mixc('B08A5E','4A3A44',night_),mixc('6A4E34','1E1820',night_)); r=rnd(4)
    for i in range(13): x=430+i*84; w=80+30*r.random(); hh=70+60*r.random(); c=sh(h('C69C6A'),(.85+.25*r.random())*(1-.55*night_)); rect(cr,x,760-hh+20*math.sin(i),w,hh+20,c); rect(cr,x,760-hh+20*math.sin(i),w,8,sh(c,1.2)); rect(cr,x+w*.35,790-hh+20*math.sin(i),16,26,'FFC870' if night_>.4 else '5A3E28')
    for i,(x,y,s) in enumerate(((240,800,1.0),(420,770,.7),(700,800,.6),(1090,796,.66),(1480,776,.75),(1660,820,1.1),(60,860,1.3),(1860,870,1.35))): palm(cr,x,y+30,s,t+i)
    if night_: mul(cr,mix((1,1,1),h('9CA4D8'),night_))
def ask4b(cr,t,u): cellg(cr,t,2.0+.12*u,985,500,.9,lean=.5,fire_=(720,330,.5),d=(900,520,1000,.88))
def obeyed(cr,t,u): oasis(cr,t,u)
def waiting(cr,t,u):
    """he sits. The torch burns lower. Sand runs from the ceiling."""
    cellg(cr,t,1.0+.10*u,960,600,.55,fb=.75-.2*u,d=(760,560,1180,.92)); 
    for i in range(60): q=rnd(i); v=(t*.7+q.random())%1; ell(cr,1290+10*(q.random()-.5),-20+1000*v*v,2.4,4); cr.set_source_rgba(.95,.78,.55,.7); cr.fill()
def told(cr,t,u):
    cellg(cr,t,1.12+.28*io(u),980,540,1,lean=.6+.9*u,d=(900,480,1150,.9))
# ---------------- what he says he will do
def words_(cr,t,u):
    if t<274.6: listen(cr,t,u,look=-.6,brow=(11,4),smile=-.3)
    else: cellg(cr,t,1.3+.1*(t-274.6)/2.8,970,480,1,lean=.6)
def comeout(cr,t,u):
    """one link cracks"""
    cell(cr,t,1); cr.set_source_rgba(.02,.015,.03,.72); cr.paint(); k=seg(t,278.6,279.0); sh_=8*k*math.sin(t*50)*math.exp(-(t-278.8)*2) if t>278.7 else 0; chain(cr,(60,380+sh_),(1860,760+sh_),30,t*1.5,17,4.2,1,amp=5); x,y=990,612
    if k>0: glow(cr,x,y,300,h('FF8A3C'),.8*k); P=[(x-30,y-70),(x-6,y-34),(x-22,y-4),(x+10,y+26),(x-8,y+64)]; stroke(cr,P,(.05,.02,.02),15,k); stroke(cr,P,h('FFC070'),6,k); [ (ell(cr,x+(rnd(i).random()-.5)*340*cl((t-278.7)*1.6),y+(rnd(i+5).random()-.3)*300*cl((t-278.7)*1.6)**1.5,5,5),cr.set_source_rgba(1,.75,.4,cl(1.2-(t-278.7))),cr.fill()) for i in range(24)]
    add(cr,220,220,900,'FF9A3C',.3); dark(cr,980,600,1050,.9)
def shadowman(cr,x,y,s,a=.9): cr.save(); cr.translate(x,y); cr.scale(s,s*1.0); path(cr,[(-150,0),(-170,-300),(-230,-480),(-190,-620),(-70,-660),(-74,-760),(0,-830),(74,-760),(70,-660),(190,-620),(230,-480),(170,-300),(150,0)],ten=.4); cr.set_source_rgba(.02,.01,.03,a); cr.fill(); cr.restore()
def travel(cr,t,u):
    """only a shadow crossing the land"""
    vg(cr,-400,-300,2720,900,'3A2A48','D9774A'); cloudbank(cr,t,'trv','6E3A44',90,14,40,1.5,.9); d=260*(t-280)
    cr.save(); cr.translate(-d*.15,0); ridge(cr,620,120,'6A4450',91); cr.restore(); cr.save(); cr.translate(-d*.45,0); ridge(cr,760,90,'54343E',93); cr.restore(); vg(cr,-400,860,2720,1400,'4A2E34','1C1016')
    for i in range(5): x=(i*520-d)%2600-300; palm(cr,x,900,.9+.2*(i%2),t+i)
    cr.save(); cr.translate(0,0); g=cairo.LinearGradient(0,0,1500,0); g.add_color_stop_rgba(0,.02,.01,.03,.9); g.add_color_stop_rgba(.5,.02,.01,.03,.6); g.add_color_stop_rgba(1,.02,.01,.03,0); w=lerp(-700,700,u); cr.translate(w,0); cr.new_path(); cr.move_to(-1500,-100); cr.line_to(480+50*math.sin(t*2),-100); cr.curve_to(700,300,420,600,760,1200); cr.line_to(-1500,1200); cr.close_path(); cr.set_source(g); cr.fill(); cr.restore(); mul(cr,'E0C4CC')
def towns(cr,t,u):
    """town after town goes dark; the moon runs through its forty nights"""
    vg(cr,-400,-300,2720,900,'0C1126','3A2E50'); [ (ell(cr,rnd(i).random()*1920,rnd(i+1).random()*440,1.7,1.7),cr.set_source_rgba(1,1,1,.5),cr.fill()) for i in range(70)]; v=(t-282.4)/4.5
    mx=lerp(-60,1980,(v*3)%1); cr.save(); cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.new_path(); cr.rectangle(mx-160,40,320,320); cr.new_sub_path(); cr.arc(mx+lerp(-90,90,v),190,50,0,7); cr.clip(); ell(cr,mx,200,52,52); cr.set_source_rgb(.94,.94,1); cr.fill(); cr.restore(); ridge(cr,640,80,'241F38',95); vg(cr,-400,720,2720,1400,'1E1A2C','0A080E')
    for j in range(6):
        x0=90+j*310; off=cl((v*7.2-j)*1.6); r=rnd(j*9)
        for i in range(5): w=52; hh=70+80*r.random(); x=x0+i*50; rect(cr,x,800-hh+(j%2)*40,w,hh+30,sh(h('5A4A58'),.8+.3*r.random())); rect(cr,x+18,824-hh+(j%2)*40,15,22,mix(h('FFC870'),h('171320'),off))
        glow(cr,x0+120,780,220,h('FFB860'),.45*(1-off))
    sx=lerp(-300,2100,v); soft(cr,sx,700,640,560,(0,0,0),.75)
def twocities(cr,t,u):
    """the darkness comes up to two cities and stops"""
    vg(cr,-400,-300,2720,900,'0A0E20','2A2440'); cloudbank(cr,t,'twc','15101C',40,22,50,1.9); ridge(cr,680,80,'1A1628',97); vg(cr,-400,740,2720,1400,'1A1522','08060C'); push=.5+.5*math.sin(t*1.5); ang=seg(t,293.4,295)
    for x,nm,t0 in((540,'Makkah',288.2),(1390,'Taybah (Madinah)',289.3)):
        k=seg(t,t0,t0+.7); r=rnd(int(x))
        for i in range(9): w=44; hh=50+60*r.random(); xx=x-190+i*42; rect(cr,xx,810-hh,w,hh+30,sh(h('C69C6A'),.5+.5*k)); rect(cr,xx+14,830-hh,12,18,'FFE0A0',.3+.7*k)
        glow(cr,x,740,480,h('FFE3A0'),.75*k); R=330+6*math.sin(t*2)
        cr.new_path(); cr.arc(x,840,R,math.pi,2*math.pi); cr.set_source_rgba(1,.92,.66,.16*k); cr.fill(); cr.new_path(); cr.arc(x,840,R,math.pi,2*math.pi); cr.set_source_rgba(1,.95,.75,.9*k); cr.set_line_width(5+4*ang); cr.stroke(); htext(cr,x,452,nm,46,'FFF1D0',k,'Poppins-SemiBold','mm')
    for q,cx in((-1,60),(1,1880),(0,965)):          # the dark presses in and is thrown back
        d=lerp(0,70,push)*(1-ang)-120*ang*abs(math.sin((t-293.4)*1.3)) if t>293 else lerp(0,70,push); soft(cr,cx-q*d,560,420 if q else 190,620,(0,0,0),.85)
def roads_(cr,t,u):
    """every road in is guarded: shown only as gates of light"""
    vg(cr,-400,-300,2720,1400,'141026','2A2030'); C_=(960,470); 
    for k in range(7):
        a=.25+k*(math.pi-.5)/6; x=960+1250*math.cos(a); y=470+820*math.sin(a); stroke(cr,[(x,y),C_],h('8A6A52'),34,.8); stroke(cr,[(x,y),C_],h('C9A27A'),20,.5); u_=((t*.28+k*.31)%1); d=min(u_*1.5,.62); dx,dy=lerp(x,960,d),lerp(y,470,d); soft(cr,dx,dy,70,52,(0,0,0),.95*(1-cl((u_-.62)*4))); gx,gy=lerp(x,960,.66),lerp(y,470,.66); f=.7+.3*math.sin(t*3+k)+(.8 if .40<u_<.6 else 0); glow(cr,gx,gy,120,h('FFF0C0'),.8*f); rect(cr,gx-30,gy-190,60,200,'FFF6D8',.18*f); rect(cr,gx-5,gy-200,10,210,'FFFBEA',.7*f)
    glow(cr,960,440,520,h('FFE3A0'),.9); r=rnd(8)
    for i in range(11): w=46; hh=60+70*r.random(); x=700+i*46; rect(cr,x,500-hh,w,hh+14,sh(h('D8AE78'),.8+.3*r.random())); rect(cr,x+15,522-hh,12,20,'FFF1C8')
# ---------------- Madinah: empty places only
def sail(cr,t,u):
    vg(cr,-400,-300,2720,760,'4E6E9A','F6B880'); sunball(cr,1300,540,66,.9,'FFE0A0'); cloudbank(cr,t,'slc','E0A088',110,10,16,1.2,.6); waves(cr,t,650,14,'3A6E80',1.5,.8,.5,35); ship(cr,lerp(620,900,u),640,.62,t,.03*math.sin(t*1.1),men=0); waves(cr,t,740,24,'2A5A6A',1.1,1,.5,36); waves(cr,t,900,40,'1E4654',.8,1.1,.5,37)
def toMad(cr,t,u): cr.save(); cam(cr,lerp(1.0,1.5,io(u)),960,740); oasis(cr,t,u); cr.restore()
def masjid_s(cr):
    vg(cr,-300,-200,2520,760,'B48A5C','8E6A44'); r=rnd(2)
    for j in range(11):
        for i in range(19): rr(cr,-300+i*140+(j%2)*70,120+j*56,132,48,6); cr.set_source_rgb(*sh(h('B08656'),.86+.2*r.random())); cr.fill()
    vg(cr,-300,730,2520,1280,'D2AC78','7A5838'); [rect(cr,-300+i*90,-200,44,300,sh(h('6A5232'),.8+.4*r.random())) for i in range(29)]; rect(cr,-300,86,2520,26,'4E3A24')
def masjid(cr,t,pul=1.,mats=0,par=0.,k=1.):
    """palm trunks, mud brick, light through the leaves. Empty."""
    lay(cr,'masjid',masjid_s,tex=.2,dx=par*.4)
    for i in range(8): a=.5+.5*math.sin(t*.7+i*2); x=180+i*230+par*.4; cr.new_path(); cr.move_to(x,100); cr.line_to(x+70,100); cr.line_to(x+330,1080); cr.line_to(x+120,1080); cr.close_path(); cr.set_source_rgba(1,.90,.62,.07+.10*a*k); cr.fill(); ell(cr,x+230,930,120,26); cr.set_source_rgba(1,.92,.7,.18*a); cr.fill()
    if pul:
        cr.save(); cr.translate(1010+par*.6,760); w=h('7A5230')
        for i in range(3): rect(cr,-150+i*66,-70*(i+1),330-i*66,72,sh(w,.95+.12*i)); rect(cr,-150+i*66,-70*(i+1),330-i*66,8,sh(w,1.5)); [stroke(cr,[(-140+i*66,-70*i-20-j*18),(176,-70*i-22-j*18)],sh(w,.7),3,.6) for j in range(2)]
        rect(cr,168,-330,16,332,sh(w,.8)); rect(cr,60,-330,124,14,sh(w,1.2)); glow(cr,0,-190,320,h('FFE3A0'),.35); cr.restore()
    for x,s in((330,1.0),(760,.8),(1420,.8),(1760,1.05)): xx=x+par*(.5+.5*s); limb(cr,(xx,830*1.0),(xx+6,460),(xx+2,60),(84*s,74*s,70*s),h('7A5A38'),4,open_=0); [stroke(cr,[(xx-38*s,120+j*52),(xx,136+j*52),(xx+38*s,120+j*52)],h('4A341E'),5,.7) for j in range(14)]
    for j in range(mats): y=860+j*74; s=1+.16*j; [ (path(cr,[(960+(x-110)*s+par,y),(960+(x+110)*s+par,y),(960+(x+126)*s+par,y+46*s),(960+(x-126)*s+par,y+46*s)],ten=.02),paint(cr,h('A88650' if j<mats-1 else '8A6A74'),lw=3,lo=.7)) for x in(-780,-520,-260,0,260,520,780)]
    dust(cr,t,36,.6)
def gather(cr,t,u): cr.save(); cam(cr,1.0+.10*u,1000,600); masjid(cr,t,1,0,40*(1-u)); cr.restore()
def pulpit(cr,t,u): cr.save(); cam(cr,1.35+.16*u,1010,620); masjid(cr,t,1,0); cr.restore()
def matsrow(cr,t,u): cr.save(); cam(cr,1.06+.06*u,960,760); masjid(cr,t,1,4,50-100*u); cr.restore()
def dajj(cr,t,u): cellg(cr,t,1.25+.10*u,970,350,1,lean=.6,d=(900,600,1050,.92))
def call(cr,t,u):
    """dawn: the call goes out over the roofs"""
    cr.save(); cam(cr,1.5-.2*u,960,740); oasis(cr,t,u,night_=.55*(1-u)); cr.restore(); [ (cr.new_path(),cr.arc(960,700,60+((t*.5+i/4)%1)*760,math.pi,2*math.pi),cr.set_source_rgba(1,.93,.7,.35*(1-((t*.5+i/4)%1))),cr.set_line_width(5),cr.stroke()) for i in range(4)]
def taybah(cr,t,u):
    g=max(math.exp(-max(0,t-x)*1.1) if t>=x else 0 for x in(262.95,264.4,265.9)); cr.save(); cam(cr,1.25+.1*u,960,740); oasis(cr,t,u,glow_=.5+.8*g); cr.restore(); dust(cr,t,40,.7)
def warnings(cr,t,u): k=seg(t,302.6,310.8); cr.save(); k_=io((t-311)/6); cam(cr,1.0+.30*k_,lerp(960,800,k_),lerp(540,700,k_)); lamps(cr,t,k); cr.restore()
def lampsb(cr,t,u): cr.save(); cam(cr,1.30,800,700); lamps(cr,t,1); cr.restore()
def nodate(cr,t,u):
    """first light. He has not slept."""
    vg(cr,-400,-300,2720,760,'33507E','F2B07E'); sunball(cr,1440,lerp(680,560,u),60,.8,'FFE0A0'); waves(cr,t,650,14,'2E5E74',1.5,.8,.5,35); waves(cr,t,740,20,'24505F',1.1,1,.5,36); cr.save(); cr.translate(960,900); cr.rotate(.02*math.sin(t*1.2)); cr.translate(-960,-900); rect(cr,-300,850,2600,500,'5E4330'); rect(cr,-300,844,2600,18,'9A7048'); cr.restore(); sailor(cr,700,480,1.5,t,wind=.8,turn=.6,look=(.8,0),lid=.25,brow=(6,0),smile=-.05); mul(cr,'F4DCD0')
# ---------------- home
def h_knots(cr,t,u):
    cr.save(); cam(cr,1.25+.12*u,960,700); deckset(cr,t,h('5E86AE'),h('F8D49A'),'2E6472',.02*math.sin(t*1.2)); e=seg(t,388.6,389.6); sailor(cr,960,430,1.22,t,wind=.5,turn=-.1+.1*math.sin(t*.6),pitch=.7,look=(0,.8),lid=.35+.4*e,brow=(9*e,0),smile=-.2); knots(cr,t,30,884); cr.restore(); mul(cr,'FFE8D4')
def h_run(cr,t,u):
    """the ship is not even tied up yet"""
    harbour(cr,t,'F6C07A'); x=lerp(1500,620,io(u)*.6+u*.4); cr.save(); cr.translate(0,0); man(cr,x,960,1.18,t,-1,run=1,seed=1,c='4F7C86',wind=1.2,rim=(1,.85,.55),ra=.7); bx=250; man(cr,bx,950,1.12,t,1,seed=9,c='5E7A4E',arm=(40,105),rim=(1,.85,.55)); cr.restore(); mul(cr,'FFE8D0')
def h_turn(cr,t,u):
    harbour(cr,t,'F6C07A'); k=seg(t,394.3,395.0); m=seg(t,395.2,396.2); bro(cr,980,470,1.6,t,turn=lerp(-.8,.45,k),look=(lerp(-.6,.8,k),0),es=1.05+.12*k,brow=(12*k,6*k),smile=lerp(-.25,.35,m),wet=.6*m,lid=.1); add(cr,420,520,900,'FFD08A',.3); mul(cr,'FFE8D0')
def h_hug(cr,t,u):
    """nothing said. He holds on."""
    c=spring(t-396.6,1.0,4.6); r=.016*math.sin((t-396.6)*2.1); cr.save(); cam(cr,1.50+.05*cl((t-396.6)/4),960,500); harbour(cr,t,'F6C07A'); cr.save(); cr.translate(960,1400); cr.rotate(r); cr.translate(-960,-1400); e=io((t-397)/.5)
    bro(cr,lerp(1330,1105,c),505,1.5,t,wind=.2,turn=-.5,tilt=-.05-.12*c,lid=max(.1,e),smile=.6,brow=(11,3),look=(-.5,.2),wet=.4); sailor(cr,lerp(560,815,c),480,1.55,t,wind=.2,turn=.5,tilt=.05+.12*c,lid=max(.1,e),smile=.5,brow=(13,2),look=(.5,.3),wet=.6,tear=.8*e,tt=t)
    cr.restore(); cr.restore(); add(cr,420,520,1100,'FFD08A',.35); mul(cr,'FFEBD6'); dust(cr,t,30,.6)
def still(cr,t,u):
    harbour(cr,t,'F6C07A'); 
    for x,d,c,s_ in((820,1,'4F7C86',1),(1010,-1,'5E7A4E',9)): man(cr,x,950,1.1,t,d,seed=s_,c=c,arm=(62,60),lean=.06,rim=(1,.85,.55))
    add(cr,420,520,1100,'FFD08A',.35); mul(cr,'FFE8D0')
# ---------------- today, at home
def mushaf(cr,x,y,s,t,p=0.):
    cr.save(); cr.translate(x,y); cr.scale(s,s); soft(cr,0,60,330,40,a=.45)
    for q in(-1,1): poly(cr,[(q*20,70),(q*250,-30),(q*268,-8),(q*44,96)],'7A5230',4)
    for q in(-1,1):
        path(cr,[(0,10),(q*70,-26),(q*180,-30),(q*262,-6),(q*238,-176),(q*160,-196),(q*64,-190),(0,-158)],ten=.35); paint(cr,h('FFF8E6'),lw=4,lo=.88); path(cr,[(q*18,-12),(q*74,-40),(q*170,-44),(q*236,-24),(q*216,-160),(q*156,-176),(q*70,-172),(q*14,-146)],ten=.35); cr.set_source_rgb(*h('C9A24A')); cr.set_line_width(4); cr.stroke()
        for i in range(7): y0=-150+i*19; stroke(cr,[(q*34,y0+6),(q*76,y0-8),(q*150,y0-10),(q*(206+i*2),y0+3)],h('4A3A30'),5,.55)
    if 0<p<1: a=math.pi*p; path(cr,[(0,10),(120*math.cos(a),-50-80*math.sin(a)),(250*math.cos(a),-20-120*math.sin(a)),(230*math.cos(a),-180-90*math.sin(a)),(0,-158)],ten=.3); paint(cr,h('FFF3DA'),lw=3,lo=.85)
    cr.restore()
def kahf(cr,t,u):
    room(cr,t,.82); k=seg(t,403.0,404); dad(cr,1290,470,1.25,t,turn=-.35,look=(-.5,.8),pitch=.35,lid=.35,smile=.35,mo=0); ray(cr,690,540,1.18,t,turn=.3,look=(.4,.85),pitch=.35,lid=.35,smile=.3,mo=0); table(cr,830); mushaf(cr,960,985,1.15,t,0); grade(cr,.82,k=.7)
def book(cr,t,u):
    """only the page, while the hadith is told"""
    room(cr,t,.88); cr.set_source_rgba(.05,.04,.10,.35); cr.paint(); table(cr,700); v=(t-404.6)%5.2; mushaf(cr,960,900,1.9+.02*(t-404.6),t,(v-3.8)/1.2 if v>3.8 else 0); grade(cr,.85,lamp=(960,420),k=.8)
def rugs(cr,t,u):
    """two empty prayer mats, while the hadith is told"""
    cr.save(); cam(cr,1.02+.06*u,960,700); room(cr,t,.95)
    for x,c in((640,'2F6F73'),(1230,'8A3F3A')):
        k=(x-960)*.22; P=[(x-150,884),(x+150,884),(x+230+k,1110),(x-230+k,1110)]; poly(cr,P,c,4); poly(cr,[(x-122,894),(x+122,894),(x+186+k,1092),(x-186+k,1092)],'E2C48A',0,.9); poly(cr,[(x-112,900),(x+112,900),(x+172+k,1084),(x-172+k,1084)],c); path(cr,[(x-70+k*.3,1060),(x-60+k*.2,960),(x,912),(x+60+k*.2,960),(x+80+k*.5,1060)],ten=.3); cr.set_source_rgba(*h('E2C48A'),.9); cr.set_line_width(5); cr.stroke()
    grade(cr,.95); cr.restore(); cr.set_source_rgba(.03,.03,.09,.30); cr.paint(); dust(cr,t,24,.4)
def alone(cr,t,u):
    """the cell, without him: the high window, the light, the sand"""
    cr.save(); cam(cr,1.9-.1*u,1500,420); cell(cr,t,1); cr.set_source_rgba(.02,.015,.03,.35); cr.paint(); glow(cr,1560,300,330,(.62,.72,1),.5)
    for i in range(70): q=rnd(i); v=(t*.6+q.random())%1; ell(cr,1440+16*(q.random()-.5),120+760*v*v,1.8,3); cr.set_source_rgba(.85,.85,1,.75); cr.fill()
    cr.restore(); dark(cr,1060,430,1150,.9)
def sit(cr,t,u):
    """the last sitting of the prayer: eyes down, still"""
    room(cr,t,.95); cr.set_source_rgba(.05,.05,.12,.25); cr.paint(); dad(cr,1260,500,1.5,t,pitch=.6,look=(0,.95),lid=.5,smile=.12,mo=0,brow=(2,0)); ray(cr,640,600,1.32,t,pitch=.6,look=(0,.95),lid=.5,smile=.12,mo=0); grade(cr,.95)
def duabg(cr,t,u): sit(cr,t,u); cr.set_source_rgba(.02,.03,.07,.62); cr.paint()
# ---------------- he is still waiting
def again(cr,t,u):
    if t<470.3: cellg(cr,t,1.1,960,580,.3,d=(760,560,1150,.92)); return
    f,k=(grove,470.3) if t<471.15 else (lake,471.15) if t<472.1 else (spring_,472.1); cr.save(); cam(cr,1.02+.06*(t-k),960,540); f(cr,t); cr.restore(); mul(cr,'D8B890'); dark(cr,960,520,1200,.85)
def nextw(cr,t,u):
    """bare desert, and towers growing out of it"""
    vg(cr,-400,-300,2720,900,'2A2A4E','F09A5E'); sunball(cr,500,600,60,.8); ridge(cr,680,60,'6A4A52',101); r=rnd(6)
    for i in range(12): x=620+i*104; hh=(160+430*r.random())*io((t-473.4-i*.14)/2.2); w=54+26*r.random(); rect(cr,x,760-hh,w,hh+10,sh(h('3A3048'),.8+.4*r.random())); [rect(cr,x+10+(j%2)*24,770-hh+(j//2)*34,12,16,'FFD98A',.6+.4*math.sin(t*2+i+j)) for j in range(int(hh/34)*2)]; hh>60 and stroke(cr,[(x+w/2,760-hh),(x+w/2,720-hh)],h('3A3048'),4)
    vg(cr,-400,750,2720,1400,'A87850','4A3028'); ridge(cr,860,40,'8A5E42',103); dust(cr,t,40,.6)
def stillw(cr,t,u): k=seg(t,478.6,479.8); cellg(cr,t,1.45+.35*io(u),975,450,k,lean=.8*u,fire_=(520,280,.9),d=(940,440,940,.92))
def endc(cr,t,u): storm(cr,t,u) if False else o_storm(cr,t+1.6,0); cr.set_source_rgba(.02,.03,.06,.55); cr.paint()
# ---------------- added for length: scenes without words, and the two beats after the warning
def w_mast(cr,t,u):
    """he holds on to the mast while the sea comes over the side"""
    T=(500.5,502.6,504.5); fl=flash(t,T); vg(cr,-400,-300,2720,900,mix(h('0A111C'),h('9FC3E0'),fl*.6),mix(h('1E3844'),h('CFE4F0'),fl*.5)); cloudbank(cr,t,'stc','22303C',60,18,60,1.7); bolt(cr,1500,-20,t,T,5); bolt(cr,300,-40,t,T[1:],9); roll=.09*math.sin(t*1.9)
    cr.save(); cr.translate(960,900); cr.rotate(roll); cr.translate(-960,-900); waves(cr,t,600,80,'1C4450',1.0,1.6,.5,3); [stroke(cr,[(1014,-200),(1014+q*300,400),(1014+q*460,900)],h('15100E'),9) for q in(-1,1)]
    sh_=5*math.sin(t*19); sailor(cr,790+sh_*.5+18*math.sin(t*1.9),470,1.5,t,wind=1.8,turn=.45,tilt=.10*math.sin(t*1.9+1),look=(.3,-.5),lid=.30,brow=(12,2),smile=-.45,mo=.14,mw=.9)
    for yy in(650,800): limb(cr,(690,yy+170),(850,yy+150),(1016,yy),(190,158,112),sh(TUN,.95),3.6)
    limb(cr,(1010,1300),(1014,500),(1018,-300),(96,90,84),h('3E2C20'),5)
    for i in range(3): rect(cr,-300,960+i*90,2600,86,sh(h('4A3428'),1.1-.2*i)); rect(cr,-300,960+i*90,2600,6,'7A5A40')
    cr.restore(); v=(t-500)%2.1/2.1; k=math.sin(min(1,v*1.4)*math.pi)
    for i in range(130): q=rnd(i+int((t-500)/2.1)*200); w=cl(v*1.7-q.random()*.4); ell(cr,lerp(2050,200+1500*q.random(),w),lerp(760,520+420*q.random(),w)-380*w*(1-w)*q.random()*2,4+13*q.random(),4+9*q.random()); cr.set_source_rgba(.86,.95,1,.75*(1-w)*(w>0)); cr.fill()
    waves(cr,t,1030-130*k,60,'0F3844',.8,2.0,.8,4); rain(cr,t,.75,230)
    if fl: add(cr,1100,100,1800,'BFE0FF',.35*fl)
def w_door(cr,t,u):
    """the door of the monastery swings in; their shadows go before them"""
    k=io((t-510.8)/2.4); cr.save(); cam(cr,1.0+.22*u,960,640); vg(cr,-400,-300,2720,1500,'1A1826','0C0A12')
    def wl(c):
        for j in range(17):
            x=-300-(70 if j%2 else 0)
            while x<2240: q=rnd(int(x*3+j*71)); w=130+46*q.random(); rr(c,x,-190+j*76,w-8,68,10); paint(c,sh(h('45404E'),.6+.4*q.random()),lw=3,lo=.6); x+=w
    lay(cr,'mwall',wl,tex=.3); arch_(cr,960,960,560,820); cr.set_source_rgb(*h('0B0910')); cr.fill(); cr.save(); arch_(cr,960,960,500,780); cr.clip(); vg(cr,600,100,720,1000,'3A2214','8A4A1E'); glow(cr,960,560,520,h('FF9A3C'),.9); g=cairo.LinearGradient(0,700,0,960); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.7); cr.set_source(g); cr.rectangle(600,600,720,400); cr.fill(); giant(cr,960,800,.42,t,head=0,fl=.8) if k>.5 else None; cr.restore()
    for q in(-1,1): w=250*(1-.86*k); x=960-250 if q<0 else 960+250-w; cr.save(); arch_(cr,960,960,500,780); cr.clip(); rect(cr,x,160,w,810,'4A3020'); [rect(cr,x+w*i/4,160,max(2,w*.03),810,'2A1A10') for i in range(5)]; [rect(cr,x,yy,w,24,'3C3D44') for yy in(330,720)]; cr.restore()
    vg(cr,-400,955,2720,1400,'2E2832','100C12'); cr.new_path(); cr.move_to(960-250*k,960); cr.line_to(960+250*k,960); cr.line_to(960+720*k,1300); cr.line_to(960-720*k,1300); cr.close_path(); cr.set_source_rgba(1,.6,.25,.34*k); cr.fill(); cr.restore()
    for i,(x,s_) in enumerate(((470,1.45),)): back(cr,x+(40 if x<900 else -40)*seg(t,512.4,515),1330,s_,t+i,('3E6670','2E242C','2A2430','2A2028')[i],i+1,walk=seg(t,512.4,512.8),dark=.45)
    fog(cr,t,820,260,.5,(.3,.28,.42),60,1)
def w_meet(cr,t,u):
    """the basket falls; both of them run"""
    harbour(cr,t,'F6C07A'); k=cl((t-520.3)/2.9); xa=lerp(1620,1030,k); xb=lerp(330,860,io(k*1.0)); r1=1 if k<.97 else 0; r2=seg(t,520.7,520.9)*(1 if k<.97 else 0); f=cl((t-520.35)*2.2)
    cr.save(); cr.translate(300,940-180*(1-f*f)); cr.rotate(.5*f); rr(cr,-60,-60,120,80,18); paint(cr,h('A87A46'),lw=4); cr.restore(); [ (ell(cr,300+(rnd(i).random()-.2)*260*f,950+30*rnd(i+3).random()-70*f*(1-f),9,11),cr.set_source_rgb(*h('9A4A22')),cr.fill()) for i in range(14)]
    man(cr,xb,958,1.15,t,1,run=r2,seed=9,c='5E7A4E',wind=1.2,rim=(1,.85,.55)); man(cr,xa,962,1.18,t,-1,run=r1,seed=1,c='4F7C86',wind=1.3,rim=(1,.85,.55)); mul(cr,'FFE8D0')
def two(cr,t,u):
    """two flames, side by side, with almost nothing between them"""
    night(cr,t); ridge(cr,700,80,'1E1B30',61); vg(cr,-400,780,2720,1400,'1A1624','08070E'); k=io((t-321.2)/2.6); a=seg(t,319.3,320.0); b=seg(t,320.6,321.3); cr.save(); cam(cr,1.0+.22*k,960,560)
    for q,hh,al in((-1,330,a),(1,400,b)):
        x=960+q*lerp(290,66,k); rr(cr,x-50,850-hh,100,hh+16,24); paint(cr,h('E9D9B8'),lw=5,lo=.62); stroke(cr,[(x-24,850-hh+40),(x-26,820)],(1,1,1),8,.35); ell(cr,x,850-hh,50,12); cr.set_source_rgb(*h('FFF3D6')); cr.fill(); stroke(cr,[(x,850-hh),(x,828-hh)],h('2A211C'),7)
        if al>0: cr.save(); cr.translate(x,828-hh); cr.scale(al,al); fire(cr,0,6,.75,t+q); cr.restore()
    cr.restore()
def close_(cr,t,u):
    """fourteen hundred years: the sun runs down to the edge of the sea"""
    vg(cr,-400,-300,2720,760,mixc('3A4A7A','3A1E3A',u),mixc('F2B070','E8602E',u)); y=lerp(430,628,u); sunball(cr,960,y,92,.95,'FFB050'); cloudbank(cr,t*5,'clz','C8704A',130,12,16,1.3,.6); waves(cr,t,650,12,mix(h('6A4A5A'),h('4A2438'),u),1.6,.8,.6,7); waves(cr,t,760,20,mix(h('4A3A4E'),h('2E1830'),u),1.2,.8,.5,8)
    for i in range(20): q=rnd(i+11); yy=664+i*20; w=(40+80*q.random())*(1+i*.05); stroke(cr,[(960-w+14*math.sin(t*3+i),yy),(960+w+14*math.sin(t*3+i),yy+1)],(1,.78,.45),5,.5)
def why(cr,t,u):
    if t<351.6: cellg(cr,t,1.7,985,430,.9,lean=.5,fire_=(560,250,.8),d=(960,430,900,.9)); return
    f,k=(grove,351.6) if t<352.7 else (lake,352.7) if t<353.6 else (spring_,353.6); cr.save(); cam(cr,1.02+.06*(t-k),960,540); f(cr,t); cr.restore(); mul(cr,'E8C8A0'); dark(cr,960,520,1300,.75)
def noguess(cr,t,u):
    """night watch on the way home: he turns the question over, and lets it go"""
    vg(cr,-400,-300,2720,760,'0E1630','2E3A62'); [ (ell(cr,rnd(i).random()*1920,rnd(i+1).random()*560,1.9,1.9),cr.set_source_rgba(1,1,1,.45+.4*math.sin(t*2+i)),cr.fill()) for i in range(90)]; glow(cr,1440,220,400,(.8,.85,1),.35); ell(cr,1440,220,50,50); cr.set_source_rgb(.93,.94,1); cr.fill(); waves(cr,t,650,14,'1E3A5A',1.5,.8,.5,35); waves(cr,t,740,20,'162C48',1.1,1,.5,36)
    cr.save(); cr.translate(960,900); cr.rotate(.02*math.sin(t*1.2)); cr.translate(-960,-900); rect(cr,-300,850,2600,500,'3A2C2A'); rect(cr,-300,844,2600,18,'5E4638'); cr.restore(); k=seg(t,356.6,357.4); sailor(cr,740,480,1.5,t,wind=.6,turn=lerp(.5,.1,k),look=(lerp(.7,0,k),lerp(-.5,.5,k)),lid=.2+.25*k,brow=(8-4*k,2),smile=-.1); mul(cr,'B4C0EE')
def itgives(cr,t,u): cellg(cr,t,1.02+.10*u,960,600,.4,d=(760,560,1180,.91))
def cinema(cr,t,u):
    """rows of empty seats and a loud screen"""
    vg(cr,-400,-300,2720,1400,'0C0A14','050409'); fl=.75+.25*math.sin(t*9)*math.sin(t*3.1); rr(cr,360,130,1200,560,10); cr.save(); cr.clip(); vg(cr,360,130,1200,690,mix(h('3A1020'),h('8A2A1E'),fl),h('E8783A')); r=rnd(7)
    for i in range(16): w=50+50*r.random(); hh=110+260*r.random(); rect(cr,360+i*78,690-hh,w,hh,'180A12')
    for i in range(9): v=((t*.35+i/9)%1); x=500+i*130-160*v; y=90+640*v; stroke(cr,[(x+60,y-110),(x,y)],(1,.75,.4),10*(1-v)+3,.8); ell(cr,x,y,12,12); cr.set_source_rgb(1,.9,.6); cr.fill()
    cr.restore(); glow(cr,960,420,1000,h('E8783A'),.30*fl)
    for j in range(4):
        y=800+j*92; s_=1+.22*j
        for i in range(-6,7): x=960+(i+.5*(j%2))*168*s_; rr(cr,x-66*s_,y-66*s_,132*s_,190*s_,30*s_); paint(cr,sh(h('5A1E2A'),.9-.17*j),lw=4,hi=1.5*fl+.2,lo=.4)
def realday(cr,t,u): lamps(cr,t,1); k=io(u); glow(cr,960,690,1300*k+10,h('FFD890'),.85*k); add(cr,960,690,900*k+10,'FFE9B8',.5*k)
def shadowq(cr,t,u):
    """the question fills the wall: his shadow, and the one who has to answer it"""
    cell(cr,t,1); f=1+.03*math.sin(t*11); cr.save(); cr.translate(1180,1010); cr.scale(1.25*f,1.25*f); path(cr,[(-560,60),(-520,-240),(-430,-420),(-230,-520),(-130,-560),(-120,-700),(-40,-790),(60,-780),(130,-690),(130,-560),(240,-520),(430,-420),(520,-240),(560,60)],ten=.45); cr.set_source_rgba(.02,.01,.03,.80); cr.fill(); cr.restore()
    chain(cr,(1000,360),(660,1080),30+10*math.sin(t),t,17,1.5,.5); add(cr,200,760,1100,'FF9A3C',.45*f); n=.02*math.sin(t*2); sailor(cr,420,760,1.15,t,wind=.06,turn=.55,look=(.8,-.9),pitch=-.35,es=1.1,brow=(11,3),smile=-.3,tilt=n,lid=.04); dark(cr,760,560,1250,.82); embers(cr,t,220,900)
def brow(cr,t,u):
    """close on the one thing the warning describes; the rest of the face stays hidden"""
    cellg(cr,t,2.5+.35*io(u),980,372,1,lean=.2,fire_=(640,250,.5),d=(980,380,900,.86),fb=1.1)
A_=ask_
SH2=[(0,o_storm),(3.35,o_shore),(7.3,o_mon),(11.2,o_him),(19.0,o_news),(21.0,o_places),(26.7,o_fourth),(33.15,o_warn),(37.45,o_three),(40.7,o_title),(48.2,v_rope),(55.25,v_leave),(61.2,v_quarrel),(66.5,v_later)]+SH+[
(125.45,ask_),(130.0,lambda c,t,u:listen(c,t,u,nod=1)),(131.8,vis(lambda c,t,u:grove(c,t,io((t-132)/1.5)))),(133.85,vis(home_,1.0,1.05,'FFEBD0')),(138.7,shadowq),(143.3,vis(lambda c,t,u:lake(c,t))),(145.2,vis(lambda c,t,u:lake(c,t,io((t-145.3)/1.9)))),(147.65,ask4b),(151.5,lambda c,t,u:listen(c,t,u,look=-.2,brow=(5,3))),(154.1,vis(lambda c,t,u:spring_(c,t))),(158.8,fourth),(161.6,ask4),(166.0,road),(170.5,shadowq),(172.85,vis(obeyed)),(178.0,ask_),
(185.5,alone),(188.95,waiting),(190.7,told),(200.4,sail),(205.85,toMad),(212.7,gather),(221.7,pulpit),(226.4,dajj),(231.6,call),(239.9,matsrow),(244.4,pulpit),(250.6,matsrow),(255.7,gather),(262.8,taybah),(267.75,matsrow),(272.0,words_),(277.4,comeout),(280.05,travel),(282.35,towns),(286.85,twocities),(298.9,roads_),(302.2,warnings),(312.85,brow),(317.15,lampsb),(319.0,two),(329.5,close_),(350.0,why),(354.55,noguess),(358.65,itgives),(362.6,pulpit),(366.9,gather),(371.3,nodate),(376.9,cinema),(380.9,realday),
(384.9,h_knots),(391.0,h_run),(393.95,h_turn),(396.55,h_hug),(400.4,still),(402.2,kahf),(404.15,book),(413.75,kahf),(417.7,sit),(422.4,rugs),(440.1,sit),(449.2,duabg),(468.6,again),(473.1,nextw),(478.2,stillw),(482.9,endc),(500,w_mast),(510,w_door),(520,w_meet)]
