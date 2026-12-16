"""Integer certificate checks. No optimization software needed."""
import csv,json,math
from pathlib import Path
from collections import Counter,defaultdict
from times import sets

data=json.loads(Path('second.json').read_text())
with open('raw.csv',newline='') as f:
    assert data=={r[1].lower().replace(' ','-'):list(map(int,filter(None,r[2:]))) for r in list(csv.reader(f))[1:]}
assert sum(len(v)-1 for v in data.values())==1027
def independent():
    # Build token identities by recurrence on last occurrence, independent of times.py.
    T={i:set() for i in range(83) if i!=66}
    F=[set() for _ in range(83)];gaps=set()
    with open('raw.csv') as f:
        for row in list(csv.reader(f))[1:]:
            y=list(map(int,filter(None,row[2:])))
            tok=[None]*len(y)
            assert y[1]==66
            for t,x in enumerate(y[1:],1):
                p=max([0]+[j for j in range(1,t) if y[j]==x])
                if not p:F[x].add(t)
                else:gaps.add(t-p)
                if t==1:continue
                tok[t]=tok[p+1] if p else x
                T[tok[t]].add(t)
    assert all(T.values()) and all(F) and set(range(2,8))<=gaps
    return F,list(T.values())
def prices(name,rows,M):
    w,unit=json.load(open('certificates/'+name+'.json'))
    assert len(w)==len(rows) and unit>0 and all(type(a)==int and a>=0 for a in w)
    # A mask is the set of allowed positions within one untouched cycle.
    # Each starting phase must be feasible for at least one label.
    masks=eligible=0
    for m in range(1,M+1):
        possible=[set() for _ in range(1<<m)]
        for i,tt in enumerate(rows):
            possible[sum(1<<t for t in {t%m for t in tt})].add(i)
        for i in range(m):
            for p in range(1<<m):
                if (p>>i)&1:possible[p].update(possible[p^(1<<i)])
        for mask in range(1,1<<m):
            masks+=1
            p=mask;candidates=set()
            for shift in range(m):
                if not possible[p]:break
                candidates.update(possible[p])
                p=(p>>1)|((p&1)<<(m-1))
            else:
                if len(candidates)<m:continue
                eligible+=1
                upper=sum(sorted((w[i] for i in candidates),reverse=True)[:m])
                assert upper<=unit*mask.bit_count(),(m,mask,upper)
    print(name,'nonempty masks',masks,'passed initial screens',eligible,'total',sum(w),'cap',max(w),'unit',unit)
    return lambda r:(sum(w)-r*max(w)+unit-1)//unit
def bounds():
    first,tok=sets()
    assert (first,tok)==independent()
    f=prices('first7',first,7)
    g=prices('token10',tok,10)
    h=prices('token12',tok,12)
    # Top moves and lies in a touched cycle. Otherwise a return gap equals
    # the length of its untouched cycle, which is impossible for L=2..7.
    assert f(21)>29
    print('moving top, <=3 touched cycles <=7, untouched slots >=',f(21))
    for r in range(22,29):
        # Four cycles force two disjoint pairs. One pair is external and needs >=1 slot.
        # Both cycles of the top pair have length >=r-21. Shorter return gaps
        # need separate slots even if a card moves between those two cycles.
        forced=max(0,r-21-2)
        total=f(r)+forced+1
        assert total>29
        print('moving top, touched positions',r,'untouched',f(r),'short gaps',forced,'external pair 1, total >=',total)
    # Fixed top. Tokens are all observed. Four touched cycles give two
    # separate components, each needing a selectable position.
    assert g(30)>29 and g(40)+2>29 and h(36)>29
    print('fixed top, <=3 touched cycles <=10, slots >=',g(30))
    print('fixed top, 4 touched cycles <=10, slots >=',g(40)+2)
    print('fixed top, <=3 touched cycles <=12, slots >=',h(36))
def count_bound(length,k=29):
    tree=defaultdict(set)
    for row in data.values():
        for t,x in enumerate(row[1:length+1],1):tree[tuple(row[1:t])].add(x)
    a=math.prod(math.perm(k,len(v)) for v in tree.values())
    d=math.prod(math.perm(82 if prefix else 83,len(v)) for prefix,v in tree.items())
    common=83*math.factorial(83)*math.comb(82,k)*a
    w=math.comb(82,2)
    return common*(w+math.comb(w,2)*(2**k-2)),common*w**k,d,Counter(map(len,tree.values()))
def counting():
    u,v,d,counts=count_bound(200)
    assert counts=={1:905,2:2,3:3}
    print('tree outdegrees',dict(sorted(counts.items())),'edges',sum(i*c for i,c in counts.items()))
    assert u*2**831<d and v*2**544<d
    print('log2 union bounds, two types, unrestricted',round(math.log2(u)-math.log2(d),3),round(math.log2(v)-math.log2(d),3))
    for i in [0,1]:
        for t in range(1,137):
            vals=count_bound(t)
            if vals[i]*2**32<vals[2]:
                print('first uniform prefix length with upper bound < 2^-32',('two','any')[i],t)
                assert t==[55,77][i]
                break
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    bounds();counting()
