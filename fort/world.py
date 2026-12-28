from math import *
import numpy as np,random
V=lambda *a:np.array(a,dtype=float)
I=np.eye(3)
def unit(a):return a/max(1e-7,np.linalg.norm(a))
def rot(a):
 c,s=cos(a),sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def side(a):
 c,s=cos(a),sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def align(z):
 z=unit(z);x=unit(np.cross(V(0,0,1) if abs(z[2])<.97 else V(1,0,0),z));return np.column_stack((x,np.cross(z,x),z))
def surface(rings,n=18):
 a=[]
 for z,r in rings:
  a.extend([[cos(2*pi*i/n)*r,sin(2*pi*i/n)*r,z] for i in range(n)])
 f=[]
 for j in range(len(rings)-1):
  for i in range(n):
   k=j*n+i;l=j*n+(i+1)%n;f.extend([[k,l,l+n],[k,l+n,k+n]])
 return mesh(a,f)
def mesh(p,f):
 p=np.array(p);f=np.array(f);v=p[f];norm=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);N=np.zeros_like(p,dtype=float)
 for i in range(3):np.add.at(N,f[:,i],norm)
 N/=np.maximum(np.linalg.norm(N,axis=1)[:,None],1e-8)
 return np.c_[p,N][f].reshape(-1,6)
def grid(n,m):
 a=[]
 for j in range(m):
  for i in range(n):
   k=j*(n+1)+i;a.extend([[k,k+1,k+n+2],[k,k+n+2,k+n+1]])
 return a
def cube():
 a=[]
 for j in range(3):
  for s in [-1,1]:
   for x,y in [(-1,-1),(-1,1),(1,1),(-1,-1),(1,1),(1,-1)]:
    a.append([*np.roll([s*.5,x*.5,y*.5],j),*np.roll([s,0,0],j)])
 return np.array(a)
shapes={'box':cube(),'orb':surface([(sin(t),cos(t)) for t in np.linspace(-pi/2,pi/2,11)],16),'cyl':surface([(-.5,0),(-.5,.98),(-.47,1),(.47,1),(.5,.98),(.5,0)],14),'skirt':surface([(-.5,0),(-.5,1),(-.44,1),(.49,.64),(.5,0)],32),'flag':mesh([[x/40,0,(y/10-.5)*(1-.37*x/40)] for y in range(11) for x in range(41)],grid(40,10))}
vs=[];fs={}
for line in open('rim.obj'):
 a=line.split()
 if not a:continue
 if a[0]=='v':vs.append(list(map(float,a[1:])))
 if a[0]=='o':key=a[1];fs[key]=[]
 if a[0]=='f':fs[key].append([int(i.split('/')[0])-1 for i in a[1:]])
for k,f in fs.items():shapes[k]=mesh(vs,[[q[0],q[i],q[i+1]] for q in f for i in range(1,len(q)-1)])
blade=[]
for t in np.linspace(0,1,16):
 w=.024*(1-t**12);blade.extend([[.14*t*t+x*w,0,t] for x in [-1,1]])
shapes['steel']=mesh(blade,grid(1,15))
base=V(0,0,0);orient=I
from functools import lru_cache
@lru_cache(None)
def color(c):return list(bytes.fromhex(c))
def put(k,p,sz,c,r=I,fx=0):
 scene[k].append([*(base+orient@p),*((orient@r)*sz).T.flatten(),*color(c),fx])
def ball(p,sz,c,r=I,fx=0):put('orb',p,sz,c,r,fx)
def box(p,sz,c,r=I,fx=0):put('box',p,sz,c,r,fx)
def rod(p,q,w,c,fx=0):
 p=np.array(p);q=np.array(q);d=q-p
 put('cyl',(p+q)*.5,[w,w,np.linalg.norm(d)],c,align(d),fx)
gold='e7ae53';dark='231c23';iron='8193a0';orange='ff6916';skin='b66d46';white='e8d2ac'
def flag(p,h,scale=1):
 p=np.array(p);rod(p,p+V(0,0,h),.038,'865631');ball(p+V(0,0,h),(.067,.067,.12),gold)
 put('flag',p+V(0,0,h-.63*scale),(scale*2.35,1,scale*1.05),orange,rot(.13),3)
def fire(p,h=1.6):
 p=np.array(p);q=p+V(0,0,h);fires.append(q+V(0,0,.23))
 rod(p,q,.04,'402b1d');put('skirt',q,(.15,.15,.27),dark,side(pi))
 for j in range(5):
  a=clock*12+j*35+q[1];z=.19+.052*sin(a)
  ball(q+V(.063*sin(a),.045*cos(a),z),(.064,.053,z),'ff9a24' if j else 'fffbb2',side(.18+.3*sin(a)),2)
