import numpy as np,wave
w=wave.open('raw.wav','rb')
hz=w.getframerate()
a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float).reshape(-1,2)/32768
def peak(t):
 start=int((t-.22)*hz)
 return (start+abs(a[start:start+int(.4*hz)]).max(axis=1).argmax())/hz
p,q=peak(8.5),peak(10.5);print('sync',p,q)
t=np.arange(len(a))/hz
pos=np.interp(t,[0,4,7.4,9.1,10.7,12],[0,4,7.4,p,q,12])
gain=np.interp(t,[0,1,3.6,4.1,8,8.9,9.3,10.5,11,11.6,12],[0,19,19,10,10,4,4,4,4,7,0])
a=np.stack([np.interp(pos,t,col) for col in a.T],axis=1)
with wave.open('gate.wav','wb') as out:
 out.setparams(w.getparams());out.writeframes((np.tanh(a*gain[:,None])*30000).astype('<i2').tobytes())
