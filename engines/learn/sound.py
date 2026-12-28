from pathlib import Path
import wave,subprocess,json,hashlib,math
from piper_tts import PiperVoice,SynthesisConfig
root=Path(__file__).resolve().parent
FPS=24
voice=None
def narrate(p,folder):
 global voice
 if voice is None:voice=PiperVoice.load(root/'tools/voice.onnx')
 cache=root/'audio';cache.mkdir(exist_ok=True)
 with wave.open(str(folder/'voice.wav'),'wb') as out:
  rate=voice.config.sample_rate;out.setparams((1,2,rate,0,'NONE',''))
  f=0
  for sh in p['shots']:
   speed=1.17 if p['age']<=5 else 1.07
   key=hashlib.sha256((sh['voice']+str(speed)).encode()).hexdigest()
   file=cache/(key+'.wav')
   if not file.exists():
    with wave.open(str(file),'wb') as w:voice.synthesize_wav(sh['voice'],w,SynthesisConfig(length_scale=speed,noise_scale=.42))
   with wave.open(str(file)) as w:data=w.readframes(w.getnframes())
   n=math.ceil((len(data)/2/rate+.65+sh['wait'])*FPS)
   sh.update(start=f,frames=n);f+=n
   out.writeframes(data);out.writeframes(bytes(2*(round(f*rate/FPS)-out.getnframes())))
 exe=next((root/'tools').glob('Rhubarb*/rhubarb'))
 subprocess.run([exe,'-q','-r','phonetic','-f','json','-o',folder/'mouth.json',folder/'voice.wav'],check=True,stderr=subprocess.DEVNULL)
 (folder/'lesson.json').write_text(json.dumps(p,indent=2,ensure_ascii=False))
