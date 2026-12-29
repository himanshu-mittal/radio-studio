import asyncio,json,sys
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
async def test():
 async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name('radio.py').resolve())])) as pipes,ClientSession(*pipes) as c:
  assert (await c.initialize()).serverInfo.name=='Radio Studio'
  assert {t.name for t in (await c.list_tools()).tools}=={'shorts_standard','studio_guide','write_story','direct_story','render_lesson'}
  async def call(name,**kw):
   r=await c.call_tool(name,kw)
   assert not r.isError,r.content
   return json.loads(r.content[0].text)
  assert (await call('shorts_standard'))['review']['native_listener'] is False
  brief='Explain the water cycle for children age 5 in a realistic jungle'
  story=(await call('write_story',brief=brief))['story']
  assert (await call('direct_story',brief=brief,story=story))['recipe']=='water-cycle'
  assert (await call('render_lesson',topic='water-cycle',age=5))['existing']
  assert (await c.call_tool('studio_guide',{'section':'../other'})).isError
  if '--render' in sys.argv:print((await call('render_lesson',topic='addition',age=5))['video'])
  print('Radio Studio MCP passed')
asyncio.run(test())
