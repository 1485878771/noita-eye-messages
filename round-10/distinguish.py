"""Necessary constraints for fixed-top bases. No assumed language or cycle length."""
import itertools,json,csv
from collections import Counter
def tokens(row):
    assert row[1]==66
    prev=66;tag={j:j for j in range(83) if j!=66}
    out=[None,None]
    for i,x in enumerate(row[2:],2):
        tag[prev]=tag.pop(x);out.append(tag[prev]);prev=x
        # Independent recurrence on the previous occurrence of this symbol.
        p=max([0]+[t for t in range(1,i) if row[t]==x])
        assert out[i]==(out[p+1] if p else x)
    return out
def rank(edges):
    comps=[]
    for a,b in edges:
        if a==b:continue
        u={a,b}
        for j in range(len(comps)-1,-1,-1):
            if u&comps[j]:u.update(comps.pop(j))
        comps.append(u)
    return sum(len(c)-1 for c in comps),sum(len(c)//2 for c in comps)
def test(steps,edits,shared):
    # At a non-edit the pre-step map pairs x with y.
    run={};reverse={};seen=[];budget=0
    for i,(x,y) in steps.items():
        if i in edits:
            if run.get(x)==y:return 'already paired'
            run.clear();reverse.clear();budget+=1
        else:
            if run.get(x,y)!=y or reverse.get(y,x)!=x:return 'run conflict'
            run[x]=y;reverse[y]=x
            if x!=y:
                seen.append((x,y))
                h,c=rank(seen)
                if h>2*budget or (shared and c>budget):return 'connection cost'
    return 'open'
def study(d,a,b,start,end):
    x,y=tokens(d[a]),tokens(d[b])
    assert x[:start]==y[:start] and x[start]!=y[start]
    steps={t:(x[t],y[t]) for t in range(start,end+1)}
    edges=[t for t in steps if x[t]!=y[t]]
    match=[]
    for k in range(len(edges),0,-1):
        match=[set(c) for c in itertools.combinations(edges,k) if len(set(z for t in c for z in steps[t]))==2*k]
        if match:break
    common=set.intersection(*match)
    print(a,b,'token mismatches',{t:steps[t] for t in edges})
    print('max matching',k,'count',len(match),'example',sorted(match[0]),'common',sorted(common))
    assert k==(6 if start==25 else 8)
    for shared in [False,True]:
        for size in range(1,9):
            counts=Counter();cases=[]
            for c in itertools.combinations(range(start+1,end+1),size-1):
                edit=(start,)+c;result=test(steps,edit,shared);counts[result]+=1
                if result=='open':cases.append(edit)
            print('shared' if shared else 'general',size,dict(counts))
            if cases:
                print('examples of unexcluded masks',cases[:2])
                break
    print('first four shared',test(steps,range(start,start+4),True))
    if start==25:
        print('EAST TO WEST shared',test(steps,[25,26,33,34],True))
        print('GOLD OR LIFE shared',test(steps,[25,26,27,28,33,34,35,36],True))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    d=json.load(open('second.json'))
    study(d,'east-1','west-1',25,49)
    study(d,'east-4','east-5',21,42)
