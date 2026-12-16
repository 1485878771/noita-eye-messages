import hashlib,json,re,sys,csv
from pathlib import Path
def read(f,blob):
    b=Path(f).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==blob
    return b.decode('utf-8')
def clean(t):
    t=re.sub(' +',' ',re.sub('[^a-zäö ]+',' ',t.lower()))
    return [' abcdefghijklmnopqrstuvwxyzäö'.index(c) for c in t]
d=json.loads(read('second.json','6d9c396c10540731e8aee2f4b7028843f0f33248'))
with open('raw.csv') as f:
    assert d=={s[1].lower().replace(' ','-'):list(map(int,filter(None,s[2:]))) for s in list(csv.reader(f))[1:]}
for row in d.values():print(len(row)-1,*row[1:])
fi=clean(read(sys.argv[1],'1a2114e220efcd9715d9db58539701239fd169c2'))
m=read(sys.argv[2],'b2c99c7b9bc69563e9e9999d6271e87ad00fa881')
m=' '.join(line.split('\\vp* ')[-1] if line.startswith('\\v ') else line[3:] for line in m.splitlines() if line.startswith(('\\v ','\\p ')))
m=re.sub(r'\\zsp .*?\\zsp\*|\\z(?:qm|say)-[se][^\\]*?\\\*','',m)
assert '\\' not in m
en=clean(m)
for corpus in (fi[:len(fi)//2],fi[len(fi)//2:],en):print(len(corpus),*corpus)
# Stress test only. Link previously proposed related passages. Do not assert true plaintext.
links=[]
names=list(d)
for a,i,j,b,k,l,reps,_ in json.load(open('strong.json')):
    assert reps>=5 and j-i==l-k
    for t in range(j-i+1):
        if 0<i+t<len(d[a]) and 0<k+t<len(d[b]):links.append((names.index(a),i+t-1,names.index(b),k+t-1))
print(len(links))
for link in links:print(*link)
