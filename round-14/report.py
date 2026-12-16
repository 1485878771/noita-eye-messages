from geom import *
r=np.loadtxt('extra.txt',usecols=(0,2,3,4,5,6,7,8,9,10,11))
b=r[:,0].astype(int)
def report(m,txt):
 c=np.bincount(b[m],minlength=1999)
 print(txt,c[0],[(float(s.mean().round(3)),np.quantile(s,[.025,.975]).tolist(),int((s>=c[0]).sum())) for s in (c[1:1000],c[1000:])])
for k,s in enumerate(['eater','music','tele','dragon']):
 report(r[:,3]==k,s)
report(r[:,3]>=4,'passenger')
report(r[:,3]<2,'music+eater')
report(r[:,3]<4,'all except passenger')
for k in [0,1,2,3]:
 report((r[:,3]<4)&(r[:,1]==k),'mode '+str(k))
d=np.full(1999,100.)
m=r[:,3]<2
np.minimum.at(d,b[m],r[m,4])
print('best in music + eater', d[0],(d[1:1000]<=d[0]).sum(),(d[1000:]<=d[0]).sum())
