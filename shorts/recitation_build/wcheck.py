import json, sys, re
from difflib import SequenceMatcher
import numpy as np
Q=json.load(open('/home/claude/dl/qj/package/dist/quran.json'))
def norm(w):
    w=re.sub('[ً-ٰٟۖ-ۭࣳـ]','',w)
    w=re.sub('[ٱأإآ]','ا',w).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ء','')
    return re.sub('[^ء-ي]','',w)
def sim(a,b): return SequenceMatcher(None,a,b).ratio() if a and b else 0
def align(ref,asr):
    n,m=len(ref),len(asr); G=-0.4
    S=np.zeros((n+1,m+1)); B=np.zeros((n+1,m+1),int)
    S[1:,0]=G*np.arange(1,n+1); S[0,1:]=G*np.arange(1,m+1)
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=[S[i-1,j-1]+(sim(ref[i-1],asr[j-1])*2-0.8),S[i-1,j]+G,S[i,j-1]+G]; k=int(np.argmax(c)); S[i,j]=c[k]; B[i,j]=k
    i,j=n,m; mp={}
    while i>0 and j>0:
        k=B[i,j]
        if k==0: mp[i-1]=(j-1,sim(ref[i-1],asr[j-1])); i-=1; j-=1
        elif k==1: i-=1
        else: j-=1
    return mp
REF={'duha':(93,1,11),'sharh':(94,1,8),'zumar':(39,53,54)}
J=json.load(open(sys.argv[1]))
for f,words in J.items():
    key=[k for k in REF if k in f][0]; s,a,b=REF[key]
    ref=[norm(w) for v in Q[s-1]['verses'] if a<=v['id']<=b for w in v['text'].split() if norm(w)]
    asr=[norm(w) for w,_,_ in words if norm(w)]
    mp=align(ref,asr)
    miss=[(i,ref[i]) for i in range(len(ref)) if i not in mp or mp[i][1]<0.5]
    used={mp[i][0] for i in mp if mp[i][1]>=0.5}
    extra=[(j,asr[j]) for j in range(len(asr)) if j not in used]
    print(f"{f}: ref {len(ref)} words, matched {len(ref)-len(miss)}, weak/missing {miss} | extra ASR {extra}")
