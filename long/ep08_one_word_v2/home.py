from people import *
from PIL import ImageFont
EV=lambda t: cl((t-40)/(285-40))          # one evening: 0 = late afternoon, 1 = night
def skyc(ev):
    K=[(0,'8CC8EC','FFE9BE'),(.35,'F0A36B','FFD79A'),(.6,'5A4E8C','E58E7A'),(1,'161F45','34407A')]
    for (a,x,y),(b,x2,y2) in zip(K,K[1:]):
        if ev<=b: k=(ev-a)/(b-a); return mixc(x,x2,k),mixc(y,y2,k)
    return h(K[-1][1]),h(K[-1][2])
def window(cr,x,y,w,hh,ev,t):
    rr(cr,x-18,y-18,w+36,hh+36,10); paint(cr,h('FFF6E6'),lw=3); cr.save(); cr.rectangle(x,y,w,hh); cr.clip(); a,b=skyc(ev); vg(cr,x,y,w,y+hh,a,b)
    if ev<.62: sy=y+hh*(.25+.95*ev); glow(cr,x+w*.62,sy,hh*.7,h('FFE7A8'),.9); ell(cr,x+w*.62,sy,36,36); cr.set_source_rgb(*h('FFF4CC')); cr.fill()
    n=cl((ev-.55)/.3)
    if n>0:
        for i in range(34): r=rnd(i); ell(cr,x+r.random()*w,y+r.random()*hh*.7,2.2,2.2); cr.set_source_rgba(1,1,.9,n*(.45+.5*math.sin(t*2+i))); cr.fill()
        glow(cr,x+w*.7,y+hh*.28,120,h('FFF2C4'),.5*n); ell(cr,x+w*.7,y+hh*.28,32,32); cr.set_source_rgba(*h('FFF2C8'),n); cr.fill(); ell(cr,x+w*.7-13,y+hh*.28-8,29,29); cr.set_source_rgba(*mix(a,b,.2),n); cr.fill()
    for i in range(8):
        r=rnd(i+50); bw=w/6; bx=x+i*w/7-20; by=y+hh*(.62+.16*r.random()); rect(cr,bx,by,bw,hh,mix(h('A9B8B0'),h('1D2445'),cl(ev*1.5)))
        for j in range(6): 
            if r.random()<.6: rect(cr,bx+10+(j%2)*26,by+14+(j//2)*26,12,14,'FFD98A',.15+.8*cl((ev-.35)*2.2))
    cr.restore(); rect(cr,x+w/2-6,y,12,hh,'FFF6E6'); rect(cr,x,y+hh*.42,w,12,'FFF6E6')
    for q in(-1,1):
        s_=6*math.sin(t*.9+q); X=x+w/2+q*(w/2+6); path(cr,[(X+q*44,y-40),(X-q*70,y-40),(X-q*(50+s_),y+hh*.5),(X-q*(16-s_),y+hh+54),(X+q*52,y+hh+54)],ten=.4); paint(cr,h('D98A5C'),lw=3,lo=.7)
        for k in(0,1,2): stroke(cr,[(X+q*(26-k*26),y-30),(X+q*(24-k*20),y+hh*.5),(X+q*(32-k*12),y+hh+46)],sh(h('D98A5C'),.74),4,.6)
    rect(cr,x-90,y-56,w+180,14,'8A5A38')
def star(cr,x,y,r,c,a=1):
    for k in(0,math.pi/4):
        cr.new_path(); [cr.line_to(x+r*math.cos(k+i*math.pi/2+math.pi/4),y+r*math.sin(k+i*math.pi/2+math.pi/4)) for i in range(4)]; cr.close_path(); cr.set_source_rgba(*h(c),a); cr.fill()
def clock(cr,x,y,r,mins):
    ell(cr,x,y,r,r); paint(cr,h('FFF8EA'),lw=r*.10,ink=.35)
    for i in range(12): a=i*math.pi/6; stroke(cr,[(x+r*.8*math.sin(a),y-r*.8*math.cos(a)),(x+r*.68*math.sin(a),y-r*.68*math.cos(a))],h('6B5A50'),r*(.06 if i%3==0 else .03))
    hh=(mins/60)*math.pi/6; mm=mins*math.pi/30; stroke(cr,[(x,y),(x+r*.42*math.sin(hh),y-r*.42*math.cos(hh))],h('3A2E2A'),r*.08); stroke(cr,[(x,y),(x+r*.64*math.sin(mm),y-r*.64*math.cos(mm))],h('3A2E2A'),r*.055); ell(cr,x,y,r*.06,r*.06); cr.set_source_rgb(*h('D9614C')); cr.fill()
def room_s(cr):      # everything in the room that does not move
    vg(cr,-300,-200,2520,840,'F4D9B4','EFCBA0'); 
    for i in range(13): vg(cr,-300+i*200,-200,100,840,'F7E0BF','F1D0A8',.5)
    rect(cr,-300,640,2520,200,'E2B88A'); rect(cr,-300,634,2520,12,'FFF1DA'); [rect(cr,-300+i*150,652,6,170,'CFA172') for i in range(17)]; rect(cr,-300,822,2520,24,'FFF1DA')
    vg(cr,-300,846,2520,1280,'B98658','8A5A38')
    # framed star pattern
    rr(cr,1010,150,210,250,8); paint(cr,h('8A5A38'),lw=3); rect(cr,1026,166,178,218,'F8ECD4'); 
    for i in range(3):
        for j in range(4): star(cr,1055+i*60,198+j*52,17,'2F8F8B' if (i+j)%2 else 'D9A046')
    # bookshelf
    rr(cr,1290,150,300,690,8); paint(cr,h('9A6440'),lw=3,lo=.8); 
    for k in range(4):
        y=170+k*165; rect(cr,1306,y,268,140,'6E4329'); r=rnd(k+3); x=1314
        while x<1530 and not(k==0 and x>1400):
            w_=16+r.random()*18; hh=84+r.random()*44; rect(cr,x,y+140-hh,w_,hh,r.choice(['2F8F8B','C9664A','E2B04A','5C6E9C','F0E2C6','7C9A62'])); rect(cr,x,y+152-hh,w_,5,'FFF1DA',.6); x+=w_+3
            if r.random()<.12: x+=24
    # the Quran on its stand, top shelf
    poly(cr,[(1440,310),(1490,262),(1498,270),(1452,312)],'6B4226'); poly(cr,[(1550,310),(1500,262),(1492,270),(1538,312)],'6B4226'); poly(cr,[(1434,262),(1495,276),(1495,250),(1434,236)],'1F6A5E',2); poly(cr,[(1556,262),(1495,276),(1495,250),(1556,236)],'1F6A5E',2); poly(cr,[(1440,254),(1495,268),(1550,254),(1550,240),(1495,252),(1440,240)],'FFF8E6')
    # plant
    rr(cr,-60,700,120,130,16); paint(cr,h('D98258'),lw=3)
    # rug under table
def hallopen(cr,ev,t):
    x=1690; rect(cr,x-22,130,304,712,'FFF1DA'); cr.save(); cr.rectangle(x,152,260,692); cr.clip(); vg(cr,x,152,260,844,mixc('D9B891','6A5266',ev),mixc('C79C70','4A3A4E',ev)); poly(cr,[(x,844),(x+80,700),(x+180,700),(x+260,844)],mixc('A87848','5A4450',ev))
    rect(cr,x+84,360,92,342,'8A5A3A'); rect(cr,x+92,370,76,326,'A36E48'); ell(cr,x+158,540,5,5); cr.set_source_rgb(*h('F0C96A')); cr.fill(); rect(cr,x+84,698,92,6,'FFE39A'); glow(cr,x+130,702,150,h('FFD98A'),.55+.25*ev); glow(cr,x+214,470,130,h('FFD98A'),.7); rr(cr,x+200,440,28,38,8); cr.set_source_rgb(*h('FFF2C0')); cr.fill(); cr.restore()
def lampshade(cr,t,x=960,on=1.,y0=-200):
    a=.02*math.sin(t*1.1); cr.save(); cr.translate(x,y0); cr.rotate(a); rect(cr,-3,0,6,y0*-1+96,'4A3024'); cr.translate(0,-y0); path(cr,[(-30,80),(30,80),(120,170),(-120,170)],ten=.25); paint(cr,h('E2A34C'),lw=3.4); ell(cr,0,172,60,15); cr.set_source_rgb(1,.97,.80+.1*on); cr.fill(); cr.restore()
def room(cr,t,ev,par=0.):
    """back wall of the dining room; par = small sideways parallax"""
    cr.save(); cr.translate(par*.5,0); lay(cr,'room',room_s,tex=.10); window(cr,250,120,420,430,ev,t); clock(cr,850,250,78,1070+95*ev); hallopen(cr,ev,t)
    for i in range(8): a=-1.2+i*.34+.03*math.sin(t*1.3+i); path(cr,[(0,710),(110*math.sin(a)-20,710-150*math.cos(a*.7)),(176*math.sin(a),710-246*math.cos(a*.7)),(110*math.sin(a)+24,710-136*math.cos(a*.7))]); paint(cr,h('5F9E6E'),lw=2)
    if ev<.5: cr.save(); poly(cr,[(250,550),(670,550),(1180,1100),(560,1100)],(1,.86,.55),0,.17*(1-ev*2)); cr.restore()
    cr.restore()
def table(cr,y=800,par=0.):
    cr.save(); cr.translate(par*1.3,0); vg(cr,-400,y,2720,y+34,'C98E5A','B67B49'); vg(cr,-400,y+34,2720,1400,'8E5B36','5E3A22'); rect(cr,-400,y,2720,5,'E9B884'); rect(cr,-400,y+34,2720,5,'4E2F1C',.6)
    for i in range(9): stroke(cr,[(-200+i*280,y+70),(0+i*280,y+76),(60+i*280,y+72)],h('4E2F1C'),4,.35)
    cr.restore()
def glass(cr,x,y,s,t,lvl=.72,w=0.):
    cr.save(); cr.translate(x,y); cr.scale(s,s); P=[(-44,-130),(44,-130),(34,0),(-34,0)]; soft(cr,0,2,70,12,a=.35); poly(cr,P,(.85,.95,1),0,.30); top=-6-116*lvl; k=lambda yy:34+(-yy/130)*10
    cr.save(); cr.new_path(); [cr.line_to(*p) for p in P]; cr.close_path(); cr.clip(); wv=lambda X:top+3*math.sin(X*.09+t*4)*(1+w); cr.new_path(); cr.move_to(-60,10); [cr.line_to(X,wv(X)) for X in range(-60,61,6)]; cr.line_to(60,10); cr.close_path(); g=cairo.LinearGradient(0,top,0,0); g.add_color_stop_rgba(0,*h('BDE8F7'),.85); g.add_color_stop_rgba(1,*h('5FB0D8'),.85); cr.set_source(g); cr.fill(); cr.restore()
    ell(cr,0,-130,44,9); cr.set_source_rgba(1,1,1,.85); cr.set_line_width(3.4); cr.stroke(); stroke(cr,[(-44,-130),(-34,0),(34,0),(44,-130)],(1,1,1),3.4,.75); stroke(cr,[(-30,-112),(-25,-30)],(1,1,1),7,.5); cr.restore()
def plate(cr,x,y,s,fork=True,part=1.):
    cr.save(); cr.translate(x,y); cr.scale(s,s); soft(cr,0,16,190,34,a=.35); ell(cr,0,0,170,50); paint(cr,h('FBF6EC'),lw=3.4,lo=.85); ell(cr,0,-3,126,34); cr.set_source_rgb(*h('EDE3D2')); cr.fill()
    path(cr,[(-110,-8),(-96,-46),(-50,-58),(-10,-46),(0,-12),(-30,10),(-84,10)]); paint(cr,h('FFF9EA'),lw=2.5,lo=.88)
    for i in range(26): r=rnd(i); ell(cr,-100+r.random()*90,-44+r.random()*46,5,2.6,r.random()*3); cr.set_source_rgb(*sh(h('FFF9EA'),.90)); cr.fill()
    if part>0: path(cr,[(16,-6),(26,-50),(66,-70),(106,-54),(112,-18),(80,6),(40,8)]); paint(cr,h('C9763A'),lw=3,hi=1.25,lo=.65); stroke(cr,[(44,-46),(64,-56),(88,-48)],h('F3B36E'),6,.8); stroke(cr,[(106,-40),(142,-64)],h('FFF3DC'),13); ell(cr,146,-70,10,9); cr.set_source_rgb(*h('FFF3DC')); cr.fill()
    for i in range(4): ell(cr,-20+i*16,14+(i%2)*6,13,9); paint(cr,h('7FB55E'),lw=2)
    cr.restore()
def grade(cr,ev,lamp=(960,200),k=1.):
    """evening light over everything, then the lamp's warm pool"""
    c=mix(h('FFF4E2'),h('8C84AA'),ev); mul(cr,c); a=(.10+.50*ev)*k; add(cr,lamp[0],lamp[1]+230,1150,'FFB45A',a*.85); add(cr,lamp[0],lamp[1],300,'FFE2A0',a*.6)
def emoji(cr,x,y,r):
    ell(cr,x,y,r,r); g=cairo.LinearGradient(0,y-r,0,y+r); g.add_color_stop_rgb(0,*h('FFE27A')); g.add_color_stop_rgb(1,*h('F7B733')); cr.set_source(g); cr.fill()
    for q in(-1,1): stroke(cr,[(x+q*r*.62,y-r*.12),(x+q*r*.38,y-r*.38),(x+q*r*.14,y-r*.12)],h('5A3A1E'),r*.11); path(cr,[(x+q*r*.66,y+r*.02),(x+q*r*1.02,y+r*.16),(x+q*r*.86,y+r*.46),(x+q*r*.62,y+r*.30)]); cr.set_source_rgb(*h('6EC3F0')); cr.fill()
    cr.new_path(); cr.arc(x,y+r*.10,r*.52,0,math.pi); cr.close_path(); cr.set_source_rgb(*h('6B2B1E')); cr.fill(); cr.rectangle(x-r*.46,y+r*.10,r*.92,r*.13); cr.set_source_rgb(1,1,1); cr.fill()
_F={}
def text(cr,x,y,s,sz,c,a=1,font='Poppins-SemiBold',anchor='lm',rtl=False):
    """crisp text through PIL, cached"""
    k=(s,sz,c,font,rtl)
    if k not in _F:
        f=ImageFont.truetype(f'{HERE}/fonts/{font}.ttf',sz); kw=dict(direction='rtl',language='ar') if rtl else {}; b=f.getbbox(s,anchor='ls',**kw); im=Image.new('RGBA',(int(b[2]-b[0]+12),int(b[3]-b[1]+12)),(0,0,0,0))
        from PIL import ImageDraw
        ImageDraw.Draw(im).text((6-b[0],6-b[1]),s,font=f,fill=tuple(int(v*255) for v in h(c))+(255,),anchor='ls',**kw); A=np.array(im).astype(np.float32); A[...,:3]*=A[...,3:]/255; B=A[...,[2,1,0,3]].astype(np.uint8).copy(order='C')
        _F[k]=(cairo.ImageSurface.create_for_data(B,cairo.FORMAT_ARGB32,B.shape[1],B.shape[0]),B.shape[1]-12,b[1]-6,b[3]-b[1],B)
    S,w,top,hh,_=_F[k]; X=x-6-(w/2 if anchor[0]=='m' else w if anchor[0]=='r' else 0); Y=y-6-hh/2 if anchor[1]=='m' else y+top; cr.set_source_surface(S,X,Y); cr.paint_with_alpha(a); return w
def chat(cr,w,hh,typed=None,sent=0.,caret=False,glowb=0.,kb=False):
    """the phone's screen, origin top left, w x hh"""
    vg(cr,0,0,w,hh,'EAF1EE','DCE8E4'); rect(cr,0,0,w,120,'1F6A6A'); ell(cr,70,66,34,34); cr.set_source_rgb(*h('E9C9C4')); cr.fill(); ell(cr,70,70,19,20); cr.set_source_rgb(*GS); cr.fill(); text(cr,124,66,'Grandma',40,'FFFFFF')
    def bub(y,s,me,a=1,ext=0):
        f=ImageFont.truetype(f'{HERE}/fonts/Poppins-Regular.ttf',36); tw=f.getlength(s)+56+ext; x=w-28-tw if me else 28; rr(cr,x,y,tw,84,26); cr.set_source_rgba(*h('BFE8C9' if me else 'FFFFFF'),a); cr.fill(); text(cr,x+28,y+40,s,36,'23302E',a,'Poppins-Regular'); return x,tw
    bub(168,'Have you eaten, my dear?',False); bub(268,'I saved you some cake.',False)
    if sent>0:
        k=spring(sent,1.6,6); y=lerp(hh-150-(KBH if kb else 0),392,min(1.03,k)); 
        if glowb: glow(cr,w-200,y+42,380,h('FFD98A'),glowb)
        x,tw=bub(y,'Soz, Grandma',True,1,66); emoji(cr,x+tw-50,y+42,25)
        if sent>.7: text(cr,w-40,y+106,'Sent',24,'7A8A86',cl((sent-.7)*3),'Poppins-Regular','rm')
    Y=hh-KBH if kb else hh
    rr(cr,22,Y-112,w-140,84,42); cr.set_source_rgb(1,1,1); cr.fill(); ell(cr,w-64,Y-70,42,42); cr.set_source_rgb(*h('1F8A7A')); cr.fill(); poly(cr,[(w-80,Y-88),(w-42,Y-70),(w-80,Y-52),(w-72,Y-70)],'FFFFFF')
    if typed: s,e=typed; tw=text(cr,54,Y-70,s,36,'23302E',1,'Poppins-Regular') if s else 0; (emoji(cr,54+tw+34,Y-70,23) if e else None)
    if kb:
        rect(cr,0,Y,w,KBH,'C3CFCC')
        for ch,(kx,ky,kw) in KEYS.items(): rr(cr,kx-kw/2,hh-KBH+ky-33,kw,66,10); cr.set_source_rgb(*h('FFFFFF')); cr.fill(); (emoji(cr,kx,hh-KBH+ky,21) if ch==':)' else text(cr,kx,hh-KBH+ky,ch if len(ch)==1 else '',30,'23302E',1,'Poppins-Regular','mm'))
KBH=330; KEYS={c:(29+i*56.6,48,50) for i,c in enumerate('qwertyuiop')}; KEYS.update({c:(57+i*56.6,126,50) for i,c in enumerate('asdfghjkl')}); KEYS.update({c:(114+i*56.6,204,50) for i,c in enumerate('zxcvbnm')}); KEYS[':)']=(57,282,90); KEYS['sp']=(300,282,330)
def keypos(x,y,s,ch):
    """screen position of a key when the phone is at x,y with scale s (send button = '>')"""
    if ch=='>': X,Y=568-64,1028-KBH-70
    else: X,Y,_=KEYS[ch]; Y+=1028-KBH
    return x+(X-284)*s,y+(Y-514)*s
def phone(cr,x,y,s,rot=0.,hand_=True,tap=0.,on=1.,skin=None,**k):
    """phone centred at x,y, 560 x 1000 screen"""
    skin=skin or RSK; cr.save(); cr.translate(x,y); cr.rotate(rot); cr.scale(s,s)
    if hand_: nh(cr,'raised-hand',58,430,1250,0.,skin,ax=50,ay=90,flip=-1); sleeve(cr,[(138,1800),(98,1250),(58,690)],(560,500,440),TEE,CUFF,5)
    rr(cr,-308,-540,616,1080,66); paint(cr,h('22242C'),lw=4,hi=1.6); cr.save(); rr(cr,-284,-514,568,1028,48); cr.clip(); cr.translate(-284,-514)
    if on>0: chat(cr,568,1028,**k)
    else: rect(cr,0,0,568,1028,'0B0D14')
    poly(cr,[(0,0),(220,0),(0,520)],(1,1,1),0,.07); cr.restore()
    cr.restore()
def hall(cr,t,ev,open_=0.,lampon=1.):
    """the hall: her door at the end, light under it, a lamp beside it"""
    def st(cr):
        vx,vy=960,430; wl,wr,tp,bt=720,1200,210,700
        poly(cr,[(-300,-200),(2220,-200),(wr,tp),(wl,tp)],'EAD3AE'); poly(cr,[(-300,-200),(wl,tp),(wl,bt),(-300,1280)],'E3BF92'); poly(cr,[(2220,-200),(wr,tp),(wr,bt),(2220,1280)],'D9B184'); poly(cr,[(-300,1280),(wl,bt),(wr,bt),(2220,1280)],'A87648'); rect(cr,wl,tp,wr-wl,bt-tp,'EBC998')
        for i in range(-9,10): stroke(cr,[(960+i*27,bt),(960+i*150,1280)],h('6E4426'),4,.35)
        for q,e in((wl,-300),(wr,2220)): poly(cr,[(q,bt-14),(q,bt),(e,1280),(e,1216)],'FFF1DA')
        path(cr,[(842,bt+12),(1078,bt+12),(1330,1290),(590,1290)],ten=.02); cr.set_source_rgb(*h('9C4A48')); cr.fill(); path(cr,[(856,bt+14),(1064,bt+14),(1290,1290),(630,1290)],ten=.02); cr.set_source_rgb(*h('F0C96A')); cr.set_line_width(5); cr.stroke()
        for i,(x,w_) in enumerate(((330,180),(540,90))):      # pictures on the left wall
            f=lambda X,Y:(X,430+(Y-430)*(960-X)/630*1.0); P=[f(x,250),f(x+w_,250),f(x+w_,520),f(x,520)]; poly(cr,P,'8A5A38',3); cx=sum(p[0] for p in P)/4; cy=sum(p[1] for p in P)/4; Q=[(cx+(p[0]-cx)*.82,cy+(p[1]-cy)*.86) for p in P]; poly(cr,Q,'F8ECD4'); star(cr,cx,cy,30-i*12,'2F8F8B')
    lay(cr,'hall',st,tex=.10); 
    rect(cr,824,276,272,428,'FFF1DA'); rect(cr,842,294,236,410,'FFE3A6')
    if open_>0: glow(cr,960,520,420,h('FFE2A0'),.9*open_)
    w_=236*(1-.82*open_); poly(cr,[(842,294),(842+w_,294+30*open_),(842+w_,704+14*open_),(842,704)],'A36E48',3)
    if open_<.5:
        for yy in(320,520): rr(cr,868,yy,w_-52,150 if yy>400 else 170,8); cr.set_source_rgba(*h('8A5A3A'),.6); cr.set_line_width(5); cr.stroke()
        ell(cr,842+w_-26,505,10,10); paint(cr,h('F0C96A'),lw=2.5); star(cr,960,404,20,'F0C96A')
    rect(cr,842,700,236,7,'FFF0B8')
    rect(cr,1112,560,76,144,'8A5A38'); rect(cr,1104,552,92,12,'A8714A'); rect(cr,1144,496,10,58,'B68D45'); path(cr,[(1126,498),(1172,498),(1186,440),(1112,440)],ten=.1); paint(cr,h('FFE3A0'),lw=3)
def hallgrade(cr,ev,k=1.):
    mul(cr,mix(h('FFF1DC'),h('5A5888'),ev)); a=.35+.5*ev; add(cr,1149,470,520,'FFC46A',a*k); add(cr,960,730,560,'FFC870',a*.8*k); add(cr,960,704,160,'FFF0C0',.7*k)
