import json,random,hashlib
M=2147483647
A=16807
K=0x0e4bc7e0
STEP=A*A%M
BACK=pow(STEP,-1,M)
mask=json.load(open('map.json'))
materials=open('materials.txt').read().split()
assert len(materials)==48 and sum(map(sum,mask))==1517
def cell(t):
    return int(t*4.656612875e-10*70),int((t*A%M)*4.656612875e-10*48)
def eyes(s):
    t=s^K
    assert 0<t<M
    v=[]
    for _ in range(5):
        for j in range(1000):
            t=t*STEP%M
            x,y=cell(t)
            if mask[y][x]:
                v.extend([x,y])
                break
        else: raise ValueError(s)
    return tuple(v)
def coords(v):
    return [(17968+512*x,-7104+512*y) for x,y in zip(v[::2],v[1::2])]
def alchemy(s):
    u=int(s*0.17127+1323.5903)*pow(A,6,M)%M
    v=((s>>1)+12534)*A%M
    order=list(range(4))
    for i in (3,2,1):
        v=v*A%M
        j=v*(i+1)//M
        order[j],order[i]=order[i],order[j]
    out=[]
    for _ in range(2):
        a=[]
        while len(a)<3:
            u=u*A%M
            z=30*u//M
            if z not in a:a.append(z)
        u=u*A%M
        a.append(30+18*u//M)
        out.extend(a[i] for i in order[:3])
        u=u*STEP%M
    return tuple(out)
def names(s):return [materials[j] for j in alchemy(s)]
def samples():
    rnd=random.Random(20261215)
    return [s for s in rnd.sample(range(1,M),100010) if 0<(s^K)<M][:100000]
if __name__=='__main__':
    assert names(123)==['lava','magic_liquid_invisibility','diamond','swamp','magic_liquid_movement_faster','wax']
    assert set(names(3633970)[3:])=={'water','oil','blood'}
    assert set(names(132411319)[3:])=={'soil','blood','radioactive_liquid'}
    assert set(names(132411319)[:3])=={'grass','magic_liquid_berserk','blood_worm'}
    assert coords(eyes(1249563923))==[(22064,-6080),(52272,14400),(52784,-5056),(52784,6208),(36400,2624)]
    with open('cases.txt','w') as out,open('positions.txt','w') as inp:
        for s in samples():
            z=eyes(s)
            print(s,*z,*alchemy(s),file=out)
            print(*z,file=inp)
    with open('mask.txt','w') as out:
        for row in mask:print(*row,file=out)
    assert hashlib.sha256(open('cases.txt','rb').read()).hexdigest()=='9b17008f0463d328d598523182160eb44972f861a433624b706207f301864004'
