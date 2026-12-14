def solve(N,bounds,top):
 A=[[c]*(N+1) for c in bounds]
 for m,k,j,z,n in top:
    if z==0:
        for x in range(j,N+1):A[m][x]=max(A[m][x],k+1)
 d=[[(0,[])]+[(1000,[])]*N]
 for length in range(1,84):
    d.append([min((A[m][r]+d[length-m][t-r][0],[(m,r,A[m][r])]+d[length-m][t-r][1])for m in range(1,length+1) for r in range(0,min(m,t)+1)) for t in range(N+1)])
 return d,A
