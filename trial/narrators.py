"""Calmer narrators, designed in words. usage: narrators.py OUT"""
import sys,os,subprocess,time,numpy as np,soundfile as sf,torch
from qwen_tts import Qwen3TTSModel
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
T=['After this, Job lived a hundred and forty years, and saw his children and their children to the fourth generation. And so Job died, old and full of years.','So Moses the servant of the Lord died there in the land of Moab, as the Lord had said.','It was now about the sixth hour, and darkness came over all the land until the ninth hour.']
V={'q1-reader':'An older British man reading aloud from an old book, late in the evening. Low, warm, unhurried and even. Quiet, plain and sober, with falling sentence endings. Never excited, never like an advertisement.',
'q2-documentary':'A middle-aged British documentary narrator with a grave, deep, gentle voice. Restrained and serious, close to the microphone, slow, with long calm phrases. No enthusiasm, no smile.',
'q3-storyteller':'A calm, thoughtful man of about fifty with a soft, slightly husky baritone, neutral English, telling a true and weighty story to one person. Still and intimate. Never cheerful.'}
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.float32)
for n,h in V.items():
    t=time.time(); torch.manual_seed(5); w,sr=m.generate_voice_design(text=T,language=['English']*3,instruct=[h]*3); g=np.zeros(int(sr*.5)); x=np.concatenate([q for p in w for q in (np.asarray(p,float),g)]); sf.write('t.wav',x*.8/abs(x).max(),sr); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','t.wav','-b:a','112k',f'{OUT}/{n}.mp3'],check=True); print(n,len(x)/sr,'s in',time.time()-t,flush=True)
