"""Where a tall screen should look in each painting. For each: x (0..1, centre of the best window), x2 (second best, or -1), cover (part of what matters inside the window), biggest face (width 0..1), its centre x and y, number of faces."""
import sys,os,json,numpy as np
from PIL import Image
os.environ['OMP_NUM_THREADS']='1'
import onnxruntime as ort
from ai_edge_litert.interpreter import Interpreter
W=.262 # part of the painting's width that an upright phone shows
H='/home/claude/app/work/h/'
o=ort.SessionOptions(); o.intra_op_num_threads=1
S=ort.InferenceSession('u2netp.onnx',o,providers=['CPUExecutionProvider']); I=Interpreter('fd/fdlite/data/face_detection_full_range.tflite',num_threads=1); I.allocate_tensors(); ii=I.get_input_details()[0]; oo=I.get_output_details()
A=np.array([[(x+.5)/48,(y+.5)/48] for y in range(48) for x in range(48)])
def faces(im):
    q=im.resize((192,108),Image.BILINEAR); a=np.zeros((192,192,3),np.float32); a[42:150]=np.asarray(q,np.float32); I.set_tensor(ii['index'],(a/127.5-1)[None]); I.invoke(); r=[I.get_tensor(d['index'])[0] for d in oo]; r.sort(key=lambda z:-z.shape[-1]); b,s=r[0],1/(1+np.exp(-np.clip(r[1][:,0],-80,80)))
    k=np.where(s>.45)[0]; out=[]
    for i in k[np.argsort(-s[k])]:
        x,y=b[i,0]/192+A[i,0],(b[i,1]/192+A[i,1]-42/192)*16/9; w=b[i,2]/192
        if all(abs(x-f[0])>.5*max(w,f[2]) or abs(y-f[1])>.9*max(w,f[2]) for f in out): out.append((float(x),float(y),float(w),float(s[i])))
    return out
def sal(im):
    a=np.asarray(im.resize((320,320),Image.BILINEAR),np.float32); a/=a.max()+1e-6; a=(a-[.485,.456,.406])/[.229,.224,.225]; m=S.run(None,{S.get_inputs()[0].name:a.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; m-=m.min(); return m/(m.max()+1e-6)
def look(p):
    im=Image.open(p).convert('RGB'); f=faces(im); big=f and max(q[2] for q in f)>.05; m=np.ones((320,320)) if big else sal(im); c=m.sum(0); c=c/(c.sum()+1e-6); x=(np.arange(320)+.5)/320; d=.55*c
    if f:
        g=np.zeros(320)
        for fx,fy,fw,s in f: g+=min(fw,.22)**1.3*np.exp(-.5*((x-fx)/max(.012,fw*.3))**2)/max(.012,fw*.3)
        d=.35*c+.65*g/(g.sum()+1e-9)
    n=int(W*320); cs=np.concatenate([[0],np.cumsum(d)]); w=cs[n:]-cs[:-n]; cen=(np.arange(len(w))+n/2)/320; mid=1-.12*np.abs(cen-.5)
    # soft window: what is near its middle counts more
    k=np.hanning(n+2)[1:-1]**.5; v=np.convolve(d,k[::-1],'valid')*mid; i=int(v.argmax()); x1=cen[i]; far=np.abs(cen-x1)>.2; x2=-1
    if far.any():
        j=int(np.where(far,v,-1).argmax())
        if v[j]>.5*v[i]: x2=float(cen[j])
    b=max(f,key=lambda q:q[2]) if f else (0,0,0,0)
    return [round(float(x1),3),round(x2,3),round(float(w[i]/d.sum()),3),round(b[2],3),round(b[0],3),round(b[1],3),len(f)]
if __name__=='__main__':
    part,of=int(sys.argv[1]),int(sys.argv[2]); U=[n for n,_ in json.load(open('/home/claude/ds/names.json'))]; os.makedirs('foc',exist_ok=True)
    for u in U[part::of]:
        if os.path.exists(f'foc/{u}.json'): continue
        L=sorted(os.listdir(H+u),key=lambda x:int(x.split('.')[0])); json.dump([look(H+u+'/'+n) for n in L],open(f'foc/{u}.tmp','w')); os.rename(f'foc/{u}.tmp',f'foc/{u}.json')
