import sys,time
from make_sat import *
H,K,N=map(int,sys.argv[1:4])
s=generate(H,K,N).replace('90000','200000')
if len(sys.argv)>4:
 split=int(sys.argv[4])
 b=int(sys.argv[5]);s+='\n'+'\n'.join(f'(assert (= {t} {"true" if b>>j&1 else "false"}))'for j,t in enumerate(['r0','l1','l2','r1','r2'][:split]))
t=time.monotonic();print(evaluate(s+'\n(check-sat)'),time.monotonic()-t,flush=True)
