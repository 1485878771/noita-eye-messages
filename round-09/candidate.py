"""Build an explicit two-swap key from matching.cpp's token layout."""
from pathlib import Path
import json,random,sys
data=json.loads(Path('second.json').read_text())
def generate(deck,u,v,w,e,dual):
    assert sorted(deck)==[x for x in range(83) if x!=66]
    # B followed by default swap U on non-top slots gives the 82-cycle C.
    C=[0]+[1+(z+1)%82 for z in range(82)]
    B=C[:]; B[u],B[v]=B[v],B[u]
    extra=[None]+[[u,v] for _ in range(82)]
    if dual:extra[e]=[v,w]
    target=[66]+deck
    first=[target[i] for i in B].index(5)
    # Undo step 1. Use the same input for the first two positions.
    d=target[:];a,b=extra[first];d[a],d[b]=d[b],d[a]
    d[0],d[first]=d[first],d[0]
    return {'start':[d[B.index(i)] for i in range(83)],'base':B,'extra':extra}
def decode(key,end):
    codes=[]
    for row in data.values():
        d=key['start'][:]
        for x in row[1:end+1]:
            d=[d[i] for i in key['base']];r=d.index(x)
            assert r and key['base'][r]
            d[0],d[r]=d[r],d[0]
            i,j=key['extra'][r];d[i],d[j]=d[j],d[i]
            codes.append(r)
    return codes
def build(source,limit,out):
    layout=list(map(int,Path(source).read_text().split()))
    rng=random.Random(19388)
    for trial in range(1,15000):
        u,v,w,e=rng.sample(range(1,83),4)
        simple=generate(layout,u,v,w,e,False)
        dual=generate(layout,u,v,w,e,True)
        base=decode(simple,limit)
        if e not in base:continue
        test=decode(dual,limit)
        if base==test or len(set(test))>len(set(base)):continue
        print(out,trial,len(set(base)),len(set(test)),test.count(e),sum(a!=b for a,b in zip(base,test)))
        for label,key in [('shared',simple),('dual',dual)]:
            Path(out+'-'+label+'.json').write_text(json.dumps(key,separators=(',',':'))+'\n')
        return
    raise RuntimeError('No active alternate rule found')
if __name__=='__main__':build(sys.argv[1],int(sys.argv[2]),sys.argv[3])
