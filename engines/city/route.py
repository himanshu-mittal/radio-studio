import numpy as np,json
sites=np.array([[0,0],[194,-191],[660,516]])
keys=np.array([[-314,-99,228,-46,-24,81],[-137,-280,251,-25,-10,61],[-16,-359,196,99,-114,27],[123,-425,162,190,-210,16],[337,-376,132,200,-186,19],[411,-226,124,335,-42,21],[437,-42,149,606,425,19],[505,142,118,660,516,17],[581,307,72,660,516,15],[681,421,30,660,520,12]],float)
def pose(f):
 t=f*9/647;i=min(int(t),8);t-=i
 a,b,c,d=keys[np.clip(np.arange(i-1,i+3),0,9)]
 p=b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(-a+3*b-3*c+d)))
 return p[:3],p[3:]
if __name__=='__main__':
 B=[[300,250,-2,4500,4500,3.75,'819363']]
 for i,(dx,dy) in enumerate(sites):
  for row in json.load(open(str(i)+'.json')):
   x,y,z,w,d,h,c,*leaf=row
   if w>500 or d>500:
    if w>1000:continue
    w=min(w,257);d=min(d,225)
   elif i==2 and (abs(x)>143 or abs(y)>140):continue
   row[0]+=int(dx);row[1]+=int(dy)
   B.append(row)
 rng=np.random.default_rng(32)
 R=rng.uniform
 for x in range(-800,1700,60):
  for y in range(-940,1650,60):
   if any(abs(x-a)<184 and abs(y-b)<170 for a,b in sites):continue
   if x%240==0:B.append([x-29,y,0,10,60,.1,'4d5456'])
   if (y+940)%240==0:B.append([x,y-29,-.02,60,10,.1,'4d5456'])
   for k in range(3):
    h=R(5,14)
    B.append([x+R(-23,23),y+R(-23,23),h*.4,h,h,h,'56733e',1])
   if R(0,1)<.28:continue
   h=R(8,37)*(2.6 if R(0,1)<.16 else 1)
   if min(np.linalg.norm(pose(f)[0][:2]-[x,y]) for f in range(0,648,24))<145:h*=.32
   w=R(21,41)
   B.append([x,y,h/2,w,29,h,str(rng.choice(['bcb39e','bfbbb0','d7c8af','a69d85','859798']))])
   B.append([x,y,h+1,w*.42,12,2,'e3d6bc'])
 for j in range(1900):
  x,y=R(-295,910),R(-415,715)
  if any(abs(x-a)<155 and abs(y-b)<147 for a,b in sites):continue
  h=R(4,13);B.append([x,y,h*.4,h,h,h,"537344",1])
 json.dump(B,open('city.json','w'))
 json.dump([list(np.hstack(pose(f))) for f in range(648)],open('path.json','w'))
