from world import *
import moderngl as gl,sys,subprocess
from PIL import Image
g=gl.create_context(standalone=True,backend='egl')
W,H=1280,720
buf=g.simple_framebuffer((W,H),samples=4)
resolve=g.simple_framebuffer((W,H))
out=g.simple_framebuffer((W,H))
tex=g.texture((W,H),3);tex.repeat_x=tex.repeat_y=False
target=g.framebuffer(tex)
rng=np.random.default_rng(54)
noise=g.texture((256,256),1,rng.integers(0,256,(256,256),dtype='u1').tobytes());noise.build_mipmaps()
sd=g.depth_texture((2048,2048));sd.repeat_x=sd.repeat_y=False
shadow=g.framebuffer(depth_attachment=sd)
def view(e,t):
 z=unit(e-t);x=unit(np.cross(V(0,0,1),z));y=np.cross(z,x)
 r=np.eye(4);r[:3,:3]=[x,y,z];r[:3,3]=-r[:3,:3]@e;return r
L=np.diag([.075,.075,-.04,1])@view(V(0,3,0),V(-5,-3,-9))
def mat(m):return m.T.astype('f').tobytes()
vs="""#version 330
in vec3 v,n,loc,x,y,z,c;in float fx;uniform float T;uniform mat4 M;
out vec3 P,N,C;out float F;
void main(){
 P=loc+mat3(x,y,z)*v;
 N=normalize(mat3(x/dot(x,x),y/dot(y,y),z/dot(z,z))*n);
 if(fx==3.){
 float a=v.x*9.-T*6.+v.z*1.67;
 P.y+=v.x*.31*sin(a)+.035*sin(2.*a);
 P.z+=.11*v.x*sin(a*.6)-.16*v.x;
 N=normalize(vec3(.8*v.x*cos(a),-1.,.22*sin(a)));
 }
 C=c/255.;F=fx;gl_Position=M*vec4(P,1);}
"""
head="""#version 330
uniform sampler2D noiseT;
uniform vec3 E;uniform float T;
float noise1(vec2 x){return texture(noiseT,x/256.).r;}
float fb(vec2 q){return noise1(q)*.51+noise1(q*2.15)*.27+noise1(q*4.28)*.15+noise1(q*9.2)*.07;}
"""
depth=g.program(vertex_shader=vs,fragment_shader='#version 330\nvoid main(){}')
p=g.program(vertex_shader=vs,fragment_shader=head+"""
uniform vec3 fire[11];uniform mat4 L;uniform sampler2DShadow S;uniform float flash;
in vec3 P,N,C;in float F;out vec4 color;
void main(){
 vec3 n=normalize(N),v=normalize(E-P),c=C;
 vec3 light=normalize(vec3(5,6,9));
 if(F>.5&&F<1.5){
 vec2 uv=abs(n.z)>.68?P.xy*vec2(1.28,2.25):vec2(dot(P.xy,vec2(1.1,1.3)),P.z*2.83);
 vec2 a=uv+vec2(mod(floor(uv.y),2.)*.5,0.);
 float j=noise1(floor(a)+.5);vec2 h=fract(a);
 float edge=min(min(h.x,1.-h.x),min(h.y,1.-h.y)*.56);
 float fine=fb(uv*7.);
 c*=.42+.54*j+.34*fine;
 c*=.65+.35*smoothstep(.005,.037,edge+fine*.014);
 n=normalize(n+.16*(fine-.5)+vec3(.09,.07,.03)*sin(h.y*6.28)*exp(-edge*25.));
 }
 vec3 b=(L*vec4(P+n*.008,1)).xyz*.5+.5;
 float lit=texture(S,b-vec3(0,0,.00036));
 float rim=pow(1.-abs(dot(n,v)),3.);
 vec3 col=c*(vec3(.22,.285,.41)+vec3(.49,.63,.85)*max(dot(n,light),0.)*lit);
 col+=rim*vec3(.15,.245,.34)*(.25+.75*lit);
 vec3 warm=vec3(1.,.44,.12);
 for(int i=0;i<11;i++){
 vec3 r=fire[i]-P;
 float power=(1.26+.18*sin(12.*T+float(i)))/(dot(r,r)+.34);
 col+=power*warm*(c+.085)*(.12+max(dot(n,normalize(r)),0.))*2.6;
 }
 if(F<.5||F>2.5){
 col+=c*warm*max(0.,dot(n,normalize(vec3(-1,-1,1))))*.76;
 col+=rim*vec3(.19,.105,.035);
 }
 if(F>1.5&&F<2.5)col=vec3(1.,.87,.41);
 if(F>3.5)col=vec3(.72,.88,1.);
 col+=flash*warm*.42/(.35+distance(P,vec3(.2,-.25,1.5)));
 float fog=1.-exp(-.029*length(P-E)*(1.+.34*sin(P.z+T*.27)));
 col=mix(col,vec3(.23,.34,.47),fog);
 color=vec4(col,1);}
""")
quad="""#version 330
out vec2 uv;void main(){uv=vec2(gl_VertexID==1?2:0,gl_VertexID==2?2:0);gl_Position=vec4(uv*2.-1.,.999998,1.);}
"""
def screen(src):
 shader=g.program(vertex_shader=quad,fragment_shader=head+'in vec2 uv;out vec4 color;\n'+src);return shader,g.vertex_array(shader,[])
