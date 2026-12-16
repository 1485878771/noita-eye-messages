"""Verify local tag lower bounds, explicit constructions and the exclusions."""
from replay import *
from itertools import combinations
A=('east-1','west-1',25,49)
B=('east-4','east-5',21,42)

def tags(row):
    z=[None,66]
    for i,x in enumerate(row[2:],2):
        p=max([0]+[j for j in range(1,i) if row[j]==x])
        z.append(z[p+1] if p else x)
    return z

def demands(spec):
    left,right,s,t=spec
    p,q=tags(data[left]),tags(data[right])
    assert p[:s]==q[:s]
    edges=[(p[i],q[i]) for i in range(s,t+1)]
    components=[{i} for i in range(83)]
    for x,y in edges:
        joined=components[x]|components[y]
        for u in joined:components[u]=joined
    rank=sum(i!=min(components[i]) for i in range(83))
    assert rank==(8 if spec==A else 11)
    print(left,right,'rank',rank,'required edits >=',(rank+2)//3)
    if spec==B:
        assert edges[1][0]==edges[3][1]==44
        assert edges[0]==(77,33) and edges[2]==(38,18)
        needed=set((x,y) for x,y in edges[4:] if x!=y)
        moved=set(u for e in needed for u in e)
        assert len(moved)==13 and all(e in needed for e in [(58,79),(79,47),(4,44)])
        assert not moved & {77,33,38,18}
        print('B later pairs',sorted(needed),'distinct labels',len(moved))

def verify_local(path,dual,expected=None):
    key=make(path,paired=True);z=decode(key)
    alphabet=set();results=[];trigger=key['trigger']
    for spec,edits in ([(A,[25,26,28]),(B,[21,22,23,24])] if dual else [(B,[21,22,23,24])]):
        left,right,s,t=spec
        diff=[i for i in range(1,t+1) if z[left][i-1]!=z[right][i-1]]
        assert diff==edits
        mask=0
        for j,i in enumerate(diff):
            assert (z[left][i-1]==trigger) != (z[right][i-1]==trigger)
            if z[right][i-1]==trigger:mask|=1<<j
        if expected is not None:assert mask==expected
        for m in [left,right]:
            # Forward check via conventional per-input gather permutations.
            D=key['start'][:]
            for i,r in enumerate(z[m][:t],1):
                alphabet.add(r)
                u,v=key['extra'][r]
                step=key['base'][:]
                step[0],step[r]=step[r],step[0];step[u],step[v]=step[v],step[u]
                D=[D[j] for j in step]
                assert D[0]==data[m][i]
                results.append([m,i,D[0],r,u,v,int(r==trigger)])
    assert len(alphabet)==29
    key['alphabet']=sorted(alphabet)
    if dual:print('simultaneous minima',len(results),'steps',len(alphabet),'slots')
    return key,results

# Independent check: when L22 and R24 use the same trigger, R23 cannot
# trigger. In the two other cases Q must swap cells 1 and 3.
def short_check():
    def sw(d,t,c,e):
        for x,y in [(1,3),(c,e)]:
            x,y=(x+t)%82,(y+t)%82
            d[x],d[y]=d[y],d[x]
    for side0 in [0,1]:
        hits=0
        for c,e in combinations(set(range(82))-{1,3},2):
            D=[list(range(82)) for _ in range(2)]
            forced=[]
            for t,side in enumerate([side0,0,0,1]):
                forced.append(D[side][t])
                sw(D[side],t,c,e)
            assert forced[1]==forced[3]
            if len(set(forced))!=3:continue
            P=dict(zip(*D))
            movable={u for u,v in P.items() if u!=v}
            if len(movable-{forced[0],forced[2]})<13:continue
            if any(len({x,P[x],P[P[x]]}-set(forced))==3 for x in movable):hits+=1
        assert hits==0
        print('independent two-edge test',8+side0,3160,'survivors',hits)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    demands(A);demands(B)
    k,trace=verify_local('min.txt',True)
    if len(sys.argv)>1:
        Path(sys.argv[1]+'.json').write_text(json.dumps(k,separators=(',',':'))+'\n')
        with open(sys.argv[1]+'.csv','w') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['message','t','output','slot','swap_a','swap_b','alternate'])
            w.writerows(trace)
    short_check()
    for mask in range(16):
        choices=''.join('5' if mask>>i&1 else '4' for i in range(4))
        bad=not(mask&2) and bool(mask&8)
        if not bad:verify_local('patterns/y%d.txt'%mask,False,mask)
        print(mask,choices,'excluded' if bad else 'verified')
