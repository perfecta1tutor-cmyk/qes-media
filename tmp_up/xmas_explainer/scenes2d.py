import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SS=2; PW,PH=1000,750; W2,H2=PW*SS,PH*SS
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def back(x):
    x=max(0,min(1,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def S(v): return int(v*SS)
def canvas(top,bot):
    im=Image.new('RGBA',(W2,H2)); d=ImageDraw.Draw(im)
    for y in range(0,H2,4):
        k=y/H2; c=tuple(int(top[i]*(1-k)+bot[i]*k) for i in range(3)); d.rectangle([0,y,W2,y+4],fill=c+(255,))
    return im,d
def rays(im,cx,cy,t,col,n=12,r=900):
    L=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(L)
    for i in range(n):
        a=t*0.25+i*2*math.pi/n
        d.polygon([(S(cx),S(cy)),(S(cx+r*math.cos(a-0.08)),S(cy+r*math.sin(a-0.08))),(S(cx+r*math.cos(a+0.08)),S(cy+r*math.sin(a+0.08)))],fill=col)
    im.alpha_composite(L.filter(ImageFilter.GaussianBlur(S(6))))
def glow(im,cx,cy,r,col):
    L=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse([S(cx-r),S(cy-r),S(cx+r),S(cy+r)],fill=col); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(S(r*0.4))))
def fin(im): return im.resize((PW,PH),Image.LANCZOS)
def label(d,x,y,s,sz,fill,font=P):
    f=ImageFont.truetype(font,S(sz)); w=d.textlength(s,font=f); d.text((S(x)-w/2,S(y)),s,font=f,fill=fill)
def person(d,x,y,body,skin=(224,172,122),kufi=False,beard=False,arms='down',t=0,wave=0.0,scale=1.0):
    k=scale
    # legs
    d.rounded_rectangle([S(x-30*k),S(y+120*k),S(x-8*k),S(y+230*k)],S(10*k),fill=(50,55,75)); d.rounded_rectangle([S(x+8*k),S(y+120*k),S(x+30*k),S(y+230*k)],S(10*k),fill=(50,55,75))
    d.rounded_rectangle([S(x-55*k),S(y),S(x+55*k),S(y+140*k)],S(40*k),fill=body)
    # arms (round-capped limbs, small round hands)
    def limb(p,q,w,col):
        d.line([S(p[0]),S(p[1]),S(q[0]),S(q[1])],fill=col,width=S(w))
        for (ux,uy) in (p,q): d.ellipse([S(ux-w/2),S(uy-w/2),S(ux+w/2),S(uy+w/2)],fill=col)
    def hand(c,r=15):
        d.ellipse([S(c[0]-r*k),S(c[1]-r*k),S(c[0]+r*k),S(c[1]+r*k)],fill=skin)
    sh_l=(x-48*k,y+28*k); sh_r=(x+48*k,y+28*k); aw=24*k
    if arms=='down':
        for sh,sg in ((sh_l,-1),(sh_r,1)):
            e=(x+sg*62*k,y+75*k); hd=(x+sg*60*k,y+118*k); limb(sh,e,aw,body); limb(e,hd,aw,body); hand(hd)
    elif arms=='wave':
        e=(x-62*k,y+75*k); hd=(x-58*k,y+118*k); limb(sh_l,e,aw,body); limb(e,hd,aw,body); hand(hd)
        ang=0.35*math.sin(t*7)*wave
        el=(x+85*k,y-5*k); hx=el[0]+55*k*math.sin(ang); hy=el[1]-55*k*math.cos(ang)
        limb(sh_r,el,aw,body); limb(el,(hx,hy),aw,body); hand((hx,hy),16)
    elif arms=='dua':
        for sh,sg in ((sh_l,-1),(sh_r,1)):
            e=(x+sg*58*k,y+85*k); hd=(x+sg*20*k,y+62*k); limb(sh,e,aw,body); limb(e,hd,aw,body)
        # cupped hands together, palms up
        d.chord([S(x-40*k),S(y+38*k),S(x+40*k),S(y+82*k)],0,180,fill=skin)
        d.line([S(x),S(y+60*k),S(x),S(y+80*k)],fill=(190,140,100),width=S(3*k))
    # head
    d.ellipse([S(x-42*k),S(y-95*k),S(x+42*k),S(y-10*k)],fill=skin)
    if beard: d.chord([S(x-42*k),S(y-75*k),S(x+42*k),S(y+5*k)],0,180,fill=(60,40,30))
    if kufi: d.chord([S(x-42*k),S(y-108*k),S(x+42*k),S(y-48*k)],180,360,fill=(250,250,250))
    else: d.chord([S(x-43*k),S(y-100*k),S(x+43*k),S(y-40*k)],180,360,fill=(70,45,30))
    d.ellipse([S(x-18*k),S(y-62*k),S(x-10*k),S(y-54*k)],fill=(30,30,30)); d.ellipse([S(x+10*k),S(y-62*k),S(x+18*k),S(y-54*k)],fill=(30,30,30))
    d.arc([S(x-14*k),S(y-50*k),S(x+14*k),S(y-30*k)],20,160,fill=(120,60,50),width=S(4*k))
