"""Optional test. Supply the two cited source files. Needs NumPy."""
from verify import data
import itertools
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
M,W=sources()
from collections import defaultdict
def triple(vs,n):
 d={}
 for v in vs:
    for j in range(len(v)-n):
        a=v[j:j+n];b=v[j+n]
        if a not in d:d[a]=b
        elif b not in d[a]:d[a]+=b
 return {a:b for a,b in d.items() if len(b)>=3}
def follow(vs,heads):
 out={a:set() for a in heads}
 for s in vs:
    for a in heads:
        j=-1
        while (j:=s.find(a,j+1))!=-1:
            if j+len(a)<len(s):out[a].add(s[j+len(a)])
 return out
def full(vs,h):
 A=triple(vs,24-h)
 B=triple(vs,20-h)
 four=follow(vs,{v[:9-h] for v in B})
 six=follow(vs,{v[:5-h] for v in B})
 F=[v for v in B if len(four[v[:9-h]])>=2]
 G=[v for v in F if len(six[v[:5-h]])>=3]
 both=[(a,b) for a in A for b in G if a[:2-h]==b[:2-h] and a[2-h]!=b[2-h]]
 return len(A),len(B),len(F),len(G),len(both),both[:2]
for h in range(3):
 print('h',h)
 for label,f in [('original',lambda t:t),('lower',str.lower),('nospace',lambda t:t.replace(' ','')),('letters',lambda t:re.sub('[^a-z]','',t.lower()))]:
    vs=list(map(f,[M,W]))
    print(label,full(vs,h))
 print('control',full([''.join(chr(400+n) for n in s[1+h:]) for s in data],h)[:5])
rng=np.random.default_rng(20081993)
def test(x,start=50):
 return sum(a==b for r,s in itertools.combinations(x,2) for a,b in zip(r[start:],s[start:]))
def exp(d,v,start=50,T=10000):
 lens=[len(r)-start for r in d];a=np.frombuffer(v.encode('utf-32-le'),dtype='<i4')
 obs=test(d,start);sims=[]
 for _ in range(T//1000):
    tabs=[a[rng.integers(0,len(a)-n+1,(1000,1))+np.arange(n)] for n in lens]
    counts=sum(np.sum(r[:,:min(r.shape[1],s.shape[1])]==s[:,:min(r.shape[1],s.shape[1])],axis=1) for r,s in itertools.combinations(tabs,2))
    sims.extend(counts.tolist())
 print(len(d),start,obs,len(sims),sum(t<=obs for t in sims),min(sims),np.percentile(sims,[2.5,50,97.5]))
for d in [data,[x for h,x in enumerate(data) if h not in (0,5)]]:
 for v in [M,W,re.sub('[^a-z]','',M.lower()),re.sub('[^a-z]','',W.lower())]:exp(d,v)
# Confirm exact positions of the three occurrences in the normalized source.
phrase='Thou art whatever I may '
hits=[m.start() for m in re.finditer(phrase,M)]
assert hits==[42327,42355,42383] and len(phrase)==24
assert [M[i+24:].split()[0] for i in hits]==['be;','do;','speak.']
print('Mead offsets',hits)
