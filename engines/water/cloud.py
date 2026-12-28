import numpy as np,moderngl as gl
from PIL import Image
import sys,os
g=gl.create_context(standalone=True,backend='egl')
w,h=768,432
fb=g.simple_framebuffer((w,h));fb.use()
tex=g.texture3d((96,96,96),1,np.random.default_rng(441).integers(0,256,(96,96,96),'u1').tobytes())
tex.use(0)
p=g.program(vertex_shader="""#version 330
out vec2 uv;void main(){uv=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);gl_Position=vec4(uv*2.-1.,0,1);}""",fragment_shader="""#version 330
in vec2 uv;uniform sampler3D vol;uniform float t;out vec4 frag;
float n(vec3 p){return texture(vol,p/96.).r-.5;}
float shape(vec3 p){
 p.x-=.23*t;
 float s=length((p-vec3(.06,.16,0))*vec3(1.35,1.25,1.36))-.65;
 s=min(s,length((p-vec3(-.59,-.055,.0))*vec3(1.05,1.45,1.25))-.55);
 s=min(s,length((p-vec3(.64,-.067,.05))*vec3(1.13,1.35,1.3))-.52);
 s=min(s,length((p-vec3(-.18,-.12,.32))*vec3(.82,1.4,1.15))-.52);
 return max(s,-p.y-.43);
}
float density(vec3 p){
 float d=shape(p);
 if(d>.37)return 0.;
 vec3 q=p*3.3+vec3(-.42*t,-.44*t,0.);
 float a=n(q)*.44+n(q*2.23)*.21+n(q*4.6)*.105+n(q*9.3)*.047+n(q*18.)*.024;
 return clamp((a-d-.46*(1.-smoothstep(.0,.69,t)))*6.,0.,1.);
}
void main(){
 vec2 v=uv*2.-1.;v.x*=1.77778;
 vec3 sky=mix(vec3(.75,.898,.95),vec3(.055,.38,.72),uv.y);
 sky+=vec3(1.,.88,.62)*.38*exp(-length(v-vec2(-1.15,.87))*2.3);
 vec3 p=vec3(v.x+.1,v.y-.08,-1.2);
 vec4 cloud=vec4(0);
 vec3 light=normalize(vec3(-.88,1.1,-.28));
 for(int i=0;i<55;i++){
 p.z+=.043;
 float d=density(p);
 if(d>.003){
 float l=density(p+light*.18);
 float lit=clamp(.88-l*.8+(.25+p.y)*.21,0.,1.);
 vec3 c=mix(vec3(.43,.57,.73),vec3(1.14,1.1,1.04),lit);
 float alpha=(1.-exp(-d*.58))*(1.-cloud.a);
 cloud+=vec4(c,1.)*alpha;
 if(cloud.a>.995)break;
 }}
 frag=vec4(cloud.rgb+sky*(1.-cloud.a),1);
}""")
va=g.vertex_array(p,[])
os.makedirs('clouds',exist_ok=True)
for i in range(97):
 p['t'].value=i/96;va.render(vertices=3)
 Image.frombytes('RGB',(w,h),fb.read(),'raw','RGB',0,-1).save('clouds/%03d.jpg'%i,quality=97)
 if i%12==0:print(i,flush=True)