def draw_scene(name,lt,t):
    if 'lake' in name:   # WHAT THE QURAN SAYS: open book with light
        im,d=canvas((40,70,110),(20,35,70)); rays(im,500,380,t,(255,220,140,70))
        glow(im,500,400,260,(255,210,120,120)); d=ImageDraw.Draw(im)
        o=ease(lt/0.6); cx,cy=500,430; w=300*o
        d.polygon([(S(cx),S(cy-130)),(S(cx-w),S(cy-160)),(S(cx-w),S(cy+130)),(S(cx),S(cy+160))],fill=(250,246,232)); d.polygon([(S(cx),S(cy-130)),(S(cx+w),S(cy-160)),(S(cx+w),S(cy+130)),(S(cx),S(cy+160))],fill=(244,238,220))
        d.polygon([(S(cx),S(cy+160)),(S(cx-w-20),S(cy+130)),(S(cx-w-20),S(cy+150)),(S(cx),S(cy+185)),(S(cx+w+20),S(cy+150)),(S(cx+w+20),S(cy+130))],fill=(20,110,80))
        for i in range(6):
            yy=cy-100+i*40; d.line([S(cx-w+40),S(yy),S(cx-30),S(yy+8)],fill=(180,160,120),width=S(5)); d.line([S(cx+30),S(yy+8),S(cx+w-40),S(yy)],fill=(180,160,120),width=S(5))
        random.seed(2)
        for i in range(14):
            a=random.random()*6.28; r=(lt*120+i*40)%320+40; x=cx+r*math.cos(a); y=cy-60+r*math.sin(a)*0.6
            d.ellipse([S(x-5),S(y-5),S(x+5),S(y+5)],fill=(255,230,150))
        return fin(im)
    if 'cradle' in name: # empty cradle under a star-lit window
        im,d=canvas((25,35,75),(60,50,80)); d=ImageDraw.Draw(im)
        random.seed(4)
        for i in range(40):
            x=random.randint(0,1000); y=random.randint(0,380); a=int(150+100*math.sin(t*3+i))
            d.ellipse([S(x-3),S(y-3),S(x+3),S(y+3)],fill=(255,255,230,max(0,a)))
        d.ellipse([S(760),S(80),S(860),S(180)],fill=(250,240,200)); d.ellipse([S(790),S(70),S(880),S(160)],fill=(25,35,75))
        glow(im,500,470,240,(255,220,150,int(90+40*math.sin(t*2)))); d=ImageDraw.Draw(im)
        d.rectangle([0,S(600),W2,H2],fill=(90,60,45))
        sw=6*math.sin(lt*2)
        cx=500+sw; d.pieslice([S(cx-200),S(330),S(cx+200),S(650)],0,180,fill=(150,95,55)); d.rectangle([S(cx-200),S(470),S(cx+200),S(490)],fill=(120,75,45))
        d.pieslice([S(cx-170),S(380),S(cx+170),S(600)],0,180,fill=(245,238,220))
        d.line([S(cx-170),S(600),S(cx-200),S(640)],fill=(110,70,40),width=S(14)); d.line([S(cx+170),S(600),S(cx+200),S(640)],fill=(110,70,40),width=S(14))
        d.arc([S(cx-260),S(590),S(cx+260),S(690)],200,340,fill=(110,70,40),width=S(14))
        return fin(im)
    if 'village' in name: # scroll unrolls: MESSENGER OF ALLAH
        im,d=canvas((240,225,190),(215,190,150)); d=ImageDraw.Draw(im); rays(im,500,375,t,(255,255,255,60)); d=ImageDraw.Draw(im)
        o=ease(lt/0.9); h=420*o
        d.rectangle([S(220),S(375-h/2),S(780),S(375+h/2)],fill=(250,240,210),outline=(170,130,80),width=S(5))
        for yy in (375-h/2,375+h/2): d.rounded_rectangle([S(190),S(yy-28),S(810),S(yy+28)],S(28),fill=(160,110,60))
        if o>0.9:
            label(d,500,290,'A MESSENGER',64,(120,70,30),A); label(d,500,380,'OF ALLAH',64,(20,110,80),A)
        return fin(im)
    if 'window' in name: # masjid, Allah alone
        im,d=canvas((255,210,150),(250,160,120)); glow(im,500,240,200,(255,250,220,180)); d=ImageDraw.Draw(im)
        d.ellipse([S(430),S(170),S(570),S(310)],fill=(255,248,225))
        rise=60*(1-ease(lt/0.8))
        g=(35,85,95); y0=380+rise
        d.rectangle([S(250),S(y0+90),S(750),S(y0+330)],fill=g); d.pieslice([S(360),S(y0-60),S(640),S(y0+220)],180,360,fill=g); d.rectangle([S(360),S(y0+80),S(640),S(y0+100)],fill=g)
        for x in (190,810):
            d.rectangle([S(x-22),S(y0-40),S(x+22),S(y0+330)],fill=g); d.polygon([(S(x-28),S(y0-40)),(S(x),S(y0-110)),(S(x+28),S(y0-40))],fill=g)
        d.line([S(500),S(y0-60),S(500),S(y0-110)],fill=g,width=S(8)); d.arc([S(485),S(y0-150),S(515),S(y0-110)],60,300,fill=g,width=S(6))
        for i in range(5):
            x=320+i*90; on=0.6+0.4*math.sin(t*3+i); col=(255,int(200*on+40),int(100*on))
            d.rounded_rectangle([S(x-18),S(y0+160),S(x+18),S(y0+240)],S(18),fill=col)
        d.rectangle([0,min(S(y0+330),H2-2),W2,H2],fill=(70,120,90))
        return fin(im)
    if 'palm' in name or 'dates' in name: # palm tree swaying, dates fall
        im,d=canvas((150,210,240),(250,230,180)); d=ImageDraw.Draw(im)
        d.ellipse([S(780),S(60),S(900),S(180)],fill=(255,235,150))
        d.rectangle([0,S(600),W2,H2],fill=(230,200,140))
        for i in range(4):
            yy=640+i*25; ph=t*3+i
            d.line([(S(x),S(yy+6*math.sin(x/40+ph))) for x in range(0,1001,20)],fill=(90,170,220),width=S(6))
        sw=8*math.sin(t*1.5); tx,ty=430+sw,190
        d.polygon([(S(400),S(610)),(S(460),S(610)),(S(tx+18),S(ty)),(S(tx-12),S(ty))],fill=(150,105,60))
        for j in range(8): yy=600-j*52; d.line([S(400+ (tx-400)*j/8),S(yy),S(460+(tx-460)*j/8),S(yy)],fill=(120,80,45),width=S(5))
        for i in range(7):
            a=math.pi+i*math.pi/6+0.05*math.sin(t*2+i); L=230
            pts=[(S(tx+L*k/10*math.cos(a)),S(ty+L*k/10*math.sin(a)+ 60*(k/10)**2)) for k in range(11)]
            d.line(pts,fill=(40,140,70),width=S(26))
        allt=lt+(4.478 if 'dates' in name else 0)
        for i in range(9):
            bx=tx-50+i*12; by=ty+30+(i%3)*14
            st=1.2+i*0.35; f=allt-st
            if f>0:
                yfall=min(1,f/0.6); y=by+(640-by)*yfall**2; x=bx+(i-4)*30*yfall
                if yfall>=1: y=640-14*abs(math.sin((f-0.6)*8))*max(0,1-(f-0.6)/0.6)
            else: x,y=bx,by
            d.ellipse([S(x-13),S(y-18),S(x+13),S(y+18)],fill=(140,50,30))
        return fin(im)
    if 'olive' in name: # person makes du'a, own deeds, light
        im,d=canvas((255,200,140),(240,150,110)); glow(im,500,150,260,(255,245,210,200)); d=ImageDraw.Draw(im)
        d.rectangle([0,S(620),W2,H2],fill=(120,160,110))
        dua=lt>2.2
        person(d,500,395,(40,110,150),kufi=True,beard=True,arms='dua' if dua else 'down',t=t)
        if not dua:
            d.rounded_rectangle([S(560),S(425),S(660),S(535)],S(20),fill=(170,110,60)); label(d,610,460,'MY',22,(255,255,255)); label(d,610,487,'DEEDS',20,(255,255,255))
        else:
            random.seed(9)
            for i in range(16):
                x=380+random.random()*240; y=(300-((lt-2.2)*90+i*35)%300); d.ellipse([S(x-5),S(y-5),S(x+5),S(y+5)],fill=(255,250,200))
        return fin(im)
    if 'sunset' in name: # two neighbours wave
        im,d=canvas((130,190,240),(250,210,170)); d=ImageDraw.Draw(im)
        d.rectangle([0,S(600),W2,H2],fill=(130,175,110))
        for hx,col,roof in ((230,(240,220,190),(190,80,70)),(770,(210,225,240),(70,100,150))):
            d.rectangle([S(hx-150),S(300),S(hx+150),S(600)],fill=col); d.polygon([(S(hx-180),S(300)),(S(hx),S(170)),(S(hx+180),S(300))],fill=roof)
            d.rectangle([S(hx-40),S(460),S(hx+40),S(600)],fill=(120,80,50)); d.rectangle([S(hx+70),S(360),S(hx+130),S(420)],fill=(255,240,180))
        e=ease(lt/0.8)
        person(d,330+40*(1-e),400,(40,110,150),kufi=True,beard=True,arms='wave',t=t,wave=1.0,scale=0.85)
        person(d,670-40*(1-e),400,(170,60,70),arms='wave',t=t+1,wave=1.0,scale=0.85)
        if lt>1.5:
            k=back((lt-1.5)/0.5); cx,cy=500,260; r=40*k
            d.ellipse([S(cx-r),S(cy-r*0.6),S(cx),S(cy+r*0.4)],fill=(230,70,80)); d.ellipse([S(cx),S(cy-r*0.6),S(cx+r),S(cy+r*0.4)],fill=(230,70,80)); d.polygon([(S(cx-r*0.98),S(cy)),(S(cx+r*0.98),S(cy)),(S(cx),S(cy+r*1.1))],fill=(230,70,80))
        return fin(im)
    im,d=canvas((30,40,70),(30,40,70)); return fin(im)
