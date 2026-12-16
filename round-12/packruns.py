"""Check ordered results against their exact case lists and store search node counts compactly."""
from pathlib import Path
from itertools import zip_longest,chain
from two_cases import double
from rest import rest
import sys,struct,zlib

def pack(mode,files,dest):
    keys=double() if mode=='pairs' else rest()
    n=0; buf=bytearray();maxnodes=0
    for key,line in zip_longest(keys,files):
        assert key is not None and line
        v=list(map(int,line.split()))
        if mode=='pairs':
            assert len(v)==6 and tuple(v[:4])==key
        else:
            assert len(v)==7 and tuple(v[2:5]+v[:2])==key
        assert v[-2]==0 and v[-1]>0
        maxnodes=max(maxnodes,v[-1]);buf.extend(struct.pack('<I',v[-1]));n+=1
    assert n=={'pairs':1282960,'rest':4689440}[mode]
    Path(dest).write_bytes(zlib.compress(buf,9))
    print(mode,n,'excluded, largest tree',maxnodes)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    handles=[open(p) for p in sys.argv[3:]]
    lines=(line for batch in zip_longest(*handles) for line in batch if line is not None) if len(handles)>1 else handles[0]
    pack(sys.argv[1],lines,sys.argv[2])
