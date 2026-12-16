"""Independent direct checks using raw cards and an alternative token derivation."""
import csv,random,math,itertools,subprocess
from pathlib import Path
rows={name[0]+name[-1]:[int(i) for i in arr if i] for _,name,*arr in list(csv.reader(open('raw.csv')))[1:]}
def shape(c):
    return [c.index(t) for t in c]
def main():
    a,b=rows['E1'],rows['W1']
    assert a[1:25]==b[1:25] and a[25]!=b[25]
    assert shape(a[26:50])!=shape(b[26:50])
    assert (a[27],a[33],b[27],b[33])==(40,40,30,25)
    assert shape(rows['E4'][25:45])==shape(rows['E5'][25:45])
    assert set(itertools.chain.from_iterable(r[1:] for r in rows.values()))==set(range(83))
    assert rows['E4'][73:80]==[60,18,75,43,60,59,67]
    print('Direct E1/W1 contradiction and E4/E5 control verified')
    eq=set()
    # If card x was previously the pivot at u, the next read at u+1
    # gave x its current token. All later reads through i-1 are ahead.
    for name,row in rows.items():
        ts=[None,None]
        for i in range(2,len(row)):
            loc=[j for j in range(1,i) if row[j]==row[i]]
            if not loc:ts.append(row[i]);continue
            h=loc[-1]+1
            t=ts[h]
            assert t not in ts[h+1:]
            ts.append(t)
            mask=sum(2**c for c in set(ts[h+1:i]))
            eq.add((t,mask%2**64,mask>>64))
    assert eq=={tuple(map(int,l.split())) for l in open('constraints.txt')}
    print('All',len(eq),'token constraints regenerated from previous indices')
    total=0
    for line in open('edge.txt'):
        k,n,m,_,*ids=line.split()
        k,n,m=map(int,(k,n,m));ids=list(map(int,ids))
        assert math.comb(82,k)==n and k==len(ids)
        total+=n
        for order in (1,-1):
            observed=set()
            for name,row in rows.items():
                deck=ids[::order]+[66]+sorted(set(range(83))-{66}-set(ids),reverse=order==1)
                seen={66}
                for t in row[2:]:
                    j=deck.index(t)
                    if t in seen:observed.add(j)
                    seen.add(t);deck.insert(k,deck.pop(j))
            assert len(observed)==m
    print('Edge counts and attaining witnesses verified for two orders',total)
    rng=random.Random(371983)
    for _ in range(1000):
        a,b=list(range(83)),list(range(83))
        rng.shuffle(a);rng.shuffle(b)
        x=[];y=[]
        for i in range(80):
            j=rng.randrange(83);k=rng.randrange(83)
            x.append(a[j]);y.append(b[j])
            a.insert(k,a.pop(j));b.insert(k,b.pop(j))
        assert shape(x)==shape(y)
    print('1000 equal-plaintext arbitrary-start controls passed')
if __name__=='__main__':main()
