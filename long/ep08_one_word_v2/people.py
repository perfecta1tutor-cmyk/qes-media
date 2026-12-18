from core import *
from durood import dad_head,baju,DSK,BAJU,songkok,ears
import durood
RSK=h('E9B58C'); RH=h('2E2019'); TEE=h('E8964A'); C.CSK=RSK
GS,GH,GD=h('CF9A74'),h('E9C9C4'),h('8A5F86')
def tee(cr,x,y,s,br=0.,c=TEE,lean=0.):
    cr.save(); cr.translate(x,y); cr.scale(s,s); b=-br*5
    path(cr,[(-40,70),(-42,150),(0,186),(42,150),(40,70)]); paint(cr,sh(RSK,.84),lw=3)
    path(cr,[(-46,136),(-124,166+b),(-168,236+b),(-172,470),(-178+lean,1200),(178+lean,1200),(172,470),(168,236+b),(124,166+b),(46,136),(22,168),(0,176),(-22,168)],ten=.45); paint(cr,c,lw=3.4,lo=.68)
    stroke(cr,[(-46,138),(-24,171),(0,180),(24,171),(46,138)],sh(c,.60),14); stroke(cr,[(-46,135),(-24,168),(0,177),(24,168),(46,135)],h('FFF3DC'),8)
    for yy in (330,356): stroke(cr,[(-170,yy+b),(0,yy+10+b),(170,yy+b)],h('FFF3DC'),11,.85)
    for q in(-1,1): stroke(cr,[(q*128,262+b),(q*124,400),(q*134,620)],sh(c,.68),5,.7)
    cr.restore()
def ray_head(cr,x,y,s,tilt=0.,turn=0.,**f):
    cr.save(); cr.translate(x,y); cr.scale(s,s); cr.rotate(tilt); ears(cr,RSK,turn,26); o=turn*14
    path(cr,[(0,-112),(74,-94),(105,-26),(102,44),(68,100),(0,119),(-68,100),(-102,44),(-105,-26),(-74,-94)]); paint(cr,RSK,lw=3.2,lo=.84)
    f.setdefault('es',1.10); face(cr,RSK,turn,child=True,lashes=False,browc='35231A',**f)
    path(cr,[(-107,12),(-120,-44),(-104,-104),(-58,-146),(6,-158),(70,-146),(110,-100),(119,-40),(107,12),(98,-18),(92+o*.4,-50),(70+o*.7,-70),(52+o,-52),(34+o,-82),(8+o,-58),(-14+o,-84),(-40+o,-56),(-62+o*.7,-78),(-88+o*.4,-48),(-97,-18)],ten=.5); paint(cr,RH,lw=3,hi=1.7,lo=.8)
    for P in([(-70,-112),(-20,-134),(30,-132)],[(-48,-96),(-6,-112),(30,-110)],[(54,-118),(84,-92),(98,-62)]): stroke(cr,P,h('6A4B3A'),6,.55)
    path(cr,[(-6,-154),(8,-178),(30,-182),(24,-166),(44,-168),(38,-148)]); paint(cr,RH,lw=2.5,hi=1.5); cr.restore()
def ray(cr,x,y,s,t,br=None,lean=0.,**f):
    br=.5+.5*math.sin(t*1.9) if br is None else br; f.setdefault('lid',.06); f['lid']=max(f['lid'],bl(t,'ray')); f.setdefault('mo',talk('ray',t)); f.setdefault('look',(.25*math.sin(t*.5),0)); f.setdefault('smile',0)
    nd=talk('ray',t); f['tilt']=f.get('tilt',0)+.02*math.sin(t*1.1)+.05*nd*math.sin(t*5); tee(cr,x,y,s*.98,br,lean=lean); ray_head(cr,x+lean*.2,y+3*math.sin(t*1.9)+8*nd,s,**f)
def dad(cr,x,y,s,t,br=None,**f):
    br=.5+.5*math.sin(t*1.5) if br is None else br; f.setdefault('lid',.12); f['lid']=max(f['lid'],bl(t,'dad')); f.setdefault('mo',talk('dad',t)); f.setdefault('look',(.2*math.sin(t*.43),0)); f.setdefault('smile',.15)
    nd=talk('dad',t); f['tilt']=f.get('tilt',0)+.015*math.sin(t*.9)+.03*nd*math.sin(t*4.1); baju(cr,x,y,s,DSK,BAJU,br,1.06); dad_head(cr,x,y+3*math.sin(t*1.5)+6*nd,s,**f)
