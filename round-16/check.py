import numpy as np,json,csv
from itertools import combinations
R=json.load(open('patterns.json'))
E={a[0].upper()+a[-1]:b[1:] for a,b in json.load(open('eyes.json')).items()}
def read(p):return list(csv.DictReader(open(p+'.csv')))
# For all placements simultaneously project out unknown per-letter and phase values.
# The remaining equations form a matrix with three common unknowns and one RHS per placement.
def constraints(s,p):
 n=len(s); rows=np.arange(n)
 m=np.zeros((n,max(s)+1+p+n),np.int64)
 m[rows,s]=1;m[rows,max(s)+1+rows%p]=1;m[:,-n:]=np.eye(n,dtype=np.int64)
 i=0
 for j in range(m.shape[1]-n):
  t=np.flatnonzero(m[i:,j])
  if len(t)==0:continue
  t=i+t[0];m[[i,t]]=m[[t,i]]
  m[i]=m[i]*pow(int(m[i,j]),-1,83)%83
  m[i+1:]=(m[i+1:]-m[i+1:,j,None]*m[i])%83;i+=1
 return m[i:,-n:]
inv=np.array([0]+[pow(v,-1,83) for v in range(1,83)])
def solve(s,p):
 n=len(s)
 labels=[(id,j) for id,e in E.items() for j in range(2,len(e)-n+1)]
 rows=np.array([E[id][j-2:j+n] for id,j in labels],dtype=np.int64)
 a=np.stack((rows[:,1:-1],rows[:,:-2],np.tile(np.arange(n),(len(rows),1)),rows[:,2:]),axis=2)
 b=(constraints(s,p)@a)%83
 for j in range(3):
  if b.shape[1]==0:break
  w=b[:,:,j]!=0
  ids=np.flatnonzero(w.any(1));r=w.argmax(1)[ids]
  pivot=b[ids,r]*inv[b[ids,r,j],None]%83
  b[ids]=(b[ids]-b[ids,:,j,None]*pivot[:,None,:])%83
 accepted=~np.any(b[:,:,3],axis=1)
 return {z for z,ok in zip(labels,accepted) if ok}
out=[]
for p in range(1,9):
 for n in (16,20,24,28,32,36,52):
  a=solve(R[0][8][-n:],p)
  row=next(r for r in read('context') if int(r['period'])==p and int(r['length'])==n)
  assert len(a)==int(row['fit']),(n,p,len(a),row)
  if n==24:
   next4=solve(R[0][8][-28:],p)
   assert not any((k,j-4) in next4 for k,j in a if j>=6)
   assert sum(j>=6 for k,j in a)==int(row['extendable'])
   assert int(row['extend_plus4'])==0
  if n==24:out.extend((p,k,j+1,j+24)for k,j in sorted(a))
with open('candidates.csv','w')as f:
 w=csv.writer(f);w.writerow(['period','row','start','end','extended28'])
 for row in out:w.writerow([*row,("no_context" if row[2]<7 else "no")])
print('Independent mod-83 elimination agrees for all 56 length/period groups')
print('24-letter candidates:',len(out),'28-letter survivors: 0')
assert len(out)==1582 and sum(t[2]>=7 for t in out)==1511
for p in ['keys','crib']:
 data=read(p)
 print(p,{k:sum(int(r[k])for r in data) for k in list(data[0].keys())[2:5]})
print('G9 full exact test layouts',sum(int(r['total'])for r in read('crib') if r['family']=='1'))
assert sum(int(r['complete'])for r in read('crib'))==0
assert sum(int(r['tests'])for r in read('keys'))==2317360
assert min(int(r['minimum_all'])for r in read('keys'))==49
assert sum(int(r['all9_le32'])for r in read('keys'))==0
assert sum(int(r['first5_le32'])for r in read('keys'))==26
for j in (16,20,24,28):
 print('length',j, [sum(int(x[h])for x in read('context')if int(x['length'])==j)for h in ['total','fit','extendable','extend_plus4']])
# Directly cross-check minimum-bound witnesses. No use of C++ code.
for t in read('keys'):
 m=int(t['mode']);j=int(t['key'])
 key=R[m][j-1] if j<13 else sum(R[m],[])
 if int(t['dir']):key=key[::-1]
 off=int(t['offset']);a=int(t['feedback'])
 per=[set()for _ in range(32)]
 for row in E.values():
  for i in range(1,len(row)):
   per[key[(i+off)%len(key)]].add((row[i]-a*row[i-1])%83)
 assert max(map(len,per))==int(t['minimum_all'])
print('39 bound witnesses checked')

# Onset where one or both prior ciphertext symbols are unavailable:
# ignore the first two output constraints (a relaxation), test the remaining 26.
for p in range(1,9):
 z=solve(R[0][8][-26:],p)
 print('edge cases with 26 observed letters',p,sorted((k,j) for k,j in z if j in (2,3)))
