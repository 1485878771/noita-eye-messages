// Constraint propagation for arbitrary slot sets. g++ -std=c++17 -O3 -march=native
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;
using U=uint64_t;using M=__uint128_t;
M bit(int i){return M(1)<<i;}
int pop(M m){return __builtin_popcountll(U(m))+__builtin_popcountll(U(m>>64));}
int low(M m){return U(m)?__builtin_ctzll(U(m)):64+__builtin_ctzll(U(m>>64));}
const M ALL=(bit(83)-1)^bit(66);
struct C {M t,a;};
vector<C> obs;
M slots[2]; int cap[2];
long long nodes,limit=100000;
M witness;
#ifdef POSITIVE_TEST
M planted;
bool guided;
#endif
bool allowed(M sl,int l,int h){return (sl>>l)&(bit(h-l+1)-1);}
int dfs(M L,M R){
 if(++nodes>limit)return -1;
 int b=-1;
 while(true){
   M assigned=L|R;
   int l=pop(L),r=pop(R);
   if(l>cap[0]||r>cap[1])return 0;
   if(l==cap[0])R=ALL^L;
   if(r==cap[1])L=ALL^R;
   int score[83]={};
   for(auto [t,a]:obs){
     int x=pop(a&L),y=pop(a&R);
     M f=a&~(L|R);int z=pop(f);
     int n=x+y+z;
     auto valid=[](M sl,int lo,int hi){return hi>=lo&&allowed(sl,lo,hi);};
     bool okL=!(R&t)&&valid(slots[0],max(x,n-cap[1]),min(x+z,cap[0]-1));
     bool okR=!(L&t)&&valid(slots[1],max(y,n-cap[0]),min(y+z,cap[1]-1));
     if(!okL&&!okR)return 0;
     if(!okL)R|=t;
     if(!okR)L|=t;
     if(z){
       if(!okR){
         if(!allowed(slots[0],x,x+z-1))L|=f;
         if(!allowed(slots[0],x+1,x+z))R|=f;
       }
       if(!okL){
         if(!allowed(slots[1],y,y+z-1))R|=f;
         if(!allowed(slots[1],y+1,y+z))L|=f;
       }
       bool freeL=!okL||!allowed(~slots[0],x,x+z);
       bool freeR=!okR||!allowed(~slots[1],y,y+z);
       if(freeL && freeR)continue;
       if(okL&&okR)score[low(t)]+=500/z;
       if(z<9)for(M u=f;u;u&=u-1)score[low(u)]+=200/(z*z);
     }
   }
   if((L|R)!=assigned)continue;
   if(assigned==ALL){witness=L;return 1;}
   b=low(ALL^assigned);
   for(M u=ALL^assigned;u;u&=u-1)if(score[low(u)]>score[b])b=low(u);
   break;
 }
#ifdef POSITIVE_TEST
 if(guided)return (planted&bit(b))?dfs(L|bit(b),R):dfs(L,R|bit(b));
#endif
 int p=dfs(L|bit(b),R);
 return p?p:dfs(L,R|bit(b));
}
int solve(M layout,int d){
 cap[0]=d;cap[1]=82-d;slots[0]=slots[1]=0;
 for(int i=0;i<83;i++)if(i!=d&&(layout&bit(i)))slots[i>d]|=bit(abs(i-d)-1);
 nodes=0;return dfs(0,0);
}
int main(int argc,char**argv){
 int t;U a,b;
 while(scanf("%d%lu%lu",&t,&a,&b)==3)obs.push_back({bit(t),M(a)|(M(b)<<64)});
 assert(obs.size()==454);
 sort(obs.begin(),obs.end(),[](C a,C b){return pop(a.a)<pop(b.a);});
 int q=argc>1?atoi(argv[1]):30;
 if(argc>2)limit=atoll(argv[2]);
 int counts[4]={};long long total=0;
 for(int s=1;s<=41;s++)for(int off=0;off<83;off++){
   M mask=0;
   for(int i=0;i<q;i++)mask|=bit((off+s*i)%83);
   for(int d=0;d<=82;d++){
    if(((mask|bit(d))&(bit(0)|bit(82)))!=(bit(0)|bit(82))){counts[0]++;continue;}
    int res=solve(mask,d);total+=nodes;
    counts[2+res]++;
    if(res)printf("status %d step %d offset %d depth %d nodes %lld\n",res,s,off,d,nodes);
   }
 }
 printf("q=%d span=%d unknown=%d impossible=%d feasible_relaxation=%d nodes=%lld\n",q,counts[0],counts[1],counts[2],counts[3],total);
 return 0;
}
