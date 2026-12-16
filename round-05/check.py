"""Run in this directory. No third-party packages needed."""
from collections import Counter
import json,csv
from pathlib import Path
D=json.loads(Path("second.json").read_text())
with open("raw.csv") as f:
    assert D=={r[1].lower().replace(' ','-'):list(map(int,filter(None,r[2:]))) for r in list(csv.reader(f))[1:]}
rows=[r[1:] for r in D.values()]
assert sum(map(len,rows))==1027 and set(sum(rows,[]))==set(range(83))
# Wiki Game Lore, volume IV, whitespace removed. Do not infer the punctuation on the game sprites.
table="Valkuainenvaluilänteenjasiitämuodostuikylmyysjajää.Kuorestamuodostuivatmaatjavuoret"
assert len(table)==83
def neighbors(rows):
    p=[0]*83
    for r in rows:
        for x,y in zip(r,r[1:]):p[x]|=1<<y
    return p
def compatible(p):
    def rec(chosen,rem,mask):
        yield chosen
        for i,v in enumerate(rem):
            if not mask&p[v]:yield from rec(chosen+(v,),rem[i+1:],mask|p[v])
    yield from rec((),list(range(83)),0)
def absolute(rows):
    incoming=neighbors([r[::-1] for r in rows])
    classes=list(compatible(incoming))
    print('possible single letter classes incl. empty',dict(sorted(Counter(map(len,classes)).items())))
    assert max(map(len,classes))==7
    weights=[0,14,14,1,0,24,4,0,12,12,4,17,3,26,12,4,1,4,12,12,7,10,6,6,10,17,19,0,5,4,12,9,5,4,10,3,3,6,16,1,17,0,13,5,9,16,10,15,13,13,0,18,0,2,12,0,0,11,5,14,25,0,15,19,19,14,12,5,10,13,10,4,4,3,4,10,0,9,12,19,10,5,0]
    assert len(weights)==83 and min(weights)>=0
    total=sum(weights)
    top=max(sum(weights[i] for i in c) for c in classes)
    print('total, capacity, lower bound',total,top,(total+top-1)//top)
    assert (total,top)==(724,30)
    return classes
def landing(t,k=14):
    # All legal jumps, including d=n for symbols with just one occurrence.
    n=len(t); out=[set() for _ in t];ends=set()
    for i in range(n):
        seen=set()
        for d in range(1,n+1):
            j=(i+d)%n
            if t[j] in seen:continue
            seen.add(t[j])
            out[i].add(d)
            if d>n-k:ends.add(j)
    return len(ends),len(set().union(*(out[i] for i in ends)))
def largest(p,cap):
    # Exact union bound. For 43 use the faster optional C++ replay.
    best=0
    def go(rem,mask,k):
        nonlocal best
        best=max(best,k)
        rem=[j for j in rem if (mask|p[j]).bit_count()<=cap]
        for i,v in enumerate(rem):
            if len(rem)-i+k<=best:break
            go(rem[i+1:],mask|p[v],k+1)
    go(sorted(range(83),key=lambda i:p[i].bit_count()),0,0)
    return best
def window(rows):
    pred=neighbors([r[::-1] for r in rows])
    out=neighbors(rows)
    print('distinct directed pairs',sum(x.bit_count() for x in out))
    assert sum(x.bit_count() for x in pred)==843
    for t in [table.lower(),table.lower()[::-1],table,table[::-1]]:
        print('size, alphabet, top 14 destinations and successor capacity',len(t),len(set(t)),*landing(t))
    assert [landing(t) for t in [table.lower(),table.lower()[::-1],table,table[::-1]]]==[(2,27),(2,29),(4,43),(4,43)]
    assert largest(out,27)==7 and largest(out,29)==8
    print('largest subset with <=27, <=29 successors: 7, 8')
    lines=[' '.join(map(str,[n,14]+[v for x in out for v in (x%(1<<64),x>>64)])) for n in (27,29,43)]
    assert Path('bound-input.txt').read_text().splitlines()==lines
if __name__=='__main__':
    absolute(rows)
    window(rows)
    print('PASS')
def verify_partition():
    groups=json.loads(Path('classes.json').read_text())
    assert len(groups)==25 and sorted(sum(groups,[]))==list(range(83))
    labels={v:g for g,c in enumerate(groups) for v in c}
    # For any observed state and target class, there is a single possible output.
    paths={}
    for r in rows:
        for a,b in zip(r,r[1:]):
            assert paths.setdefault((a,labels[b]),b)==b
    print('25-class transition witness PASS',len(paths))
if __name__=='__main__':verify_partition()
