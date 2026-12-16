import json,sys
rows=json.load(open('second.json'))
T={i:set() for i in range(83) if i!=66}
for row in rows.values():
    assert row[1]==66
    token={x:x for x in T}
    prev=66
    for t,x in enumerate(row[2:],2):
        u=token.pop(x)
        T[u].add(t)
        token[prev]=u
        prev=x
assert all(T.values())
for m in range(1,83):
    print(m,int(sys.argv[1])*m//82)
    for times in T.values():
        bits=sum(1<<i for i in set(t%m for t in times))
        print(bits%(1<<64),bits>>64)
