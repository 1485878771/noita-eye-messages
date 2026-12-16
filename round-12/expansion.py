from cases import specs
def extend():
    spare=sorted(set(range(82))-{e for a,b,e in specs()})
    for a,b,e in specs():
        if e!=57:continue
        for x in spare:
            for z in [57,x]:yield a,b,z,x,x
if __name__=='__main__':
    for row in extend():print(*row)
