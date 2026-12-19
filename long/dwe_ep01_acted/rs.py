from act import *
import ep as EP          # captions, labels and grain of the episode
EP.OV[:]=[o for o in EP.OV if not(o[2] is EP.L_card)]
EP.OV[:]=[o for o in EP.OV if not(o[2] is EP.L_txt and 74.5<o[0]<76)]
EP.OV[:]=[o for o in EP.OV if not(o[2] is EP.L_badge and 55<o[0]<126)]; IL='Illustration only · not real people'
EP.badge(55.2,83.6,IL+' · the sailor and his knots are our own story'); EP.badge(83.8,97.6,IL+' · Source: Sahih Muslim 2942'); EP.badge(97.8,101.4,'al-Jassasa: “the one who seeks out news” · Sahih Muslim 2942'); EP.badge(101.6,125.2,IL+' · Source: Sahih Muslim 2942')
HEAD=dict(); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.40*np.clip((((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2,0,1)**1.4)[...,None].astype(np.float32)
def pic(i,t):
    e=SH[i+1][0] if i+1<len(SH) else END; s,cr=surf(); SH[i][1](cr,t,cl((t-SH[i][0])/(e-SH[i][0]))); s.flush(); return np.ndarray((H,W,4),np.uint8,s.get_data())[...,:3].astype(np.float32)
def put(f,l,al=1.):
    x0,y0,c,m=l; hh,w=c.shape[:2]; r=f[y0:y0+hh,x0:x0+w]; m=m*al; f[y0:y0+hh,x0:x0+w]=r*(1-m)+c[...,::-1]*m
def frame(t):
    i=max([k for k,s in enumerate(SH) if s[0]<=t] or [0]); f=pic(i,t); d=t-SH[i][0]
    if i and d<.5 and SH[i][1].__name__ in('pointup','inside'): a=io(d/.5); f=f*a+pic(i-1,t)*(1-a)
    f=f*VIG+EP.GR[int(t*30)%8]*.7
    for a,b,fn,k in EP.OV:
        if a<=t<b:
            l=fn(*k); al=min(1,(t-a)/.3,(b-t)/.25)
            if l: put(f,l,al)
    for j,(a,tx) in enumerate(EP.CAP):
        b=EP.CAP[j+1][0] if j+1<len(EP.CAP) else 999
        if a<=t<b and tx: put(f,EP.L_cap(tx,tx.startswith('“')))
    if t-SH[0][0]<.3: f*=(t-SH[0][0])/.3
    if END-t<.5: f*=max(0,(END-t)/.5)
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        I=[]
        for x in sys.argv[3:]: g=cv2.resize(frame(float(x)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(g,x,(6,352),0,.5,(0,255,255),2); I.append(g)
        while len(I)%3: I.append(I[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n/30).tobytes())
        p.stdin.close(); p.wait()
