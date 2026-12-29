from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
with ZipFile('Radio-Studio.zip','w',ZIP_DEFLATED,compresslevel=4) as z:
 for name in ['narration_test.py','radio.py','connect.sh','CONNECT.md','radio_test.py','director.py','writer.py','water.html','films/water.mp4','films/water.jpg','films/water.vtt','assembly.py','continuity.py','tests.py','integration.py','configure.py','install.sh','requirements.txt','README.md','package.json','package-lock.json','serve.cjs','studio.html','release.py','.codex-plugin/plugin.json','fort/world.py','fort/render.py','fort/edit.sh','fort/edit/index.html','fort/edit/DESIGN.md','fort/gate.wav','fort/raw.wav','fort/sync.py','fort/rim.obj','fort/shield.sculta','films/night-watch.mp4','films/cover.jpg']:
  z.write(name,'radio-studio/'+name)
 for dr in ['engines','skills']:
  for file in Path(dr).rglob('*'):
   if file.is_file() and not file.is_symlink() and not set(file.parts)&{'tools','__pycache__','output','audio','imports','map.png'}:
    z.write(file,'radio-studio/'+str(file))
 z.writestr('radio-studio/.mcp.json','{"mcpServers":{"radio-studio":{"command":"python3","args":["director.py"]}}}')
with ZipFile('Radio-Studio.zip') as z:
 assert z.testzip()==None
 print(len(z.namelist()),'files')
