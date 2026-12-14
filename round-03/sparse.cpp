#include <omp.h>
// Enumerate the short side in increasing order. For each prefix with one
// token left, maintain a bitset of candidate tokens witnessing each rank.
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t; using W=__uint128_t;
W bit(int i){return W(1)<<i;}
int pc(W a){return __builtin_popcountll(a)+__builtin_popcountll(a>>64);}
struct Obs{W t,m;int n;};vector<Obs> data0;
long long total[32],leaf[32],miss[32];int K=7;
W all=(bit(83)-1)^bit(66);
W prefix(int i){return bit(i)-1;}
void check(W pick,int low,int id){
 W cand=all&~prefix(low);
 if(!cand)return;
 total[id]+=pc(cand);leaf[id]++;
 W cover[85]={};
 // Bit j of cover[d] means final choice j forces distance d on the long side.
 for(auto r:data0)if(!(r.t&pick)){
   int k=r.n-pc(r.m&pick);
   cover[k+1]|=~(r.m|r.t);
   cover[k]|=r.m;
 }
 cover[82-K]|=all; // long side length 82-K, hence max index 82-K
 // All short sides are nonempty. Need another 30 on long side.
 W b0=0,b1=0,b2=0,b3=0,b4=0,b5=0;
 for(int i=1;i<=82-K;i++){
   W x=cover[i],y=x&b0;b0^=x;
   x=y&b1;b1^=y; y=x&b2;b2^=x;
   x=y&b3;b3^=y; y=x&b4;b4^=x;
   b5|=y;
 }
 W fail=cand&~(b5|(b4&b3&b2&b1));
 miss[id]+=pc(fail);
}
void dfs(int start,int k,W pick,int id){
 if(k==1){check(pick,start,id);return;}
 for(int t=start;t<=83-k;t++)if(t!=66)dfs(t+1,k-1,pick|bit(t),id);
}
int main(int argc,char**argv){
 K=atoi(argv[1]);assert(K>=2&&K<=30);
 int t;U lo,hi;while(cin>>t>>lo>>hi){W m=W(hi)<<64|lo;data0.push_back({bit(t),m,pc(m)});}
 assert(data0.size()==454);
 // The first selected token assigns the branch to a thread.
 #pragma omp parallel for schedule(dynamic,1) num_threads(6)
 for(int i=0;i<82;i++)if(i!=66)dfs(i+1,K-1,bit(i),omp_get_thread_num());
 cout<<K<<" "<<accumulate(total,total+32,0LL)<<" "<<accumulate(leaf,leaf+32,0LL)<<" "<<accumulate(miss,miss+32,0LL)<<endl;
}
