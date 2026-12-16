"""Check the inventories and replay every positive witness using ordinary card positions."""
from verifydata import *
from cases import specs
from two_cases import double
from collections import Counter,defaultdict
from itertools import zip_longest,combinations_with_replacement
import sys
def read(path):
    with open(path) as f:
        for row in f:
            yield list(map(int,row.split()))
def inspect(name,configs,k):
    positive=[]
    for line,case in zip_longest(read(name),configs):
        assert case is not None and line and tuple(line[:k])==case
        assert line[k] in [0,1] and line[k+1]>0
        if line[k]:positive.append((case,line[k+2:]))
        else:assert len(line)==k+2
    return positive

def short():
    assert len(raw)==9 and len(alphabet())==29
    valid=inspect('baseline.txt',specs(),3)
    assert [a for a,b in valid]==[(24,i,57) for i in (25,60,64,70)]
    for case,deck in valid:
        backcheck(case,deck,[row[1:49] for row in ordered.values()],alphabet())
    assert not inspect('full.txt',specs(),3)
    old=[tuple(z[:3]) for z in read('unresolved.txt')]
    assert len(set(old))==len(old)==869 and set(old)<=set(specs())
    assert not inspect('closed.txt',old,3)
    print('Round 11 unresolved 869/869 excluded')
    print('One trigger: 91,640 cases, 4 feasible at 48, 0 at 49')
    cases=[(k,*a) for a,b in valid for k in range(512)]
    subsets=inspect('subsets.txt',cases,4)
    good=defaultdict(set); witness={}
    for (k,*case),deck in subsets:
        K,C=backcheck(case,deck,[ordered[name][1:49+(k>>j&1)] for j,name in enumerate(names)],alphabet())
        good[case[1]].add(k);witness[case[1],k]=K,C
    for b,mask in zip([25,60,64,70],[492,456,484,488]):
        assert good[b]=={k for k in range(512) if (k&mask)==k}
        print('V',25,b+1,'maximal continuation',','.join(m for j,m in enumerate(names) if mask>>j&1))
    print('Feasible subsets',len(subsets),'of',len(cases))
    return witness[25,492]
def long():
    assert len(list(specs()))*14==1282960
    print('Two triggers: 1,282,960 cases, 0 feasible at 49')
def rows_for(steps):return [row[1:1+steps] for row in ordered.values()]
def addcheck():
    unused=sorted(set(range(82))-{e for a,b,e in specs()})
    hits=inspect('extras.txt',((u,v,24,d,57) for d in [25,60,64,70] for u,v in combinations_with_replacement(unused,2)),5)
    assert [a for a,b in hits]==[(2,70,24,d,57)for d in (25,60,70)]
    for (x,y,*case),layout in hits:
        slots=sorted(alphabet()+[to_slot(x),to_slot(y)])
        k,c=backcheck(case,layout,rows_for(49),slots)
        assert set(sum(c,[]))==set(slots)
    assert not inspect('long50.txt',(a for a,b in hits),5)
    print('Four earlier tables: 212 single additions failed, 3 successful pairs out of 5512')
def save(k,c,path):
    k['alphabet']=sorted(set(sum(c,[])));k['lengths']={m:len(row) for m,row in zip(names,c)}
    path=Path(path)
    path.with_suffix('.json').write_text(json.dumps(k,indent=1)+'\n')
    with path.with_suffix('.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['message','index','slot','swap1','swap2','reconstructed','observed'])
        for m,seq in zip(names,c):
            got=encode(k,seq)
            for t,(r,z) in enumerate(zip(seq,got),1):
                assert z==ordered[m][t]
                w.writerow([m,t,r,*k['extra'][r],z,ordered[m][t]])
def fresh(out):
    unused=sorted(set(range(82))-{e for a,b,e in specs()})
    extra=inspect('extension.txt',((x,x,a,b,e) for a,b,e1 in specs() if e1==57 for x in unused for e in sorted([57,x])),5)
    assert len(extra)==2
    for (x,y,*case),layout in extra:
        slots=sorted(alphabet()+[to_slot(x)])
        k,c=backcheck(case,layout,rows_for(49),slots)
        assert set(sum(c,[]))==set(slots)
        print('New 30-slot witness',to_slot(x),'V',case[0]+1,case[1]+1,'trigger',to_slot(case[2]),'uses',sum(c,[]).count(to_slot(x)))
        save(k,c,out/('key-'+str(to_slot(x))))
    assert not inspect('extra50.txt',(a for a,b in extra),5)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
    save(*short(),out/'frontier')
    long();addcheck();fresh(out)

def pin():
    allowed=alphabet()
    candidates=inspect('positions.txt',((24,d,57,i,r) for d in (25,60,64,70) for i in range(9) for r in range(82)),5)
    result=defaultdict(list)
    for (c,d,e,i,r),layout in candidates:
        k,seq=backcheck((c,d,e),layout,[v[1:49+(j==i)] for j,v in enumerate(ordered.values())],allowed+[to_slot(r)])
        assert all(z in allowed for s in seq for z in s[:48])
        assert seq[i][48]==to_slot(r)
        result[d,names[i]].append(to_slot(r))
    assert len(result)==36
    for m in names:
        opts=[sorted(result[d,m]) for d in (25,60,64,70)]
        if m in ['east-1','west-1']:assert opts==[[71]]*4
        if m=='east-3':assert opts==[[3,79],[3],[3],[3]]
        print('49',m,*opts)
def compact():
    from struct import iter_unpack
    import zlib
    for label,n in [('pairs',1282960),('rest',4689440)]:
        raw=zlib.decompress(Path(label+'.z').read_bytes())
        assert len(raw)==4*n
        mx=0
        for (k,) in iter_unpack('<I',raw):
            assert k>0
            mx=max(mx,k)
        print(label,n,'excluded, largest tree',mx)
    swaps=sorted({e for _,_,e in specs()})
    assert not inspect('trade.txt',((x,u,c,d,57) for c,d,x in [(24,29,70),(27,42,36)] for u in swaps),5)
    print('29-slot one-replacement sets',29*53,'joint action-table configurations',29*53*29*3160)
if __name__=='__main__':pin();compact()
