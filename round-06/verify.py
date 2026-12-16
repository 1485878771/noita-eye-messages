"""Independent check using exact word and canonical repetition sets, no hashing shortcut."""
import csv,json,itertools
from collections import Counter,defaultdict
from pathlib import Path
data=json.loads(Path('second.json').read_text())
rows=[r[1:] for r in data.values()]
def count(n,start=0):
    offsets=defaultdict(set)
    for r in rows:
        for i in range(start,len(r)-n+1):offsets[tuple(r[i:i+n])].add(i)
    print('n, start, types, multiplicities',n,start,len(offsets),sorted(Counter(map(len,offsets.values())).items()))
    return sum(len(x)-1 for x in offsets.values())
def signature(r):
    h={}
    return tuple(h.setdefault(v,i) for i,v in enumerate(r))
def iso(w):
    spots=defaultdict(list);best=0;winners=[]
    for key,a in data.items():
        for i in range(1,len(a)-w+1):
            s=signature(a[i:i+w])
            for alt,j in spots[s]:
                if i==j or (key==alt and abs(i-j)<w): continue
                k=w-len(set(s))
                if k>best:best=k;winners=[]
                if k==best:winners.append((alt,j,key,i))
            spots[s].append((key,i))
    print('window, maximum, pairs, first three (header at 0)',w,best,len(winners),winners[:3])
    return best
def verify():
    out=next(csv.DictReader(open('output/real.csv')))
    counts=Counter(itertools.chain.from_iterable(rows))
    vals=(count(2),count(2,49),count(3),sum(x==y for r in rows for x,y in zip(r,r[1:])),sum(t*(t-1)//2 for t in counts.values()),iso(26))
    assert vals==tuple(int(out[k]) for k in ('pair','tail','triple','doubles','collisions','iso26'))
    hits = 0
    for a,b in [('east-1','west-1'),('east-4','east-5')]:
        same=[x==y for x,y in zip(data[a][1:],data[b][1:])]
        for ok,g in itertools.groupby(same[same.index(False):]):
            k=len(list(g))
            if ok and k>=3: hits+=k
    assert hits==int(out['aligned'])==26
    print('All real statistics verified',vals,hits)
if __name__=='__main__':verify()
