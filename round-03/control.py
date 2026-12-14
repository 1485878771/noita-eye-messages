from random import Random
import subprocess, itertools
rng=Random(12432)
jobs=[]
for m in range(1,84):
    k=1+rng.randrange(1+min(30,m-1))
    slots=rng.sample(range(m),k)
    phases=rng.sample(range(m),m)
    labels=rng.sample(range(83),m)
    # On this cycle token x moves one cell right each tick.
    masks=[(1<<m)-1 for _ in range(83)]
    for x,p in zip(labels,phases):
        masks[x]=sum(1<<((s-p)%m) for s in rng.sample(slots,rng.randint(1,k)))
    jobs.append((m,k,masks,True))
for m in range(2,9):
 for k in range(1,m+1):
    masks=[rng.randrange(1,1<<m) for _ in range(m+2)]+[(1<<m)-1]*(81-m)
    ok=False
    for cells in itertools.combinations(range(m),k):
        f=sum(1<<j for j in cells)
        if sum(any(not (((v<<i)|(v>>(m-i)))&((1<<m)-1)&~f) for i in range(m)) for v in masks)>=m:
            ok=True;break
    jobs.append((m,k,masks,ok))
feed=[]
for m,k,masks,_ in jobs:
    feed.append(f'{m} {k}')
    for a in masks:feed.append(f'{a%(1<<64)} {a>>64}')
r=subprocess.run(['./orbit','1000000'],text=True,input='\n'.join(feed)+'\n',capture_output=True,check=True)
assert [int(l.split()[2]) for l in r.stdout.splitlines()]==[int(job[3])for job in jobs]
print('PASS',len(jobs),'orbit trials, covering all 83 lengths')
