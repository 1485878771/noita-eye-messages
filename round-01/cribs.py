"""Candidates are represented by equality classes, not plaintext copies."""
from recency import *
def show(k,start,p,mode):
    x=D[k][start:start+len(p)]
    f=conflicts(p,x)
    hits=[(u+start,t+start,j+start) for u,t,j in f]
    width,a,holes=band(p,x)
    print(k,mode,'start',start,'length',len(p),'forbidden',len(hits),'compact',
        min(hits,key=lambda h:h[2]-h[0]) if hits else '-', 'band >=',width,'witness start',a+start,
        'holes',[q+start for q in holes])
    print(' unbroken prefix length',min((v[2]-start for v in hits),default=len(x)))
def main():
    candidates=json.load(open('candidates.json'))
    for label,p in candidates.items():
        k=label[:2];show(k,len(D[k])-len(p),p,label[3:])
        tested=passed=0
        for name,row in D.items():
            for a in range(1,len(row)-len(p)+1):
                tested+=1;passed+=not conflicts(p,row[a:a+len(p)])
        print(' all possible body placements:',tested,'survived:',passed)
if __name__=='__main__': main()
