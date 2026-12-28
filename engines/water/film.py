from draw import *
from PIL import ImageFilter
import subprocess
from pathlib import Path
from functools import lru_cache
rng=random.Random(21)
seeds=[(rng.random(),rng.random(),rng.random()) for i in range(800)]
@lru_cache(8)
def cloud(i):
 return Image.open(f'clouds/{i:03}.jpg').resize((W,H),Image.Resampling.BILINEAR)
def puff(x):
 x=min(95.99,max(0,x));i=int(x)
 return Image.blend(cloud(i),cloud(i+1),x-i)
mist=cloud(76).filter(ImageFilter.GaussianBlur(48))
clear=Image.new('RGB',(W,H))
d=ImageDraw.Draw(clear)
for y in range(H):d.line((0,y,W,y),(42+y//5,121+y//7,199+y//18))
def beads(t):
 first=t<45
 base=Image.blend(clear,mist,smooth(t,37.5,42) if first else .95)
 screen.write(base.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes());screen.use(2)
 g.copy_framebuffer(fb,buf);fb.use();g.disable(gl.DEPTH_TEST)
 def ball(x,y,r):
  if r>.001:
   setp(mode=3,center=(x,y,0.),r=r);drop.render()
 for a,b,c in seeds[:65]:
  x=(a*2.2-1.1)+.016*math.sin(t+b*45);y=1.15-((b*2.3+t*.04)%2.3)
  if first or abs(x)>.48 or abs(y)>.55:ball(x,y,(.008+.044*c)*smooth(t,38+c*1.8,40+c*1.4))
 if not first:
  u=smooth(t,46.3,49.85);v=smooth(t,49.42,49.85)
  y=.11-.14*u-1.65*smooth(t,51.3,52.85)
  for k in (-1,1):ball(k*.39*(1-u),y+k*(1-u)*.17,.193*(1-v))
  ball(0,y,.243*v)
 return snap()
def stream(t):
 i=int(round(t*24))%240
 return Image.open('frames/%04d.jpg'%i).convert('RGB')
def rain(im,t,strength,rings):
 im=Image.blend(im,Image.new('RGB',im.size,(33,58,78)),strength*.27)
 d=ImageDraw.Draw(im,'RGBA')
 for a,b,c in seeds[:int(680*strength)]:
  y=(b*840+t*(610+1520*c))%840-80;x=(a*1400-y*.116)%1400-50
  l=12+50*c*c;d.line((x,y,x-l*.116,y+l),(222,244,255,int(28+62*c)),1+int(c>.86))
 if rings:
  for a,b,c in seeds[:65]:
   f=(c+t*1.8)%1;y=435+b*254;x=625+(a-.5)*(490+790*b);r=1+f*(13+54*b)
   d.ellipse((x-r,y-r*.22,x+r,y+r*.22),outline=(202,246,255,int(139*(1-f)*strength)),width=2)
   if f<.35:d.line((x-4,y-10,x,y,x+6,y-13),(255,255,255,100),2)
 return im
font=ImageFont.truetype('DejaVuSerif.ttf',83)
def frame(t):
 if t<6.33:return stream(t)
 if t<25.6:return render(t)
 if t<34.9:
  im=canopy(t)
  if t<26.5:return Image.blend(render(t),im,smooth(t,25.6,26.5))
  return Image.blend(im,clear,smooth(t,32,34.9))
 if t<37.6:return clear
 if t<41.55:return beads(t)
 if t<46:
  im=puff((t-41.55)*21)
  if t<42.35:return Image.blend(beads(t),im,smooth(t,41.55,42.35))
  if t>45.25:return Image.blend(im,beads(t),smooth(t,45.25,46))
  return im
 if t<54.5:return beads(t)
 if t<68.25:
  im=canopy(t) if t<59.3 else stream(t-59.3)
  if t<55.5:im=Image.blend(mist,im,smooth(t,54.5,55.5))
  return rain(im,t,smooth(t,54.8,55.84)*(1-.65*smooth(t,64,68.25)),t>=59.3)
 if t<84.1:return render(t)
 if t<86.2:return puff(10+(t-84.1)*38)
 im=stream(t-86.2)
 if t<88.8:return rain(im,t,1-smooth(t,87.65,88.8),True)
 a=smooth(t,88.8,89.75)
 im=Image.blend(im,Image.new('RGB',im.size,(2,24,20)),a*.44)
 ImageDraw.Draw(im,'RGBA').text((640,336),'The Water Cycle',font=font,anchor='mm',fill=(255,249,227,round(255*a)))
 return Image.blend(im,Image.new('RGB',im.size),smooth(t,92.3,93.22))
if __name__=='__main__':
 out=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -s 1280x720 -pix_fmt rgb24 -r 24 -i - -threads 3 -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p silent.mp4'.split(),stdin=subprocess.PIPE)
 for i in range(2237):
  im=frame(i/24)
  if i%48==0:print(i,flush=True);im.save(f'test{i//24}.jpg',quality=90)
  out.stdin.write(im.tobytes())
 out.stdin.close();assert out.wait()==0
