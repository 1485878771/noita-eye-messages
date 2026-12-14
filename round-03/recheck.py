from cycle import signatures
import subprocess
def main():
 rows=open('jobs.txt').read().splitlines()
 top=list(map(int,rows[0].split()[1:]))
 for name in ['orbit','top']:
    cases=[]
    parts=[] if name=='orbit' else ['14 '+' '.join(map(str,top))]
    for line in rows[1:]:
        m,k,q,n=map(int,line.split())
        if (n==83)!=(name=='orbit'):continue
        parts.append(f'{m} {k}' if n==83 else f'{m} {k} {k}')
        tags=range(83) if n==83 else top
        sig=signatures(m)
        for t in tags:parts.append(f'{sig[t]%(1<<64)} {sig[t]>>64}')
        cases.append((m,k,q))
    r=subprocess.run(['./'+name,'10000000'],input='\n'.join(parts)+'\n',text=True,capture_output=True,check=True)
    out={}
    for l in r.stdout.splitlines():
        v=list(map(int,l.split()))
        if v[-2]==0:out[tuple(v[:2])]=v[2] if len(v)==5 else v[0]
    for m,k,q in cases:assert out.get((m,k),999)<=q,(m,k,q,out.get((m,k)))
    print(name,'passed',len(cases))
if __name__=='__main__':main()
