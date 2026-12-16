from cases import specs
def rest():
    spare=sorted(set(range(82))-{e for a,b,e in specs()})
    for a,b,e in specs():
        if e==57:continue
        for x in spare:yield a,b,e,x,x
if __name__=='__main__':
    for row in rest():print(*row)
