import numpy as np,moderngl as gl,json,sys,math,random,subprocess,time
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
from math import pi,sin,cos
g=gl.create_context(standalone=True,backend='egl')
W,H=1280,720
rng=np.random.default_rng(945);R=rng.uniform
def tex(im,mip=True):
 a=g.texture(im.size,len(im.getbands()),im.tobytes())
 if mip:a.build_mipmaps();a.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
 return a
sky=tex(Image.open('mossy_forest.jpg').convert('RGB').resize((8192,4096)));sky.repeat_y=False
stones=tex(Image.open('stones.jpg').convert('RGB'))
noise=tex(Image.fromarray(rng.integers(0,256,(256,256,3),dtype='u1')))
def fb(w,h):
 c=g.texture((w,h),3);c.repeat_x=c.repeat_y=False
 z=g.depth_texture((w,h));z.compare_func=''
 return g.framebuffer(c,z),c,z
scene,sceneC,sceneZ=fb(W,H);mirror,refl,_=fb(800,450);out=g.simple_framebuffer((W,H))
sd=g.depth_texture((3072,3072));sd.repeat_x=sd.repeat_y=False
shadow=g.framebuffer(depth_attachment=sd)
def unit(v):return v/np.linalg.norm(v)
def view(e,t):
 z=unit(e-t);x=unit(np.cross([0,1,0],z));y=np.cross(z,x)
 m=np.eye(4);m[:3,:3]=[x,y,z];m[:3,3]=-m[:3,:3]@e
 return m
def mat(m):return m.T.astype('f').tobytes()
light=np.array([-5.,7.,-6.]);center=np.array([0.,0.,-2.])
L=np.diag([1/11,1/11,-1/20,1])@view(center,center-light)
common="""
uniform mat4 M,L; uniform vec3 E; uniform float T;uniform sampler2D sky,noiseT;uniform sampler2DShadow shadow;
const vec3 sun=vec3(-.4767,.6674,-.5721);
vec3 env(vec3 ray){
 vec2 uv=vec2(.484+atan(ray.x,-ray.z)*.159155,.5-asin(ray.y)*.31831);
 vec3 c=textureLod(sky,uv,0.65).rgb;
 return c*vec3(.79,.86,.81)+vec3(.01,.06,.06);
}
float shade(vec3 p){
 vec3 uv=(L*vec4(p,1)).xyz*.5+.5;
 return texture(shadow,uv-vec3(0,0,.00038));
}
float noise1(vec2 x){return texture(noiseT,x/256.).r;}
float spots(vec3 p){
 vec2 q=p.xz-p.y*sun.xz/sun.y;
 float v=noise1(q*1.9+.02*T)+.55*noise1(q*6.-.06*T)+.32*noise1(q*21.);
 return .16+.84*smoothstep(.89,1.16,v);
}
vec3 haze(vec3 c,vec3 p){return mix(c,vec3(.47,.63,.63),1.-exp(-.030*length(p-E)));}
"""
quad="""#version 330
out vec2 uv;void main(){uv=vec2(gl_VertexID==1?2:0,gl_VertexID==2?2:0);gl_Position=vec4(uv*2.-1.,.999999,1.);}
"""
def full(f):
 p=g.program(vertex_shader=quad,fragment_shader='#version 330\nin vec2 uv;out vec4 color;uniform mat4 inv;\n'+common+f);return p,g.vertex_array(p,[])
