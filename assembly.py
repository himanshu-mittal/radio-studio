"""One deterministic Hyperframes timeline for original clips and editorial cards."""
import html,subprocess,json,shutil,os,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def compose(title,shots,theme='midnight'):
 if theme not in ['midnight','paper']:raise ValueError('Use midnight or paper')
 if not 1<=len(shots)<=60:raise ValueError('Supply 1–60 shots')
 (ROOT/'projects').mkdir(exist_ok=True)
 project=Path(tempfile.mkdtemp(prefix='edit-',dir=ROOT/'projects'));work=project/'edit';work.mkdir()
 shutil.copy(ROOT/'node_modules/gsap/dist/gsap.min.js',work)
 fg,bg,accent=('#fff1d9','#0c1926','#ffb85b') if theme=='midnight' else ('#132c44','#fff9e9','#017164')
 (work/'DESIGN.md').write_text(f'# {title}\nUse {fg} type on {bg}, accent {accent}. DejaVu Sans. Gentle upward reveal. Maintain uncluttered margins.')
 tags=[];anims=[];t=0
 for i,shot in enumerate(shots):
  duration=float(shot['seconds']);label=str(shot.get('text',''))
  if not 1<=duration<=120 or len(label)>110:raise ValueError('Use 1–120 s and up to 110 characters per shot')
  clip=shot.get('clip')
  if clip:
   path=Path(clip).resolve(strict=True)
   if path.suffix.lower() not in ('.mp4','.webm','.mov') or not path.is_file():raise ValueError('Use a local video file')
   meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_type','-of','json',path]))
   if duration>float(meta['format']['duration'])+.02:raise ValueError('Shot exceeds clip duration')
   name=f'v{i}'+path.suffix;shutil.copy(path,work/name)
   tags.append(f'<video id="v{i}" src="{name}" muted playsinline data-track-index="0" data-start="{t}" data-duration="{duration}"></video>')
   if shot.get('sound',True) and any(s['codec_type']=='audio' for s in meta['streams']):
    subprocess.run(['ffmpeg','-v','error','-i',path,'-t',str(duration),'-ar','48000',work/f'a{i}.wav'],check=True)
    tags.append(f'<audio id="a{i}" src="a{i}.wav" data-track-index="1" data-start="{t}" data-duration="{duration}"></audio>')
  if label:
   mode='lower' if clip else 'card'
   tags.append(f'<div id="s{i}" class="clip {mode}" data-start="{t}" data-duration="{duration}" data-track-index="2">{html.escape(label)}</div>')
   anims.append(f'tl.from("#s{i}",{{opacity:0,y:18,duration:.32,ease:"power2.out"}},{t}).to("#s{i}",{{opacity:0,duration:.23}},{t+duration-.24});')
  elif not clip:raise ValueError('Empty shot')
  t=round(t+duration,5)
 page=f"""<!doctype html><html><head><meta charset="utf-8"><script src="gsap.min.js"></script><style>
 body{{margin:0}}#film{{position:relative;width:1280px;height:720px;overflow:hidden;color:{fg};background:{bg};font:700 50px/1.22 'DejaVu Sans'}}
 video{{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}}
 .clip{{position:absolute;z-index:2;overflow-wrap:anywhere}}.card{{inset:80px;display:flex;align-items:center;justify-content:center;text-align:center}}
 .lower{{bottom:52px;left:60px;max-width:1060px;font-size:34px;border-left:5px solid {accent};background:{bg}eb;padding:14px 26px}}
 </style></head><body><div id="film" data-composition-id="cut" data-width="1280" data-height="720" data-fps="24" data-start="0" data-duration="{t}">{''.join(tags)}</div>
 <script>const tl=gsap.timeline({{paused:true}});{''.join(anims)}window.__timelines={{cut:tl}}</script></body></html>"""
 (work/'index.html').write_text(page);(project/'shots.json').write_text(json.dumps(shots,indent=2))
 env=dict(os.environ,HOME=str(project),XDG_CACHE_HOME=str(project/'cache'),HYPERFRAMES_BROWSER_PATH=shutil.which('chromium') or os.environ.get('HYPERFRAMES_BROWSER_PATH',''))
 hf=ROOT/'node_modules/.bin/hyperframes'
 with open(project/'render.log','w') as log:
  for cmd in [[hf,'lint',work],[hf,'render',work,'--fps','24','--workers','1','--no-browser-gpu','-o',project/'cut.mp4']]:
   subprocess.run(cmd,cwd=project,env=env,check=True,stdout=log,stderr=subprocess.STDOUT)
 return project/'cut.mp4'
