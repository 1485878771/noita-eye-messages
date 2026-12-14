from info import data
import subprocess
def trial(skip,e):
 T=[set()for i in range(83)]
 for k,row in data.items():
    if k not in skip:
      for i,c in enumerate(row[1:]):T[c].add(i)
 def prove(m,k):
    feed=[f'{m} {k}']
    for a in T:
        v=sum(1<<j for j in {t%m for t in a})
        feed.append(f'{v%(1<<64)} {v>>64}')
    p=subprocess.run(['./orbit','4000000'],input='\n'.join(feed)+'\n',text=True,capture_output=True,check=True)
    return int(p.stdout.split()[2])==0
 p=e*30//83
 allowed=sum(len({t%e for t in a})<=p for a in T)
 assert sum(len({t%e for t in a})<p for a in T)<e
 # A cheap exception consumes e distinct eligible labels. Even an empty
 # signature can be used by only one cycle.
 low=[i*30//83+1 for i in range(84)]
 low[e]=p+1
 def lowerbound():
    d=[(0,[])]
    for i in range(1,84):
       d.append(min((low[m]+d[i-m][0],[m]+d[i-m][1]) for m in range(1,i+1)))
    return min((j*p+d[83-j*e][0],[e]*j+d[83-j*e][1]) for j in range(allowed//e+1))
 forbidden=set()
 print(skip,'exception',e,'eligible',allowed,flush=True)
 for it in range(200):
    v,part=lowerbound()
    if v>30:break
    choices=[m for m in part if m!=e and m not in forbidden and low[m]<m]
    if not choices:break
    m=max(choices);passed=prove(m,low[m])
    print(m,low[m],passed,flush=True)
    if passed:low[m]+=1
    else:forbidden.add(m)
 print('DP',skip,lowerbound(),flush=True)
if __name__=='__main__':
 for a,b,e in [('E5','W2',7),('E5','W4',1),('W2','W4',3)]:trial((a,b),e)
