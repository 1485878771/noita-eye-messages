from model import M,A
pool="mud water_swamp water_salt swamp snow water blood acid magic_liquid_polymorph magic_liquid_random_polymorph magic_liquid_berserk magic_liquid_charm magic_liquid_movement_faster urine gold slime gunpowder_unstable".split()
def starting(s):
    q=s^0x93262e6f
    x=(q&4095)-4.5
    y=((q>>12)&4095)-4
    U=0xffffffff
    a=int(x*134217727)&U
    b=int(y*(134217727 if abs(x)<=1 else (y*3483.328+a)))&U
    c=s
    for r,t,v in [(13,8,13),(12,16,5),(3,10,15)]:
        a=((a-b-c)&U)^(c>>r)
        b=((b-a-c)&U)^((a<<t)&U)
        c=((c-a-b)&U)^(b>>v)
    k=c//252645135
    cuts=[0,4,6,25,12,39,52,9,21,64,78,92,104,118,18,32,44,0]
    z=c+(c<2**31)+(c==0)-k+(c%252645135<cuts[k] and not 0xc3c3c3c7<=c<0xc3c3c401)
    z=(((z+(c>2**31))&U)>>1)+(c==U)
    z=z*pow(A,1+(s&3),M)%M
    def draw(n):
        nonlocal z
        z=z*A%M
        return z*n//M
    r=draw(100)+1
    if r<=65:return pool[min(draw(100)//10,5)]
    if r<=70:return pool[6]
    if r<=99:
        draw(101)
        return pool[7+draw(6)]
    q=draw(100001)
    return pool[13 if q==666 else 14 if q==79 else 15+draw(2)]
if __name__=='__main__':
    assert [starting(s) for s in [123,5151515,123435616]]==['snow','mud','water']
    print([(s,starting(s))for s in [123,2,1462108645,2104374730,329003942,308151513,709143425,279744161,1089508770]])
