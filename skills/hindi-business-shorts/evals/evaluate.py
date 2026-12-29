"""Offline regression checks. Editorial and listener judgments are separate."""
import json,hashlib,subprocess,sys,re
from pathlib import Path
from fractions import Fraction
G=Path(__file__).with_name('gold')
def read(f):return json.loads((G/f).read_text())
def verify():
 for name,digest in read('manifest.json').items():
  if hashlib.sha256((G/name).read_bytes()).hexdigest()!=digest:raise ValueError('Changed benchmark '+name)
 for track,n in [('topic',12),('writing',12),('production',6)]:
  rows=read(track+'.json')
  assert len(set(x['id'] for x in rows))==n and all(x['ref'] in read('anchors.json') for x in rows)
def check(track,c):
 issues=[]
 def require(ok,msg):
  if not ok:issues.append(msg)
 if track=='topic':
  for key in ['hook','prop','decision','mechanism']:
   require(bool(c.get(key,'').strip()),key)
  require('?' in c.get('hook',''),'question')
  require(c.get('mechanism') not in c.get('recent',[]),'repeat')
  require(not re.search('गारंटी|पक्का मुनाफ़ा|guaranteed',c.get('hook','')),'promise')
 elif track=='writing':
  for key in ('opening','clue','test','limit','action'):
   require(bool(c.get(key,'').strip()),key)
  facts=c.get('balance',[])
  for total,parts in facts:require(total==sum(parts),'unbalanced')
  require('?' in c.get('action',''),'closing question')
  require(c.get('unit')==c.get('comparison_unit') and bool(c.get('unit')),'basis')
 elif track=='production':
  case=c['id']
  script=(' '.join(b['say'] for b in read('lunch-full.json')['beats']) if case=='full' else next(x['input']['script'] for x in read('production.json') if x['id']==case))
  norm=lambda s:re.sub('[।?!,.।“” ]','',s.replace('\n',' '))
  require(norm(c.get('transcript',''))==norm(script),'spoken text differs or missing')
  for k in ('prices','pronunciation','continuity','visual_clue','safe_area','sync','listener'):
   require(c.get(k) is True,k)
  if c.get('movie'):
   m=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',c['movie']]))
   v=next(x for x in m['streams'] if x['codec_type']=='video')
   a=next(x for x in m['streams'] if x['codec_type']=='audio')
   require(v['width']>=1080 and v['width']*16==v['height']*9,'portrait')
   require(float(Fraction(v['avg_frame_rate']))>=24,'fps')
   require(abs(float(v['duration'])-float(a['duration']))<.15,'track lengths')
   if case=='full':require(60<=float(v['duration'])<=120,'duration')
  else:issues.append('no movie')
 else:raise ValueError(track)
 return issues
if __name__=='__main__':
 verify()
 if len(sys.argv)==1:
  for track in ['topic','writing','production']:
   rows=read(track+'.json')
   print(track,len(rows),'including',sum(x['split']=='reserved' for x in rows),'reserved')
  print('Hashes verified. One complete pilot in addition to excerpts.')
 elif sys.argv[1]=='prompt':
  for x in read(sys.argv[2]+'.json'):
   if x['split']==sys.argv[3]:print(json.dumps({k:x[k] for k in ('id','input')},ensure_ascii=False))
 else:
  results={x['name']:check(x['track'],x['candidate']) for x in json.loads(Path(sys.argv[1]).read_text())}
  print(json.dumps(results,ensure_ascii=False,indent=2))
  if any(results.values()):sys.exit(1)
