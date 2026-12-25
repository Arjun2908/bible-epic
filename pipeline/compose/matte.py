import json,os,cv2,numpy as np,onnxruntime as ort,functools
D='/tmp/claude-0/npm/package/dist/'
@functools.lru_cache(None)
def S():
    r=json.load(open(D+'resources.json'))['/models/medium']; b=bytearray(r['size'])
    for c in r['chunks']:
        o=c.get('offsets'); d=open(D+(c.get('hash') or c['name']),'rb').read(); b[o[0]:o[0]+len(d)]=d
    return ort.InferenceSession(bytes(b))
def matte(im):   # BGR uint8 -> alpha float HxW
    s=S(); x=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32); x=((x-128)/256).transpose(2,0,1)[None]
    y=s.run(None,{s.get_inputs()[0].name:x})[0].squeeze()
    y=(y-y.min())/(y.max()-y.min()+1e-6)
    return cv2.resize(y.astype(np.float32),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
