import wave,json
from pathlib import Path
out=wave.open('voice.wav','wb')
out.setparams((1,2,24000,0,'NONE',''))
times=[]
for i in range(4):
 w=wave.open(f'runs/cedar{i}.wav');times.append(out.tell()/24000);out.writeframes(w.readframes(w.getnframes())+bytes(14400))
times.append(out.tell()/24000);out.close()
print(times)
Path('times.json').write_text(json.dumps(times))
