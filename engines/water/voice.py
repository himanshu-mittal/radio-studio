import json,wave,sys,math,numpy as np
from pathlib import Path
from piper_tts import PiperVoice,SynthesisConfig
data=json.load(open('story.json'))
voice=PiperVoice.load('../../engines/learn/tools/voice.onnx')
sr=voice.config.sample_rate
def read(text):
 return np.concatenate([np.frombuffer(c.audio_int16_bytes,dtype='<i2') for c in voice.synthesize(text,SynthesisConfig(length_scale=1.43,noise_scale=.38,noise_w_scale=.5))])
def stamp(t):
 n=round(t*1000);return f'{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02}.{n%1000:03}'
import re
timeline=[];audio=[];cues=[];frame=0
for b in data['beats']:
 start=frame;segments=re.split(r'(?<=[.?!]) +',b['say']);ids=[]
 for n,s in enumerate(segments):
  f=Path('slow'+b['id']+str(n)+'.npy')
  if not f.exists():np.save(f,read(s.replace('vapour','vapor').replace('smaller...','smaller,')))
  a=np.load(f);lead=.44 if n==0 else .16
  dur=len(a)/sr;at=frame/24+lead
  end=at+dur;ids.append([round(at,2),round(end,2),s])
  cues.append(f'{stamp(at)} --> {stamp(end)}\n{s}\n')
  audio.append((int(sr*at),a));frame=math.ceil((end+.16)*24)
 frame+=round(b['pause']*24)
 timeline.append(dict(id=b['id'],first=start,last=frame-1,lines=ids));print(b['id'],round(start/24,2),round(frame/24,2),flush=True)
a=np.zeros(round(frame*sr/24),dtype='<i2')
for idx,b in audio:a[idx:idx+len(b)]=b
with wave.open('voice.wav','wb') as w:w.setparams((1,2,sr,0,'NONE',''));w.writeframes(a.tobytes())
Path('time.json').write_text(json.dumps(timeline,indent=2));Path('captions.vtt').write_text('WEBVTT\n\n'+'\n'.join(cues))
