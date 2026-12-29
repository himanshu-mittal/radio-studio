"""Private ChatGPT surface. Never accept arbitrary commands, files or URLs."""
import os,sys,secrets,shutil
from typing import Literal
from pathlib import Path
os.environ.pop('CONTROL_PLANE_API_KEY',None)
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
import director as d
app=FastMCP('Radio Studio',instructions='Write the story before choosing tools. Start with write_story. For a new subject author and source the script in chat, then use direct_story. Only render matching reviewed lessons. Never imply a plan is a completed video.')
read=ToolAnnotations(readOnlyHint=True,destructiveHint=False,openWorldHint=False)
write=ToolAnnotations(readOnlyHint=False,destructiveHint=False,openWorldHint=False,idempotentHint=False)
def link(name):
 base=d.ROOT/'.studio-url'
 return (base.read_text().strip().rstrip('/')+'/' if base.exists() else '')+name
@app.tool(annotations=read)
def shorts_standard()->dict:
 """Get the Hindi business Shorts release checks and an empty review."""
 return d.shorts_standard()
@app.tool(annotations=read)
def studio_guide(section:Literal['writing','direction','learning','tools','realism'])->dict:
 """Get Radio Studio's writing, teaching, tool selection and cinematography guidance. Local production tools require a separate local session."""
 return dict(guide=(d.REF/(section+'.md')).read_text(),studio=link(''))
@app.tool(annotations=read)
def write_story(brief:str,age:int|None=None)->dict:
 """Get a reviewed draft or a writing assignment for the chat author. Check sources before direction."""
 return d.write_story(brief,age)
@app.tool(annotations=read)
def direct_story(brief:str,story:dict,age:int|None=None,dimension:str='auto',look:str='auto',engine:str='auto')->dict:
 """Direct a finished script. Preserve user choices. Use 2d or 3d, realistic or stylized, or auto."""
 p=d.direct_story(brief,story,age,dimension=dimension,look=look,engine=engine)
 p.pop('read',None)
 if p.get('recipe')=='water-cycle':p['player']=link('water')
 return p
@app.tool(annotations=write)
def render_lesson(topic:Literal['addition','multiplication','india','transport','wars','water-cycle'],age:int)->dict:
 """Produce one fixed reviewed lesson for ages 4–12. Water cycle returns the existing age-five Children film. Other topics render a new standard 2D lesson. Does not render customized stories."""
 if topic=='water-cycle':
  if age!=5:raise ValueError('The available water story is for age five')
  return dict(player=link('water'),video=link('water.mp4'),existing=True)
 if not 4<=age<=12:raise ValueError('Age must be 4–12')
 d.write_story('Explain '+topic.replace('india','india map'),age)
 result=d.render_recipe('lesson',age,topic)
 folder=d.ROOT/'renders';folder.mkdir(exist_ok=True)
 out=folder/(secrets.token_hex(16)+'.mp4')
 shutil.copyfile(result['video'],out)
 return dict(video=link('renders/'+out.name),streams=result['streams'],sources=result['sources'])
if __name__=='__main__':app.run()
