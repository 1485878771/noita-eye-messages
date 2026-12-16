"""List provably incompatible slot pairs, or check one or more aligned cribs.
Offsets in the CSV and command line are one-based INCLUDING the header.
Usage: python3 filter.py E1 28 A W1 28 A
"""
from info import data,tables
from collections import Counter
import csv,itertools,sys
def partition():
 entries=[]
 for k,v in data.items():
    for i,(t,r,ls) in enumerate(tables(v)[2:],3):
        entries.append((k,i,t,r,sum(1<<u for u in ls)))
 return entries
def conflict(a,b):
    _,_,t,r,A=a;_,_,u,s,B=b
    # Ordered by whether the first entry is a repeated token.
    if not r and not s:return 'different_new' if t!=u and A==B else ''
    if not r:return conflict(b,a)
    if (A | (1<<t)) & ~B==0:return 'contained_repeat'
    if s and (B | (1<<u)) & ~A==0:return 'contained_repeat'
    return ''
def rows():
    for a,b in itertools.combinations(partition(),2):
        reason=conflict(a,b)
        if reason:yield a[0],a[1],b[0],b[1],reason
def check(args):
    if len(args)%3:raise SystemExit("Use triples MESSAGE START TEXT. Positions 3 and above, counted from 1 including header.")
    cribs={}
    for k,start,phrase in zip(args[::3],args[1::3],args[2::3]):
        for i,c in enumerate(phrase,int(start)):
            if k not in data or not 3<=i<=len(data[k]):raise ValueError((k,i))
            if cribs.setdefault((k,i),c)!=c:raise ValueError("Inconsistent overlapping inputs")
    hits=[(a,i,b,j,cribs[a,i],r)for a,i,b,j,r in rows() if (a,i) in cribs and cribs[a,i]==cribs.get((b,j))]
    for hit in hits[:12]:print(*hit)
    print('Conflicts',len(hits),'(zero is inconclusive)')
if __name__=='__main__':
 if len(sys.argv)>1:check(sys.argv[1:])
 else:
    counts=Counter()
    with open('forbidden.csv','w',newline='') as f:
      o=csv.writer(f);o.writerow(['message_a','position_a','message_b','position_b','reason'])
      for a,i,b,j,r in rows():
        o.writerow([a,i,b,j,r]);counts['within' if a==b else 'cross']+=1
        if a!=b and i==j:counts['aligned']+=1
    print(dict(counts),'total',counts['within']+counts['cross'])
