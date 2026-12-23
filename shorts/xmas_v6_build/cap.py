import sys
from PIL import ImageFont,Image,ImageDraw,ImageFilter
F='/home/claude/qes-media/lib/fonts/Poppins-Bold.ttf'
def cap(lines,out,top=1285,size=50,pitch=58):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); f=ImageFont.truetype(F,size)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); d2=ImageDraw.Draw(sh); d=ImageDraw.Draw(im)
    for i,l in enumerate(lines):
        w=d.textlength(l,font=f); x=540-w/2; y=top+i*pitch-12
        d2.text((x+2,y+3),l,font=f,fill=(0,0,0,200))
        d.text((x,y),l,font=f,fill='white',stroke_width=3,stroke_fill=(25,25,25,255))
    sh=sh.filter(ImageFilter.GaussianBlur(4)); Image.alpha_composite(sh,im).save(out)
if __name__=='__main__':
    cap(sys.argv[2].split('|'),sys.argv[1])
