"""A free trial: scenes of Esther 4-7, already described, painted by an open model on a free machine. usage: paint.py MODEL OUT"""
import json,re,subprocess,sys,time,os
from send import send
M,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True); D='models/'
def load(u): return json.load(open(f'episodes/{u}/episode.json'))
F,G=load('s07e03f'),load('s07e03g')
def text(e,p):
    for _ in range(4): p=re.sub(r'\{(\w+)\}',lambda m:e['blocks'].get(m[1]) or (e['characters'][m[1]]['desc'] if m[1] in e['characters'] else m[0]),p)
    return re.sub(r'\s+',' ',p)
def still(e,i): return next(s for s in e['stills'] if s['id']==i)
LLM=['--llm',D+'qwen.gguf']
ARGS={'klein':['--diffusion-model',D+'klein.gguf','--vae',D+'vae2.safetensors',*LLM,'--steps','4','--cfg-scale','1.0'],'zimage':['--diffusion-model',D+'zimage.gguf','--vae',D+'ae.safetensors',*LLM,'--steps','8','--cfg-scale','1.0']}[M]
def run(name,prompt,refs=(),w=1344,h=768,seed=7):
    t=time.time(); a=['./sd-cli',*ARGS,'--diffusion-fa','-W',str(w),'-H',str(h),'--seed',str(seed),'-p',prompt,'-o',f'{OUT}/{M}-{name}.png','-t','4']
    if M=='klein':
        for r in refs: a+=['-r',r]
    p=subprocess.run(a,capture_output=True,text=True); ok=os.path.exists(f'{OUT}/{M}-{name}.png'); print(name,'ok' if ok else 'FAILED',round(time.time()-t),'s',flush=True)
    if not ok: print((p.stdout+p.stderr)[-1500:])
    send(OUT,'paint-'+M)
    return f'{OUT}/{M}-{name}.png'
style=G['style']; ref={}
for k in ('ESTHER','XERXES'):
    s=next((s for s in F['stills'] if s['id'].startswith('REF-'+k)),None) or {'prompt':'Character portrait of {%s}. One person only. {SHEETBG}.'%('ESTHER_Q' if k=='ESTHER' else 'XERXES')}
    e=F; 
    try: ref[k]=run('1-portrait-'+k.lower(),text(e,s['prompt'])+' '+style)
    except Exception as z: print(k,z)
for i,name,refs in (('B02a','2-the-scepter',('XERXES','ESTHER')),('B04a','3-esther-answers',('ESTHER',)),('A01b','4-mordecai',()),('B01a','5-the-inner-court',('ESTHER',)),('B14c','6-the-post',())):
    p=text(G,still(G,i)['prompt']); refs=[ref[r] for r in refs if r in ref]
    if refs and M=='klein': p+=' The attached pictures show the same people: keep their faces, hair and clothes exactly.'
    run(name,p+' '+style,refs)
