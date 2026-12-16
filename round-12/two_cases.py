from cases import specs
from itertools import combinations
def double():
    choices=sorted({e for c,d,e in specs()})
    for c,d,e in specs():
        for f in choices:
            if f>e:yield c,d,e,f
if __name__=="__main__":
    for case in double():print(*case)
