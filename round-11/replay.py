"""Rebuild conventional 83-card keys and check forward replay with fixed actions."""
import csv,json,sys
from pathlib import Path
from collections import Counter
data=json.load(open('second.json'))
with open('raw.csv') as f:
    assert data=={row[1].lower().replace(' ','-'):list(map(int,filter(None,row[2:]))) for row in list(csv.reader(f))[1:]}
assert all(row[1:3]==[66,5] for row in data.values())
def make(path,paired=False):
    values=list(map(int,Path(path).read_text().split()))
    if paired:
        kind,mode,a,b,c,d=values[:6]
        L=[49,49,42,42] if kind==3 else [42,42]
        e=0
    else:L,a,b,c,d,e=values[:6]
    deck=values[6:]
    assert sorted(deck)==[x for x in range(83) if x!=66]
    a,b,c,d,e=(x+1 for x in [a,b,c,d,e])
    assert len({a,b,c,d})==4
    B=[0]+[1+(i+1)%82 for i in range(82)]
    B[a],B[b]=B[b],B[a]
    T=[None]+[[a,b] for i in range(82)]
    E=b if e==a else a if e==b else e
    T[E]=[c,d]
    after=[66]+deck
    first=[after[i] for i in B].index(5)
    i,j=T[first]
    after[i],after[j]=after[j],after[i]
    after[0],after[first]=after[first],after[0]
    S=[after[B.index(i)] for i in range(83)]
    return dict(start=S,base=B,extra=T,trigger=E,scope=L)
def decode(key):
    S,B,T=key['start'],key['base'],key['extra']
    assert sorted(S)==sorted(B)==list(range(83))
    assert all(0<a<83 and 0<b<83 and a!=b for a,b in T[1:])
    out={}
    for m,row in data.items():
        state=S.copy();codes=[]
        for x in row[1:]:
            state=[state[i] for i in B]
            r=state.index(x)
            assert r and B[r]
            codes.append(r)
            state[r],state[0]=state[0],state[r]
            i,j=T[r];state[i],state[j]=state[j],state[i]
        out[m]=codes
    return out
def inspect(key):
    L=key['scope'];codes=decode(key)
    alphabet=sorted(set(r for row in codes.values() for r in row[:L]))
    assert len(alphabet)==29
    trace=[];fail={};used=Counter();triggers=[]
    # From inputs only, via inverse cell positions rather than gathering the deck.
    S,B,T=key['start'],key['base'],key['extra'];inv=[B.index(i) for i in range(83)]
    for m,code in codes.items():
        pos=[S.index(i) for i in range(83)]
        for t,r in enumerate(code,1):
            pos=[inv[j] for j in pos]
            pos=[0 if j==r else r if j==0 else j for j in pos]
            a,b=T[r]
            pos=[b if j==a else a if j==b else j for j in pos]
            x=pos.index(0)
            assert x==data[m][t]
            if t<=L:
                assert r in alphabet
                used[tuple(sorted((a,b)))]+=1
                if r==key['trigger']:triggers.append((m,t))
            if r not in alphabet:fail.setdefault(m,t)
            trace.append([m,t,x,r,a,b,int(r in alphabet)])
    assert len(used)==2 and len(trace)==1027
    alt={**key,'extra':T.copy()}
    alt['extra'][key['trigger']]=T[1 if key['trigger']!=1 else 2]
    baseline=decode(alt)
    changes=[(m,t) for m in codes for t in range(1,L+1) if codes[m][t-1]!=baseline[m][t-1]]
    print('scope',L,9*L,'slots',len(alphabet),'moves',dict(used))
    print('alt used',triggers)
    print('without alt',len(set(r for row in baseline.values() for r in row[:L])),'slots;',len(changes),'changed cells')
    print('first out of set',fail)
    print('different positions for full replay',len(set(r for row in codes.values() for r in row)))
    return alphabet,trace
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    key=make(sys.argv[1])
    key['alphabet'],trace=inspect(key)
    if len(sys.argv)>2:
        Path(sys.argv[2]+'.json').write_text(json.dumps(key,separators=(',',':'))+'\n')
        with open(sys.argv[2]+'.csv','w') as f:
            csv.writer(f,lineterminator='\n').writerows([['message','index','observed','slot','swap_a','swap_b','allowed']]+trace)
