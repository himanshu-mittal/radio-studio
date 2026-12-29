"""Prepare anonymized pairs for an independent multimodal judge. No external calls."""
from pathlib import Path
import argparse,secrets,json,subprocess as sp,hashlib
p=argparse.ArgumentParser()
p.add_argument('out',type=Path)
p.add_argument('left',type=Path)
p.add_argument('right',type=Path)
p.add_argument('--events',type=float,nargs='+',required=True)
a=p.parse_args()
paths=[a.left,a.right]
if secrets.randbelow(2):paths.reverse()
def duration(f):return float(sp.check_output(['ffprobe','-v','error','-of','csv=p=0','-show_entries','format=duration',str(f)]))
d=min(map(duration,paths))
if min(a.events)<0 or max(a.events)>=d:raise SystemExit('Events must fall inside both films')
a.out.mkdir(parents=True,exist_ok=False)
for i,f in enumerate(paths):
 root=a.out/'review'/'AB'[i];root.mkdir(parents=True)
 def run(*args):sp.run(['ffmpeg','-loglevel','error',*map(str,args)],check=True)
 run('-i',f,'-map_metadata','-1','-c','copy',root/'film.mp4')
 run('-i',f,'-an','-map_metadata','-1','-c:v','copy',root/'silent.mp4')
 for n,t in enumerate(a.events):
  run('-ss',t,'-i',f,'-frames:v',1,'-q:v',2,root/f'{n}-{t}.jpg')
  run('-ss',max(0,t-1),'-i',f,'-vf','fps=5,scale=198:-2,tile=5x2','-frames:v',1,root/f'{n}-motion.jpg')
(a.out/'private-key.json').write_text(json.dumps({lab:[str(f),hashlib.sha256(f.read_bytes()).hexdigest()]for lab,f in zip('AB',paths)},indent=2))
