# v2 brand cards: gold Arabic (Amiri Quran), cream Lora translation, mint labels, navy scenes
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys; sys.path.insert(0,'/home/claude/work')
W,H=1920,1080
GF='/usr/share/fonts/truetype/google-fonts/'; AM='/usr/share/fonts/opentype/fonts-hosny-amiri/'
AR=AM+'AmiriQuran.ttf'; ARR=AM+'Amiri-Regular.ttf'; LO=GF+'Lora-Variable.ttf'; PB=GF+'Poppins-Bold.ttf'; PM=GF+'Poppins-Medium.ttf'
GOLD=(246,203,98); CREAM=(246,238,220); MINT=(142,226,196); RED=(214,58,58)
_f={}
def F(p,s):
    if (p,s) not in _f: _f[(p,s)]=ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
    return _f[(p,s)]
def tw(d,t,f,rtl=False):
    b=d.textbbox((0,0),t,font=f,direction='rtl' if rtl else None); return b[2]-b[0]
def wrap(d,text,f,m,rtl=False):
    L=[];c=''
    for w in text.split():
        t=(c+' '+w).strip()
        if tw(d,t,f,rtl)<=m or not c: c=t
        else: L.append(c); c=w
    return L+[c]
def bwrap(d,text,f,m,rtl=False):
    n=len(wrap(d,text,f,m,rtl)); lo,hi=200,m
    while hi-lo>8:
        mid=(lo+hi)//2
        if len(wrap(d,text,f,mid,rtl))<=n and all(tw(d,x,f,rtl)<=mid for x in wrap(d,text,f,mid,rtl)): hi=mid
        else: lo=mid
    return wrap(d,text,f,hi,rtl)
KF={'ٗ':'ࣰ','ٞ':'ࣱ','ٖ':'ࣲ','۞':'',' ':' '}
def fixar(t):
    for a,b in KF.items(): t=t.replace(a,b)
    return ' '.join(t.split())
def fixen(t):
    t=t.strip()
    if t[-1] not in '.?!"”)]': t+='.'
    if t.count('"')%2: t+='"'
    return t
def card(path,ar,en,label):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); ar=fixar(ar); s=76
    while True:
        fa=F(AR,s); al=bwrap(d,ar,fa,1640,True); lh=int(s*2.45)
        if len(al)*lh<=540 or s<=40: break
        s-=2
    e=42
    while True:
        fe=F(LO,e); el=bwrap(d,en,fe,1460); eh=int(e*1.45)
        if len(el)*eh<=250 or e<=27: break
        e-=1
    gap=56; tot=len(al)*lh+gap+len(el)*eh; y=max(120,(H-tot)//2+15)
    assert y+tot<H-30,(label,y+tot)
    for ln in al: d.text(((W-tw(d,ln,fa,True))//2,y+int(s*.15)),ln,font=fa,fill=GOLD+(255,),direction='rtl'); y+=lh
    y+=gap
    for ln in el: d.text(((W-tw(d,ln,fe))//2,y),ln,font=fe,fill=CREAM+(255,)); y+=eh
    d.text((72,54),label,font=F(PM,32),fill=MINT+(255,))
    im.save(path); return s,e,len(al),len(el)
def static(path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle([120,170,1690,980],radius=200,fill=110); im.putalpha(m.filter(ImageFilter.GaussianBlur(90)))
    k=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(k); f=F(PB,24); t='QURAN EXPLAINED SIMPLY'; d.text((W-72-tw(d,t,f),60),t,font=f,fill=CREAM+(190,))
    d.text((72,H-58),'Recitation: Sheikh Ali al-Hudhaifi',font=F(PM,22),fill=CREAM+(130,))
    Image.alpha_composite(im,k).save(path)
def mixed(d,y,parts,size,fill):
    q=[(t,F(LO,size) if k=='en' else F(ARR,int(size*1.2)),k) for t,k in parts]; w=[d.textlength(t,font=f) for t,f,k in q]; x=(W-sum(w))/2
    for (t,f,k),a in zip(q,w): d.text((x,y-(int(size*.42) if k=='ar' else 0)),t,font=f,fill=fill); x+=a
def intro(path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    c=lambda t,y,f,col: d.text(((W-tw(d,t,f))//2,y),t,font=f,fill=col+(255,))
    c('SURAH YASIN',150,F(PB,170),GOLD); c('BEFORE SLEEP',345,F(PB,104),CREAM)
    c('Ayat al-Kursi  ·  Al-Baqarah 285–286  ·  Al-Ikhlas  ·  Al-Falaq  ·  An-Nas',500,F(PM,34),MINT)
    c('About 2 hours, repeated',552,F(PM,30),MINT)
    mixed(d,670,[('The Prophet ','en'),('ﷺ','ar'),(' said: “If somebody recited the last two Verses of','en')],40,CREAM+(255,))
    c('Surat Al-Baqara at night, that will be sufficient for him.”',730,F(LO,40),CREAM)
    c('Sahih al-Bukhari 5009  ·  also Sahih Muslim 807',808,F(PM,28),MINT)
    im.save(path)
def end(path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    c=lambda t,y,f,col: d.text(((W-tw(d,t,f))//2,y),t,font=f,fill=col+(255,))
    c('Send this to someone',360,F(PB,96),GOLD); c('who needs it.',480,F(PB,96),GOLD)
    c('A new Quran Before Sleep every week',660,F(LO,42),CREAM); im.save(path)
