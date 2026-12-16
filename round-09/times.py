import json
def sets():
    first={i:set() for i in range(83)}
    token={i:set() for i in range(83) if i!=66}
    for row in json.load(open('second.json')).values():
        last=set()
        prev=66;state={i:i for i in token}
        for t,x in enumerate(row[1:],1):
            if x not in last:
                first[x].add(t)
                last.add(x)
            if t>1:
                u=state.pop(x)
                token[u].add(t)
                state[prev]=u
                prev=x
            else:assert x==66
    return list(first.values()),list(token.values())
if __name__=='__main__':
 for v in sets():
    print(len(v),sum(map(len,v)))
    for m in range(1,16):
        a=sorted(len({t%m for t in row}) for row in v)
        print(m,a[m-1],a[40],a[60],a[-1],a.count(m))
