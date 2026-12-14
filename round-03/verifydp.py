from cycle import T
from dp import solve
nums=open('jobs.txt').read().splitlines()
pool=list(map(int,nums[0].split()[1:])); assert len(set(pool))==14
def verify():
 rows=[list(map(int,l.split())) for l in open('results.txt')]
 assert [r[:4] for r in rows]==[list(map(int,l.split())) for l in nums[1:]]
 base=[0]+[1]*83
 top=[]
 for m,k,q,n,nodes in rows:
    assert 1<=m<=83 and 1<=q<=min(n,m) and 0<=k<m and nodes>0
    if n==83:
        assert q==m
        base[m]=max(base[m],k+1)
    else:
        assert n==14
        top.append((m,k,q,0,nodes))
 d,A=solve(14,base,top)
 print('jobs',len(rows),'nodes',sum(r[-1]for r in rows))
 print('DP',d[83][14])
 assert d[83][14][0]>=42
if __name__=='__main__':verify()
