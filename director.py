"""One auditable route for the CLI, MCP tools and agent skill."""
from pathlib import Path
import re,os,sys,shutil,subprocess,json,tempfile,threading,argparse,importlib.util
ROOT=Path(__file__).resolve().parent
REF=ROOT/'skills/video-director/references'
sys.path.insert(0,str(ROOT/'engines/learn'))
os.environ.setdefault('SCULTA',shutil.which('sculta') or str(ROOT.parent/'sculta/sculta'))
os.environ.setdefault('BLENDER_MCP',shutil.which('mcp-for-blender') or str(ROOT.parent/'flight/.venv/bin/mcp-for-blender'))
from plugin import mcp,create_video,preview_lesson
CUES={
 'history':r'combat|warfare|war|wars|battle|warriors?|marathas?|fort|siege|armies|historical|history|soldiers?|duel|conflict',
 'nature':r'jungle|rivers?|rainforest|forest|water|creek|waterfall|nature|ocean|wildlife|underwater|lake|stream',
 'city':r'society|societies|apartments?|buildings?|architecture|drone|flyover|neighbou?rhood|urban|city|cities|gurugram|town|village',
 'characters':r'character|cartoon|dialogue|conversation|story|stories|family|dance|walking|hero',
 'education':r'explain|study|children|child|kids?|knowledge|teach|learn|school|age|lesson|ib|pyp|students?|educational|year.old',
 'graphics':r'infographic|diagram|graphics|typography|title|chart|presentation|timeline|2d|hyperframes'}
