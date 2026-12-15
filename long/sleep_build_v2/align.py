import json,re,subprocess,numpy as np
from difflib import SequenceMatcher
Q=json.load(open('/home/claude/dl/qj/package/dist/quran_en.json'))
BASM='بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ'
def norm(w):
    w=re.sub('[ً-ٰۖ-ࣰۭ-ࣳـ]','',w)
    w=re.sub('[ٱأإآ]','ا',w).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ء','')
    return re.sub('[^ء-ي]','',w)
def sim(a,b): return SequenceMatcher(None,a,b).ratio() if a and b else 0
def align(ref,asr):
    n,m=len(ref),len(asr); G=-0.4; S=np.zeros((n+1,m+1)); B=np.zeros((n+1,m+1),int)
    S[1:,0]=G*np.arange(1,n+1); S[0,1:]=G*np.arange(1,m+1); B[1:,0]=1; B[0,1:]=2
    cache={}
    for i in range(1,n+1):
        for j in range(1,m+1):
            k=(ref[i-1],asr[j-1])
            if k not in cache: cache[k]=sim(*k)
            c=[S[i-1,j-1]+cache[k]*2-0.8,S[i-1,j]+G,S[i,j-1]+G]; b=int(np.argmax(c)); S[i,j]=c[b]; B[i,j]=b
    i,j=n,m; mp={}
    while i>0 and j>0:
        k=B[i,j]
        if k==0: mp[i-1]=(j-1,sim(ref[i-1],asr[j-1])); i-=1; j-=1
        elif k==1: i-=1
        else: j-=1
    return mp
def env(wav):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    n=len(x)//320; return 20*np.log10(np.sqrt((x[:n*320].reshape(n,320)**2).mean(1)+1e-12))
