from info import data
import subprocess
def test(skip):
    T=[set() for _ in range(83)]
    for k,row in data.items():
        if k not in skip:
           for i,x in enumerate(row[1:]):T[x].add(i)
    text=[]
    for m in range(1,84):
        text.append(f'{m} {30*m//83}')
        for A in T:
            v=sum(1<<j for j in set(i%m for i in A))
            text.append(f'{v%(1<<64)} {v>>64}')
    result=subprocess.run(['./orbit','2000000'],text=True,input='\n'.join(text)+'\n',capture_output=True,check=True)
    tests=[list(map(int,l.split()))for l in result.stdout.splitlines()]
    assert len(tests)==83
    fail=[m for m,k,z,n in tests if z]
    print(skip,'missing',sum(not a for a in T),'excluded',83-len(fail),'inconclusive',fail,'nodes',sum(r[3]for r in tests),flush=True)
if __name__=='__main__':
    from itertools import combinations
    for skip in combinations(data,2):test(skip)