def gran(cr,x,y,s,t,br=None,tilt=0.,turn=0.,body=True,glass=True,**f):
    br=.5+.5*math.sin(t*1.6) if br is None else br; a=(C.HIJ,C.DRS,C.MSK); C.HIJ,C.DRS,C.MSK=GH,GD,GS
    f.setdefault('lid',.16); f['lid']=max(f['lid'],bl(t,'gran')); f.setdefault('smile',.3); f.setdefault('browc','9C9088'); f.setdefault('look',(0,0)); f['lashes']=False; tilt+=.015*math.sin(t*1.1)
    if body: C.mum_body(cr,x,y,s,br)
    C.mum_wrap(cr,x,y,s,tilt,lag=.4*math.sin(t*1.3),br=br); C.mum_head(cr,x,y,s,tilt,turn,**f); C.HIJ,C.DRS,C.MSK=a
    cr.save(); cr.translate(x,y); cr.scale(s,s); cr.rotate(tilt); fx=turn*30; w=sh(GS,.70); sm=f['smile']; py=f.get('pitch',0)*16
    for q in(-1,1):
        xx=fx+q*43; stroke(cr,[(xx-13,py+36),(xx+2,py+41),(xx+16,py+36)],w,3,.8)          # under the eyes
        for j in(-1,0,1): stroke(cr,[(xx+q*27,py+4+j*6),(xx+q*36,py+4+j*12)],w,2.8,.75)        # laughter lines
        stroke(cr,[(fx*1.3+q*17,py+50),(fx*1.2+q*31,py+64),(fx*1.2+q*(35+3*sm),py+80)],w,3.4,.8)
    for yy in(-64,-54): stroke(cr,[(fx-30,py+yy+3),(fx,py+yy),(fx+30,py+yy+3)],w,2.8,.6)
    if glass:
        for q in(-1,1): ell(cr,fx+q*43,py+5,34*(1-.15*abs(turn)*(q*turn>0)),31); cr.set_source_rgba(1,1,1,.10); cr.fill_preserve(); cr.set_source_rgba(*h('7A5A3C'),.95); cr.set_line_width(4.6); cr.stroke()
        stroke(cr,[(fx-10,py+2),(fx,py-2),(fx+10,py+2)],h('7A5A3C'),4.6)
    cr.restore()
def arm(cr,sh_,w_,s,c,skin,rot,flip=1,curl=.25,bend=(0,90),hs=1.,k=.5):
    """sleeve and hand: shoulder -> wrist"""
    e=drop(sh_,w_,k,*bend); limb(cr,sh_,e,w_,(128*s,104*s,74*s),c,3.4); hand(cr,w_[0]+math.cos(rot)*14*s,w_[1]+math.sin(rot)*14*s,1.12*s*hs,rot,skin,flip,curl)
def ray_back(cr,x,y,s,t,walk=1.,bow=0.):
    """Rayyan from behind, full figure; y = feet"""
    cr.save(); cr.translate(x,y); cr.scale(s,s); p=t*5.2; b=abs(math.sin(p))*8*walk; soft(cr,0,2,120,18,a=.4)
    for q in(-1,1):
        up=max(0,q*math.sin(p))*34*walk; sc=1-.10*(up/34 if walk else 0); limb(cr,(q*36,-230-b),(q*40,-130-up*.3),(q*38,-26-up),(76,62,46),h('3E4E6E'),3.2); path(cr,[(q*38-26,-26-up),(q*38+26,-26-up),(q*38+28,0-up),(q*38-28,0-up)],ten=.4); paint(cr,h('F3EDE2'),lw=3)
    cr.translate(0,-b)
    for q in(-1,1): sw=q*math.sin(p)*22*walk; limb(cr,(q*92,-432),(q*118,-340),(q*112+sw*.3,-262-abs(sw)*.5),(56,48,36),sh(RSK,.95),3); limb(cr,(q*88,-436),(q*104,-400),(q*114,-366),(66,64,62),TEE,3)
    path(cr,[(-42,-470),(-96,-446),(-106,-380),(-98,-210),(98,-210),(106,-380),(96,-446),(42,-470)]); paint(cr,TEE,lw=3.4,lo=.7)
    for yy in(-330,-312): stroke(cr,[(-100,yy),(0,yy+6),(100,yy)],h('FFF3DC'),8,.85)
    path(cr,[(-28,-500),(28,-500),(32,-460),(-32,-460)]); paint(cr,sh(RSK,.82),lw=0)
    cr.save(); cr.translate(0,-574+46*bow); cr.scale(.86,.86-.1*bow)
    for q in(-1,1): ell(cr,q*104,18,16,25); paint(cr,RSK,lw=3)
    path(cr,[(0,-150),(72,-134),(112,-76),(110,10),(84,72),(48,96),(24,86),(0,98),(-24,86),(-48,96),(-84,72),(-110,10),(-112,-76),(-72,-134)]); paint(cr,RH,lw=3.2,hi=1.8,lo=.8)
    for P in([(-60,-100),(-10,-122),(44,-112)],[(-74,-40),(-66,20),(-46,62)],[(10,-60),(16,0),(8,60)]): stroke(cr,P,h('6A4B3A'),6,.5)
    cr.restore(); cr.restore()
