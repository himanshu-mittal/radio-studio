from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from functools import lru_cache
from math import sin,pi,cos
import json,subprocess,bisect,sys
from sound import FPS,root
ink='#153553';mint='#007e75';gold='#ffba48';cream='#fff9e9';pink='#f36c60'
@lru_cache(None)
def font(n):return ImageFont.truetype(str(root/'assets/type.ttf') if (root/'assets/type.ttf').exists() else 'DejaVuSans-Bold.ttf',n)
@lru_cache(96)
def apple(c,n):return Image.open(root/'assets'/(c+'.png')).convert('RGBA').resize((n,n),Image.Resampling.LANCZOS)
@lru_cache(None)
def mapimg():return Image.open(root/'assets/map.png').convert('RGB').resize((282,389),Image.Resampling.LANCZOS)
def ease(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def draw(p,idx,t,mouth):
 sh=p['shots'][idx];v=sh['visual'];dt=t*sh['frames']/FPS
 im=Image.new('RGB',(1280,720),cream);d=ImageDraw.Draw(im)
 def rect(a,b,c,e,r,col):d.rounded_rectangle((a,b,c,e),r,col)
 def dot(x,y,w,h,c):d.ellipse((x-w,y-h,x+w,y+h),c)
 def label(x,y,s,n=32,c=ink,limit=1190):
  while font(n).getlength(s)>limit:n-=1
  d.text((x,y),s,font=font(n),fill=c,anchor='mm')
 def line(points,c,w=6):d.line(points,c,w,joint='curve')
 def fruit(x,y,n=160,g=False):
  pic=apple('green' if g else 'red',int(n));im.paste(pic,(round(x-n/2),round(y-n/2)),pic)
 rect(0,0,1280,100,0,ink)
 label(168,49,'RADIO'+'   /   LEARN',24,'#ffdc88')
 label(640,48,p['goal'],32,'white')
 label(1155,48,'AGE  '+str(p['age']),23,'white')
 rect(42,130,1238,630,42,'#e3f4ee')
 label(640,192,sh['title'],56,ink,1080)
 # speaking rabbit
 x=190;y=439+6*sin(dt*3)
 for s in [-1,1]:
  dot(x+s*39,y-93,30,80,ink);dot(x+s*39,y-93,25,75,'white');dot(x+s*39,y-93,13,56,'#ffbbb1')
 dot(x,y+93,70,72,ink);dot(x,y+93,65,67,gold)
 dot(x,y+80,10,10,'white')
 dot(x,y,100,82,ink);dot(x,y,95,77,'white')
 for s in [-1,1]:
  dot(x+53*s,y+14,16,9,'#ffbdb1')
  dot(x+35*s,y-10,9,2 if dt%3.8>3.64 else 14,ink)
  if dt%3.8<=3.64:dot(x+35*s-2,y-15,3,4,'white')
  dot(x+62*s,y+106,25,23,ink);dot(x+62*s,y+106,20,18,'white')
 dot(x,y+6,7,5,pink)
 if mouth in 'AX':d.arc((x-16,y+5,x+16,y+27),0,180,ink,4)
 else:
  a,b={'B':(17,5),'C':(19,11),'D':(18,17),'E':(11,12),'F':(8,8)}.get(mouth,(12,6))
  dot(x,y+28,a,b,ink);dot(x,y+28+b*.53,a*.58,b*.32,pink)
 if v in ['two','join','count','three','try']:
  for j in range(2+(v!='two')):
   xx=521+220*j;yy=405
   if j==2 and v=='join':xx+=320*(1-ease(dt/1.35))
   if v=='count' and dt>j*.79:label(xx,547,str(j+1),58,mint)
   if v=='try':
    rect(xx-72,335,xx+72,479,22,[gold,pink,mint][j]);label(xx,410,'ABC'[j],72,'white')
   else:fruit(xx,yy+sin(dt*3+j)*6,218,j==2)
 elif v in ['four','seven'] or v.startswith('hop'):
  hops=int(v[-1]) if v.startswith('hop') else 0
  for j in range(4 if v=='four' else 4+hops if v.startswith('hop') else 7):
   xx=414+j*112;fruit(xx,355+sin(dt*3+j)*4,115,j>=4)
  if v.startswith('hop'):
   line([(450,531),(1050,531)],ink)
   for j in range(4):
    xx=450+200*j;dot(xx,531,11,11,ink);label(xx,572,str(4+j),36)
   f=hops if sh['title'].startswith('4 +') else hops-1+ease(dt/1.35)
   dot(450+200*f,493-55*abs(sin(pi*f)),22,22,gold)
 elif v in ['eight','five','move','full','nine','solve']:
  a=9 if v in ['nine','solve'] else 8
  for j in range(10):
   xx=405+j%5*99;yy=350+j//5*105
   rect(xx-47,yy-47,xx+47,yy+47,14,'#acd8c9' if j>=a else 'white')
   if j<a:fruit(xx,yy,98)
  if v!='eight':
   for j in range(13-a):
    xx=948+(j%3)*90;yy=344+(j//3)*110
    if j<10-a:
     f=1 if v=='full' else ease((dt-.35-j*.6)/1.3) if v in ['move','solve'] else 0
     xx+=(405+(j+a-5)*99-xx)*f;yy+=(455-yy)*f-70*sin(pi*f)
    fruit(xx,yy,89,True)
  label(605,556,'10 spaces',30,mint)
 elif v.startswith('pairs'):
  n=int(v[-1]);w=min(280,850/n)
  for j in range(n):
   xx=757+(j-(n-1)/2)*w;dot(xx,430,w*.48,82,'#9ed4c8');dot(xx,423,w*.46,77,'white')
   for s in [-1,1]:fruit(xx+s*w*.20,404+4*sin(3*dt+j),int(w*.48),j%2)
 elif v in ['map','south','islands']:
  im.paste(mapimg(),(570,238))
  if v!='map':
   xx,yy=(677,544) if v=='south' else (793,503)
   line([(1034,yy),(xx+12,yy)],pink,6);dot(xx,yy,9+4*sin(4*dt),9+4*sin(4*dt),pink)
   label(1038,yy-40,'South' if v=='south' else 'Islands',30)
  label(1050,370,'N ↑',34,mint);label(1050,422,'Survey of India',18)
 elif v in ['river','boat','cross','bridge','meet','turn']:
  rect(349,440,1180,576,28,'#84bf7f');rect(618,411,920,580,20,'#42acd9')
  for k in range(6):line([(655+30*(k%2)+sin(dt*3)*13,430+25*k),(815+30*(k%2)+sin(dt*3)*13,430+25*k)],'#b3e8ef',5)
  if v in ['bridge','meet','turn']:rect(540,418,997,457,6,'#996444')
  def bus(cx,cy,col):
   rect(cx-81,cy-84,cx+81,cy,18,col)
   for a in [-54,-18,18,54]:rect(cx+a-14,cy-70,cx+a+14,cy-32,5,'white')
   for a in [-52,52]:dot(cx+a,cy,16,16,ink);dot(cx+a,cy,7,7,'white')
  bus(461+(580*ease(t) if v=='bridge' else 600*ease(2*t) if v=='turn' else 0),419,gold)
  if v in ['meet','turn']:bus(1092-620*ease(2*t-1) if v=='turn' else 1092,395 if v=='turn' else 419,pink)
  if v in ['boat','cross']:
   xx=680+170*ease(t) if v=='cross' else 754;yy=482+6*sin(dt*4)
   d.polygon([(xx-70,yy),(xx+70,yy),(xx+45,yy+38),(xx-44,yy+38)],ink);line([(xx,yy),(xx,yy-115)],ink)
   d.polygon([(xx+5,yy-115),(xx+57,yy-14),(xx+5,yy-14)],'white')
 else:
  dot(751,415,147,147,'#308db7')
  for k in [-1,0,1]:
   xx=750+k*64+11*sin(dt);dot(xx,400+45*sin(3+k*2),38,49,'#80c887')
  if v=='year':rect(517,360,986,473,21,ink);label(751,410,'United Nations',43,'white')
  elif v=='peace':rect(537,358,964,473,21,ink);label(750,412,'Talk  •  Listen',44,'white')
  else:
   for x1 in [480,1020]:dot(x1,403,65,50,'white');label(x1,401,'?',50,mint)
 
 for i in range(len(p['shots'])):
  w=1070/len(p['shots']);xx=105+i*w;rect(xx,671,xx+w-9,683,6,'#dedfd6')
  if i<=idx:rect(xx,671,xx+(w-9)*(t if i==idx else 1),683,6,mint)
 return im
def render(folder):
 p=json.loads((folder/'lesson.json').read_text());cues=json.loads((folder/'mouth.json').read_text())['mouthCues'];times=[c['start'] for c in cues]
 proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(FPS),'-i','-','-i',str(folder/'voice.wav'),'-c:v','libx264','-threads','3','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-af','apad=pad_dur=4','-c:a','aac','-movflags','+faststart',str(folder/'lesson.mp4')],stdin=subprocess.PIPE)
 for i,sh in enumerate(p['shots']):
  for f in range(sh['frames']):
   sec=(sh['start']+f)/FPS;k=bisect.bisect_right(times,sec)-1
   im=draw(p,i,f/sh['frames'],cues[k]['value'] if k>=0 and sec<cues[k]['end'] else 'X')
   proc.stdin.write(im.tobytes())
 for f in range(4*FPS):
  if f==0:
   card=Image.new('RGB',(1280,720),ink);pen=ImageDraw.Draw(card)
   lines=[('FOR GROWN-UPS',26,'#ffdc88'),(p['goal'],54,'white'),('Teaching approach  •  IB Primary Years Programme',31,'white'),({'addition':'Maths  /  Modelling numbers with objects','multiplication':'Maths  /  Modelling equal groups','india':'Map  /  Survey of India','transport':'Inquiry  /  Choosing how to travel','wars':('History  /  United Nations' if p['age']>=8 else 'Inquiry  /  Resolving conflict')}[p['topic']],29,'#94dfcc'),('Original lesson   •   Suggested age   •   Independent of the IB',22,'white')]
   for j,(txt,n,c) in enumerate(lines):pen.text((640,157+100*j),txt,anchor='mm',font=font(n),fill=c)
   final=card.tobytes()
  proc.stdin.write(final)
 proc.stdin.close()
 if proc.wait():raise RuntimeError('Video export failed')
if __name__=='__main__':
 for a in sys.argv[1:]:render(Path(a));print(a,flush=True)
