from bg import *; from PIL import ImageFont
f=grad((8,16,52),(40,66,130)); f+=glow(1480,360,430,(70,75,90),1.5); m,a=moon(1480,360,215,(246,238,208)); k=(1-a)*(1-hills(3,900,60))
xs,ys,b=stars(900,860,11); put(f,xs,ys,(b+50)*k[ys,xs]); f=f*(1-a[:,:,None])+m; f+=glow(1480,360,300,(60,55,40),2.4)*(1-.85*a[:,:,None])
for s,bs,am,c in ((3,900,60,(10,17,40)),(5,975,40,(4,8,20))): h=hills(s,bs,am)[:,:,None]; f=f*(1-h)+h*np.array(c)
im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)).convert('RGBA')
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def txt(x,y,t,s,c):
    fo=ImageFont.truetype(A,s); l=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(l).text((x+10,y+12),t,font=fo,fill=(0,0,0,220)); im.alpha_composite(l.filter(ImageFilter.GaussianBlur(12))); ImageDraw.Draw(im).text((x,y),t,font=fo,fill=c,stroke_width=10,stroke_fill=(6,10,28))
txt(85,10,'SURAH',330,(255,255,255)); txt(85,375,'YASIN',440,(255,214,10))
d=ImageDraw.Draw(im); fo=ImageFont.truetype(P,104); d.rounded_rectangle([1235,730,1800,890],radius=36,fill=(255,214,10)); d.text((1517,808),'2 HOURS',font=fo,fill=(8,12,34),anchor='mm')
im.convert('RGB').resize((1280,720),Image.LANCZOS).save('thumb.jpg',quality=92)
