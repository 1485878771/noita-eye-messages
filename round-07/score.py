"""Selector receives only the training mask. No tuning on the opposite pair."""
import json,csv,math,re
from collections import defaultdict
D=json.load(open('second.json'))
masks={}
for name,l,r,s in [('A','east-1','west-1',25),('B','east-4','east-5',21)]:
    masks[name]=[int(D[l][j]!=D[r][j]) for j in range(s,s+22)]
P=defaultdict(dict)
for row in csv.DictReader(open('probabilities.csv')):
    p=[int(row['d'+str(i)])/int(row['trials']) for i in range(22)]
    assert p[0]==1
    P[row['train'],int(row['stage'])][row['mechanism'],int(row['edit'])]=p
assert len(P)==6 and all(len(v)==44 for v in P.values())
def loss(p,y,start=1,end=22):
    return sum((a-b)**2 for a,b in zip(p[start:end],y[start:end]))/(end-start)
def hits(p,y,start=1):
    return sum((a>=0.5)==b for a,b in zip(p[start:],y[start:]))
def choose(train_predictions,y):
    smallest={}
    for key,p in train_predictions.items():
        family=re.sub(r'\d+','',key[0])
        candidate=(loss(p,y),key)
        if family not in smallest or candidate<smallest[family]:smallest[family]=candidate
    return sorted(smallest.values())
def mark(p):return ''.join('D' if x>=0.5 else 'S' for x in p)
print('D = mismatch. First D given, excluded from scores. Training winner marked *. Lower Brier is better.')
for name,other in [('A','B'),('B','A')]:
    train=masks[name]
    result=choose(P[name,0],train)
    y=masks[other]
    print('train',name,mark(train),'target',other,mark(y))
    def report(label,p):
        assert len(p)==22
        print('%-29s'%label,mark(p),'Brier %.4f'%loss(p,y),'correct',hits(p,y),'early Brier %.4f'%loss(p,y,1,8),'early correct',hits(p,y)-hits(p,y,8),'late Brier %.4f'%loss(p,y,8),'late correct',hits(p,y,8))
    report('training rate',[1]+[sum(train[1:])/21]*21)
    report('direct transfer',train)
    for stage in [1,2]:
        print('held-out Finnish' if stage==1 else 'English')
        for k,(score,key) in enumerate(result):
            report(('*' if k==0 else ' ')+str(key)+' %.4f'%score,P[name,stage][key])