TOPICS={'addition':r'add|adding|addition|plus','multiplication':r'multiply|multiplication|times tables?|equal groups','india':r'india map|map of india|indian map','transport':r'transport|transportation|vehicles','wars':r'wars?|world war ii|war and peace'}
TOOLS={'history':['Sculta','Blender / Rigify','ModernGL'],'nature':['Three.js','ModernGL','CC0 scans'],'city':['Blender MCP','Blender','ModernGL'],'characters':['Blender','Rigify','Rhubarb'],'education':['Piper','Rhubarb','Pillow','Sculta','Blender'],'graphics':['Hyperframes','GSAP']}
def contains(q,pattern):return bool(re.search(r'\b(?:'+pattern+r')\b',q))
from writer import draft,review,age_for,WATER
def _route(brief:str,age:int|None=None,category:str='auto',dimension:str='auto',look:str='auto',engine:str='auto')->dict:
 """Route a plain-language brief. Categories history, nature, city, characters, education, graphics. Dimensions 2d/3d. Looks realistic/stylized. Explicit fields override inference."""
 q=brief.lower().strip()
 if not q:raise ValueError('Give a video brief')
 if category not in ['auto',*CUES] or dimension not in ['auto','2d','3d'] or look not in ['auto','stylized','realistic']:raise ValueError('Unknown category, dimension or look')
 if age is None:
  match=re.search(r'(?:ages?\s*|for a?\s*)(\d{1,2})\b|\b(\d{1,2})[ -]years?[ -]old',q)
  if match:age=int(match[1] or match[2])
 if age is not None and not 1<=age<=110:raise ValueError('Age out of range')
 hits=[name for name,rx in CUES.items() if contains(q,rx)]
 topic=next((k for k,r in TOPICS.items() if contains(q,r)),None)
 teaching='education' in hits or category=='education' or age is not None or topic in ['addition','multiplication','india']
 if category=='auto':
  category=next((h for h in hits if h not in ('graphics','education')), 'education' if teaching else 'graphics')
  if topic=='wars' and teaching and not contains(q,'fort|battle|warriors?|siege|cinematic'):category='education'
  if category=='characters' and topic and teaching and not contains(q,'character|dialogue'):category='education'
 explicit3=contains(q,'3d|three dimensional|three.js');explicit2=contains(q,'2d|flat animation|motion graphics')
 if contains(q,'no 3d|not 3d|without 3d'):explicit2=True;explicit3=False
 if contains(q,'no 2d|not 2d|without 2d'):explicit2=False;explicit3=True
 if dimension=='auto':
  dimension='2d' if explicit2 else '3d' if explicit3 or category not in ('education','graphics') or contains(q,'photorealistic|realistic') and not contains(q,'not realistic|non.realistic') else '2d'
 if look=='auto':
  if contains(q,'stylized|stylised|cartoon|not realistic|non.realistic|no realism|not photorealistic|low.poly'):look='stylized'
  elif contains(q,'realistic|photoreal|photorealistic|lifelike|realism'):look='realistic'
  else:look='realistic' if category=='nature' and dimension=='3d' else 'stylized'
 requested=engine.lower()
 if requested=='auto':
  requested=next((e for e in ['ashen','three.js','sculta','blender','hyperframes'] if contains(q,e) and not contains(q,'no '+e+'|without '+e+'|not '+e)),'auto')
 if requested not in ['auto','ashen','three.js','sculta','blender','hyperframes','moderngl']:raise ValueError('Unsupported engine')
 tools=TOOLS[category].copy()
 if dimension=='2d' and category!='education':tools=['Hyperframes','GSAP']
 if dimension=='3d' and category in ['education','graphics']:tools=['Blender','Three.js','Sculta']
 if look=='realistic' and dimension=='3d' and category!='nature':tools+=['Blender Cycles','PBR materials']
 if requested!='auto':tools=[requested]+[x for x in tools if x.lower()!=requested]
 if teaching:tools+=['PYP source review','Piper','Rhubarb']
 tools+=['FFmpeg','ffprobe']
 checks=['Review representative frames and motion','Decode final video and verify audio and duration']
 if teaching:checks+=['Check learning objective, reading level, sources and a question with thinking time']
 if category=='history':checks+=['Distinguish fictional action from verified history','Check contact poses and keep violence age appropriate']
 if category=='city':checks+=['Verify map pins, orientation and plans. Label reconstructed geometry']
 if requested=='ashen':checks+=['External Windows render required here. Import a verified clip only.']
 if teaching and age is not None and age<8 and category=='history':checks+=['Prefer cooperation and safety. Exclude weapon contact for young children.']
 recipe=None
 if dimension=='3d' and category=='nature' and look=='realistic' and requested in ['auto','three.js','moderngl']:recipe='stream'
 if dimension=='3d' and category=='history' and look=='stylized' and requested in ['auto','sculta','moderngl']:recipe='fort'
 if dimension=='3d' and category=='city' and look=='stylized' and requested in ['auto','moderngl']:recipe='flyover'
 if teaching and category=='education' and topic and dimension=='2d' and look=='stylized' and requested=='auto' and age and 4<=age<=12:recipe='lesson'
 if teaching and recipe!='lesson':recipe=None
 if recipe=='stream' and not contains(q,'forest|jungle|creek|stream|river|rainforest'):recipe=None
 if recipe=='fort' and not contains(q,'maratha|fort|warriors?'):recipe=None
 if recipe=='flyover' and not contains(q,'gurugram|gurgaon|urbana|worldmark|victory valley'):recipe=None
 if contains(q,'without blender|no blender|without sculta|no sculta|without three.js|no three.js'):
  tools=[tool for tool in tools if not any(contains(q,'without '+e+'|no '+e) and e in tool.lower() for e in ['sculta','blender','three.js'])]
  recipe=None
 return dict(brief=brief,category=category,related=[x for x in hits if x!=category],dimension=dimension,look=look,engine=requested,age=age,teaching=teaching,topic=topic,tools=list(dict.fromkeys(tools)),recipe=recipe,checks=checks,read=[str(REF/'tools.md'),str(REF/'direction.md')]+([str(REF/'learning.md')] if teaching else []),next_step='Use the recipe only if its actual subject matches. Otherwise build fresh shots following the skill.' if recipe else 'Author custom shots following the skill. Preserve the requested style.')
@mcp.tool()
def write_story(brief:str,age:int|None=None)->dict:
 """Start with the audience, objective and sourced narrative. For new material the calling writer authors story.json before direct_story."""
 age=age_for(brief,age)
 story=draft(brief,age,TOPICS,preview_lesson)
 if story:return dict(stage='written',story=review(story,age),age=age,brief=brief)
 return dict(stage='writing',brief=brief,age=age,next_step='Write the story for this audience first. Check primary sources for claims. Give each beat a purpose, words or action, and time for a response. Review the ending against the objective. Submit the finished story to direct_story.',fields=['title','age','audience','objective','sources [{id,url,use}]','beats [{id,intent,say or action,pause,refs}]'])

