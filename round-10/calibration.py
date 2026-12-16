"""Uniform assignments subject to fixed same-column equalities, with adjacent repeats forbidden."""
import json,math,csv,sys
from collections import defaultdict
from pathlib import Path
D=list(json.load(open("second.json")).values())
K=29
N=math.comb(82,2)
def rook(groups,edges):
    # Inclusion-exclusion. Each selected forbidden pair fixes one new group.
    r=[0]*(groups+1)
    def walk(i,left,right,size):
        if i==len(edges):
            r[size]+=1;return
        x,y=edges[i]
        walk(i+1,left,right,size)
        if x not in left and y not in right:
            walk(i+1,left|{x},right|{y},size+1)
    walk(0,set(),set(),0)
    return sum((-1)**j*q*math.perm(83-j,groups-j) for j,q in enumerate(r))
def direct(groups,edges):
    # Second count, no inclusion-exclusion. Give each old label to at most one group.
    prev=sorted(set(y for x,y in edges))
    ways={0:1}
    for y in prev:
        nxt=ways.copy()
        for mask,n in ways.items():
            for x in range(groups):
                if mask>>x&1 or (x,y) in edges:continue
                j=mask|1<<x;nxt[j]=nxt.get(j,0)+n
        ways=nxt
    return sum(n*math.perm(83-len(prev),groups-mask.bit_count()) for mask,n in ways.items())
def counts():
    denom=numer=treeIn=treeOut=1;nodes=groups=0
    for t in range(1,max(map(len,D))):
        live=[row for row in D if len(row)>t]
        labels=sorted(set(row[t] for row in live))
        d=len(labels)
        forbidden=sorted(set((labels.index(row[t]),row[t-1]) for row in live)) if t>1 else []
        n=rook(d,forbidden)
        assert n==direct(d,forbidden)
        denom*=n;numer*=K**d
        tree=defaultdict(set)
        for row in live:tree[tuple(row[1:t])].add(row[t])
        for children in tree.values():
            treeIn*=math.perm(K,len(children))
            treeOut*=math.perm(83 if t==1 else 82,len(children))
            nodes+=len(children)
        groups+=d
        # Canonical initial order given its top. All per-slot choices of second transposition.
        base=83*math.factorial(83)*math.comb(82,K)
        two=base*(N+math.comb(N,2)*(2**K-2))
        free=base*N**K
        # Conditional on fixed common first symbol. Choose post-first deck on fixed cycle,
        # normalized slot set and ordered pair of swaps. Divide by cyclic coordinate rotations.
        sub=math.factorial(82)*math.comb(82,K)*N*(N-1)*K//82
        yield t,nodes,groups,[(two*treeIn,treeOut),(two*numer,denom),
                             (free*treeIn,treeOut),(free*numer,denom),
                             (sub*(numer//K),denom//83)]
if __name__=='__main__':
    assert __debug__
    rows=list(counts())
    names=['tree_two','column_two','tree_any','column_any','column_single_trigger']
    for j,name in enumerate(names):
        threshold=next(t for t,a,b,values in rows if values[j][0]*2**32<values[j][1])
        print(name,'first below 2^-32',threshold)
    for t in (46,47,48,49,50,55,60,63,64,65,77,136):
        _,a,b,values=rows[t-1]
        print(t,a,b,*[round(math.log2(u)-math.log2(v),3) for u,v in values])
    if len(sys.argv)>1:
        with open(sys.argv[1],'w') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['t','tree_edges','column_groups']+names)
            for t,a,b,values in rows:w.writerow([t,a,b]+[round(math.log2(u)-math.log2(v),6) for u,v in values])
