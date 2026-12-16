from model import *
from flask import starting
from collections import Counter,defaultdict
import numpy as np,csv
from scipy.spatial import cKDTree
data=np.loadtxt('cases.txt',dtype=np.int64)
X=data[:,1:11];Y=data[:,11:]
C=[list(map(int,l.split())) for l in open('candidates.txt')]
assert len(C)==len(X)==100000
keys=[tuple(x) for x in X]
counts=Counter(keys)
te=np.array([i for i,k in enumerate(keys) if counts[k]==1][-20000:])
hold=set(te)
tr=np.array([i for i in range(len(X)) if i not in hold])
assert not set(map(tuple,X[tr])).intersection(map(tuple,X[te]))
def canon(r):return tuple(sorted(r[:3])),tuple(sorted(r[3:]))
def tag(s):return hashlib.sha256(('eye-blind:'+str(s)).encode()).digest()[:8]
print('train/test',len(tr),len(te),'duplicate rows',sum(counts[k]>1 for k in keys))
n=[];p=[];f=[];hidden=[];details=defaultdict(list)
with open('audit.csv','w') as o:
 w=csv.writer(o);w.writerow(['index','split','true_seed','E1_x','E1_y','E2_x','E2_y','E3_x','E3_y','E4_x','E4_y','E5_x','E5_y','LC','AP','seeds','flask','filtered','recipe_pairs','filtered_pairs'])
 for i,(d,group) in enumerate(zip(data,C)):
    seed=int(d[0]);z=keys[i]
    assert seed in group and all(eyes(s)==z for s in group)
    a={s:alchemy(s) for s in group}
    assert a[seed]==tuple(Y[i])
    mat=starting(seed)
    sub=[s for s in group if starting(s)==mat]
    assert seed in sub
    q=[len(set(canon(a[s]) for s in g)) for g in [group,sub]]
    n.append([len(group),len(sub),*q,int(tag(seed)==tag(group[0]))])
    p.append(a[group[0]]);f.append(a[sub[0]])
    hidden.append(len(set(zip(z[::2],z[1::2])))<5)
    details[mat].append(len(sub))
    w.writerow([i,'test' if i in hold else 'train',seed,*[v for pt in coords(z) for v in pt],*[','.join(materials[j] for j in a[seed][k:k+3]) for k in (0,3)],' '.join(map(str,group)),mat,' '.join(map(str,sub)),*q])
n=np.array(n);hidden=np.array(hidden)
print('overlapping',sum(hidden))
for name,ix in [('full',np.arange(100000)),('test',te),('distinct',np.where(~hidden)[0])]:
 for j in [0,1]:
    nn=n[ix,j];print(name,'flask',j,'N',len(ix),'unique seeds',sum(nn==1),'unique pair',sum(n[ix,j+2]==1),'up to 3/5/10',sum(nn<=3),sum(nn<=5),sum(nn<=10),'mean',nn.mean(),'p50 p95 max',np.quantile(nn,[.5,.95,1]))
print('independent synthetic tag matched',sum(n[te,4]))
for mat,g in sorted(details.items()):print(mat,len(g),g.count(1),round(g.count(1)/len(g),5))
def score(title,pr):
 both=np.ones(len(te),dtype=bool)
 for off in [0,3]:
    x=pr[:,off:off+3];t=Y[te,off:off+3]
    hits=(x[:,:,None]==t[:,None,:]).any(2).sum(1)
    both&=hits==3
    print(title,'LC' if off==0 else 'AP','hits',np.bincount(hits,minlength=4),'mean',hits.mean())
 print(title,'both',both.sum())
score('min',np.array(p)[te])
score('min+flask',np.array(f)[te])
frequent=np.hstack([np.bincount(Y[tr,i:i+3].flatten(),minlength=48).argsort()[-3:] for i in [0,3]])
score('frequency',np.tile(frequent,(len(te),1)))
query=cKDTree(X[tr]/np.tile([70,48],5))
indices=tr[query.query(X[te]/np.tile([70,48],5),k=200,workers=5)[1]]
score('nearest',Y[indices[:,0]])
def pick(probs):
 out=[]
 for off in (0,48):
    a=probs[:,off:off+48]
    liquid=np.argsort(a[:,:30],axis=1)[:,-3:]
    solid=a[:,30:].argmax(1)+30
    r=np.arange(len(a));liquid[:,0]=np.where(a[r,solid]>a[r,liquid[:,0]],solid,liquid[:,0])
    out.append(liquid)
 return np.hstack(out)
V=np.zeros((len(Y),96),dtype=np.float32)
V[np.arange(len(Y))[:,None],Y+[0,0,0,48,48,48]]=1
score('200NN',pick(np.vstack([V[ix].mean(1) for ix in np.array_split(indices,100)])))
prior=V[tr].mean(0)
for features in [X,(X[:,::2]+70*X[:,1::2])]:
 s0=np.tile(prior,(len(te),1))
 for j in range(features.shape[1]):
    vals=features[:,j]
    sums=np.zeros((vals.max()+1,96),dtype=np.float64)
    np.add.at(sums,vals[tr],V[tr])
    cnt=np.bincount(vals[tr],minlength=len(sums))[:,None]
    s0+=((sums-cnt*prior)/(cnt+500))[vals[te]]
 score('additive'+str(features.shape[1]),pick(s0))
def std(a):return (a-a.mean(0))/a.std(0)
def statistic(x,y):return np.max(np.abs(x.T@y))/len(x)
x=std(X[te].astype('float32'));y=std(V[te])
obs=statistic(x,y)
rng=np.random.default_rng(701723)
perm=np.array([statistic(x,y[rng.permutation(len(y))]) for _ in range(999)])
print('max abs corr, 960 tests',obs,'permutation p',(1+sum(perm>=obs))/1000)
