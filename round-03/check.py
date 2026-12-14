import math
from pathlib import Path
from collections import Counter
from archive import stream
import csv,json
def read(f):
    return [list(map(int,l.split())) for l in open(f)]
def check():
    rows={n[0]+n[-1]:[int(i)for i in r if i] for _,n,*r in list(csv.reader(open('raw.csv')))[1:]}
    assert rows=={n[0].upper()+n[-1]:r for n,r in json.load(open('second.json')).items()}
    assert sum(map(len,rows.values()))==1036
    for k,(d,n,leaves,miss) in enumerate(read('small.txt')+read('k7.txt'),2):
        assert k==d and n==math.comb(82,k) and miss==0
    assert k==7
    near=[open('split'+str(i)).read().split()[0] for i in range(4)]
    assert near==['unsat']*4
    f=read('far3')
    assert sorted(r[0]for r in f)==list(range(8,42))
    for d,n,excluded,unknown,sat,nodes in f:
        assert n==excluded==math.comb(80-10-min(10,d-1),3-1-int(d>10)) and unknown==sat==0
    print('near 9, far 4, total >= 13')
    table=read('sieve45')
    assert sorted(r[0]for r in table)==list(range(8,42))
    rem={d:z for d,n,s,z in table}
    total=sum(r[1] for r in table)
    assert total==math.comb(29,3)*math.comb(52,2)*34
    for path in ['next.log','after.log','late.log','final.log','last.log']:
        for d,n,c,u,s,nodes in read(path):
            assert n==rem[d] and c+u==n and s==0
            rem[d]=u
    actual=Counter(v[-1]for v in stream())
    assert all(actual[d]==n for d,n in rem.items())
    print('4 blocks',total,'rejected',total-sum(rem.values()),'pending',sum(rem.values()))
if __name__=='__main__':check()