bg,bgva=full("""
void main(){vec3 ray=normalize((inv*vec4(uv*2.-1.,1.,1.)).xyz);
 vec3 c=env(ray);float fog=.36*exp(-max(ray.y,0.)*5.);
 color=vec4(mix(c,vec3(.55,.695,.63),fog),1.);}
""")
vs="""#version 330
in vec3 pos,n,loc,scale;in vec2 st,rot;
out vec3 P,N;out vec2 U;uniform float fern,T;uniform mat4 M;
void main(){
 mat3 r=mat3(rot.x,0,rot.y,0,1,0,-rot.y,0,rot.x);
 P=r*(pos*scale)+loc;N=normalize(r*(n/scale));U=st;
 if(fern>.5)P.x+=.054*max(P.y-loc.y,0.)*sin(1.9*T+P.x*2.+P.z*3.);
 gl_Position=M*vec4(P,1);}
"""
header="""#version 330
uniform sampler2D base,normalTex;uniform float fern;in vec2 U;in vec3 P,N;out vec4 color;
"""
depth=g.program(vertex_shader=vs,fragment_shader=header+"""void main(){if(fern>.5&&texture(base,U).a<.47)discard;}""")
obj=g.program(vertex_shader=vs,fragment_shader=header+common+"""
void main(){
 if(P.y<-.002)discard;
 vec4 b=texture(base,U);if(b.a<.45)discard;
 vec3 n=normalize(N);vec3 dx=dFdx(P),dy=dFdy(P);vec2 u=dFdx(U),v=dFdy(U);
 vec3 a=cross(dy,n),c=cross(n,dx);vec3 tangent=a*u.x+c*v.x,bit=a*u.y+c*v.y;
 float fac=inversesqrt(max(max(dot(tangent,tangent),dot(bit,bit)),1e-12));
 vec3 nm=texture(normalTex,U).rgb*2.-1.;
 n=normalize(n*nm.z+fac*(tangent*nm.x+bit*nm.y));
 float sh=shade(P+N*.008)*spots(P);
 vec3 al=b.rgb;
 float l=max(0.,dot(n,sun));
 if(fern>.5){l=.45+.65*abs(dot(n,sun));al=al*vec3(1.05,.93,.94)+vec3(.008,.046,.009);}
 vec3 col=al*(vec3(.50,.64,.69)*(.8+.3*n.y)+sh*l*vec3(1.29,1.09,.68));
 col+=vec3(.018,.035,.037);
 float wet=1.-smoothstep(.005,.13,P.y+.03*noise1(P.xz*22.));
 vec3 ref=reflect(normalize(P-E),n);
 col=mix(col,col*.60+.19*env(ref),wet);
 col+=vec3(1.,.95,.78)*sh*pow(max(0.,dot(ref,sun)),45.)*.6;
 color=vec4(haze(col,P),1);}
""")
models=[]
for k,name in enumerate(['rock_moss_set_01','rock_moss_set_02','fern_02']):
 im=Image.open('textures/'+name+'_diff_2k.jpg').convert('RGB')
 if k==2:im.putalpha(Image.open('alpha.png').convert('L'))
 base=tex(im);normal=tex(Image.open('textures/'+name+'_nor_gl_2k.jpg').convert('RGB'))
 d=json.load(open(name+'.gltf'));raw=open(name+'.bin','rb').read()
 def arr(j):
  a=d['accessors'][j];b=d['bufferViews'][a['bufferView']];dt={5126:'f',5123:'H',5125:'I'}[a['componentType']]
  return np.frombuffer(raw,dtype=dt,offset=b.get('byteOffset',0)+a.get('byteOffset',0),count=a['count']*{'VEC3':3,'VEC2':2,'SCALAR':1}[a['type']]).reshape(a['count'],-1)
 group=[]
 for m in d['meshes']:
  p=m['primitives'][0];ats=p['attributes'];xyz,norm,uv=[arr(ats[key]) for key in ('POSITION','NORMAL','TEXCOORD_0')]
  if k==1:xyz=xyz-(xyz.max(0)+xyz.min(0))/2
  group.append([g.buffer(np.c_[xyz,norm,uv].astype('f').tobytes()),g.buffer(arr(p['indices']).astype('I').tobytes()),[],base,normal,k])
 models.append(group)
def put(k,x,y,z,size,sy=1,idx=None):
 a=R(0,6.28)
 if k==1 and abs(x)<1.1 and size>.32 and z>-2:x=math.copysign(1.17,x)
 if idx==None:idx=rng.integers(len(models[k]))
 models[k][idx][2].append([x,y,z,size,size*sy,size,cos(a),sin(a)])
for sign in [-1,1]:
 for z in np.arange(5,-13,-1.22):
  x=sign*(2.62+.32*sin(z*1.15+sign)+R(-.3,.3))
  put(0,x,-.24,z,R(.85,1.18),R(.67,.92))
  put(0,x+sign*2.25,.08,z,R(1.35,2.1),.79)
  for j in range(3):put(2,x+sign*R(-.76,.56),R(.19,.55),z+R(-.45,.45),R(1.65,3.25))
  for j in range(3):
   xx=x-sign*R(.5,1.45);zz=z+R(-.5,.5);s=R(.22,.65)
   put(1,xx,-s*.25,zz,s)
   if j==1:put(2,xx,s*.16,zz,s*1.85)
for sign in [-1,1]:
 for z in np.arange(3,-12,-1.6):put(2,sign*R(2.4,3.2),R(.52,.97),z,R(3.2,4.3),1.4,0)
for z in [-8,-10,-12]:
 for x in np.arange(-3,4,1.5):
  put(0,x,-.33,z,R(.6,1.35))
  put(2,x,.13,z,R(.8,2.2))