def tower(x,y,r,h):
 put('cyl',(x,y,(h-17)/2),(r,r,h+17),'625654',I,1)
 for z in [h-.28,h-1.08,h-4]:
  put('cyl',(x,y,z),(r+.11,r+.11,.23),'8b7460',I,1)
 n=int(r*5.2)
 for i in range(n):
  a=2*pi*i/n;box((x+(r-.24)*cos(a),y+(r-.24)*sin(a),h+.42),(.57,.84,.98),'73615b',rot(a),1)
def fort():
 global scene,fires,clock
 scene={k:[] for k in shapes};fires=[];clock=0
 tower(-5,9,3.15,5.4);tower(5,9,3.15,5.4)
 box((0,10,-6),(10,3,22),'554647',I,1)
 for j in range(-3,4):box((j*1.26,9,5.53),(.87,1,1.18),'806555',I,1)
 box((0,8.2,1.4),(3.25,.7,3.1),'2e201f')
 for i in range(12):
  a=pi*(i+.5)/12
  box((1.72*cos(a),8.12,2.15+1.72*sin(a)),(.36,.74,.46),'ac7450',side(-a),1)
 for s in [-1,1]:
  box((s*1.68,8.1,1),(.33,.73,2.2),'aa724e',I,1)
  for k in range(4):box((s*.75,7.78,.48+k*.56),(1.46,.13,.09),iron)
  for j in range(12):
   box((s*(8+j*1.35),10,3.22),(1,.9,.96),'7d6c60',I,1)
  box((s*15,10,-7.4),(17,2,20.4),'5f5553',I,1)
 for x in [-10,10]:tower(x,2,2.5,2.1)
 box((0,3,-8.08),(23,15,16),'635552',I,1)
 box((0,-3.85,.34),(22,1,.9),'665857',I,1)
 for i in range(-8,9):box((1.32*i,-3.9,1.16),(.82,.87,.9),'857166',I,1)
 for j in range(-6,7):
  box((j*1.5,4,.85),(.95,.88,.92),'857166',I,1)
 box((0,4,.26),(20,.84,.96),'74605b',I,1)
 flag((-4.7,9,5.5),4.2,1.6);flag((4.8,9,5.5),3.5,1.2);flag((-3.6,3.6,0),4.8,1.05)
 for x in [-7,-3,0,3,7]:fire((x,3.5,0),1.98)
 for x in [-5,5]:fire((x,5.9,4.4),.86)
 for x in [-7,-2,2,7]:fire((x,-4.48,.35),1.5)
 return scene,fires
