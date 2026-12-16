"""Optional. Supply nine Finnish entries one per line. See Eyes-05.md."""
from check import rows,table,Path
import numpy as np
import hashlib
from scipy.optimize import linear_sum_assignment
books=[''.join(t.split()).lower() for t in Path('finnish.txt').read_text(encoding='utf8').splitlines() if t.strip()]
assert len(books)==9 and books[1]==table.lower()
assert [hashlib.sha256(t.encode()).hexdigest() for t in books]==Path('books.sha256').read_text().splitlines()
alpha=sorted(set(''.join(books)))
num=[[alpha.index(x) for x in book] for book in books]
models=[]
for i,book in enumerate(num):
    counts=np.zeros((len(alpha),len(alpha)))+0.5
    for j,other in enumerate(num):
        if i!=j:np.add.at(counts,(other[:-1],other[1:]),1)
    model=np.log(counts*counts.sum()/counts.sum(axis=0)[None,:]/counts.sum(axis=1)[:,None])
    models.append(model[np.ix_(book,book)])
def scan(rows,models,n=1000):
    rng=np.random.default_rng(20261215)
    # Trial zero is real. Others relabel symbols jointly over the 9 messages.
    remap=np.stack([np.arange(83)]+[rng.permutation(83) for _ in range(n-1)])
    q=np.zeros((n,8,9,9))
    modes=[(cum,sign,plus) for cum in (False,True) for sign in (1,-1) for plus in (0,1)]
    for i,row in enumerate(rows):
        v=remap[:,row]
        offsets=[v,np.cumsum(v,axis=1)]
        for k,(cum,sign,plus) in enumerate(modes):
            t=sign*(offsets[cum]+(np.arange(1,len(row)+1) if cum else 1)*plus)
            for j,m in enumerate(models):
                ids=t%len(m)
                q[:,k,i,j]=m[ids[:,:-1],ids[:,1:]].mean(axis=1)
    scores=np.zeros((n,8))
    pair=[]
    for a in range(n):
        for b in range(8):
            _,c=linear_sum_assignment(q[a,b],maximize=True)
            scores[a,b]=q[a,b,np.arange(9),c].mean()
            if a==0:pair.append(c)
    best=scores.max(axis=1)
    print('lengths',list(map(len,models)))
    print('modes',modes)
    print('real by mode',scores[0])
    print('best',best[0],'mode',modes[scores[0].argmax()],'pairs',pair[scores[0].argmax()])
    print('random median, 95%',np.percentile(best[1:],[50,95]),'p',sum(best>=best[0]-1e-10)/n)
if __name__=='__main__':scan(rows,models)