for x,y,z,s in [(-1,.12,3.89,1.98),(1.12,.22,2.58,1.42),(-1.32,.15,.19,1.86),(.68,.12,-2.6,1.15),(-.46,.16,-4.76,1.28)]:
 put(1,x,-.13,z,.69);put(2,x,y,z,s,1,0)
for j in range(32):put(1,R(-1.6,1.5),-.045,R(-7,4),R(.09,.31),.74)
vas=[]
for group in models:
 for vb,ib,data,base,normal,k in group:
  if not data:continue
  instances=g.buffer(np.asarray(data,'f').tobytes())
  vas.append(({p:g.vertex_array(p,[(vb,'3f 3f 2f','pos','n','st'),(instances,'3f 3f 2f/i','loc','scale','rot')],ib,skip_errors=True) for p in (obj,depth)},len(data),base,normal,k))
def setup(p,m,e,t):
 for key,v in [('M',m),('L',L)]:
  if key in p:p[key].write(mat(v))
 for key,v in [('E',tuple(e)),('T',t),('sky',2),('noiseT',3),('shadow',4),('normalTex',1),('base',0),('refl',5),('stones',6),('imageT',7),('depthT',8)]:
  if key in p:p[key].value=v
def objects(p,m,e,t):
 setup(p,m,e,t)
 for va,count,b,n,k in vas:
  b.use(0);n.use(1);p['fern'].value=float(k==2);va[p].render(instances=count)