sky,skyva=screen("""
uniform mat4 inv;
void main(){vec3 d=normalize((inv*vec4(uv*2.-1.,1.,1.)).xyz);
 vec2 q=vec2(atan(d.x,d.y),d.z);
 float r=length(d-normalize(vec3(.59,1.,.32)));
 vec3 c=mix(vec3(.41,.54,.65),vec3(.022,.059,.127),smoothstep(-.13,.52,d.z));
 float clouds=fb(q*vec2(4.,12.)+vec2(T*.025,0.));
 c*=.63+clouds*.68;
 c+=vec3(.59,.71,.84)*(.46*exp(-r*6.)+.86*(1.-smoothstep(.054,.057,r)));
 for(int j=0;j<5;j++){
 float i=float(j);float h=fb(vec2(q.x*5.2,i*7.1))*.43-.16-.055*i;
 c=mix(c,vec3(.29,.42,.53)-vec3(.037,.047,.051)*i,1.-smoothstep(h-.005,h,d.z));
 }
 color=vec4(c,1);}
""")
post,postva=screen("""
uniform sampler2D img;uniform vec3 fires[11];uniform vec2 impact;uniform float burst;
void main(){
 vec3 c=texture(img,uv).rgb;
 vec2 a=uv*vec2(1.7778,1.);
 for(int i=0;i<11;i++){
 vec3 f=fires[i];if(f.z<=0.)continue;
 vec2 r=a-f.xy*vec2(1.7778,1.);
 float d=length(r)*f.z;
 c+=vec3(1.,.37,.052)*(.4*exp(-d*2.)+.9*exp(-d*12.));
 }
 c+=vec3(1.,.49,.13)*burst*exp(-length(a-impact*vec2(1.7778,1.))*12.);
 float mist=fb(uv*vec2(4.,7.)+vec2(-.32*T,T*.11));
 c+=vec3(.13,.17,.21)*smoothstep(.32,.85,mist)*(1.-uv.y);
 c=(c-.26)*1.19+.235;
 c*=1.06-.68*dot(uv-.5,uv-.5);
 c+=vec3(.012,.016,.033)+.023*(fract(sin(dot(gl_FragCoord.xy,vec2(12.91,7.43)))*4375.5)-.5);
 color=vec4(c,1.);}
""")
parts={}
for k,a in shapes.items():
 vb=g.buffer(a.astype('f').tobytes());ib=g.buffer(reserve=16*4*1024)
 va={h:g.vertex_array(h,[(vb,'3f 3f','v','n'),(ib,'3f 3f 3f 3f 3f 1f/i','loc','x','y','z','c','fx')],skip_errors=True) for h in [p,depth]}
 parts[k]=(ib,va)
p['L'].write(mat(L));p['fire'].write(np.array(lights,'f').tobytes());p['S'].value=1;post['img'].value=2
sparks=rng.uniform(0,1,(90,5))
def frame(i):
 t=i/24;e,tgt,items=animate(t)
 f=1.47 if t<4 else 1.77 if t<8 else 1.65
 proj=np.array([[f*9/16,0,0,0],[0,f,0,0],[0,0,-1.002,-.1],[0,0,-1,0]])
 age=min([t-a for a in [9.10,10.70] if a<=t] or [90])
 burst=exp(-age*14)
 e[2]+=.046*burst*cos(age*55)
 M=proj@view(e,tgt)
 center=V(.18,-.255,1.67)
 def screenpos(v):
  q=M@np.r_[v,1];return [q[0]/q[3]*.5+.5,q[1]/q[3]*.5+.5,q[3]]
 if age<.55:
  for a,b,c,d,j in sparks:
   if age>j*.45+.07:continue
   speed=V(a-.5,b-.5,c-.18)*7
   point=center+speed*age-V(0,0,6)*age*age
   rod(point,point-speed*.026,.006,'ff8528',2)
 for j,firepos in enumerate(lights):
  for a,b,c,d,h in sparks[:9]:
   z=(h+t*.69+j*.173)%1
   ball(firepos+V(.37*z+.13*sin(t*5+j+a*7),b*.2,z*.97),(.011,.011,.034),'ffca5a',I,2)
 for k,v in items.items():
  if v:parts[k][0].write(np.array(v,'f').tobytes())
 def geo(sh,m):
  sh['M'].write(mat(m));sh['T'].value=t
  for k,v in items.items():
   if v:parts[k][1][sh].render(instances=len(v))
 g.enable(gl.DEPTH_TEST);shadow.use();shadow.clear();geo(depth,L)
 sd.use(1);noise.use(0);buf.use();buf.clear()
 for h in [sky,p,post]:
  if 'E' in h:h['E'].value=tuple(e)
  if 'T' in h:h['T'].value=t
 sky['inv'].write(mat(np.linalg.inv(proj@view(V(0,0,0),tgt-e))));skyva.render(vertices=3)
 p['flash'].value=burst;geo(p,M)
 g.copy_framebuffer(target,buf);g.disable(gl.DEPTH_TEST);out.use();tex.use(2)
 post['fires'].write(np.array([screenpos(x) for x in lights],'f').tobytes())
 post['impact'].value=screenpos(center)[:2];post['burst'].value=burst;postva.render(vertices=3)
 return Image.frombytes('RGB',(W,H),out.read(),'raw','RGB',0,-1)
if __name__=='__main__':
 if sys.argv[1:]:
  for i in map(int,sys.argv[1:]):frame(i).resize((640,360)).save(str(i)+'.jpg',quality=95)
 else:
  proc=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - -c:v libx264 -preset veryfast -crf 15 -threads 3 -pix_fmt yuv420p scene.mp4'.split(),stdin=subprocess.PIPE)
  for i in range(288):
   proc.stdin.write(frame(i).tobytes())
   if i%24==0:print(i,flush=True)
  proc.stdin.close();sys.exit(proc.wait())
