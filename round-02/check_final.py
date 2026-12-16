import json,random,csv
from info import *
def read(deck,k):
 d=deck.index(66)
 # initial order before the first read chosen as post-66 order
 # place 66 at d, use slot d for that initial read
 cur=deck[:]
 indices=[None]
 for c in data[k][1:]:
    i=cur.index(c);indices.append(i);cur.insert(d,cur.pop(i))
 # verify reverse, no search, replay the same positions
 cur=deck[:]
 for i,c in zip(indices[1:],data[k][1:]):
    assert cur[i]==c;cur.insert(d,cur.pop(i))
 return indices
def verify(name,deck):
 assert sorted(deck)==list(range(83))
 d=deck.index(66);L=set(deck[:d]);R=set(deck[d+1:])
 rows={k:read(deck,k) for k in data}
 for k in data:
    for idx,(t,r,X) in enumerate(tables(data[k])[2:],2):
        side=L if t in L else R
        if r:q=len(side.intersection(X))
        else:q=len(side.intersection(X))+sum(1 for y in side.difference(X) if abs(deck.index(y)-d)<abs(deck.index(t)-d))
        assert rows[k][idx]==d+(-1 if t in L else 1)*(q+1)
 out=[]
 for a,b,n in [('E1','W1',50),('E4','E5',45)]:
    v=[i+1 for i in range(1,n) if rows[a][i]!=rows[b][i]]
    out.append(v)
 if name:print(name,'d',d,'diffs one-based',out,'slots excluding raw1',len(set(x for k in rows for x in rows[k][2:])))
 return out
if __name__=='__main__':
 alt={name[0]+name[-1]:[int(i) for i in arr if i] for _,name,*arr in list(csv.reader(open('raw.csv')))[1:]}
 assert alt==data
 for name,deck in json.load(open('witnesses.json')).items():
    a,b=verify(name,deck)
    if name=='E1-W1':assert a==[26,34]
    if name.startswith('E4-E5'):assert len(b)==5
    if name=='joint':assert len(a)+len(b)<=8
 rng=random.Random(2194)
 for _ in range(100):
    deck=list(range(83));rng.shuffle(deck);verify('',deck)
 print('Verified 100 shuffled decks on all nine rows')
