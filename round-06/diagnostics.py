import csv,sys
from pathlib import Path
from collections import defaultdict
root=Path(sys.argv[1])
print('phase model pairs(q025,middle,q975) pair<=53 iso26>=7 triple=0 aligned(middle,max) aligned=26 pair<=53&iso>=7 joint_incl_all_26')
for phase in ['test','en','copy']:
    rows=defaultdict(list)
    for row in csv.DictReader(open(root/(phase+'.csv'))):
        rows[row['model']].append([int(row[t]) for t in ['pair','iso26','triple','aligned']])
    for model,d in rows.items():
        assert len(d)==3000
        x=sorted(u[0] for u in d);y=sorted(u[3] for u in d)
        print(phase,model,(x[75],x[1500],x[2924]),sum(a<=53 for a,b,c,e in d),sum(b>=7 for a,b,c,e in d),sum(c==0 for a,b,c,e in d),(y[1500],y[-1]),y.count(26),sum(a<=53 and b>=7 for a,b,c,e in d),sum(a<=53 and b>=7 and e==26 for a,b,c,e in d))
