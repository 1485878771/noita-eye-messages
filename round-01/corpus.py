"""Optional larger test on two public-domain works, no network access required.
Place the two source files next to this script as described in the report."""
from recency import D,prev,pat
import hashlib,html,json,random,re
from pathlib import Path
import numpy as np

def read(path,oid):
    b=Path(path).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==oid
    return b.decode('utf8')
def sources():
    m=read('mead.usfm','b2c99c7b9bc69563e9e9999d6271e87ad00fa881')
    m=' '.join(line.split('\\vp* ')[-1] if line.startswith('\\v ') else line[3:] for line in m.splitlines() if line.startswith(('\\v ','\\p ')))
    m=re.sub(r'\\zsp .*?\\zsp\*|\\z(?:qm|say)-[se][^\\]*?\\\*','',m)
    assert '\\' not in m
    w=read('hm107.md','7af04519c47275aa674366d9b706f20b3d7a1d3e')
    w=w[w.index('NATURE (speaks'):w.rindex('<center>')]
    w=html.unescape(re.sub(r'<[^>]*>|p\. 1[234]\d\b|_{2,}',' ',w))
    return [' '.join(v.split()) for v in (m,w)]
def audit(m,w):
    a=m[m.index('There is no Good that can be got'):].split(';')[0]+';'
    b=w[w.index('Sublime that which is the lowest'):].split('.')[0]+'.'
    for p,v in zip(json.load(open('candidates.json')).values(),(a.replace(' ',''),b.replace(' ',''),b.replace(' ','')[:-1],b,b.upper()),strict=True):
        assert pat(v)==tuple(p)
    print('candidate patterns verified',a.replace(' ','')[72:79])
def scan(row,v):
    last=prev(row)
    ok=np.arange(len(v)-len(row)+1)
    n=len(ok)
    for j in range(len(row)):
        for i in range(j):
            if last[i]>=0 and last[j]<=last[i]:
                ok=ok[v[ok+i]!=v[ok+j]]
                if not len(ok):return n,j,ok
    return n,len(row),ok
def run():
    books=sources()
    audit(*books)
    rng=random.Random(97141)
    nt=ns=0
    for title,s in zip(('Mead','Waite'),books):
        for mode,u in [('no_space',s.replace(' ','')),('space',s),('letters',re.sub('[^A-Za-z]','',s).upper())]:
            v=np.array(list(map(ord,u)),np.int32)
            print(title,mode,'length',len(u),'distinct',len(set(u)))
            for name,row in D.items():
                n,j,ok=scan(row[1:],v)
                print(name,n,'max_prefix',j,'of',len(row)-1,'survivors',len(ok),ok[:8])
                nt+=n;ns+=len(ok)
            # Synthetic positive control per mode. Different symbols can share a slot.
            start=rng.randrange(len(u)-150); deck=list(range(83));rng.shuffle(deck)
            d=rng.randrange(83);slots={c:rng.randrange(83) for c in sorted(set(u))}
            x=[]
            for c in u[start:start+130]:
                t=deck.pop(slots[c]);x.append(t);deck.insert(d,t)
            assert start in scan(x,v)[2]
    print('total placements',nt,'survivors',ns,'synthetic controls 6 passed')
if __name__=='__main__':run()
