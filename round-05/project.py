from check import *
from itertools import permutations,product
sequences=[[v for v in range(83) if m>>v&1] for m in neighbors(rows)]
def quality(label):
    return sum(len(z)-len({label[i] for i in z}) for z in sequences)
def plain():
    for a,b in [(0,1),(0,2),(1,2)]:
        label=[(t[a],t[b]) for t in digits]
        print('coordinates',a,b,len(set(label)),quality(label))
def kernels():
    for v in product(range(5),repeat=3):
        if next((x for x in v if x),0)==1:yield v
digits=[(i//25,i//5%5,i%5) for i in range(83)]
if __name__=='__main__':
    plain()
    codes=set()
    best=10000
    for perm in permutations(range(5)):
        for v in kernels():
            k=v.index(1)
            # Choose a representative of each coset of the one-dimensional kernel.
            label=[tuple((perm[t[i]]-v[i]*perm[t[k]])%5 for i in range(3) if i!=k) for t in digits]
            value=quality(label)
            nm={}
            codes.add(tuple(nm.setdefault(c,len(nm)) for c in label))
            if value<best:best=value;arg=(perm,v,len(set(label)))
    print('tested',120*len(list(kernels())),'distinct partitions',len(codes),'best extra outputs',best,'parameters',arg)
    assert best>0
    # Independent recoding at each corner: translations cancel in equality,
    # each nonzero scaling merely changes the kernel in our complete list.
    normalized=[(0,1)+p for p in permutations((2,3,4))]
    best=10000
    codes=set()
    for maps in product(normalized,repeat=3):
        points=[tuple(maps[i][u[i]] for i in range(3)) for u in digits]
        for v in kernels():
            k=v.index(1)
            label=[tuple((t[i]-v[i]*t[k])%5 for i in range(3) if i!=k) for t in points]
            val=quality(label);nm={}
            codes.add(tuple(nm.setdefault(c,len(nm)) for c in label))
            if val<best:best=val;arg=maps,v,len(nm)
    print('independent corner remaps:',6**3*31,'distinct partitions',len(codes),'best extra outputs',best,'parameters',arg)
    assert best>0
