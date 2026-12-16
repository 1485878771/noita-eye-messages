"""Round 8. Python 3.10+, no dependencies. Indices include the excluded header."""
import csv,json
from pathlib import Path
from itertools import combinations
D=json.loads(Path('second.json').read_text())
with open('raw.csv',newline='') as f:
    assert D=={r[1].lower().replace(' ','-'):list(map(int,filter(None,r[2:]))) for r in list(csv.reader(f))[1:]}
assert sum(len(r)-1 for r in D.values())==1027
A=('east-1','west-1',25,49)
B=('east-4','east-5',21,42)

def graph(edges):
    group=[{i} for i in range(83)]
    for a,b in edges:
        u=group[a]|group[b]
        for x in u:group[x]=u
    return [v for i,v in enumerate(group) if min(v)==i]

def bounds(pair):
    a,b,s,e=pair
    assert D[a][1:s]==D[b][1:s]
    match={i:(D[a][i],D[b][i]) for i in range(s,e+1)}
    comps=graph(match.values())
    rank=83-len(comps)
    first=set(match[s])
    assert len(first)==2 and first in comps
    print(a,b,'required rank',rank,'plus first pivot >=',rank+1)
    if pair==A:
        assert rank==8
        return
    assert rank==11
    # If three edits suffice, 12 available links must all merge separate sets.
    # First top triple connects the isolated first pair to one other component.
    # Before a later top triple there must still be two free merges in its component.
    tested=kept=0
    for z in sorted(set(range(83))-first):
        final=graph(list(match.values())+[(match[s][0],z)])
        assert 83-len(final)==12
        for i,j in combinations(range(s+1,e+1),2):
            tested+=1
            if not (24<=i<=28 or 24<=j<=28):continue
            for t in [i,j]:
                block=next(g for g in final if match[t][0] in g)
                prior=[match[q] for q in range(s,t) if match[q][0] in block]
                if block&first:prior.append((match[s][0],z))
                consumed=83-len(graph(prior))
                if len(block)-1-consumed<2:break
            else:kept+=1
    assert match[23]==(38,59) and match[28]==(4,59)
    assert tested==17010 and kept==0
    print('B pivot and time triples',tested,'survivors',kept)

def readkey(path):
    numbers=list(map(int,Path(path).read_text().split()))
    assert len(numbers)==250
    l=numbers[0];s=numbers[1:84]
    assert l==74 and sorted(s)==list(range(83))
    p=[(i+1)%l if i<l else i for i in range(83)]
    k=list(zip(numbers[84::2],numbers[85::2]))
    assert all(0<u<83 and 0<v<83 and u!=v for u,v in k)
    return s,p,k

def decode(row,key):
    s,p,k=key
    d=s[:];slots=[None]
    for x in row[1:]:
        d=[d[i] for i in p]
        r=d.index(x)
        assert r and p[r]
        d[r],d[0]=d[0],d[r]
        u,v=k[r];d[u],d[v]=d[v],d[u]
        slots.append(r)
    return slots

def forward(seq,key):
    s,p,k=key
    d=s[:];out=[]
    for r in seq[1:]:
        rule=p[:]
        rule[0],rule[r]=rule[r],rule[0]
        u,v=k[r];rule[u],rule[v]=rule[v],rule[u]
        d=[d[i] for i in rule]
        out.append(d[0])
    return out

def check(kind):
    key=readkey('keys/'+kind+'.txt')
    seq={m:decode(row,key) for m,row in D.items()}
    assert all(forward(seq[m],key)==row[1:] for m,row in D.items())
    full=set(x for v in seq.values() for x in v[1:])
    assert len(full)==81
    tested=[A,B] if kind in ('minimum','firstfour') else [A]
    allowed=set()
    for a,b,s,e in tested:
        allowed.update(seq[a][1:e+1]+seq[b][1:e+1])
    print(kind,'tested slots',len(allowed),'full slots',len(full))
    assert len(allowed)<=29
    for a,b,s,e in tested:
        edits=[t for t in range(1,e+1) if seq[a][t]!=seq[b][t]]
        if kind=='minimum':assert edits==([25,28,34] if s==25 else [21,22,28,32])
        elif kind=='firstfour':assert edits==list(range(s,s+4))
        else:
            names=('EAST TO WEST','WEST TO EAST') if kind=='directions' else ('GOLD OR LIFE','LIFE OR GOLD')
            letters={}
            for m,word in zip([a,b],names):
                for ch,r in zip(word,seq[m][s:s+12]):
                    assert letters.setdefault(ch,r)==r
            assert len(set(letters.values()))==len(letters)
            assert seq[a][37:50]==seq[b][37:50]
            for m,word in zip([a,b],names):
                code=seq[m][:];code[25:37]=[letters[c] for c in word]
                assert forward(code,key)==D[m][1:]
            print(names,letters)
        print(a,b,'edits',edits)
        for m in (a,b):
            fail=next((t for t in range(e+1,len(seq[m])) if seq[m][t] not in allowed),None)
            print(m,'first outside frozen slot set',fail)
    stats=[]
    for m in D:
        for i,r in enumerate(seq[m][1:],1):
            stats.append([kind,m,i,D[m][i],r,*key[2][r],int(r in allowed)])
    return stats
if __name__=='__main__':
    import sys
    if not __debug__:raise RuntimeError('Enable assertions')
    bounds(A);bounds(B)
    out=[['key','message','t','output','slot','swap_a','swap_b','in_prefix_alphabet']]
    for kind in ('minimum','firstfour','directions','alchemy'):out.extend(check(kind))
    if len(sys.argv)>1:
        with open(sys.argv[1],'w',newline='') as f:csv.writer(f,lineterminator='\n').writerows(out)
