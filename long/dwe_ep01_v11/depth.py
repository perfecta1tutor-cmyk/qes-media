import onnxruntime as ort,numpy as np,cv2,glob,os,sys
from huggingface_hub import hf_hub_download
s=ort.InferenceSession(hf_hub_download('onnx-community/depth-anything-v2-base','onnx/model.onnx'),providers=['CPUExecutionProvider'])
fs=['img/05k.png','img/07k.png','img/13k.png','img/back.png','img/15.jpeg','img/17.jpeg','img/beach.png']+[f'old/o{n}.jpeg' for n in('01','02','08','16','17','18','20','21','23','26','31','32','33')]+[f for f in sorted(glob.glob('r3/*.png')) if 'old' not in f]
for f in fs:
    im=cv2.imread(f); h,w=im.shape[:2]; k=644/min(h,w); H,W=round(h*k/14)*14,round(w*k/14)*14
    x=cv2.cvtColor(cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype(np.float32)/255; x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    d=s.run(None,{s.get_inputs()[0].name:x})[0][0]; lo,hi=np.percentile(d,[1,99]); d=np.clip((d-lo)/(hi-lo),0,1)
    d=cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC); cv2.imwrite('dep/'+f.replace('/','_')+'.png',(np.clip(d,0,1)*255).astype(np.uint8))