@mcp.tool()
def shorts_standard()->dict:
 """Read the Hindi Shorts release rubric and blank evidence record. Does not evaluate or publish media."""
 folder=ROOT/'skills/hindi-business-shorts'
 return dict(standard=(folder/'references/release-standard.md').read_text(),review=json.loads((folder/'evals/review-template.json').read_text()))

@mcp.tool()
def direct_story(brief:str,story:dict,age:int|None=None,category:str='auto',dimension:str='auto',look:str='auto',engine:str='auto')->dict:
 """Check the written story and references, then choose a visual treatment. Source accuracy still requires editorial review."""
 age=age_for(brief,age) or story.get('age')
 teaching=bool(age or category=='education' or contains(brief.lower(),CUES['education']) or story.get('inquiry'))
 review(story,age,teaching)
 content=' '.join(b['intent']+' '+b.get('say',b.get('action','')) for b in story['beats'])
 if category=='auto' and not any(contains(brief.lower(),x) for x in TOPICS.values()) and not any(contains(brief.lower(),CUES[k]) for k in ['city','history','nature','characters']):
  category=next((k for k in ['nature','city','history','characters'] if contains(content.lower(),CUES[k])),'auto')
 p=_route(brief,age,category,dimension,look,engine)
 p.update(stage='directing',story=story,shots=[],recipe=None)
 if re.search(r'(?i)\b(shorts?|reel|reels)\b|रील',brief) and re.search(r'(?i)hindi|हिंदी|हिन्दी|[ऀ-ॿ]',brief+content):
  p['shorts_review']=shorts_standard()
 water=story==json.loads((WATER/'story.json').read_text())
 directions={};timing={}
 if water and p['category']=='nature' and p['dimension']=='3d' and p['look']=='realistic' and p['engine'] in ('auto','three.js','moderngl') and not re.search(r'\b(no|without|not) (three.js|moderngl)',brief.lower()):
  directions=dict(json.loads((WATER/'shots.json').read_text()))
  timing={b['id']:[b['first'],b['last']] for b in json.loads((WATER/'time.json').read_text())}
  p.update(recipe='water-cycle',topic='water cycle',next_step='Check for custom requests before rebuilding The Missing Drop.',tools=['Three.js','ModernGL','Piper','Sound','FFmpeg','ffprobe'])
 elif p['category']=='education' and p['topic'] and p['dimension']=='2d' and p['look']=='stylized' and p['engine']=='auto' and story==draft(brief,age,TOPICS,preview_lesson):
  p['recipe']='lesson'
 for b in story['beats']:
  action=b.get('action') or b['intent']
  task=directions.get(b['id'],action+(' Hold the evidence still while the viewer answers.' if b.get('pause') else ''))
  p['shots'].append(dict(id=b['id'],task=task,pause=b.get('pause',0),frames=timing.get(b['id'])))
 if not p['recipe']:p['next_step']='Author original shots for this story and test the result.'
 return p

@mcp.tool()
def plan_video(brief:str,age:int|None=None,category:str='auto',dimension:str='auto',look:str='auto',engine:str='auto')->dict:
 """Write before directing. New subjects return a writing brief until the author supplies a complete story to direct_story."""
 w=write_story(brief,age)
 if w['stage']=='writing':return w
 return direct_story(brief,w['story'],age,category,dimension,look,engine)

@mcp.tool()
def studio_status()->dict:
 """Report executable presence separately from connection status."""
 return {'executables':{k:shutil.which(k) for k in ['blender','ffmpeg','ffprobe','node','chromium']},'Sculta':Path(os.environ['SCULTA']).is_file(),'Blender MCP binary':Path(os.environ['BLENDER_MCP']).is_file(),'Hyperframes':(ROOT/'node_modules/.bin/hyperframes').exists(),'Piper voice':(ROOT/'engines/learn/tools/voice.onnx').exists(),'Ashen':'External Windows workflow','note':'A binary is not a live MCP connection. Call blender_scene_info to verify.'}
def run(args,folder):
 env=dict(os.environ,XDG_CACHE_HOME=str(ROOT/'.cache'))
 with open(folder/'production.log','a') as f:subprocess.run(args,cwd=folder,env=env,check=True,stdout=f,stderr=subprocess.STDOUT)
