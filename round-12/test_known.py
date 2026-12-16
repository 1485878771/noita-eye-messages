"""Generate valid ciphertexts with explicit decks, then ask the solvers to find any valid start."""
import csv,json,random,subprocess,sys
from pathlib import Path
from collections import Counter
from cases import specs
from two_cases import double
import itertools
from verifydata import key_for, alphabet, to_slot, encode, backcheck
rng=random.Random(20261215)
def plant(cases,exe):
    test=[]
    for case in cases:
        start=list(range(83));start.remove(66);rng.shuffle(start)
        slots=alphabet()
        triggers=set(to_slot(x) for x in case[2:]);assert triggers<=set(slots)
        # Random known keys, with the first two steps shared. Some examples
        # also share long initial segments to exercise the prefix tree.
        key=key_for(case,start)
        common=[key['first'],key['first']]+rng.choices(slots,k=rng.randrange(0,21))
        rows=[];tags=[]
        for l in range(9):
            seq=common+rng.choices(slots,k=49-len(common))
            seq[rng.randrange(23,49)]=to_slot(case[2+l%len(triggers)])
            out=encode(key,seq)
            rows.append(out)
            names=list(range(83))
            for prev,x in zip(out,out[1:]):
                assert x!=prev
                token=names[x];assert token!=66
                tags.append(token-int(token>66))
                names[prev]=token
        test.append((case,rows,tags))
    text=''.join(' '.join(map(str,(*case,*tags)))+'\n' for case,rows,tags in test)
    ret=subprocess.run([exe,'49','0','test','tags'],input=text,capture_output=True,text=True,check=True)
    answers=ret.stdout.splitlines()
    assert len(answers)==len(test)
    for line,(case,rows,tags) in zip(answers,test):
        v=list(map(int,line.split()))
        assert tuple(v[:len(case)])==case and v[len(case)]==1
        backcheck(case,v[len(case)+2:],rows,alphabet())
    print('Recovered and replayed',len(answers),'planted cases with',len(case)-2,'trigger(s)')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    old=[tuple(map(int,s.split()[:3])) for s in open('unresolved.txt')]
    plant(old,sys.argv[1])
    # Include triggers coinciding with swap endpoints.
    plant([(9,11,9,10),(24,26,57,26)]+[(c,d,e,f) for j,(c,d,e,f) in enumerate(double()) if j%10000==0],sys.argv[2])
