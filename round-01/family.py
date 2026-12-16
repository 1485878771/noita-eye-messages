"""Look-elsewhere control over all nonzero slopes, on oriented pairs.
Same-position comparisons. Equations are kept in time order, so 2837
instead of the 2834 under commutativity. Use NumPy 2.3.5 for exact replay.
"""
from follow import D,pairs
import numpy as np
def family(n=100000):
    entries=sorted({tuple(sorted(((a,b),(c,d)))) for a,b,c,d in pairs(list(D.values()))})
    A,B,C,D1=np.array([a+b for a,b in entries]).T
    inv=np.array([0]+[pow(i,-1,83) for i in range(1,83)],dtype=np.int16)
    def count(p):
        r=(p[:,A]-p[:,C])*inv[p[:,D1]-p[:,B]]%83
        idx=r+np.arange(len(p))[:,None]*83
        return np.bincount(idx.ravel(),minlength=len(p)*83).reshape(-1,83)[:,1:]
    c=count(np.arange(83)[None,:])[0]
    print('oriented constraints',len(entries),'k=1',c[0],'minimum',c.min(),'minimizers',np.where(c==c.min())[0]+1)
    rng=np.random.default_rng(20261214)
    total=0;prior=0
    for i in range(0,n,256):
        r=np.tile(np.arange(83,dtype=np.int16),(min(n-i,256),1))
        rng.permuted(r,axis=1,out=r)
        y=count(r)
        total+=(y.min(1)<=c.min()).sum()
        prior+=(y[:,0]<=c[0]).sum()
    print(n,prior,total,'single and family p:',(prior+1)/(n+1),(total+1)/(n+1))
if __name__=='__main__': family()
