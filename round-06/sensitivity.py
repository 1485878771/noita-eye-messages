"""Exploratory cutoffs. Change a single condition at a time."""
from collections import defaultdict
import csv,sys
from pathlib import Path
cases=[(53,7,26),(53,7,25),(53,7,23),(53,6,26),(60,7,26),(60,6,23)]
print('counts per 12000 by (pair maximum, iso minimum, alignment minimum), requiring zero doubles and shifted triples',cases)
for phase in ['fi2','en2']:
    hits=defaultdict(lambda:[0]*len(cases))
    for row in csv.DictReader(open(Path(sys.argv[1])/(phase+'.csv'))):
        vals=hits[row['model']]
        if int(row['triple']) or int(row['doubles']):continue
        p,i,a=map(int,[row['pair'],row['iso26'],row['aligned']])
        for idx,(m,n,k) in enumerate(cases):
            vals[idx]+=int(p<=m and i>=n and a>=k)
    for name,result in hits.items():print(phase,name,*result)
