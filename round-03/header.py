from info import data
import subprocess
def scan(m):
 tasks=[]
 for a in range(m):
    time=[set() for t in range(83)]
    for row in data.values():
        for i,c in enumerate(row[1:]):time[c].add((i+a*row[0])%m)
    tasks.append(f'{m} {m*30//83}')
    for group in time:
        v=sum(1<<j for j in group)
        tasks.append(f'{v%(1<<64)} {v>>64}')
 out=subprocess.run(['./orbit','2000000'],input='\n'.join(tasks)+'\n',text=True,capture_output=True,check=True)
 rows=[list(map(int,r.split()))for r in out.stdout.splitlines()]
 assert len(rows)==m
 return m,sum(r[-1]for r in rows),[a for a,r in enumerate(rows)if r[2]]
if __name__=='__main__':
 from concurrent.futures import ThreadPoolExecutor
 with ThreadPoolExecutor(4) as pool:
    for m,n,z in pool.map(scan,range(1,84)):
        print(m,n,len(z),*z,flush=True)
