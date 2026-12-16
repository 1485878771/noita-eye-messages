from itertools import permutations
import json
s="32411111321211111120311411241111311130121141111112111211222032421512112111303241111411111211112012242114111212212011115224122121112012151111412221230122422412212111201134111141111121211101215112411121223012151341112212120121111222412111221203152114111221113011342242122211201224211412112111303151124121112212031521141112211112012151124112111123031511241221111130121142211112121121301211111111242111212110121142114122212303151115121121230324224212221120311411241123121203151342121111"
def constraints(rows,steps):
    p={}
    for row in rows:
        i=0
        for sym in row:
            d=steps[sym]
            if not d:
                i=0
                continue
            for j in range(i,i+d-1):
                opposite=j==i+d-2
                if p.setdefault(j,opposite)!=opposite:return None
            i+=d
    return p
def candidates(rows,steps):
    return [m for m in permutations(steps) if constraints(rows,m)!=None]
control=[list(map(int,r)) for r in s.split('0')]
p=constraints(control,range(6))
print('control',len(p),set(range(29))-p.keys(),[m for m in permutations(range(1,6)) if constraints(control,(0,)+m)!=None])
found=[]
for a,b,c in __import__('itertools').product([0,1],repeat=3):
    key=[a]
    for j in range(29):key.append(b if j==8 else c if j==16 else key[-1]^p[j])
    bits=''.join(str(key[sum(r[:h+1])-1]) for r in control for h in range(len(r)))
    out=bytes(int(bits[h:h+8],2) for h in range(0,len(bits),8))
    print(sum(32<=n<=126 for n in out),out[:12])
    if all(32<=n<=126 for n in out):found.append(''.join(map(str,key)))
assert found==['110011110100111100101001010110']
print('unique printable key',found[0])
data=list(json.load(open("second.json")).values())
print('triangles',list(map(len,data)))
def raw(t):
    return (t//25,t//5%5,t%5)
def scan(down,up):
    rows=[]
    for seq in data:
        rs=[]
        for x in range(0,len(seq),26):
            top,bot=[],[]
            for i,t in enumerate(seq[x:x+26]):
                v=raw(t)
                a,b,c=[v[j] for j in (up if i%2 else down)]
                if i%2:top+=[c];bot+=[b,a]
                else:top+=[a,b];bot+=[c]
            rs.extend([top,bot])
        rows.append(rs)
    return rows
base=(0,1,2)
rs=scan(base,base)
print('first',rs[0][0],rs[0][1],sum(map(len,rs)))
modes=[range(1,6),range(5)]
def test(rows):return [len(candidates(rows,steps)) for steps in modes]
for skip in [0,1,2]:
    tris=[[x for t in row[skip:] for x in raw(t)] for row in data]
    print('trigram order skip',skip,test(tris))
for flip in (False,True):
    rows=[r[::-1] if flip else r for msg in rs for r in msg]
    print('row',flip,test(rows),test([msg[0] for msg in rs] if not flip else [msg[0][::-1] for msg in rs]),[test([r[::-1] if flip else r for r in msg]) for msg in rs])
for panel in ('row','message','snake','right','top only'):
    passes=[]
    for d in permutations(range(3)):
        for u in permutations(range(3)):
            rs=scan(d,u)
            if panel=='row':rows=[r for msg in rs for r in msg]
            if panel=='message':rows=[sum(msg,[]) for msg in rs]
            if panel=='snake':rows=[sum([r[::-1] if i%2 else r for i,r in enumerate(msg)],[]) for msg in rs]
            if panel=='right':rows=[r[::-1] for msg in rs for r in msg]
            if panel=='top only':rows=[msg[0] for msg in rs]
            passes.append(test(rows))
    print(panel,list(map(sum,zip(*passes))))
    assert not any(map(sum,passes))
def calendar(rows):
    # Two static output tables indexed by a cyclic 30-bit calendar.
    return min(max(len({v for r in rows for i,v in enumerate(r[1:])
                        if found[0][(i+q)%30]==u}) for u in '01') for q in range(30))
other=[r for i,r in enumerate(data) if i not in (0,5)]
print('calendar min capacity, full and seven',calendar(data),calendar(other))
assert calendar(data)==82 and calendar(other)==81
