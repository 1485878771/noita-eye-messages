"""Audit equalities in the public Noita Eye trigrams. Zero-based raw indices."""
import json,csv,itertools,random
from pathlib import Path
D={r[1][0]+r[1][-1]:list(map(int,filter(None,r[2:]))) for r in list(csv.reader(open('raw.csv')))[1:]}
assert {k[0].upper()+k[-1]:v for k,v in json.load(open('second.json')).items()}==D
assert sum(map(len,D.values()))==1036 and set(sum(D.values(),[]))==set(range(83))
assert all(x[1]==66 and not any(a==b for a,b in zip(x,x[1:])) for x in D.values())
def tokens(row):
    # Immediately after position 1, pivot contains 66. Tokens are named for
    # the other 82 cards at this point. Ignore the pre-66 order completely.
    current={c:c for c in range(83) if c!=row[1]}
    recent=[]
    for i in range(2,len(row)):
        token=current.pop(row[i])
        if token in recent:
            ahead=recent[:recent.index(token)]
            yield i,token,ahead
            recent.remove(token)
        recent.insert(0,token)
        current[row[i-1]]=token

def prev(x):
    last={}; result=[]
    for i,c in enumerate(x):
        result.append(last.get(c,-1)); last[c]=i
    return result

def conflicts(p,x):
    assert len(p)==len(x)
    a=prev(x)
    return [(a[i],i,j) for i in range(len(p)) if a[i]>=0 for j in range(i+1,len(p))
            if a[j]<=a[i] and p[i]==p[j]]

def band(p,x):
    assert len(p)==len(x)
    result=(1,0,[])
    for start in range(len(x)):
        seen=set(); used=set(); holes=[]
        for i in range(start,len(x)):
            if x[i] in seen: used.add(p[i])
            elif p[i] in used:holes.append(i)
            seen.add(x[i])
        result=max(result,(1+len(holes),start,holes))
    return result

def pat(x):
    code={}
    return tuple(code.setdefault(c,len(code)) for c in x)

def same_pattern_bad(a,b):
    return [(i,j) for i in range(len(a)) for j in range(i+1,len(a))
            if (a[i]==a[j])!=(b[i]==b[j])]

def trials(n=1000):
    rng=random.Random(20261213)
    for trial in range(n):
        w=rng.randint(1,12)
        d=rng.randrange(84-w)
        deck=list(range(83));rng.shuffle(deck)
        slots=rng.sample(range(83),rng.randint(4,35))
        p=[rng.choice(slots) for i in range(70)]
        x=[]
        for s in p:
            c=deck.pop(s);x.append(c);deck.insert(rng.randrange(d,d+w),c)
        assert band(p,x)[0]<=w
        if w==1:assert not conflicts(p,x)
        deck=list(range(83));rng.shuffle(deck)
        d=rng.randrange(83);deck.remove(66);deck.insert(d,66)
        initial={c:i for i,c in enumerate(deck)}
        x=[-1,66]
        slots=[]
        for _ in range(128):
            s=rng.randrange(82); s+=s>=d
            slots.append(s); c=deck.pop(s);x.append(c);deck.insert(d,c)
        for i,t,A in tokens(x):
            side=1 if initial[t]>d else -1
            depth=1+sum((initial[v]-d)*side>0 for v in A)
            assert slots[i-2]==d+side*depth
    print('PASS',n,'band checks and',n,'independent direct-deck simulations')

if __name__=='__main__':
    rows=[]
    for name,x in D.items():
        for i,t,A in tokens(x):
            rows.append((t,sum(1<<v for v in A)))
    print('repeat observations',len(rows),'unique constraints',len(set(rows)))
    with open('constraints.txt','w') as f:
        for t,m in sorted(set(rows),key=lambda q:-q[1].bit_count()):
            print(t,m%(2**64),m>>64,file=f)
    print('end depths',sorted(set(m.bit_count()+1 for t,m in rows)))
    for k,i,j,l in [('E1',40,68,9),('W1',34,64,26),('E2',39,74,24)]:
        x=D[k]; a=x[i:i+l];b=x[j:j+l]
        assert pat(a)==pat(b)
        p=list(range(len(x)))
        for u,c in enumerate(a):
            if a.count(c)>=2:p[j+u]=p[i+u]
        print('repeat-supported',k,'incompatible triples',conflicts(p,x),'band',band(p,x))
    for k,j,i,end in [('E1','W1',26,50),('E4','E5',25,45)]:
        print(k,j,'pattern conflicts',[(i+a,i+b) for a,b in same_pattern_bad(D[k][i:end],D[j][i:end])])
    trials()
