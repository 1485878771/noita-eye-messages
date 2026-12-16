import json,sys
rows=json.load(open('second.json'))
T=[set() for _ in range(83)]
for row in rows.values():
    for c in set(row[1:]):T[c].add(row.index(c,1))
for m in range(1,47):
    for k in [(m-1)//5]:
        print(m,k)
        for times in T:
            bits=sum(1<<i for i in set(t%m for t in times))
            print(bits%(1<<64),bits>>64)
