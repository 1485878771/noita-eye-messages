from geom import *
assert len(P)==1517
assert (seedpos(1249563923)+[35840,0]).tolist()==[[22064,-6080],[52272,14400],[52784,-5056],[52784,6208],[36400,2624]]
for seed,k,m,h,tx,ty in [(1944,'E5',0,1,39561,7550),(1754,'E4',0,6,39782,7557)]:
 start=seedpos(seed)[int(k[1])-1]+[35840,0]
 end=F[k,m,h][-1]+start
 print(seed,k,start,end,end-[tx,ty])
 assert np.max(np.abs(end-[tx,ty]))<15
assert all((p[-1,0]>0 and p[-1,1]<0) for p in F.values())
assert min(p[:,0].min() for p in F.values())>-1420
assert max(p[:,0].max() for p in F.values())<12300
print("east bound",17968-1420,"west bound",-18384+12300)
