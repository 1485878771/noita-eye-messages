import json,itertools
from pathlib import Path
def specs():
    key=json.loads(Path('prefix.json').read_text())
    L,a,b,c,d,e=map(int,Path('prefix.txt').read_text().splitlines()[0].split())
    assert L==48
    slots={b if r==a else a if r==b else r for r in (s-1 for s in key['alphabet'])}
    assert e in slots and len(slots)==29
    for E in sorted(slots):
        for C,D in itertools.combinations(sorted(set(range(82))-{a,b}),2):
            yield C,D,E
if __name__=='__main__':
    for s in specs():print(*s)