g.enable(gl.DEPTH_TEST)
shadow.use();shadow.clear();objects(depth,L,np.zeros(3),0)
sky.use(2);noise.use(3);sd.use(4);stones.use(6)
water,wva=full("""
uniform sampler2D refl,stones;
float rip(vec2 p){
 vec2 q=p*vec2(7.,13.);
 return .58*noise1(q+vec2(.55,2.14)*T)+.26*noise1(q*2.1+vec2(-1.,1.2)*T)+.13*noise1(q*4.8-vec2(.3,-2.4)*T)+.08*sin(q.y*2.2+q.x*1.4+T*6.);
}
void main(){
 vec3 ray=normalize((inv*vec4(uv*2.-1.,1,1)).xyz);
 if(ray.y>-.008)discard;
 vec3 p=E-ray*E.y/ray.y;if(p.z< -12.)discard;
 vec4 pp=M*vec4(p,1);gl_FragDepth=pp.z/pp.w*.5+.5;
 vec2 q=p.xz;float a=rip(q);
 vec2 grad=vec2(rip(q+vec2(.009,0)),rip(q+vec2(0,.009)))-a;
 for(int i=0;i<4;i++){
 float age=mod(T+float(i)*1.27,4.4);
 vec2 r=q-vec2(.6*sin(float(i)*7.1),3.3-float(i)*1.93);
 float x=length(r)-age*.45;
 grad+=normalize(r)*sin(108.*x)*exp(-75.*x*x-2.*age)*.28;
 }
 vec3 n=normalize(vec3(-grad.x*.89,1.,-grad.y*.83));
 float fres=.04+.96*pow(clamp(1.+dot(ray,n),0.,1.),4.);
 vec2 off=vec2(n.x*.34,n.z*.85);
 vec3 reflected=texture(refl,clamp(uv+off,vec2(.002),vec2(.998))).rgb;
 vec3 refractDir=refract(ray,n,.751);
 float sh=shade(p)*spots(p);
 vec3 stone=texture(stones,(q+refractDir.xz*.24)/1.85+grad*.085).rgb;
 float bright=pow(abs(a-.44),2.);
 vec3 pool=stone*vec3(.29,.46,.43)*(.43+sh*(1.27+bright*4.))+vec3(.006,.085,.082);
 vec3 col=mix(pool,reflected,clamp(.16+fres*.86,0.,.97));
 vec3 rr=reflect(ray,n);col+=vec3(1.,.93,.72)*sh*pow(max(dot(rr,sun),0.),90.)*1.8;
 color=vec4(haze(col,p),1.);
}
""")
post,pva=full("""
uniform sampler2D imageT,depthT;
uniform float focus;
void main(){
 float dist=.025/(1.00031-texture(depthT,uv).r);
 float blur=clamp(abs(1./dist-1./focus)*4.6,.35,9.);
 vec3 c=texture(imageT,uv).rgb*2.;float w=2.;
 for(int i=0;i<12;i++){
  float a=float(i)*2.4;vec2 off=vec2(cos(a),sin(a))*sqrt((float(i)+.5)/12.)*blur;
  vec3 sampleC=texture(imageT,uv+off/vec2(1280,720)).rgb;
  float lum=dot(sampleC,vec3(.25,.65,.1));float weight=1.+pow(lum,5.)*4.;
  c+=sampleC*weight;w+=weight;
 }
 c/=w;
 float occ=0.;
 for(int j=0;j<10;j++){
  float a=2.4*float(j);
  vec2 off=vec2(cos(a),sin(a))*(4.+float(j)*2.);
  float z=.025/(1.00031-texture(depthT,uv+off/vec2(1280,720)).r);
  float dz=(dist-z)/dist;
  occ+=smoothstep(.012,.045,dz)*(1.-smoothstep(.08,.29,dz));
 }
 c*=1.-occ*.067;
 vec3 ray=normalize((inv*vec4(uv*2.-1.,1.,1.)).xyz);
 vec3 side=normalize(cross(ray,sun));
 float shaft=0.;
 for(int i=0;i<6;i++){
 float k=float(i);vec3 D=vec3(-.6+.58*sin(k*1.4),0.,-3.35+k*.28)-E;
 float d=dot(D,side);
 float a=dot(ray,sun);
 float along=dot(D,ray-sun*a)/(1.-a*a);
 float width=.025+.11*(.5+.5*cos(k*2.1));
 shaft+=exp(-d*d/(width*width))*smoothstep(0.,1.6,dist-along)*smoothstep(.1,1.4,along)*(.7+.25*sin(k+T*.6));
 }
 c+=vec3(1.,.83,.44)*shaft*.081;
 vec2 v=uv-vec2(.23,1.13);
 float rays=0.;
 for(int j=0;j<12;j++){
  vec3 sm=texture(imageT,uv-v*(.052*float(j))).rgb;
  rays+=smoothstep(.51,.94,sm.g);
 }
 c+=vec3(1.,.86,.54)*(.006*rays+.09*exp(-dot(v,v)*5.));
 c=(c-.25)*1.16+.25;
 c=pow(max(c,vec3(.0)),vec3(.96,1.,1.04));
 c+=vec3(.002,.004,.018);
 c*=1.07-.42*dot(uv-.5,uv-.5);
 color=vec4(c,1);}
""")
dust=g.program(vertex_shader='''#version 330
in vec3 pos;uniform mat4 M;uniform float T;out float b;
void main(){vec3 p=pos+.12*vec3(sin(T+pos.z),sin(T*.8+pos.x),cos(T*.6+pos.z));
gl_Position=M*vec4(p,1.);
gl_PointSize=clamp(6./gl_Position.w,2.,12.);
b=(.45+.5*sin(T*1.7+pos.x*30.))*smoothstep(.35,1.8,gl_Position.w);}
''',fragment_shader='''#version 330
in float b;out vec4 color;
void main(){float r=length(gl_PointCoord-.5);color=vec4(1.,.94,.65,b*(1.-smoothstep(.03,.5,r))*.94);}''')
dustva=g.vertex_array(dust,[(g.buffer(rng.uniform([-2,.08,-6],[2,2,4],(175,3)).astype('f').tobytes()),'3f','pos')])
cams=json.load(open('camera.json'))
def frame(i):
 e,t,pr=cams[i];e=np.array(e);t=np.array(t);pr=np.array(pr).reshape(4,4).T;sec=i/24
 g.enable(gl.DEPTH_TEST)
 for flip in [True,False]:
  buf=mirror if flip else scene;buf.use();buf.clear()
  transform=pr@view(e,t)@np.diag([1,-1 if flip else 1,1,1])
  eye=e*[1,-1 if flip else 1,1]
  inv=np.linalg.inv(transform@np.array([[1,0,0,eye[0]],[0,1,0,eye[1]],[0,0,1,eye[2]],[0,0,0,1]]))
  if flip:g.scissor=(0,0,800,325)
  setup(bg,transform,eye,sec);bg['inv'].write(mat(inv));bgva.render(vertices=3)
  objects(obj,transform,eye,sec);g.scissor=None
 refl.use(5);setup(water,transform,e,sec);water['inv'].write(mat(inv));wva.render(vertices=3)
 g.enable(gl.BLEND|gl.PROGRAM_POINT_SIZE);setup(dust,transform,e,sec);dustva.render(mode=gl.POINTS);g.disable(gl.BLEND|gl.PROGRAM_POINT_SIZE)
 g.disable(gl.DEPTH_TEST);out.use();sceneC.use(7);sceneZ.use(8)
 setup(post,transform,e,sec);post['inv'].write(mat(inv));post['focus'].value=1.72+1.4*i/240;pva.render(vertices=3)
 return Image.frombytes('RGB',(W,H),out.read(),'raw','RGB',0,-1)
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):
  a=time.time();frame(i).save(str(i)+'.jpg',quality=96);print(time.time()-a)
