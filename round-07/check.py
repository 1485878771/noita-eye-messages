import csv,json,collections
from pathlib import Path
rows=json.load(open('second.json'))
assert rows=={v[1].lower().replace(' ','-'):list(map(int,filter(None,v[2:]))) for v in list(csv.reader(open('raw.csv')))[1:]}
assert len(rows)==9 and sum(len(v)-1 for v in rows.values())==1027
assert set(sum([v[1:] for v in rows.values()],[]))==set(range(83))
g=collections.Counter()
for v in rows.values():
    assert v[1]==66
    last={}
    for t,x in enumerate(v[1:],1):
        if x in last:g[t-last[x]]+=1
        last[x]=t
assert sum(g.values())==469
L=[i for i in range(1,84) if not g[i]]
assert L==[1,37,69,74]
print('consecutive return distances',sum(g.values()),'missing in 1..83',L)
for l in L[1:]:
    top=sum(i<l for i in g)
    outside=(83-l+4)//5
    print('L',l,'inside',top,'outside',outside,'total >=',top+outside)
def perm(fname):
    a=list(map(int,Path(fname).read_text().split()))
    assert sorted(a)==list(range(83))
    return a
B=perm('cycle.txt')
S=perm('start.txt')
i=B[0];length=1
while i!=0:length+=1;i=B[i]
assert length==74
used=set()
slots={}
for m,row in rows.items():
    d=S[:];p=[None]
    for x in row[1:]:
        d=[d[i] for i in B]
        j=d.index(x)
        assert j!=0
        p.append(j);used.add(j)
        d[j],d[0]=d[0],d[j]
    # Forward encryption via the 83 inverse positions.
    pos=[S.index(x) for x in range(83)]
    inv=[B.index(i) for i in range(83)]
    for j,x in zip(p[1:],row[1:]):
        pos=[inv[i] for i in pos]
        pos=[j if i==0 else 0 if i==j else i for i in pos]
        assert pos.index(0)==x
    slots[m]=p
assert len(used)==81 and B.index(0) not in used
print('roundtrip 1027/1027, distinct slots',len(used),'unused',sorted(set(B)-used))
for a,b,s,e,expect in [('east-1','west-1',25,50,7),('east-4','east-5',21,43,9)]:
    ca,cb=rows[a],rows[b]
    assert ca[1:s]==cb[1:s] and ca[s]!=cb[s]
    edits=[t for t in range(1,e) if slots[a][t]!=slots[b][t]]
    assert len(edits)==expect
    print(a,b,'different outputs',[t for t in range(s,e) if ca[t]!=cb[t]],'different inputs',edits)
def verify(name,n,budget):
    lines=Path(name).read_text().splitlines()
    assert len(lines)==n
    for m,line in enumerate(lines,1):
        size,k,result,nodes=map(int,line.split())
        assert (size,k,result)==(m,budget(m),0) and nodes>0
verify('orbit.txt',82,lambda m:39*m//82)
verify('first.txt',46,lambda m:(m-1)//5)
audit=Path('audit.txt').read_text().splitlines()
assert len(audit)==128
for i,line in enumerate(audit):
    case,m,k,state,n=line.split()
    assert state=='excluded' and int(n)>0
    assert (case,int(m),int(k))==(('token',i+1,39*(i+1)//82) if i<82 else ('first',i-81,(i-82)//5))
print('L 1: all 82 token cycles exclude local density <= 39/82, requires >= 40')
