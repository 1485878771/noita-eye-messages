"""Rebuild every rank condition from the two matching transcripts."""
from info import *
import itertools
obs=[]
for row in data.values():
    ts=[None,None]
    for i,c in enumerate(row[2:],2):
        js=[j for j in range(1,i) if row[j]==c]
        if js:
            q=js[-1]+1
            t=ts[q]
            a=set(ts[q+1:])
            assert t not in a
            obs.append((t,sum(1<<u for u in a)))
        else:t=c
        ts.append(t)
assert len(obs)==469 and len(set(obs))==454
assert set(obs)=={(t,a+(b<<64))for t,a,b in (map(int,l.split()) for l in open('constraints.txt'))}
assert set(c for row in data.values() for c in row[1:])==set(range(83))
assert all(row[1]==66 and all(a!=b for a,b in zip(row[1:],row[2:])) for row in data.values())
allset=((1<<83)-1)^(1<<66)
for k in (1,2,3):
    m=allset
    sizes=[82]
    while True:
        new=m
        for t,a in obs:
            if (m&a).bit_count()<k:new &= ~(1<<t)
        if m==new:break
        m=new;sizes.append(m.bit_count())
    print('avoiding distances 1 through',k,'remaining',sizes)
    if k==3:
        assert m==(1<<27)+(1<<55)
        print('remaining tokens 27 and 55')
def slots(m):
    used=set()
    for t,a in obs:
        sign=1 if (m>>t)&1 else -1
        used.add(sign*(1+((m if sign==1 else ~m)&a).bit_count()))
    n=m.bit_count()
    if n:used.add(n)
    if n<82:used.add(n-82)
    return used
for d in (0,1):
    print('short side',d,'minimum with endpoints',min(len(slots(sum(1<<j for j in s))) for s in itertools.combinations([i for i in range(83) if i!=66],d)))
best,r,it,d,lo,hi=map(int,open('try.log').readlines()[-1].split())
m=lo+(hi<<64)
assert d==m.bit_count() and len(slots(m))==best
print('heuristic witness verified',best,'signed slots',sorted(slots(m)))
