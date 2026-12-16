import csv,json
from pathlib import Path
raw=json.load(open('second.json'))
with open('raw.csv') as f:
    ordered={x[1].lower().replace(' ','-'):list(map(int,filter(None,x[2:]))) for x in list(csv.reader(f))[1:]}
assert ordered==raw
names=list(ordered)
control=json.load(open('prefix.json'))
def to_slot(n):
    return {43:32,31:44}.get(n,n+1)
def alphabet():return sorted(control['alphabet'])
def key_for(case,deck):
    c,d,*tr=case
    assert sorted(deck)==[i for i in range(83) if i!=66]
    assert len({43,31,c,d})==4 and len(tr)==len(set(tr))
    B=[0]+[1+(i+1)%82 for i in range(82)]
    B[44],B[32]=B[32],B[44]
    assert B==control['base']
    table=[None]+[[44,32] for _ in range(82)]
    for e in tr:table[to_slot(e)]=[c+1,d+1]
    after=[66]+deck
    first=[after[i] for i in B].index(5)
    # A new common start may use any allowed first input.
    if first not in alphabet():first=alphabet()[0]
    u,v=table[first];after[u],after[v]=after[v],after[u]
    after[0],after[first]=after[first],after[0]
    return dict(first=first,base=B,start=[after[B.index(i)] for i in range(83)],extra=table)
def encode(key,seq):
    out=[];cards=key['start'][:]
    for r in seq:
        cards=[cards[i] for i in key['base']]
        cards[0],cards[r]=cards[r],cards[0]
        a,b=key['extra'][r];cards[a],cards[b]=cards[b],cards[a]
        out.append(cards[0])
    return out
def backcheck(case,deck,rows,slots):
    k=key_for(case,deck)
    inv=[k['base'].index(i) for i in range(83)]
    allcodes=[]
    for row in rows:
        pos=[k['start'].index(i) for i in range(83)]
        seq=[]
        for x in row:
            pos=[inv[i] for i in pos]
            r=pos[x];assert r in slots
            a,b=k['extra'][r]
            pos=[0 if j==r else r if j==0 else j for j in pos]
            pos=[b if j==a else a if j==b else j for j in pos]
            seq.append(r)
        assert encode(k,seq)==row
        allcodes.append(seq)
    return k,allcodes