def verify(path):
 r=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,duration,avg_frame_rate','-of','json',path]))['streams']
 if not any(x['codec_type']=='video' and float(x.get('duration',0))>0 for x in r):raise ValueError('Missing video')
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',path,'-f','null','-'],check=True)
 return r
@mcp.tool()
def render_recipe(recipe:str,age:int|None=None,topic:str='addition',level:int|None=None)->dict:
 """Render one named baseline from source. fort = fictional 12s Maratha skirmish, stream = 10s forest, flyover = Gurugram, lesson = a supported topic. water-cycle = The Missing Drop, age 5. Long jobs can take minutes. Do not substitute these for different briefs."""
 if recipe=='water-cycle':
  if age!=5:raise ValueError('This story is for age five')
  write_story('Water cycle for children',5)
  (ROOT/'projects').mkdir(exist_ok=True)
  folder=Path(tempfile.mkdtemp(prefix='water-',dir=ROOT/'projects'))
  shutil.copytree(WATER,folder,dirs_exist_ok=True)
  stream=Path(render_recipe('stream')['video']).parent/'frames'
  (folder/'frames').symlink_to(stream,target_is_directory=True)
  for cmd in [['node','scene.mjs'],[sys.executable,'cloud.py'],[sys.executable,'film.py'],['bash','mix.sh']]:run(cmd,folder)
  path=folder/'water.mp4'
  return dict(video=str(path),captions=str(folder/'water.vtt'),streams=verify(path))
 if recipe=='lesson':
  if age is None:raise ValueError('Lesson needs age')
  r=create_video(topic,age,level);r['streams']=verify(r['video']);return r
 if recipe not in ('fort','stream','flyover'):raise ValueError('Unknown recipe')
 if age is not None:raise ValueError('Use an age-specific adaptation, not an unmodified baseline.')
 (ROOT/'projects').mkdir(exist_ok=True)
 folder=Path(tempfile.mkdtemp(prefix=recipe+'-',dir=ROOT/'projects'))
 src=ROOT/({'fort':'fort','stream':'engines/forest','flyover':'engines/city'}[recipe])
 shutil.copytree(src,folder,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.mp4','*.log','*.dat','__pycache__','.cache','.home','mesa*','frames','*.jpg.tmp'))
 if recipe=='fort':
  exe=os.environ['SCULTA']
  if Path(exe).exists():run([exe,'eval','--scene','--smooth','60','-o','rim.obj','shield.sculta'],folder)
  run([sys.executable,'render.py'],folder)
  run(['bash','edit.sh'],folder);path=folder/'final.mp4'
 elif recipe=='stream':
  (folder/'frames').mkdir(exist_ok=True)
  run(['node','path.mjs'],folder);run([sys.executable,'film.py'],folder);run(['bash','encode.sh'],folder);path=folder/'Understory.mp4'
 else:
  run([sys.executable,'render.py'],folder);path=folder/'Gurugram.mp4'
 return {'video':str(path),'streams':verify(path)}
@mcp.tool()
def edit_video(title:str,shots:list[dict],theme:str='midnight')->dict:
 """Render a custom Hyperframes timeline. Each shot needs seconds and text or an absolute local clip path. Optional sound=false mutes that clip. Use midnight or paper."""
 from assembly import compose
 path=compose(title,shots,theme)
 return {'video':str(path),'streams':verify(path)}
if __name__=='__main__':
 if len(sys.argv)==1:mcp.run()
 else:
  a=argparse.ArgumentParser();a.add_argument('action',choices=['plan','render','status']);a.add_argument('subject',nargs='?',default='')
  for name in ['category','dimension','look','engine']:a.add_argument('--'+name,default='auto')
  a.add_argument('--age',type=int);a.add_argument('--topic',default='addition');a.add_argument('--level',type=int)
  x=a.parse_args()
  if x.action=='render' and any(k!='auto' for k in [x.dimension,x.look,x.engine,x.category]):a.error('render executes a fixed recipe. Apply overrides to plan and author matching shots first.')
  print(json.dumps(studio_status() if x.action=='status' else plan_video(x.subject,x.age,x.category,x.dimension,x.look,x.engine) if x.action=='plan' else render_recipe(x.subject,x.age,x.topic,x.level),indent=2))
