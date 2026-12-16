import json,itertools,collections
E={a[0].upper()+a[-1]:b[1:] for a,b in json.load(open('eyes.json')).items()}
R=json.load(open('patterns.json'))
def lcp(*rows):
 return next((i for i,z in enumerate(zip(*rows))if len(set(z))>1),min(map(len,rows)))
def branch(rows,k):
 # all substrings length k with at least one following character, overlaps allowed
 d=collections.defaultdict(lambda:collections.defaultdict(list))
 for j,s in enumerate(rows):
  for i in range(len(s)-k):
   d[tuple(s[i:i+k])][s[i+k]].append((j+1,i+1))
 return d
def best(rows):
 # existence of 3 continuations at length k implies existence at k-1 (drop first character)
 k=0
 while max(map(len,branch(rows,k).values()),default=0)>=3:k+=1
 return k-1
assert len(E)==9 and sum(map(len,E.values()))==1027
for g in [('E1','E2','W1'),('E4','E5','W4')]:
 v=[E[t]for t in g];k=lcp(*v);print(g,k,[s[k]for s in v])
 assert len(set(s[k]for s in v))==3
print('minimum common header length to bypass branching test')
for mode,rows in enumerate(R):
 print('mode',mode,'lengths',list(map(len,rows)),'vocabulary',len(set(sum(rows,[]))))
 for n in [20,24]:
  d=branch(rows,n)
  print(n,'max multiplicity',max(sum(map(len,z.values())) for z in d.values()),'max continuations',max(map(len,d.values())))
  print('3+ count',sum(len(z)>=3 for z in d.values()))
 print('longest triple, forward / reverse / both',best(rows),best([s[::-1] for s in rows]),best(rows+[s[::-1]for s in rows]))
 for k in [20,24]:
  for length in range(k,0,-1):
   if max(map(len,branch(rows,length).values()))>=3:break
  print('header needed for',k,':',k-length)
 print('G9 positions with length',sum(len(x)-len(rows[8])+1 for x in E.values()))
 print('G9 and repeated 24+1 at any start',max(len(z)for z in branch([rows[8]],24).values()))
# Larger allowance: permit a different arbitrary input passage to start each row.
# Dynamic program computes the largest subset of eye rows embeddable while matching ALL pairwise lcp values.
def tree(rows):
 if len(rows)==1:return (1<<rows[0],None)
 k=lcp(*(list(E.values())[j] for j in rows))
 parts={}
 for j in rows:parts.setdefault(list(E.values())[j][k],[]).append(j)
 return (k,[tree(p) for p in parts.values()])
T=tree(list(range(9)))
def prune(S):
 a=[]
 for s in sorted(S,key=int.bit_count,reverse=True):
  if not any(t&s==s for t in a): a.append(s)
 return a
def embed(node,opts):
 k,ch=node
 if not ch:return [k] if any(len(s)>=len(list(E.values())[k.bit_length()-1]) for s in opts) else [0]
 # Need equal plaintext through k and different next symbols for different child groups.
 # A submask wholly in one child needs no agreement with absent sibling groups.
 d=collections.defaultdict(lambda:collections.defaultdict(list))
 for s in opts:
  if len(s)>k:d[tuple(s[:k])][s[k]].append(s)
 acc={0}
 for sub in ch:acc.update(embed(sub,opts))
 for pref,p in d.items():
  if len(p)<2:continue
  ell={0}
  for v in p.values():
   old=ell.copy()
   for sub in ch:
    def children(n):
     return n[0] if not n[1] else sum(children(q) for q in n[1])
    bits=children(sub)
    additions=embed(sub,v)
    ell.update(t|u for t in old if not t&bits for u in additions)
  acc.update(ell)
 return prune(acc)
for mode,rows in enumerate(R):
 for name,vals in [('forward',rows),('bidirectional',rows+[z[::-1]for z in rows])]:
  opts=[s[i:]for s in vals for i in range(len(s)-97)]
  m=embed(T,opts);count=max(map(int.bit_count,m))
  print('max subset',mode,name,count,'sets',['/'.join(t for j,t in enumerate(E)if b>>j&1) for b in m if b.bit_count()==count][:6])
