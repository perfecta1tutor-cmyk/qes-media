import json,os,sys; sys.path.insert(0,'/home/claude/ys')
from cards import *
Q=json.load(open('/home/claude/dl/qj/package/dist/quran_en.json'))
BASM='بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ'
EP={22:'?',23:'?',31:'?',35:'?',48:'?"',62:'?',66:'?',68:'?',71:'?',73:'?',77:'?',78:'?"',13:' -',34:' -',55:' -',60:' -',16:',"',17:'."',20:'.',25:'."',26:'',27:'."',43:'',57:'.',59:'.',64:'."'}
def ya(v):
    t=v['translation'].strip(); return t+EP[v['id']] if v['id'] in EP else fixen(t)
BE='In the name of Allah, the Entirely Merciful, the Especially Merciful.'
c=[(BASM,BE,'Surah Yasin')]+[(v['text'],ya(v),f"Surah Yasin, verse {v['id']}") for v in Q[35]['verses']]
os.makedirs('cards',exist_ok=True)
for i,(x,e,l) in enumerate(c): card(f'cards/36_{i:02d}.png',x,e,l)
def intro2(path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    cc=lambda t,y,f,col: d.text(((W-tw(d,t,f))//2,y),t,font=f,fill=col+(255,))
    cc('SURAH YASIN',230,F(PB,180),GOLD); cc('Full recitation with English meaning',460,F(PM,52),CREAM)
    cc('Surah 36  ·  83 verses',560,F(PM,36),MINT)
    cc('Recitation: Aaqib Azeez  ·  Meaning: Saheeh International',760,F(PM,30),MINT)
    im.save(path)
intro2('cards/intro_00.png'); end('cards/end_00.png'); static('static.png')
for p in os.listdir('cards'):
    if '@' in p: continue
    im=Image.open('cards/'+p); m=im.copy(); m.putalpha(im.getchannel('A').point(lambda v:v//2)); m.save('cards/'+p[:-4]+'@50.png')
print(len(c))
