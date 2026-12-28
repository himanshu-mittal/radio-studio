import * as T from 'three'
import fs from 'node:fs'
const g=new T.PlaneGeometry(1,1,220,84),p=g.attributes.position,st=g.attributes.uv
function leaf(u,v){
 let a=2*u-1,b=2*v-1
 let w=.535*Math.pow(Math.max(.001,1-a*a),.86)*(1-.19*a)
 let x=a*1.34,z=b*w*(1+.028*Math.sin(24*a+b*4))
 let y=.08-.14*x-.14*x*x+.04*Math.sin(x*4)-.18*Math.abs(z)-.35*z*z+.015*Math.sin(14*x-8*Math.abs(z))*b*b
 return new T.Vector3(x,y,z)
}
for(let i=0;i<p.count;i++){let a=leaf(st.getX(i),st.getY(i));p.setXYZ(i,a.x,a.y,a.z)}
g.computeVertexNormals()
function save(geom,name){
 const a=geom.toNonIndexed().attributes
 let out=new Float32Array(a.position.count*8)
 for(let i=0;i<a.position.count;i++)out.set([...new T.Vector3().fromBufferAttribute(a.position,i).toArray(),...new T.Vector3().fromBufferAttribute(a.normal,i).toArray(),a.uv.getX(i),a.uv.getY(i)],i*8)
 fs.writeFileSync(name,Buffer.from(out.buffer))
}
save(g,'leaf.mesh');save(new T.SphereGeometry(1,72,48),'bead.mesh')
const anchor=leaf(.544,.65),camera=new T.PerspectiveCamera(34,16/9,.025,60)
const cams=[]
for(let i=0;i<=960;i++){
 let t=i/24,zoom=1-.28*Math.min(1,t/12)+.04*Math.sin(t*.4)
 camera.position.set(zoom*(.42*Math.cos(.22*t)-.15),zoom*(.89+.13*Math.sin(.2*t)),zoom*1.65)
 camera.lookAt(anchor.clone().add(new T.Vector3(.035*Math.sin(.35*t),.095+.012*Math.sin(1.2*t),0)))
 camera.updateMatrixWorld()
 const m=new T.Matrix4().multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse)
 cams.push([camera.position.toArray(),m.elements])
}
fs.writeFileSync('camera.json',JSON.stringify({anchor:anchor.toArray(),cams}))
