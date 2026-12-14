"""Build or query the remaining 4-range layouts, indexed by shorter side d."""
import itertools,sys,struct,zlib
from pathlib import Path
from collections import Counter
def make():
    expected={int(r[0]):int(r[3])for line in open('next.log')if (r:=line.split())}
    gaps=[(i,j)for i in range(1,52)for j in range(1,53-i)]
    idx={x:t for t,x in enumerate(gaps)}
    blocks=[(a,b,c) for a in range(1,28)for b in range(1,29-a)for c in range(1,30-a-b)]
    amt=0
    with open('remaining.bin','wb')as out:
        for d in range(23,42):
            table=Counter()
            for line in open('next'+str(d)):
                a,b,c,i,j,x=map(int,line.split())
                assert x==d
                table[a,b,c]|=1<<idx[i,j]
            n=sum(v.bit_count()for v in table.values())
            assert n==expected[d]
            amt+=n
            packed=zlib.compress(b''.join(table[u].to_bytes(166,'little')for u in blocks),9)
            out.write(struct.pack('<II',n,len(packed)));out.write(packed)
    print('archived',amt)
def stream(path='remaining.bin'):
    gaps=[(i,j)for i in range(1,52)for j in range(1,53-i)]
    with open(path,'rb')as f:
        for d in range(23,42):
            n,sz=struct.unpack('<II',f.read(8))
            data=zlib.decompress(f.read(sz));off=0
            for a in range(1,28):
             for b in range(1,29-a):
              for c in range(1,30-a-b):
               w=int.from_bytes(data[off:off+166],'little');off+=166
               while w:
                p=w&-w;w-=p;i,j=gaps[p.bit_length()-1]
                yield (a,b,c,i,j,d);n-=1
            assert off==len(data) and n==0
        assert not f.read()
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='make':make()
 elif len(sys.argv)>1 and sys.argv[1]=='unpack':
    files={d:open('resume'+str(d),'w') for d in range(23,42)}
    for q in stream():print(*q,file=files[q[-1]])
    for f in files.values():f.close()
 else:
    counts=Counter(r[-1]for r in stream())
    print('Remaining per d',dict(counts),'total',sum(counts.values()))
