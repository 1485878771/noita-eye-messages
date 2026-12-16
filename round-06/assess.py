import sys,csv,json
from pathlib import Path
from collections import defaultdict
folder=Path(sys.argv[1])
def load(phase):
    out=defaultdict(list)
    with open(folder/(phase+'.csv')) as f:
        for r in csv.DictReader(f):
            assert r['phase']==phase and int(r['trial'])==len(out[r['model']])
            out[r['model']].append(tuple(int(r[k]) for k in ('pair','tail','triple','doubles','collisions')))
    return out
def stat(ds,i):
    return sorted(row[i] for row in ds)
def limits(x):
    return [x[0],x[len(x)//40],x[len(x)//2],x[-1-len(x)//40],x[-1]]
def choose(x,y):
    from bisect import bisect_left as b
    err=[(len(x)-b(x,h))+b(y,h) for h in range(1,1029)]
    choices=[h+1 for h,v in enumerate(err) if v==min(err)]
    return choices[(len(choices)-1)//2], min(choices),max(choices),min(err)
def paired(d,f):
    return stat(d[f+'1']+d[f+'2'],0) if f=='deck' else stat(d[f+'10']+d[f+'20'],0)
cal=load('cal')
h,lo,hi,err=choose(paired(cal,'deck'),paired(cal,'reset'))
print('threshold, tied range, training errors',h,lo,hi,err)
for phase in ['test','en','copy']:
    d=load(phase)
    print(phase)
    for model,rows in d.items():
        x=stat(rows,0)
        print(model,limits(x),'below threshold',sum(z<h for z in x),'tail',limits(stat(rows,1)),'triples',limits(stat(rows,2)))
    for test in ['reset','escape','ordinal','fresh']:
        x=paired(d,'deck');y=paired(d,test)
        print('balanced accuracy vs',test,(sum(i<h for i in x)+sum(i>=h for i in y))/(len(x)+len(y)))
if len(sys.argv)>2:
    real=load('real')['real'][0]
    print('real',real)
    for phase in ['test','en','copy']:
        d=load(phase)
        for key,sims in d.items():
            a=['%d/%d'%(sum(r[i]<=v for r in sims),sum(r[i]>=v for r in sims)) for i,v in enumerate(real)]
            print('counts<=/>=',phase,key,*a)
