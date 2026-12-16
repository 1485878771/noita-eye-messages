"""Minimum disagreements in a paired deck with free pivot choices."""
from functools import lru_cache
from collections import Counter
import json,itertools

def solve(aa,bb,top=False):
    # Keep only pairs of card labels that both still occur on their respective sides.
    n=len(aa)
    A=[set(aa[i:]) for i in range(n+1)]
    D=[set(bb[i:]) for i in range(n+1)]
    def project(p,i):
        return tuple(sorted((a,b) for a,b in p.items() if a in A[i] and b in D[i]))
    @lru_cache(None)
    def go(i,s):
        if i==n:return 0,{0}
        x=aa[i];y=bb[i];p=dict(s)
        if p.get(x)==y:return go(i+1,project(p,i+1))
        # Complete relevant unmatched labels with distinct anonymous partners.
        for a in A[i]-p.keys():p[a]=-1-a
        for b in D[i]-set(p.values()):p[-1-b]=b
        if len(p)<83:p[-100]=-100
        assert len(p)<=83
        u=next(a for a,b in p.items() if b==y)
        states=set()
        for z in p:
            if z==x or z==u:continue
            q=p.copy()
            q[x],q[z],q[u]=y,p[x],p[z]
            states.add(project(q,i+1))
        if top:
            q=p.copy();q[x],q[u]=y,p[x]
            states.add(project(q,i+1))
        best=999;res=set()
        for state in states:
            k,masks=go(i+1,state)
            if k<best:best=k;res=set()
            if k==best:res.update(mask|(1<<i) for mask in masks)
        return 1+best,res
    result=go(0,project({i:i for i in range(83)},0))
    return *result,go.cache_info().currsize
if __name__=='__main__':
    d=json.load(open('second.json'))
    for a,b,s,e in [('east-1','west-1',25,50),('east-4','east-5',21,43)]:
        for top in (False,True):
            k,masks,n=solve(d[a][s:e],d[b][s:e],top)
            print(a,b,'allow top',top,'min',k,'patterns',len(masks),'states',n)
            for m in sorted(masks):print([i+s for i in range(e-s) if (m>>i)&1])
