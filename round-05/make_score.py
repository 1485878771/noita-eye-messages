"""Recreate the optional score input, including synthetic control."""
from nine import books,table,rows
from collections import Counter
import math,random
s=table.lower()
cs=sorted(set(s))
idx=list(map(cs.index,s))
X=[''.join(t for t in r if t in s) for k,r in enumerate(books) if k!=1]
big=Counter(a+b for line in X for a,b in zip(line,line[1:]))
a=Counter();b=Counter()
for (x,y),v in big.items():a[x]+=v;b[y]+=v
m=sum(big.values());n=len(cs)
score=[[math.log((big[x+y]+0.5)*(m+0.5*n*n)/((a[x]+0.5*n)*(b[y]+0.5*n))) for y in cs] for x in cs]
# Same test can be replayed without any of the training texts using score-input.txt.
def edges(rows):return [(a,b) for row in rows for a,b in zip(row,row[1:])]
rng=random.Random(519)
def sample():
    line=[rng.choice(cs)]
    for i in range(110):
        line.append(rng.choices(cs,[big[line[-1]+y]+0.5 for y in cs])[0])
    return [(rng.choice([i for i,v in enumerate(s) if v==t])-19)*pow(7,-1,83)%83 for t in line]
sim=[sample() for _ in range(9)]
print(len(cs));print(*idx)
for r in score:print(*r)
print(3)
for seqs in [rows,[r for i,r in enumerate(rows) if i not in (0,5)],sim]:
 ed=edges(seqs);print(len(ed))
 for x,y in ed:print(x,y)
