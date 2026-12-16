import csv,sys
from collections import defaultdict
from pathlib import Path
def analyze(path):
    d=defaultdict(lambda:[0]*9)
    for r in csv.DictReader(open(path)):
        p,i,a,t,z=(int(r[c]) for c in ['pair','iso26','aligned','triple','doubles'])
        v=d[r['model']]
        assert v[0]==int(r['trial'])
        joint=p<=53 and i>=7 and a==26
        for k,b in enumerate([True,p<=53,i>=7,a==26,p<=53 and i>=7,joint,joint and t==0 and z==0,t==0,z==0]):
            v[k]+=int(b)
    assert len(d)==16 and all(v[0]==12000 for v in d.values())
    return d
if __name__=='__main__':
    print('phase model N lowPair highIso allAligned lowPair&highIso joint jointNoTripNoDouble noTrip noDouble')
    for phase in ['fi2','en2']:
        for k,v in analyze(Path(sys.argv[1])/(phase+'.csv')).items():print(phase,k,*v)
