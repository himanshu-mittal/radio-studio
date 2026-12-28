"""Radio Studio Lessons, a local MCP lesson generator."""
from pathlib import Path
import json,sys,subprocess,os,shutil,tempfile,threading
from mcp.server.fastmcp import FastMCP
from curriculum import plan,topics
root=Path(__file__).resolve().parent
lock=threading.Lock()
mcp=FastMCP('Radio Studio')
@mcp.tool()
def preview_lesson(topic:str,age:int,level:int|None=None)->dict:
 """Inspect sources, questions and narration. Topics include addition, multiplication, india, transport and wars. Ages 4–12. Level 1–3 overrides the default maths difficulty."""
 return plan(topic,age,level)
@mcp.tool()
def create_video(topic:str,age:int,level:int|None=None)->dict:
 """Create a narrated MP4, SRT captions and a lesson source record from a reviewed topic. Allow several minutes."""
 p=plan(topic,age,level)
 from sound import narrate
 from film import render
 with lock:
  (root/'output').mkdir(exist_ok=True)
  folder=Path(tempfile.mkdtemp(prefix=f'{topic}-{age}-',dir=root/'output'))
  narrate(p,folder);render(folder);publish(folder)
  return dict(video=str(folder/'lesson.mp4'),record=str(folder/'lesson.json'),captions=str(folder/'lesson.srt'),sources=p['sources'])
def stamp(sec):
 ms=round(sec*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
def publish(folder):
 p=json.loads((folder/'lesson.json').read_text())
 captions=[]
 for j,s in enumerate(p['shots']):
  a=s['start']/24;b=a+s['frames']/24-s['wait']
  captions.append(f"{j+1}\n{stamp(a)} --> {stamp(b)}\n{s['voice']}\n")
 (folder/'lesson.srt').write_text('\n'.join(captions))
 (folder/'lesson.vtt').write_text('WEBVTT\n\n'+'\n'.join(c.replace(',', '.',2) for c in captions))
 subprocess.run(['ffmpeg','-v','error','-y','-ss','1','-i',folder/'lesson.mp4','-frames:v','1',folder/'cover.jpg'],check=True)
 (folder/'ready').touch()
@mcp.tool()
def append_scene(lesson_id:str,clip:str)->str:
 """Append a silent visual example from Ashen or Blender. Put an MP4 or WebM in imports first. Retains the original."""
 folder=(root/'output'/lesson_id).resolve();src=(root/'imports'/clip).resolve()
 if folder.parent!=root/'output' or src.parent!=root/'imports' or src.suffix.lower() not in ['.webm','.mp4']:raise ValueError('Use a local lesson and clip filename')
 out=folder/'extended.mp4'
 def duration(path):
  return float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',path]).strip() or 0)
 clip_duration=subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]).strip()
 end=duration(folder/'lesson.mp4')+float(clip_duration)
 subprocess.run(['ffmpeg','-v','error','-y','-i',folder/'lesson.mp4','-i',src,'-filter_complex','[1:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=24,setpts=PTS-STARTPTS[v];[0:v][v]concat=n=2:v=1:a=0[film]','-map','[film]','-map','0:a','-af','apad','-t',str(end),'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',out],check=True)
 return str(out)
@mcp.tool()
def rebuild_studio()->str:
 """Build Sculta apple models and the Blender Rigify studio in a separate Blender process. Requires Sculta and Blender."""
 exe=os.environ.get('SCULTA') or shutil.which('sculta') or root.parent/'sculta/sculta'
 for cmd in [[exe,'eval','--scene','--smooth','60','--pivot','center','-o','assets/apple.glb','apple.sculta'],['blender','-b','-t','3','--python-exit-code','1','-P','models.py']]:
  subprocess.run(cmd,cwd=root,check=True,stdout=subprocess.DEVNULL)
 return str(root/'assets/studio.blend')
@mcp.tool()
async def blender_scene_info()->str:
 """Inspect the current Blender scene using the optional running Blender MCP add-on and its stdio server."""
 from mcp import ClientSession,StdioServerParameters
 from mcp.client.stdio import stdio_client
 exe=os.environ.get('BLENDER_MCP') or shutil.which('mcp-for-blender') or str(root.parent/'flight/.venv/bin/mcp-for-blender')
 params=StdioServerParameters(command=exe,env={'DISABLE_TELEMETRY':'true','BLENDER_HOST':'127.0.0.1','HOME':str(root/'tools')})
 async with stdio_client(params) as streams,ClientSession(*streams) as c:
  await c.initialize()
  r=await c.call_tool('get_scene_info',{})
  if r.isError:raise RuntimeError(r.content[0].text)
  return r.content[0].text
if __name__=='__main__':
 if len(sys.argv)==1:mcp.run()
 elif sys.argv[1]=='studio':print(rebuild_studio())
 else:print(json.dumps(create_video(sys.argv[1],*map(int,sys.argv[2:])),indent=2))
