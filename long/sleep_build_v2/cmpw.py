import sys,json,glob; sys.path.insert(0,'/home/claude/work')
from align import *
R={'t_112':(112,1,4),'t_113':(113,1,5),'t_114':(114,1,6),'kursi':(2,255,255),'baq':(2,285,286)}
for m in ('medium','large-v3'):
    tot=ok=0
    for f in sorted(glob.glob(f'/home/claude/work/fin/{m}.*.json')):
        k=f.split('/')[-1][len(m)+1:-5]; s,a,b=R[k] if k in R else (36,int(k[2:4]),int(k[5:7]))
        ref=[(v['id'],norm(w)) for v in Q[s-1]['verses'][a-1:b] for w in v['text'].split() if norm(w)]
        w=[(norm(x[0]),x[1]) for x in list(json.load(open(f)).values())[0] if norm(x[0])]
        mp=align([r[1] for r in ref],[x[0] for x in w]); bad=[(ref[i],w[mp[i][0]][0] if i in mp else None) for i in range(len(ref)) if i not in mp or mp[i][1]<.5]
        u={mp[i][0] for i in mp if mp[i][1]>=.5}; ex=[w[j] for j in range(len(w)) if j not in u]
        tot+=len(ref); ok+=len(ref)-len(bad); print(m,k,len(ref),'weak',bad,'extra',ex)
    print('==',m,ok,'/',tot)
