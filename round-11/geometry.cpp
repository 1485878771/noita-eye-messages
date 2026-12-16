// Necessary geometry for E4/E5 with only four input differences at 21--24.
// The normalized trigger is cell zero. Physical indices use t=0 at 21.
#include <bits/stdc++.h>
using namespace std;
using M=__uint128_t;
int a,b,c,d;
long long total,counts[17],passes[16][6];
int mod(int x){return x>=82?x-82:(x<0?x+82:x);}
int applyQ(int j,int t){
  int k=mod(j-t);
  if(k==a)k=b;else if(k==b)k=a;else if(k==c)k=d;else if(k==d)k=c;
  return mod(k+t);
}
int before(int j,int t,int mask,int side){
  for(int i=t-1;i>=0;i--)if((mask>>i&1)==side)j=applyQ(j,i);
  return j;
}
int after(int j,int mask,int side){
  for(int i=0;i<4;i++)if((mask>>i&1)==side)j=applyQ(j,i);
  return j;
}
int main(){
  for(a=0;a<82;a++)for(b=a+1;b<82;b++)for(c=a+1;c<82;c++)if(c!=b)for(d=c+1;d<82;d++)if(d!=b){
    ++total;
    M x=(M(1)<<a)|(M(1)<<b)|(M(1)<<c)|(M(1)<<d);
    M y=x|(x<<1)|(x<<2)|(x<<3);y=(y|y>>82)&((M(1)<<82)-1);
    int h=__builtin_popcountll(y)+__builtin_popcountll(y>>64);counts[h]++;
    if(h<13||h>15)continue;
    for(int m:{8,9,12,13}){
       ++passes[m][0];
       int l=before(1,1,m,0),r=before(3,3,m,1);
       if(l!=r)continue;
       ++passes[m][1];
       if(after(l,m,0)==after(r,m,1))continue;
       ++passes[m][2];
       // The four selected tags are distinct except L22 = R24.
       int x0=before(0,0,m,m&1),x2=before(2,2,m,m>>2&1);
       if(x0==l||x2==l||x2==x0)continue;
       ++passes[m][3];
       // A distinct three-tag chain 58 -> 79 -> 47 must avoid all tags
       // already fixed by the four trigger slots (none belong to the chain).
       auto partner=[&](int p){return before(after(p,m,0),4,m,1);};
       auto allowed=[&](int p){return p!=x0&&p!=l&&p!=x2;};
       for(int p=0;p<82;p++){
         int q=partner(p),r=partner(q);
         if(p!=q&&q!=r&&p!=r&&allowed(p)&&allowed(q)&&allowed(r)){
            passes[m][4]++;int moved=0;for(int z=0;z<82;z++)if(z!=x0&&z!=x2&&partner(z)!=z)moved++;if(moved>=13)passes[m][5]++;break;
         }
       }
    }
  }
  cout<<total<<"\n";
  for(int i=0;i<=16;i++)if(counts[i])cout<<i<<" "<<counts[i]<<endl;
  for(int m:{8,9,12,13}){
     cout<<m;for(auto n:passes[m])cout<<" "<<n;cout<<endl;
  }
}
