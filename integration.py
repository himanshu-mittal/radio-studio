import asyncio
from pathlib import Path
import sys
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
root=Path(__file__).resolve().parent
async def main():
 async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(root/'director.py')])) as pipes,ClientSession(*pipes) as c:
  await c.initialize()
  print([t.name for t in (await c.list_tools()).tools],flush=True)
  for name,params in [('plan_video',dict(brief='3D realistic jungle lesson for age 6')),('preview_lesson',dict(age=5,topic='addition')),('edit_video',dict(title='At the gate',shots=[dict(text='A hill fort at night',seconds=1.5),dict(clip=str(root/'films/night-watch.mp4'),seconds=2)]))]:
   r=await c.call_tool(name,params);print(r.content[0].text[:430],flush=True);assert not r.isError
asyncio.run(main())
