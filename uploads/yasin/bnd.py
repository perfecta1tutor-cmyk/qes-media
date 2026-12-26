import json,numpy as np
from align import *
w=json.load(open('sm.json'))['s036.wav']; V=[BASM]+[v['text'] for v in Q[35]['verses']]
ref=[(i,norm(x)) for i,t in enumerate(V) for x in t.split() if norm(x)]; asr=[(norm(a),s,e) for a,s,e in w if norm(a)]
mp=align([r[1] for r in ref],[a[0] for a in asr]); ok=lambda i:i in mp and mp[i][1]>=.5
e=env('s036.wav'); sm=np.convolve(e,np.ones(5)/5,'same')
G=[];s=None
for i,v in enumerate(list(sm<-36)+[False]):
    if v and s is None: s=i
    if not v and s is not None:
        if i-s>=10: G.append((s/50,i/50))
        s=None
print('ref',len(ref),'asr',len(asr),'weak',sum(1 for i in range(len(ref)) if not ok(i)),'gaps',len(G),'dur',len(e)/50)
cards=[0.0]; bad=[]
for v in range(1,84):
    idx=[i for i,r in enumerate(ref) if r[0]==v]; g=[i for i in idx if ok(i)]
    f=asr[mp[g[0]][0]][1] if g else None
    pv=[i for i,r in enumerate(ref) if r[0]==v-1 and ok(i)]; pe=asr[mp[pv[-1]][0]][2] if pv else None
    c=[x for x in G if f and pe and x[1]>pe-1.5 and x[0]<f+.8]
    if c: t=c[-1][1]-.25
    elif f: t=f-.3; bad.append((v,'nogap',f,pe))
    else: t=None; bad.append((v,'noword'))
    cards.append(round(t,3) if t else None)
print('bad',bad)
json.dump(cards,open('cards36.json','w'))
print([ (i,round(b-a,2)) for i,(a,b) in enumerate(zip(cards,cards[1:])) if a is not None and b is not None and b-a<1.2])
C=cards
for v in (35,71,79):
    a=C[v-1]; b=C[v+1]
    print(v,'prev start',a,'next start',b,'gaps',[x for x in G if a<x[0]<b])
    print('  words', [(x[0],x[1]) for x in w if a<x[1]<b])
