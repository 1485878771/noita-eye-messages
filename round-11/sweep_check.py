"""Check the supplemental search inventory. This check alone does not rerun it."""
from collections import Counter
import json
def entries(f):
    return [list(map(int,l.split()))for l in open(f)]
def validate():
    key=json.load(open('prefix.json'))
    _,a,b,c,d,e=map(int,open('prefix.txt').readline().split())
    slots={b if r==a else a if r==b else r for r in (z-1 for z in key['alphabet'])}
    assert len(slots)==29
    pending={}
    for line in open('sweep_counts.txt'):
        _,i,_,n,_,r,_,h=line.split()
        assert int(n)==3160 and int(h)==0
        pending[int(i)]=int(r)
    assert set(pending)==slots
    first=entries('retry.txt');second=entries('unresolved.txt')
    assert len(first)==2835 and len(second)==869
    assert Counter(x[2] for x in first)==pending
    assert len({tuple(x) for x in first})==len(first)
    assert len({tuple(x) for x in second})==len(second)
    assert all(0<=x<y<82 and len({a,b,x,y})==4 for x,y,z in first)
    assert all(r==-1 for x,y,z,r in second)
    assert set(tuple(row[:3]) for row in second)<=set(map(tuple,first))
    print('Extra-action search: 91640 tested, 90771 excluded, 869 open.')
if __name__=='__main__':validate()
