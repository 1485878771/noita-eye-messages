"""Optional LP search. The proofs themselves use only integer certificates."""
from times import sets
from itertools import combinations
from scipy.optimize import linprog
import numpy as np
import sys,math,json
def profiles(data,m):
    full=(1<<m)-1
    union=[0]*(1<<m)
    for u,row in enumerate(data):
        a=sum(1<<t for t in {t%m for t in row})
        union[a]|=1<<u
    for j in range(m):
        b=1<<j
        for z in range(1<<m):
            if z&b:union[z]|=union[z-b]
    seen=set()
    for pat in sorted(range(1,1<<m),key=int.bit_count):
        if min((pat<<j|pat>>(m-j))&full for j in range(m))<pat:continue
        possible=0
        for j in range(m):
            p=union[(pat<<j|pat>>(m-j))&full]
            if not p:break
            possible|=p
        else:
            if possible.bit_count()<m or possible in seen:continue
            seen.add(possible)
            yield m,pat.bit_count(),[i for i in range(len(data)) if possible>>i&1]
def fit(n,profiles,q):
    # maximize sum(w_i) - q * max(w)
    A=-np.eye(n+1)[:n];A[:,:n]*=-1;A[:,-1]=-1
    b=np.zeros(n)
    for it in range(150):
        opt=linprog([-1]*n+[q],A,b,bounds=(0,1),method='highs')
        w=opt.x[:n];new=[];rhs=[]
        for m,k,ix in profiles:
            if k>=m*w.max()-1e-7 or sum(w[ix])<=k+1e-7:continue
            use=sorted(ix,key=lambda i:-w[i])[:m]
            if sum(w[use])<=k+1e-7:continue
            c=np.zeros(n+1);c[use]=1;new.append(c);rhs.append(k)
        if not new:break
        A=np.vstack([A,new]);b=np.r_[b,rhs]
    price=np.rint(w*100000).astype(int)
    from fractions import Fraction
    den=max(math.ceil(sum(sorted(price[ix],reverse=True)[:m])/k)for m,k,ix in profiles)
    return list(map(int,price)),int(den)

if __name__=='__main__':
    for name,h,M,q in [('first7',0,7,24),('token10',1,10,40),('token12',1,12,36)]:
        rows=sets()[h]
        patterns=[p for m in range(1,M+1) for p in profiles(rows,m)]
        weights,den=fit(len(rows),patterns,q)
        print(name,weights,den)