def actor(x,y,z,yaw,phase=0,run=0,enemy=False,hit=0,guard=0,watch=False):
 global base,orient
 base=V(x,y,z);orient=rot(yaw)
 col='30475c' if enemy else white;wrap='6d2432' if enemy else orange
 swing=sin(phase);b=.047*run*cos(2*phase)-.065*guard
 hip=V(.035*hit,0,.89+b);neck=hip+V(.115*run+.14*hit,0,.57)
 for s in [-1,1]:
  u=phase+(pi if s==1 else 0);ft=V(s*.245*(1-run)+run*.38*sin(u),s*.126,.084+max(0.,cos(u))*.32*run)
  joint=hip+V(0,s*.11,-.03)
  knee=(joint+ft)*.5+V(.105+run*.16*max(0,cos(u)),0,.045)
  rod(joint,knee,.103,col);ball(knee,(.104,.104,.1),col);rod(knee,ft,.071,'492b22')
  ball(ft+V(.067,0,0),(.157,.071,.068),'302122')
  rod(knee,knee*.88+ft*.12,.084,wrap)
 put('skirt',hip+V(0,0,-.103),(.267,.284,.403),col,side(.08))
 put('skirt',hip+V(0,0,-.275),(.271,.288,.041),gold)
 ball((hip+neck)/2,(.173,.241,.342),col,side(.21*run+.26*hit))
 ball(hip+V(.025,0,.134),(.202,.249,.095),wrap)
 ball(hip+V(.025,0,.134),(.21,.253,.036),dark)
 box(hip+V(.23,0,.133),(.038,.09,.074),gold)
 for s in [-1,1]:rod(neck+V(.073,.16*s,-.022),hip+V(.175,-.122*s,.16),.032,'66432c')
 head=neck+V(.022,0,.153)
 rod(neck,head,.088,skin)
 ball(head,(.136,.123,.165),skin);ball(head+V(-.055,0,.018),(.123,.133,.161),dark)
 ball(head+V(.049,0,-.11),(.107,.112,.087),dark)
 ball(head+V(.129,0,-.005),(.042,.027,.034),skin)
 for s in [-1,1]:
  ball(head+V(.124,s*.051,.025),(.014,.022,.009),dark)
  ball(head+V(.133,s*.058,-.053),(.026,.073,.02),dark)
  ball(head+V(.01,s*.125,-.003),(.029,.02,.048),skin)
  ball(head+V(.01,s*.138,-.045),(.012,.012,.024),gold)
 if enemy:
  ball(head+V(0,0,.112),(.169,.155,.177),iron);rod(head+V(0,0,.258),head+V(0,0,.365),.025,gold)
  ball(head+V(0,0,.075),(.18,.168,.041),gold)
 else:
  for j in range(4):
   ball(head+V(-.024,0,.088+.036*j),(.193-j*.01,.174-j*.008,.07),[orange,'d64013','ff8120',orange][j],side((j%2-.5)*.39))
  ball(head+V(-.177,0,.108),(.078,.066,.091),orange)
  rod(head+V(-.17,0,.1),head+V(-.26-.2*run,.05,-.17+.13*run),.036,wrap)
 # Forearm targets and bent elbows
 for s in [-1,1]:
  sh=neck+V(-.01,s*.215,-.055)
  if s>0:
   hand=sh+V(.39+.11*guard,.025,.015+.1*guard)
   if watch:hand=sh+V(.04,.135,-.48)
  else:
   hand=sh+V(.28+.30*hit-.11*run*swing,-.074,.18+.09*run*swing-.12*hit)
   if watch:hand=sh+V(.22,-.04,-.33)
  mid=(sh+hand)/2;axis=unit(hand-sh);bend=V(-.41,s*.15,-1);bend=unit(bend-axis*(bend@axis))
  el=mid+bend*sqrt(max(.004,.318**2-np.linalg.norm(mid-sh)**2))
  ball(sh,(.11,.11,.107),col);rod(sh,el,.093,col);ball(el,(.089,.089,.089),col)
  rod(el,hand,.067,skin);rod(.83*el+.17*hand,.19*el+.81*hand,.076,'714130');rod(.28*el+.72*hand,.22*el+.78*hand,.081,gold)
  ball(hand,(.076,.058,.069),skin)
  if s>0:
   ax=unit(V(1,.53-.53*guard,.055)) if not watch else V(.13,1,0)
   cen=hand+ax*.066;r=align(ax)
   ball(cen,(.356,.356,.088),'272936',r);put('rim',cen,1,gold,r)
   for a in range(4):
    p=cen+r@V(.143*cos(a*pi/2+.75),.143*sin(a*pi/2+.75),.075)
    put('boss',p,1,gold,r)
  else:
   theta=-.77+2.18*hit+(.36*(1-hit)*min(1,max(0,(clock-9.7)*2)) if clock>=8 else 0)+.19*run*swing
   if watch:theta=2.42
   r=side(theta);direction=r[:,2]
   rod(hand-direction*.16,hand+direction*.12,.022,gold)
   hp=hand+direction*.094;rod(hp-r[:,0]*.10,hp+r[:,0]*.10,.021,gold)
   put('steel',hp,(.72,1,.74), 'e7f3fe',r,4)
 base=V(0,0,0);orient=I
static,lights=fort()
def animate(t):
 global scene,clock
 clock=t;scene={k:v.copy() for k,v in static.items()}
 if t<4:
  a=t/4;e=V(-7+5.6*a,-15+5*a,2.8+2.1*a);target=V(0,6,3.55)
  for i in [-6,-2,1,5]:actor(i,-3,.0,-pi*.5+.21*sin(t+i),watch=True)
  for i in [-5,5]:actor(i,7.5,5.4,-pi/2,watch=True)
 elif t<8:
  a=t-4;lead=-4.2+2.06*a;e=V(lead+2.75-a*1.05,-3.21,.88+.17*sin(a));target=V(lead-.72,.1,1.09)
  for j in range(6):
   actor(lead-j*1.16,(-.62 if j%2==0 else 1.26)+.09*j,0,0,a*7.7+j*2.4,1)
 else:
  a=t-8;h=strike(t);e=V(-1.65+.85*a,-3.36+.34*sin(a),1.28+.26*cos(a));target=V(0,0,1.29)
  actor(-1.64+.13*h,-.05,0,.04,phase=0,hit=h)
  actor(.745+.032*h,.01,0,pi,enemy=True,guard=.58+.42*h)
  for j in [-1,1]:actor(2.58*j,2.15,0,0 if j<0 else pi,enemy=j>0,watch=True)
 return e,target,scene
def strike(t):return max(exp(-((t-when)/(.28 if t<when else .46))**2) for when in [9.1,10.7])
