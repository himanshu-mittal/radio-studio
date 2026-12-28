import * as T from 'three'
import fs from 'node:fs'
const curve=p=>new T.CatmullRomCurve3(p.map(a=>new T.Vector3(...a)))
const dolly=curve([[-.32,.56,4.85],[.08,.36,3.3],[.51,.33,1.7],[.44,.57,.35],[-.13,.88,-1.25]])
const target=curve([[.8,.17,1.25],[.35,.2,-.6],[-.18,.36,-2.55],[-.42,.64,-3.6],[.15,.88,-5.6]])
const points=[]
for(let i=0;i<240;i++){
 let t=i/239;t=t*.68+.32*t*t*(3-2*t)
 const camera=new T.PerspectiveCamera(50,16/9,.025,80)
 camera.position.copy(dolly.getPointAt(t));camera.lookAt(target.getPoint(t));camera.updateMatrixWorld()
 points.push([camera.position.toArray(),target.getPoint(t).toArray(),camera.projectionMatrix.elements])
}
fs.writeFileSync('camera.json',JSON.stringify(points))
