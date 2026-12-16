"""Toboter lead as reported in Lumencrypt section 36. Fixed global relabeling null."""
import numpy as np
from recency import D, itertools
def tests(rows):
    comparisons=[]
    for u,v in itertools.combinations(rows,2):
        for i in range(1,min(len(u),len(v))-1):
            a,b=u[i:i+2]; c,d=v[i:i+2]
            # Four different labels necessary for a nontrivial equality, since no doubles.
            if len({a,b,c,d})==4:
                comparisons.append((a,b,c,d))
    # count duplicates, and after dropping equivalent equalities
    unique={tuple(sorted((tuple(sorted((a,b))),tuple(sorted((c,d)))))) for a,b,c,d in comparisons}
    distinct=[a+b for a,b in sorted(unique)]
    return comparisons,distinct

def run(n=100000):
    rng=np.random.default_rng(20261213)
    allpairs=tests(list(D.values()))
    for k,pairs in enumerate(allpairs):
        A,B,C,D1=np.asarray(pairs).T
        def count(p):
            s=p[:,A]+p[:,B]-p[:,C]-p[:,D1]
            return np.stack([(s==0).sum(axis=1),(s%83==0).sum(axis=1)],axis=1)
        original=count(np.arange(83)[None,:])[0]
        vals=[]
        for b in range(0,n,500):
            y=np.tile(np.arange(83,dtype=np.int16),(min(n-b,500),1))
            rng.permuted(y,axis=1,out=y)
            vals.append(count(y))
        z=np.concatenate(vals)
        print(['all','unique'][k],len(pairs),'obs',original,'mean',z.mean(0),
              'quantiles',np.quantile(z,[.025,.5,.975],axis=0).tolist(),
              'one-sided p',((z<=original).sum(0)+1)/(n+1))
if __name__=='__main__':run()
