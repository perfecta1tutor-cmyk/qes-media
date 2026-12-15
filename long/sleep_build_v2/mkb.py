import json,re,subprocess
t=subprocess.run(['python3','ya.py'],capture_output=True,text=True).stdout; c=[0.0]
for v in range(1,84):
    m=re.search(rf'^{v} first.*gaps \[(.*)\]$',t,re.M); g=re.findall(r'\(([\d.]+), ([\d.]+)\)',m[1])
    g=g[:1] if v==2 and False else g; a,b=map(float,g[-1]); assert b-a>.9; c.append(round(b-.25,3))
assert c==sorted(c) and len(c)==84
L=lambda x:[0.0]+[round(i-.2,3) for i in x]
B={'36':dict(wav='s036.wav',start=0,end=1047.86,cards=c),
'kursi':dict(wav='kursi_raw.wav',start=6.35,end=65.2,cards=[6.35,27.44-.25,52.8-.25]),
'baq':dict(wav='baq_raw.wav',start=8.45,end=94.95,cards=[8.45,32.52-.25,41.68-.25,52.6-.25,75.34-.25]),
'112':dict(wav='s112.wav',start=0,end=15.3,cards=L([3.66,6.58,8.9,11.58])),
'113':dict(wav='s113.wav',start=0,end=23.64,cards=L([3.68,6.64,9.62,14.1,18.58])),
'114':dict(wav='s114.wav',start=0,end=33.12,cards=L([3.66,8.1,11.84,15.6,21.82,27.2]))}
for v in B.values(): v['wav']='/home/claude/work/'+v['wav']
json.dump(B,open('bounds.json','w'),indent=1)
