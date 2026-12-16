from info import *
def build(i,j,start,end):
 a,b=tables(data[i]),tables(data[j])
 v=[]
 for k in range(start,end):
    (t,r,A),(u,s,B)=a[k],b[k]
    f=lambda x:sum(1<<p for p in x)
    L,R=f(set(A)-set(B)),f(set(B)-set(A))
    v.append((k,t,u,r,s,L,R))
 return v
def export(i,j,start,end):
 print(i,j,start,end)
 for k,t,u,r,s,L,R in build(i,j,start,end):
    print(k,t,u,int(r),int(s),L%(2**64),L>>64,R%(2**64),R>>64)
if __name__=='__main__':
 export('E4','E5',21,45)
 export('E1','W1',25,50)
