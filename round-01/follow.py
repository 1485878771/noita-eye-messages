from recency import D, itertools
from collections import Counter
def pairs(rows,g=1,stop=1,length=10000):
    for u,v in itertools.combinations(rows,2):
        for i in range(stop,min(len(u),len(v),length)-g):
            a,b,c,d=u[i],u[i+g],v[i],v[i+g]
            if len({a,b,c,d})==4:yield a,b,c,d
def eqkey(a,b,c,d):return tuple(sorted((tuple(sorted((a,b))),tuple(sorted((c,d))))))
def check(rows,g=1,stop=1,length=10000):
    obs=list(pairs(rows,g,stop,length))
    un={eqkey(*r) for r in obs}
    sets={tuple(sorted(((a,b),(c,d)))) for a,b,c,d in obs}
    cnt=Counter((a-c)*pow(d-b,-1,83)%83 for (a,b),(c,d) in sets)
    print(g,stop,length,len(sets),len(un),sum(a+b==c+d for (a,b),(c,d) in un),sum((a+b-c-d)%83==0 for (a,b),(c,d) in un),cnt[1],cnt[82],sum(cnt[i]<=cnt[1] for i in range(1,83)),cnt.most_common()[-4:])
if __name__=='__main__':
 for g in range(1,14):check(list(D.values()),g)
 for i in range(1,121,20): check(list(D.values()),1,i,i+21)
