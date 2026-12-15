import json,sys
from align import *
J=json.load(open('med.json')); w=J['s036.wav']; V=[BASM]+[v['text'] for v in Q[35]['verses']]
ref=[(i,norm(x)) for i,t in enumerate(V) for x in t.split() if norm(x)]; asr=[(norm(a),s,e) for a,s,e in w if norm(a)]
mp=align([r[1] for r in ref],[a[0] for a in asr]); ok=lambda i:i in mp and mp[i][1]>=.5
e=env('s036.wav'); sm=np.convolve(e,np.ones(5)/5,'same')
G=[];s=None
for i,v in enumerate(list(sm<-36)+[False]):
    if v and s is None: s=i
    if not v and s is not None:
        if i-s>=15: G.append((s/50,i/50))
        s=None
print('ref',len(ref),'asr',len(asr),'gaps',len(G),'end',G[-1],len(e)/50)
miss=[(ref[i],) for i in range(len(ref)) if not ok(i)]; print('weak',len(miss),miss[:80])
used={mp[i][0] for i in mp if mp[i][1]>=.5}; ex=[(asr[j][0],asr[j][1]) for j in range(len(asr)) if j not in used]; print('extra',len(ex),ex)
for v in range(1,84):
    idx=[i for i,r in enumerate(ref) if r[0]==v]; g=[i for i in idx if ok(i)]
    f=asr[mp[g[0]][0]][1] if g else None; pv=[i for i,r in enumerate(ref) if r[0]==v-1 and ok(i)]; pe=asr[mp[pv[-1]][0]][2] if pv else None
    c=[x for x in G if f and pe and x[1]>pe-1.2 and x[0]<f+.6]
    print(v,'first',f,'+%s'%(g[0]-idx[0] if g else '-'),'prevend',pe,'gaps',c)
