import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'eng'))
import math,chars2d
from chars2d import col,shade,rrect,ellipse,line,outline,INK,pattern,h
try: from chars2d import rect
except ImportError:
    def rect(cr,x,y,w,hh,c,a=1): cr.rectangle(x,y,w,hh); col(cr,c,a); cr.fill()
def poly(cr,pts,c,a=1,ol=0):
    cr.new_path(); cr.move_to(*pts[0]); [cr.line_to(*p) for p in pts[1:]]; cr.close_path(); col(cr,c if isinstance(c,tuple) else h(c),a)
    if ol: cr.fill_preserve(); outline(cr,lw=ol)
    else: cr.fill()
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kit.py')).read(); i=src.index('FOLK = ['); j=src.index('def rb(i)'); exec(src[i:j])
