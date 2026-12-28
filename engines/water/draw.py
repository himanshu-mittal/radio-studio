import moderngl as gl,numpy as np,json,sys,math,random,os
from PIL import Image,ImageDraw,ImageFont
W,H=1280,720
g=gl.create_standalone_context(backend='egl')
fb=g.simple_framebuffer((W,H));fb.use()
env=Image.open('../../engines/forest/mossy_forest.jpg').convert('RGB')
sky=g.texture(env.size,3,env.tobytes());sky.build_mipmaps();sky.use(0)
noise=g.texture((512,512),1,np.random.default_rng(88).integers(0,256,(512,512),'u1').tobytes());noise.build_mipmaps();noise.use(1)
screen=g.texture((W,H),3);buf=g.framebuffer(screen)
p=g.program(vertex_shader="""#version 330
in vec3 pos,nor;in vec2 tex; uniform mat4 M; uniform vec3 C;uniform int mode;uniform vec3 center;uniform float r,h;
out vec2 uv;out vec3 N,P;
void main(){
 uv=tex; N=nor; P=pos;
 if(mode==0)gl_Position=vec4(pos.xy,0,1);
 if(mode==1)gl_Position=M*vec4(pos,1);
 if(mode==2){P=center+r*pos*vec3(1,h,1);N=nor/vec3(1,h,1);gl_Position=M*vec4(P,1);}
 if(mode==3){gl_Position=vec4(center.xy+pos.xy*r*vec2(.5625,1),-pos.z*.5,1);}
}""",fragment_shader="""#version 330
uniform sampler2D sky,grain,bg;uniform vec3 center,C;uniform float r,h,sun,t,tilt,blur;uniform int mode;
in vec3 N,P;in vec2 uv;out vec4 col;
vec3 env(vec3 d,float lod){return textureLod(sky,vec2(.484+atan(d.x,-d.z)*.159155,.5-asin(clamp(d.y,-1.,1.))*.31831),lod).rgb;}
float n(vec2 a){return textureLod(grain,a/512.,0.).r;}
void main(){
 vec2 st=gl_FragCoord.xy/vec2(1280,720),q=(st-.5)*vec2(1.778,1.);
 vec3 c;vec3 V=normalize(C-P),nn=normalize(N);vec3 L=normalize(vec3(-.65,.84,.26));
 if(mode==0){
 vec3 d=normalize(vec3(q.x,q.y*cos(tilt)+sin(tilt),q.y*sin(tilt)-cos(tilt)));
 c=env(d,blur);
 c=mix(c*vec3(.66,.87,.94),c*vec3(1.22,1.09,.83),sun);
 c+=vec3(1,.83,.51)*sun*.38*exp(-4.*length(q-vec2(-.52,.32)));
 }else if(mode==1){
 if(nn.y<0.)nn=-nn;
 float a=abs(uv.y-.5);
 float x=uv.x-.33*a+.17*a*a+.002*sin(a*33.+uv.x*71.);
 float v=abs(fract(x*16.)-.5);
 float ridge=exp(-v*42.)*(1.-a)+exp(-a*100.);
 float f=n(uv*vec2(720,260)),j=n(uv*vec2(170,90));
 float lines=exp(-abs(fract(145.*x+j*.15)-.5)*10.);
 float light=clamp(.8+.35*sin(P.x*8.+t*.62+P.z*3.)+.22*cos(P.z*11.+t*.32)+.16*n(P.xz*6.),.25,1.25);
 c=mix(vec3(.023,.205,.084),vec3(.42,.71,.069),.22+.46*sun+.13*j+.08*f);
 c*=.7+.27*dot(nn,vec3(-.5,.6,-.5))+.16*f+.09*lines;
 c+=vec3(.33,.34,.1)*ridge;
 c*=light;c+=vec3(.13,.19,.16)*pow(1.-max(0.,dot(nn,V)),2.);
 vec2 z=(P.xz-center.xz)/max(.0001,r);
 c*=1.-.68*exp(-1.52*dot(z,z));
 c+=vec3(.83,.99,.22)*exp(-10.*dot(z-vec2(.45,.28),z-vec2(.45,.28)));
 }else{
 if(mode==3){V=vec3(0,0,1);nn=normalize(P);}
 if(dot(V,nn)<0.)discard;
 float d=dot(nn,V);vec3 R=reflect(-V,nn);
 vec3 a=texture(bg,st-nn.xy*min(.13,r*.66)).rgb;
 vec3 b=env(R,2.2)*1.4;
 if(mode==3)b=mix(vec3(.05,.22,.38),vec3(1),smoothstep(-.25,.45,R.y));
 c=a*(.29+.68*d)+b*(.16+.72*pow(1.-d,2.));
 c+=vec3(.8,.98,1.)*(pow(max(dot(R,L),0.),32.)+.68*pow(max(dot(R,normalize(vec3(.35,-.6,.5))),0.),12.));
 c+=vec3(.8,1.,1.)*.63*pow(1.-d,6.);
 }
 col=vec4(c*(1.-.24*dot(q,q)),1.);
}""")
for i,k in enumerate(['sky','grain','bg']):p[k].value=i
def vao(b):return g.vertex_array(p,[(g.buffer(b),'3f 3f 2f','pos','nor','tex')])
quad=vao(np.array([[-1,-1]+[0]*6,[3,-1]+[0]*6,[-1,3]+[0]*6],'f'))
leaf,drop=[vao(open(k+'.mesh','rb').read()) for k in ('leaf','bead')]
cam=json.load(open('camera.json'));anchor=list(cam['anchor'])
def setp(**kw):
 for k,v in kw.items():p[k].value=v
def smooth(t,a,b):
 x=min(1,max(0,(t-a)/(b-a)));return x*x*(3-2*x)
def snap():return Image.frombytes('RGB',(W,H),fb.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
def savebg():
 g.copy_framebuffer(buf,fb);screen.use(2);fb.use()
def render(t):
 fb.use();fb.clear();g.disable(gl.DEPTH_TEST)
 second=t>60
 s=t-(68.3 if second else 6.33)
 sun=smooth(t,73,76) if second else smooth(t,13,16)
 r=.152*(1-smooth(t,81.98 if second else 15.85,83.87 if second else 19.92))
 age=t-69.75
 fall=max(0,-age)*3 if second else 0
 h=.84+(.2*math.sin(age*27)*math.exp(-age*3) if second and age>0 else 0)
 C,M=cam['cams'][max(0,round(s*24))]
 p['M'].write(np.array(M,'f').tobytes())
 setp(C=tuple(C),t=t,sun=sun,mode=0,r=r,h=h,center=tuple(anchor),tilt=.16+.04*math.sin(s*.43),blur=6.25)
 quad.render()
 g.enable(gl.DEPTH_TEST)
 setp(mode=1);leaf.render()
 if r>.0005:
  savebg();setp(mode=2,center=(anchor[0],anchor[1]+r*h*.76+fall,anchor[2]));drop.render()
 return snap()
def canopy(t):
 fb.use();fb.clear();g.disable(gl.DEPTH_TEST)
 u=smooth(t,25,35) if t<40 else 1.-smooth(t,54,61)
 setp(mode=0,sun=float(t<40),tilt=.08+u*1.28,blur=1.12)
 quad.render();return snap()
if __name__=='__main__':
 for t in [7,16,19,26,30,34]: (render(t) if t<25 else canopy(t)).save(str(t)+'.jpg',quality=95)
