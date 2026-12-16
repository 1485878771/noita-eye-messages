"""Validate constructed keys with explicit permutations, independently of matching."""
import json,sys,csv
from collections import Counter
from pathlib import Path
D=json.loads(Path('second.json').read_text())
def load(name):
    k=json.loads(Path('keys/'+name+'.json').read_text())
    S,B,T=k['start'],k['base'],k['extra']
    assert sorted(S)==sorted(B)==list(range(83))
    assert len(T)==83 and T[0] is None and B[0]==0
    assert all(0<i<83 and 0<j<83 and i!=j for i,j in T[1:])
    rules={}
    for r in range(1,83):
        v=B[:];v[0],v[r]=v[r],v[0]
        a,b=T[r];v[a],v[b]=v[b],v[a]
        assert v[0]==B[r]!=0
        rules[r]=v
    return S,B,T,rules
def read(name,lim,output):
    S,B,T,rules=load(name)
    commands={};permutation=[B.index(i) for i in range(83)]
    used=Counter()
    for m,row in D.items():
        # Inverse representation: symbol -> current cell
        pos=[S.index(x) for x in range(83)]
        commands[m]=[]
        for t,x in enumerate(row[1:],1):
            pos=[permutation[i] for i in pos]
            r=pos[x]
            assert r in rules
            pos=[r if i==0 else 0 if i==r else i for i in pos]
            a,b=T[r]
            pos=[b if i==a else a if i==b else i for i in pos]
            assert pos[x]==0
            commands[m].append(r)
            if t<=lim:used[r]+=1
    moves=Counter(tuple(sorted(T[r])) for r in used.elements())
    full=set(x for q in commands.values() for x in q)
    print(name,'scope',sum(used.values()),'slots',len(used),'operations',dict(moves),'full',len(full))
    assert len(moves)==(1 if name.endswith('shared') else 2)
    if name.startswith('prefix'):
        assert len(used)==29
        print('slot 30 required at',next(i for i in range(1,100) if len(set(x for q in commands.values() for x in q[:i]))>29))
    else:assert len(used)==len(full)<=59
    bad={}
    for m,row in D.items():
        d=S[:]
        for t,r in enumerate(commands[m],1):
            # Forward encryption from command only. Never consult row to choose a rule.
            d=[d[i] for i in rules[r]]
            assert d[0]==row[t]
            if r not in used:bad.setdefault(m,t)
            output.append([name,m,t,r,*T[r],d[0],int(r in used)])
    if bad:print('first outside',bad)
    return [r for q in commands.values() for r in q[:lim]]
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    output=[['key','message','t','input','swap_a','swap_b','output','in_frozen_set']]
    for case,t in [('full',200),('prefix',int(Path('length.txt').read_text()))]:
        x=read(case+'-shared',t,output);y=read(case+'-dual',t,output)
        assert x!=y
        print('different commands under alternate rule',sum(i!=j for i,j in zip(x,y)))
    assert len(output)==4109
    if len(sys.argv)>1:
        with open(sys.argv[1],'w',newline='') as f:csv.writer(f,lineterminator='\n').writerows(output)
