import ctypes as C,sys
dll=C.CDLL('libz3.so.4')
P=C.c_void_p;S=C.c_char_p
def fn(k,t,*a):
 f=getattr(dll,'Z3_'+k);f.restype=t;f.argtypes=a;return f
cfg=fn('mk_config',P)();ctx=fn('mk_context',P,P)(cfg);run=fn('eval_smtlib2_string',S,P,S)
def evaluate(s):return run(ctx,s.encode()).decode().strip()
R=[(t,a+b*2**64)for t,a,b in(map(int,l.split())for l in open('constraints.txt'))]
def generate(H,K,N):
    out=['(set-option :timeout 90000)','(set-logic QF_FD)']
    def declare(x):out.append(f'(declare-const {x} Bool)')
    def require(x):out.append(f'(assert {x})')
    def atleast(xs,k):return f'((_ at-least {k}) '+' '.join(xs)+')'
    for t in range(83):
        if t!=66:declare('s%d'%t)
    slots=[f'{d}{i}'for d in 'lr' for i in range(H)]
    for s in slots:declare(s)
    require('l0')
    require('(or r0 r1 r2)')
    require(f'((_ at-most {K}) '+' '.join(slots)+')')
    sides=[f's{i}'for i in range(83)if i!=66]
    require(atleast(sides,8));require(atleast([f'(not {s})'for s in sides],8))
    for t,a in R:
        n=a.bit_count()
        if n>N:continue
        xs=[f's{i}' for i in range(83)if a>>i&1]
        for j in range(n+1):
           if min(j,n-j)>=H:continue
           terms=[]
           if j:terms.append(atleast(xs,j))
           if j<n:terms.append(f'(not {atleast(xs,j+1)})')
           cond='(and '+' '.join(terms)+')' if terms else 'true'
           if j<H:require(f'(=> (and s{t} {cond}) l{j})')
           if n-j<H:require(f'(=> (and (not s{t}) {cond}) r{n-j})')
    return '\n'.join(out)
if __name__=='__main__':
 h,k,n=map(int,sys.argv[1:])
 x=generate(h,k,n)+'\n(check-sat)'
 ret=evaluate(x);print(ret,flush=True)
 if ret=='sat': print(evaluate('(get-model)'))
