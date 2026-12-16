"""Reproduce using Python 3.11+ standard library. Run from this directory."""
import csv, itertools, json
from collections import Counter
from pathlib import Path
D = json.loads(Path('second.json').read_text())
with open('raw.csv',newline='') as f:
    other = {r[1].lower().replace(' ','-'):list(map(int,filter(None,r[2:])))
             for r in list(csv.reader(f))[1:]}
assert D == other and sum(map(len,D.values()))==1036
data=list(D.values())
hold=[v for k,v in D.items() if k not in ('east-1','west-1')]
cols=[{x[i] for x in data if i<len(x)} for i in range(max(map(len,data)))]
def tail(rows):
    pairs=[(x,y) for a,b in itertools.combinations(rows,2) for x,y in zip(a[50:],b[50:])]
    return sum(x==y for x,y in pairs),len(pairs)
def period(d,k):
    # Each entry is a set of output symbols in one residue of one message.
    groups=[[sum(1<<v for v in set(r[j+1::k])) for j in range(k)] for r in d]
    # Choose one residue per message. Even the sparsest resulting table
    # has this many outputs, independently of how the others are assigned.
    def single(i,s):
        nonlocal best
        if s.bit_count()>=best:return
        if i==len(groups):
            best=s.bit_count()
            return
        for u in groups[i]:single(i+1,s|u)
    best=84
    single(0,0)
    minimum=best
    def cycle(i,state):
        nonlocal best
        if max(v.bit_count() for v in state)>=best:return
        if i==len(groups):
            best=max(v.bit_count() for v in state)
            return
        g=groups[i]
        for j in range(k):
            cycle(i+1,[a|b for a,b in zip(state,g[j:]+g[:j])])
    best=84
    cycle(1,groups[0])
    return minimum,best
def bound():
    w=list(map(int,Path('weights.txt').read_text().split()))
    assert len(w)==len(cols) and w[0]==0 and min(w)==0
    active=[i for i,s in enumerate(cols) if i and len(s)>=7]
    assert [i for i,v in enumerate(w) if v]==active
    # Arbitrary common schedule. Adding a column can only increase the union.
    C=[sum(1<<u for u in cols[i]) for i in active]
    counts=Counter()
    def visit(start,mask,total,depth):
        counts[depth]+=1
        val=total
        for j in range(start,len(C)):
            m=mask|C[j]
            if m.bit_count()<=30:
                val=max(val,visit(j+1,m,total+w[active[j]],depth+1))
        return val
    largest=visit(0,0,0,0)
    print('feasible subsets by size',dict(sorted(counts.items())))
    print('weight total / max',sum(w),largest,'minimum tables >=',(sum(w)+largest-1)//largest)
    assert len(C)==76 and sum(counts.values())==3039744
    assert sum(w)==287 and largest==26
def arc(s,k):
    # Multiply by k modulo 83, then translate across the largest unused gap.
    t=sorted(v*k%83 for v in s)
    return 84-max(b-a for a,b in zip(t,t[1:]+[83+t[0]]))
def affine(rows):
    widths=[min(arc({r[i] for r in rows if len(r)>i},k) for k in range(1,83))
            for i in range(1,max(map(len,rows)))]
    return max(widths),widths.index(max(widths))+2,sum(v>30 for v in widths)
def repeated():
    # A single 24-character prefix followed by be or do, punctuation and a space,
    # then the same prefix. Any two identical plaintext substrings read by
    # symbol-controlled permutations must have identical equality patterns.
    prefix='Thou art whatever I may '
    assert len(prefix)==24
    for name in ['east-1','west-1','east-2']:
        r=D[name]
        assert r[1]==r[12] and r[29]!=r[40]
        print(name,'2 13 30 41',r[1],r[12],r[29],r[40])
    assert D['east-1'][1:25]==D['west-1'][1:25]==D['east-2'][1:25]
    assert len({D[t][25] for t in ['east-1','west-1','east-2']})==3
    assert D['east-1'][37:50]==D['west-1'][37:50]
if __name__=='__main__':
    repeated()
    for rows in [data,hold]:
        print('messages',len(rows),'tail',tail(rows),'affine',affine(rows))
        print('3 slots',period(rows,3),'6 slots',period(rows,6))
    assert tail(data)==(31,2087) and tail(hold)==(21,1325)
    assert affine(data)==(48,90,74) and affine(hold)==(41,63,43)
    assert period(data,6)==(56,67) and period(hold,6)==(53,62)
    bound()
    print('PASS')
