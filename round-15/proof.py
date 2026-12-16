from model import *
from flask import starting
s=2
z=eyes(s)
group=[2]
while True:
 u=(group[-1]^K)*STEP%M
 x,y=cell(u)
 if mask[y][x]:break
 group.append(u^K)
assert group[1]==1462108645 and len(group)==8 and all(eyes(t)==z for t in group)
assert set(alchemy(2)).isdisjoint(alchemy(group[1]))
for j in [0,3]:assert len(set(tuple(sorted(alchemy(t)[j:j+3])) for t in group))==8
print('east',coords(z))
print('west',[(x-71680,y) for x,y in coords(z)[:4]])
for t in group:print(t,starting(t),names(t))
