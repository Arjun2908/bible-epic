"""Can the finished pictures of Jesus get longer hair for nothing? An open model changes the hair in frames of a finished film. usage: hair.py OUT"""
import subprocess,sys,time,os
from send import send
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True); D='models/'
WHO='Change only the hair of Jesus: it is now dark brown, wavy and long, parted in the middle and falling to his shoulders, and his beard is full and a little longer. Keep his face, eyes, expression, skin, clothes and pose exactly the same. Keep every other person, the background, the light, the colours and the oil-painting brushwork exactly the same.'
for n,t,who in (('0-sheet',None,'the man'),('1-close',62.5,'the man'),('2-two-men',26,'the man on the right in the cream mantle'),('3-wide',131.5,'the man standing on the right with one hand lifted'),('4-behind',229.5,'the man walking on the left')):
    a=f'{OUT}/{n}-before.png'
    if t is None: subprocess.run(['ffmpeg','-y','-loglevel','error','-i','refs/REF-JESUS.jpg','-vf','scale=1344:768','-frames:v','1',a],check=True)
    else: subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i','film.mp4','-frames:v','1','-vf','scale=1344:768',a],check=True)
    s=time.time(); b=f'{OUT}/{n}-after.png'; p=subprocess.run(['./sd-cli','--diffusion-model',D+'klein.gguf','--vae',D+'vae2.safetensors','--llm',D+'qwen.gguf','--steps','4','--cfg-scale','1.0','--diffusion-fa','-W','1344','-H','768','--seed','7','-t','4','-r',a,'-p',f'In this oil painting {who} is Jesus. '+WHO,'-o',b],capture_output=True,text=True)
    print(n,os.path.exists(b),round(time.time()-s),'s',flush=True)
    if not os.path.exists(b): print((p.stdout+p.stderr)[-1500:])
    send(OUT,'hair')
