# Necessary partial-order constraints for simultaneous equality in two pairs.
from info import *
from check_final import read
from itertools import combinations
import sys,ctypes as C
lib=C.CDLL('libz3.so.4')
P=C.c_void_p
S=C.c_char_p
def fn(k,t,*a):
    f=getattr(lib,'Z3_'+k);f.restype=t;f.argtypes=a;return f
cfg=fn('mk_config',P)()
ctx=fn('mk_context',P,P)(cfg)
run=fn('eval_smtlib2_string',S,P,S)
def evaluate(s):return run(ctx,s.encode()).decode().strip()
def AND(*a):return '(and '+' '.join(a)+')'
def eq(a,b):return f'(= {a} {b})'
def num(n):return f'(_ bv{n} 7)'
def bv(x):return f'(ite {x} {num(1)} {num(0)})'
def ADD(xs):
 if not xs:return num(0)
 if len(xs)==1:return xs[0]
 i=len(xs)//2
 return f'(bvadd {ADD(xs[:i])} {ADD(xs[i:])})'
def test(i,j,control=False):
 pairs=[]
 for ka,kb,start,stop,miss in [('E1','W1',25,50,[25,33]),('E4','E5',21,45,[21,i,28,36,j])]:
    a=tables(data[ka]);b=tables(data[kb])
    for k in range(start,stop):
        if control:
            left,right=read(deck,ka),read(deck,kb)
            if left[k]==right[k]:pairs.append((a[k],b[k]))
        elif k not in miss:pairs.append((a[k],b[k]))
 T=set()
 for (t,r,A),(u,s,B) in pairs:
    if not r:T.add(t)
    if not s:T.add(u)
    T.update(set(A)^set(B))
 T=sorted(T)
 out=['(set-option :timeout 180000)','(set-logic QF_BV)']
 for t in range(83):out+=[f'(declare-const s{t} Bool)']
 for t in T:out+=[f'(declare-const x{t} (_ BitVec 7))']
 if not control:out+=['(assert s77)']
 else:
    d=deck.index(66)
    for t in T:
       out.append(f'(assert (= x{t} {num(82-abs(deck.index(t)-d))}))')
    for t in range(83):
       out.append(f"(assert (= s{t} {'true' if deck.index(t)<d else 'false'}))")
 # x ordinals from outside inward
 def lt(a,b):return 'false' if a==b else f'(bvult x{a} x{b})'
 def same(a,b):return eq(f's{a}',f's{b}')
 def add(expr):out.append('(assert '+expr+')')
 for t,u in combinations(T,2):add(f'(=> {same(t,u)} (not (= x{t} x{u})))')
 def cnt(l):return ADD([bv(x) for x in l])
 for (t,r,A),(u,s,B) in pairs:
    add(same(t,u));A,B=set(A),set(B)
    def number(M):return cnt([same(t,k) for k in sorted(M)])
    if r and s: add(eq(number(A-B),number(B-A)))
    elif r!=s:
       new,old,h=(A,B,t) if s else (B,A,u)
       terms=[AND(same(h,k),lt(h,k)) for k in T if k not in new and k!=h]
       add(f'(bvule (bvadd {number(new-old)} {cnt(terms)}) {number(old-new)})')
    elif t==u:
       f=lambda V:cnt([AND(same(t,k),lt(k,t))for k in sorted(V)])
       add(eq(f(A-B),f(B-A)))
    else:
       for p,q,X,Y in ((t,u,A,B),(u,t,B,A)):
          hit=[AND(same(p,k),lt(k,p))for k in sorted(Y-X)]
          cost=[AND(same(p,k),lt(k,p))for k in sorted(X-Y)]
          cost+=[AND(same(p,k),'true' if k==p else lt(p,k),lt(k,q)) for k in T if k not in Y and k!=q]
          op='bvuge'
          add(f'(=> {lt(p,q)} ({op} {cnt(hit)} {cnt(cost)}))')
 s='\n'.join(out)+'\n(check-sat)'
 if not control:open(f'order-{i}-{j}.smt2','w').write(s+'\n')
 ans=evaluate(s)
 print('positive control' if control else 'joint',i,j,ans,flush=True)
 assert ans==('sat' if control else 'unsat')
if __name__=='__main__':
 i,j=map(int,sys.argv[1:])
 deck=json.load(open('witnesses.json'))['joint']
 test(i,j,(i,j)==(0,0))
