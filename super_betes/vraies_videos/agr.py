import onnxruntime as o,numpy as np,cv2,glob,time,os
q=o.SessionOptions();q.intra_op_num_threads=1;s=o.InferenceSession('sr.onnx',q);i=s.get_inputs()[0];print(i.shape,i.type,flush=True)
T=lambda a:a.astype(np.float16 if '16' in i.type else np.float32)
os.makedirs('photos/hd',exist_ok=True);fx=i.shape[2] if isinstance(i.shape[2],int) else 160;p=12
import sys
for f in ['photos/mireille/'+x+'.jpg' for x in sys.argv[1:]]:
    g='photos/hd/'+os.path.basename(f)
    if os.path.exists(g): continue
    t=time.time();im=cv2.imread(f)[...,::-1]/255.;h,w=im.shape[:2];st=fx-2*p;P=np.pad(im,((p,fx),(p,fx),(0,0)),'reflect');O=np.zeros((h*4+4*fx,w*4+4*fx,3),np.float32)
    for y in range(0,h,st):
        for x in range(0,w,st):
            r=s.run(None,{i.name:T(P[y:y+fx,x:x+fx].transpose(2,0,1)[None])})[0][0].transpose(1,2,0);r=r[4*p:-4*p,4*p:-4*p];O[4*y:4*y+4*st,4*x:4*x+4*st]=r
    O=np.clip(O[:h*4,:w*4],0,1);B=cv2.resize(im.astype(np.float32),(w*4,h*4),interpolation=cv2.INTER_CUBIC);R=np.clip(O*.8+B*.2,0,1)
    cv2.imwrite(g,(R[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]);print(f,R.shape,round(time.time()-t),'s',flush=True)
