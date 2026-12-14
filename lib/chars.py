import math
from PIL import Image, ImageDraw
from base import *

SKIN=(222,178,140); SKIN2=(190,140,105)
def _a(c,al): return c[:3]+(int(al),)

def person(d,cx,by,s,al,hijab=True,col=(70,90,150),hcol=(40,50,80),mood='neutral',t=0,cry=False,beard=False):
    """Flat ordinary character, bottom of torso at by, scale s (~1 = 300px tall)."""
    if al<6: return
    hr=46*s; hy=by-250*s
    # torso
    d.rounded_rectangle((cx-85*s,by-190*s,cx+85*s,by),int(50*s),fill=_a(col,al))
    if hijab:
        d.ellipse((cx-hr*1.32,hy-hr*1.3,cx+hr*1.32,hy+hr*1.25),fill=_a(hcol,al))
        d.polygon([(cx-hr*1.3,hy),(cx+hr*1.3,hy),(cx+95*s,by-150*s),(cx-95*s,by-150*s)],fill=_a(hcol,al))
        d.ellipse((cx-hr*0.82,hy-hr*0.85,cx+hr*0.82,hy+hr*0.9),fill=_a(SKIN,al))
    else:
        d.rectangle((cx-18*s,hy+hr*0.7,cx+18*s,hy+hr*1.4),fill=_a(SKIN2,al))
        d.ellipse((cx-hr,hy-hr,cx+hr,hy+hr),fill=_a(SKIN2,al))
        d.chord((cx-hr*1.04,hy-hr*1.12,cx+hr*1.04,hy+hr*0.5),180,360,fill=_a((35,28,24),al))
        if beard: d.chord((cx-hr*0.9,hy-hr*0.2,cx+hr*0.9,hy+hr*1.05),0,180,fill=_a((35,28,24),al))
    ex=hr*0.36; ey=hy-hr*0.05; k=(hijab and 0.82) or 1
    for sx in (-1,1):
        x=cx+sx*ex*k
        if mood=='sad' or cry:
            d.line((x-9*s,ey-2*s,x+9*s,ey+3*s*(-sx)),fill=_a((40,30,30),al),width=max(2,int(4*s)))
        else:
            d.ellipse((x-6*s,ey-6*s,x+6*s,ey+6*s),fill=_a((40,30,30),al))
    my=hy+hr*0.45
    if mood=='happy': d.arc((cx-16*s,my-14*s,cx+16*s,my+8*s),20,160,fill=_a((120,50,50),al),width=max(2,int(4*s)))
    elif mood=='sad' or cry: d.arc((cx-14*s,my,cx+14*s,my+18*s),200,340,fill=_a((120,50,50),al),width=max(2,int(4*s)))
    else: d.line((cx-10*s,my+4*s,cx+10*s,my+4*s),fill=_a((120,50,50),al),width=max(2,int(3*s)))
    if cry:
        for j,sx in enumerate((-1,1)):
            ph=(t*0.9+j*0.5)%1
            x=cx+sx*ex*k; y=ey+10*s+ph*60*s
            d.ellipse((x-6*s,y-6*s,x+6*s,y+9*s),fill=(140,200,255,int(al*(1-ph))))

def phone(d,cx,cy,s,al,lines=(),title=None,tcol=RED,glow_col=None):
    w,h=150*s,270*s
    d.rounded_rectangle((cx-w/2,cy-h/2,cx+w/2,cy+h/2),int(24*s),fill=(20,22,30,al),outline=_a(CREAM,al),width=max(2,int(4*s)))
    d.rounded_rectangle((cx-w/2+10*s,cy-h/2+24*s,cx+w/2-10*s,cy+h/2-24*s),int(12*s),fill=(240,242,250,al))
    if title:
        d.rounded_rectangle((cx-w/2+16*s,cy-h/2+36*s,cx+w/2-16*s,cy-h/2+76*s),int(8*s),fill=_a(tcol,al))
    for j,c in enumerate(lines):
        y=cy-h/2+92*s+j*34*s
        d.rounded_rectangle((cx-w/2+18*s,y,cx+w/2-18*s,y+20*s),int(6*s),fill=_a(c,al))

def room(im,night=True,rain_t=None,win=(640,640,960,1060)):
    d=ImageDraw.Draw(im,'RGBA')
    x0,y0,x1,y1=win
    d.rounded_rectangle((x0,y0,x1,y1),18,fill=(14,22,48,255) if night else (150,200,240,255),outline=(90,70,60,255),width=14)
    d.line(((x0+x1)/2,y0,(x0+x1)/2,y1),fill=(90,70,60,255),width=10); d.line((x0,(y0+y1)/2,x1,(y0+y1)/2),fill=(90,70,60,255),width=10)
    if rain_t is not None:
        for k in range(40):
            x=x0+((k*37)%int(x1-x0)); y=y0+((k*91+rain_t*900)%int(y1-y0))
            d.line((x,y,x-6,y+26),fill=(170,200,240,150),width=3)
    d.rectangle((0,1430,W,1500),fill=(40,32,40,255))

def sofa(d,cx,by,al,col=(110,70,80)):
    d.rounded_rectangle((cx-260,by-150,cx+260,by),40,fill=_a(col,al)); d.rounded_rectangle((cx-300,by-200,cx-200,by),30,fill=_a(tuple(int(c*0.8) for c in col),al)); d.rounded_rectangle((cx+200,by-200,cx+300,by),30,fill=_a(tuple(int(c*0.8) for c in col),al))

def coin(d,cx,cy,r,al):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(240,198,104,al),outline=(180,130,40,al),width=max(2,int(r/7)))
    ctext(d,cy-r*0.75,"$",FB[48] if r>30 else FB[40],(150,100,20,al),False,cx=cx)

def check(d,cx,cy,r,al,col=GREEN):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=_a(col,al))
    d.line([(cx-r*0.45,cy),(cx-r*0.1,cy+r*0.35),(cx+r*0.5,cy-r*0.35)],fill=(255,255,255,al),width=max(3,int(r/5)))

def card(d,box,al,outline=GOLD,fill=(12,16,40)):
    d.rounded_rectangle(box,36,fill=fill+(int(225*al/255),),outline=_a(outline,al),width=4)

def verse(d,ar,ar2,en,ref,al,size=56,ef=44,y0=600,h=780):
    card(d,(70,y0,1010,y0+h),al)
    arab(d,y0+50,ar,GOLD+(al,),size)
    if ar2: arab(d,y0+150,ar2,GOLD+(al,),size)
    wrap(d,y0+300 if ar2 else y0+120+int(size*1.7),en,FL[ef],CREAM+(al,),maxw=840)
    ctext(d,y0+h-90,ref,FS[42],MINT+(al,),False)

def clock(d,cx,cy,r,al,label=None):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(240,236,225,al),outline=(90,70,60,al),width=8)
    d.line((cx,cy,cx,cy-r*0.65),fill=(40,40,50,al),width=8); d.line((cx,cy,cx+r*0.45,cy),fill=(40,40,50,al),width=8)
