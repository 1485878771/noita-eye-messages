import json
rows=list(json.load(open("second.json")).values())
KEY='110011110100111100101001010110'
def options(r,key,both):
    pats=set()
    for i in range(len(r)-len(key)+1):
        for k in ([key,key[::-1]] if both else [key]):
            u=v=0
            for a,b in zip(r[i:],k):
                if b=='1':u|=1<<a
                else:v|=1<<a
            if not u&v:pats.add((u,v))
    return list(pats)
def search(rows,key,both):
    blocks=[options(r,key,both) for r in rows]
    def go(rem,taken):
        nonlocal best
        best=max(best,taken)
        if taken+len(rem)<=best:return
        r=min(rem,key=len)
        nxt=rem.copy();nxt.remove(r)
        for u,v in r:
            new=[[p for p in block if not (p[0]&v or p[1]&u)] for block in nxt]
            go([b for b in new if b],taken+1)
        go(nxt,taken)
    best=0
    go([b for b in blocks if b],0)
    return list(map(len,blocks)),best
if __name__=='__main__':
 for k in [KEY,KEY[::-1]]:
    for b in [False,True]:print(search(rows,k,b))
def phase_search():
    variants=[KEY[q:]+KEY[:q] for q in range(30)]
    pool=[list(set().union(*(options(r,t,True) for t in variants))) for r in rows]
    best=0
    def visit(rem,n):
        nonlocal best
        best=max(n,best)
        if n+len(rem)<=best:return
        c=min(rem,key=len); extra=rem.copy();extra.remove(c)
        for x,y in c:
            new=[[p for p in a if not (p[0]&y or p[1]&x)] for a in extra]
            visit([b for b in new if b],n+1)
        visit(extra,n)
    visit(pool,0)
    print('independent phases',list(map(len,pool)),best)
    assert best==3
if __name__=='__main__':
    print('common phases', [search(rows,KEY[q:]+KEY[:q],True)[1] for q in range(30)])
    phase_search()
if __name__=='__main__':
    assert search(rows,KEY,True)[1]==2
    # planted two-valued assignment, with different index choices for each window
    sim=[[int(bit)*40+(i+shift)%40 for i,bit in enumerate(KEY)] for shift in range(9)]
    assert search(sim,KEY,True)[1]==9
    print('planted key recovered in nine messages')
