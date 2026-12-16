import random,json
from filter import rows,data
from check_final import read
from collections import Counter
def main():
    pairs=list(rows())
    rng=random.Random(1223)
    decks=list(json.load(open('witnesses.json')).values())
    for i in range(1000):
        p=list(range(83));rng.shuffle(p);decks.append(p)
    assert len(pairs)==20245
    for p in decks:
        positions={k:read(p,k) for k in data}
        assert all(positions[a][i-1]!=positions[b][j-1] for a,i,b,j,_ in pairs)
    print('PASS',len(pairs),'pairs x',len(decks),'decks')
    for u,v,n in [('E4','E5',45),('E1','W1',50)]:
        print(u,v,[(i,r) for a,i,b,j,r in pairs if a==u and b==v and i==j and i<=n])
if __name__=='__main__':main()
