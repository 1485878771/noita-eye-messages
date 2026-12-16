from geom import *
a=np.loadtxt('portal.txt',usecols=(0,2,3,4,5,10,11))
b,m,h,ax,d,x,y=a.T
b=b.astype(int)
f=np.isin(h,[1,3,6,10,15,30,60])
hit=(abs(x)<=15)&(abs(y)<=15)
def stat(j):
 t=np.bincount(b[j],minlength=1999)
 return [int(t[0])]+[(round(float(c.mean()),3),int((c>=t[0]).sum()))for c in [t[1:1000],t[1000:]]]
for orig in [True,False]:
 for off in [0,1]:
  r=(f==orig)&(ax==off)
  for rad in [32,64,96,128]:
   print(orig,off,rad,stat(r&(d<=rad)))
  print(orig,off,'square',stat(r&hit))
print('square all',stat((ax==0)&hit))
for line in open("portal.txt"):
 if not line.startswith('0 '):break
 s=line.split()
 if s[4]=='0' and max(abs(float(x))for x in s[-2:])<=15:print(line.strip())
