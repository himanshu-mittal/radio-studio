from render import *
from pathlib import Path
start=time.time()
for i in range(240):
 name=Path('frames/%04d.jpg'%i)
 if not name.exists():frame(i).save(name,quality=98,subsampling=0)
 if i%12==0: print(i,round(time.time()-start,2),flush=True)
