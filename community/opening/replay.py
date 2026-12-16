"""Independent cross-check, Python 3.10+. Run in the folder with the two transcriptions."""
from pathlib import Path
from collections import Counter
import csv, json, random
base=Path(__file__).resolve().parent
with (base/'raw.csv').open() as f:
    data={r[1].lower().replace(' ','-'):list(map(int,filter(None,r[2:]))) for r in list(csv.reader(f))[1:]}
assert data==json.loads((base/'second.json').read_text())
headers=[r[0] for r in data.values()]
assert headers==[50,80,36,76,63,34,27,77,33]
N=83
I=list(range(N))
P=2**31-1
def shuffle(state,method):
    deck=I.copy()
    for i in range(82,0,-1):
        state=(state*16807)%P
        j=(i*state+P//2)//P if method=='integer' else int(i*(state*4.656612875e-10)+.5)
        deck[i],deck[j]=deck[j],deck[i]
    return deck
B=shuffle(234899046,'integer')
assert B==shuffle(234899046,'legacy')
assert B[74:]==headers
print('header match',B[74:])
def apply(row,perm,start,encrypt=False):
    deck=start.copy()
    output=[]
    for t in row:
        deck=[deck[z] for z in perm]
        r=t if encrypt else deck.index(t)
        deck[0],deck[r]=deck[r],deck[0]
        output.append(deck[0] if encrypt else r)
    return output
def test():
    rng=random.Random(20261214)
    for _ in range(50):
        perm=rng.sample(I,N)
        start=rng.sample(I,N)
        plain=rng.choices(rng.sample(I,30),k=130)
        assert apply(apply(plain,perm,start,True),perm,start)==plain
test()
def replay(perm,start,header):
    slots=[]
    for m in data.values():
        x=m if header else m[1:]
        r=apply(x,perm,start)
        assert apply(r,perm,start,True)==x
        slots.extend(r[int(header):])
    assert len(slots)==1027
    return len(set(slots)),max(Counter(slots).values())
for name,b in [('P',B),('inverse',[B.index(i) for i in I])]:
    for label,S in [('identity',I),('P',B)]:
        for h in [False,True]:
            result=replay(b,S,h)
            assert result[0]==82
            print('base',name,'start',label,'consume header',h,'body slots, largest count',result)
def pop_reinsert(decks,depth,h):
    slots=set()
    for r in data.values():
        q=decks.copy()
        if h:q.insert(depth,q.pop(q.index(r[0])))
        for c in r[1:]:
            slot=q.index(c)
            slots.add(slot)
            q.insert(depth,q.pop(slot))
    return len(slots)
for h in [False,True]:
    vals=[pop_reinsert(B,d,h) for d in I]
    assert min(vals)==82
    print('fixed reinsertion, consume header',h,'min',min(vals),'distribution',dict(Counter(vals)))
