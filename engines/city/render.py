from route import *
import moderngl as gl,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
g=gl.create_context(standalone=True,backend='egl')
W,H=1280,720
fb=g.simple_framebuffer((W,H),samples=4)
out=g.simple_framebuffer((W,H))
depth=g.depth_texture((3072,3072));depth.repeat_x=depth.repeat_y=False
shadow=g.framebuffer(depth_attachment=depth)
g.enable(gl.DEPTH_TEST)
vs="""#version 330
in vec3 v,n,center,size,col;
out vec3 P,N,C;
uniform mat4 M;
void main(){P=center+size*v;N=n;C=col;gl_Position=M*vec4(P,1);}
"""
fs="""#version 330
in vec3 P,N,C;
out vec4 color;
uniform mat4 L;
uniform sampler2DShadow S;
uniform vec3 eye;
float hash(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
void main(){
 vec3 l=normalize(vec3(-.68,-.54,.63));
 vec3 uv=(L*vec4(P+N*.45,1)).xyz*.5+.5;
 float sh=texture(S,uv-vec3(0,0,.00022));
 vec3 ray=P-eye;
 vec3 c=C;
 if(abs(N.z)<.01 && P.z>1. && C.g>.26){
 float u=P.x+P.y;
 vec2 grid=vec2(u/2.35,P.z/(C.r<.23?4.3:3.4));
 float r=hash(floor(grid));
 vec2 a=fract(grid);
 if(C.b>C.r+.08){
 c=mix(c,vec3(.94,.74,.5),r>.96?.71:.0);
 c+=.12*r+.09*sin(u*.08);
 if(a.x<.048||a.y<.06)c*=.53;
 }else if(C.r<.86 && C.r>.48 && a.x>.19 && a.x<.81 && a.y>.31 && a.y<.85)c*=.53+.25*r;
 }
 vec3 lit=c*(vec3(.45,.54,.66)+vec3(.85,.68,.43)*max(dot(l,N),0.)*sh);
 if(C.b>C.r+.12 && N.z>.9)lit+=.13*vec3(.7,.95,1.)*(1.+sin(P.y*7.+sin(P.x*1.7))*.25);
 float fog=1.-exp(-length(ray)*.0015);
 vec3 haze=mix(vec3(1.,.82,.65),vec3(.55,.77,.86),smoothstep(-.02,.24,normalize(ray).z));
 color=vec4(mix(lit,haze,fog),1);
}"""
p=g.program(vertex_shader=vs,fragment_shader=fs)
d=g.program(vertex_shader=vs,fragment_shader='#version 330\nvoid main(){}')
def unit(x):return x/np.linalg.norm(x)
def view(e,t):
 z=unit(e-t);x=unit(np.cross([0,0,1],z));y=np.cross(z,x)
 m=np.eye(4);m[:3,:3]=[x,y,z];m[:3,3]=-m[:3,:3]@e
 return m
def mat(m):return m.T.astype('f').tobytes()
a=np.array([308,100,0])
L=np.diag([1/910,1/910,-1/1800,1])@view(a,a+[.68,.54,-.63])
p['L'].write(mat(L))
def draw(prog,m):
 prog['M'].write(mat(m))
 for va,count in vas[prog]:va.render(instances=count)
vas={p:[],d:[]}
rows=json.load(open('city.json'))
for k in range(2):
 ar=np.array([r[:6]+[v/255 for v in bytes.fromhex(r[6])] for r in rows if len(r)==7+k],'f')
 vb=g.buffer(open('mesh'+str(k),'rb').read());ib=g.buffer(ar.tobytes())
 for prog in vas:
  va=g.vertex_array(prog,[(vb,'3f 3f','v','n'),(ib,'3f 3f 3f/i','center','size','col')],skip_errors=True)
  vas[prog].append((va,len(ar)))
shadow.use();shadow.clear();draw(d,L);depth.use()
proj=np.array([[4/3,0,0,0],[0,64/27,0,0],[0,0,-1.0004,-1],[0,0,-1,0]])
sky=g.program(vertex_shader="""#version 330
out vec2 uv;
void main(){uv=vec2(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1);gl_Position=vec4(uv,.999999,1);}""",fragment_shader="""#version 330
in vec2 uv;uniform mat4 inv;out vec4 color;
void main(){vec3 dir=normalize((inv*vec4(uv,1,1)).xyz);
vec3 c=mix(vec3(1.,.82,.65),vec3(.49,.73,.88),smoothstep(-.02,.24,dir.z));
color=vec4(c,1);}""")
sv=g.vertex_array(sky,[])
font=lambda n,b='':ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+b+'.ttf',n)
big=font(39,'-Bold');small=font(15,'-Bold')
gold='#ffcc78'
def point(a):return tuple((np.array([1129,575])+a[:2]*[.123,-.123]).astype(int))
def frame(f):
 e,t=pose(f)
 fb.use();fb.clear(1,.82,.65);p['eye'].value=tuple(e);sky["inv"].write(mat(np.linalg.inv(proj@view(np.zeros(3),t-e))));sv.render(vertices=3);draw(p,proj@view(e,t));g.copy_framebuffer(out,fb)
 im=Image.frombytes('RGB',(W,H),out.read(), 'raw','RGB',0,-1)
 dr=ImageDraw.Draw(im,'RGBA')
 for y in range(170):dr.line((0,719-y,W,719-y),fill=(4,17,30,int(215*(1-y/170)**1.4)))
 i=0 if f<167 else 1 if f<373 else 2
 dr.text((56,592),'G U R U G R A M     /     0%d     •     SECTOR %s'%(i+1,'65' if i==2 else '67'),gold,small)
 dr.text((53,617),['Ireo Victory Valley','M3M Urbana',('Approaching Worldmark' if f<465 else 'Worldmark')][i],'white',big)
 dr.rounded_rectangle((1060,480,1250,666),20,(9,26,36,182))
 dr.line([point(pose(j)[0]) for j in range(0,648,5)],fill='#a5b4b9',width=2)
 dr.line([point(pose(j)[0]) for j in range(0,f+1,4)]+[point(e)],fill=gold,width=3)
 for j,v in enumerate(sites):
  x,y=point(v);dr.ellipse((x-4,y-4,x+4,y+4),gold if i==j else 'white');dr.text((x-20,y-21),'0'+str(j+1),gold if i==j else 'white',small)
 x,y=point(e);dr.ellipse((x-5,y-5,x+5,y+5),'white',outline='#154052')
 return im
if len(sys.argv)>1:
 for f in map(int,sys.argv[1:]):frame(f).resize((480,270)).save(str(f)+'.jpg',quality=94)
else:
 enc=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - -c:v libx264 -threads 3 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart Gurugram.mp4'.split(),stdin=subprocess.PIPE)
 for f in range(648):
  enc.stdin.write(frame(f).tobytes())
  if f%48==0:print(f,flush=True)
 enc.stdin.close();sys.exit(enc.wait())
