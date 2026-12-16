import numpy as np,json
a=np.array(json.load(open('map.json')))
P=np.argwhere(a)[:,::-1]*512+[-17872,-7104]
def seedpos(seed):
 r=(seed^0xe4bc7e0)*16807%2147483647
 def nexti(k):
  nonlocal r
  r=r*16807%2147483647
  return int(r*4.656612875e-10*k)
 s=[]
 while len(s)<5:
  x,y=nexti(70),nexti(48)
  if a[y,x]:s.append([x*512-17872,y*512-7104])
 return np.array(s)
C=json.load(open('co.json'))
def T(side):
 return [(np.array([x,y]),n) for x,y,n in C if x*side>17920]
F={}
for l in open('free.txt'):
 k,m,h,*r=l.split()
 F[k,int(m),int(h)]=np.array(r,float).reshape(-1,2)
if __name__=='__main__':
 print(len(P),P.min(0),P.max(0))
 s=seedpos(1249563923); print(s+[35840,0])
 print('max and min offsets',np.vstack(list(F.values())).min(0),np.vstack(list(F.values())).max(0))
 for side in [1,-1]:
  print('side',side)
  for t,n in T(side):
   ps=P+[35840*side,0]
   ds=np.linalg.norm(ps-t,axis=1)
   print(n,t,round(min(ds),1),ps[ds.argmin()])
 print('direct main distance', min(np.linalg.norm((P+[35840*side,0])-[x,y],axis=1).min() for side in (1,-1) for x,y,n in C if 'eyespot' in n))
