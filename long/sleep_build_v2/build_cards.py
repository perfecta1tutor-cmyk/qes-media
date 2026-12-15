import json,os,sys; sys.path.insert(0,'/home/claude/work')
from cards import *; from align import Q,BASM,norm
# end punctuation of Yasin per published Saheeh International (legacy.quran.com, read 15 Dec 2026); quran-json strips it
EP={22:'?',23:'?',31:'?',35:'?',48:'?"',62:'?',66:'?',68:'?',71:'?',73:'?',77:'?',78:'?"',13:' -',34:' -',55:' -',60:' -',16:',"',17:'."',20:'.',25:'."',26:'',27:'."',43:'',57:'.',59:'.',64:'."'}
def ya(v):
    t=v['translation'].strip(); return t+EP[v['id']] if v['id'] in EP else fixen(t)
V=lambda s,a: Q[s-1]['verses'][a-1]; BE='In the name of Allah, the Entirely Merciful, the Especially Merciful.'
N={36:'Yasin',112:'Al-Ikhlas',113:'Al-Falaq',114:'An-Nas'}; P={}
B=json.load(open('/home/claude/work/bounds.json'))   # {key:{start,end,cards:[onset seconds in wav]}}
for s in (36,112,113,114):
    c=[(BASM,BE,f'Surah {N[s]}')]+[(v['text'],ya(v) if s==36 else fixen(v['translation']),f"Surah {N[s]}, verse {v['id']}") for v in Q[s-1]['verses']]; P[str(s)]=c
K=V(2,255)['text']; k=K.split(); i2=[i for i,w in enumerate(k) if norm(w)=='من' and norm(k[i+1])=='ذا'][0]; i3=[i for i,w in enumerate(k) if norm(w)=='وسع'][0]
J=lambda x:' '.join(x); lab='Ayat al-Kursi  ·  Surah Al-Baqarah, verse 255'
def es(t,marks):
    out=[];p=0
    for m in marks: q=t.index(m,p+1 if p else 0); out.append(t[p:q].strip()); p=q
    out.append(t[p:].strip()); assert J(out)==J(t.split()); return out
P['kursi']=[(a,e,lab) for a,e in zip([J(k[:i2]),J(k[i2:i3]),J(k[i3:])],es(fixen(V(2,255)['translation']),['Who is it that can','His Kursi extends']))]
a=V(2,285)['text'].split(); j=[i for i,w in enumerate(a) if norm(w)=='وقالوا'][0]
b=V(2,286)['text'].split(); r=[i for i,w in enumerate(b) if norm(w)=='ربنا']; assert len(r)==3
P['baq']=[(x,e,'Surah Al-Baqarah, verse 285') for x,e in zip([J(a[:j]),J(a[j:])],es(fixen(V(2,285)['translation']),['And they say']))]+\
 [(x,e,'Surah Al-Baqarah, verse 286') for x,e in zip([J(b[:r[0]]),J(b[r[0]:r[2]]),J(b[r[2]:])],es(fixen(V(2,286)['translation']),['"Our Lord, do not','Our Lord, and burden']))]
os.makedirs('cards',exist_ok=True); json.dump(P,open('cards.json','w'),ensure_ascii=False,indent=1); sm=[]
for key,c in P.items():
    if key in B: assert len(B[key]['cards'])==len(c),key
    for i,(x,e,l) in enumerate(c): sm.append((card(f'cards/{key}_{i:02d}.png',x,e,l),l))
intro('cards/intro_00.png'); end('cards/end_00.png'); static('static.png')
for p in os.listdir('cards'):
    if '@' in p: continue
    im=Image.open('cards/'+p)
    for al in (25,50,75): m=im.copy(); m.putalpha(im.getchannel('A').point(lambda v:v*al//100)); m.save('cards/'+p[:-4]+f'@{al}.png')
print(len(sm),'cards; smallest Arabic',sorted(sm)[:4],'smallest English',sorted(sm,key=lambda x:x[0][1])[:3])
