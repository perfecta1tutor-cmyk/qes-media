"""one timeline for voice, pictures and captions"""
import json,re,difflib,numpy as np,subprocess,os
D=os.path.dirname(os.path.abspath(__file__))+'/../tk/'
W=json.load(open(D+'words_m.json'))
LEN={}
from scipy.io import wavfile
def wav(k):
    sr,x=wavfile.read(D+k+'.wav'); return sr,x
ORDER='a1 a2 a3 LOGO t1 b1 b2 b3 b4 c1 c2 c3 d1 d2 d3 d5 e1 e2 e3 f1 f2 f3 g1 g2 g3 g4 h1 i1 j1'.split()
# silence after each take (seconds); the room-sound and music bed keeps running underneath
GAP=dict(a1=.35,a2=.5,a3=.45,LOGO=.25,t1=.75,b1=.8,b2=.55,b3=.8,b4=.8,c1=.8,c2=.9,c3=.8,d1=.9,d2=.35,d3=.9,d5=.9,e1=.7,e2=.9,e3=.8,f1=.8,f2=.9,f3=.8,g1=.6,g2=.6,g3=1.2,g4=.7,h1=3.1,i1=.9,j1=3.6)
VGAP=dict(b1=(9.45,.35))
ST={}; t=.35
for k in ORDER:
    ST[k]=t
    if k=='LOGO': L=7.76
    else: sr,x=wav(k); L=len(x)/sr
    LEN[k]=L; t+=L+GAP[k]
DUR=round(t,2)
nrm=lambda s:re.sub(r'[^a-z0-9\u0621-\u064a]','',s.lower())
def at(k,w,n=1,end=False):
    """global time at which word w (its nth use) is said in take k"""
    c=0
    for a,b,x in W[k]:
        if nrm(x)==nrm(w):
            c+=1
            if c==n: return ST[k]+(b if end else a)
    raise KeyError((k,w,n,[x[2] for x in W[k]]))
def en(k): return ST[k]+LEN[k]
