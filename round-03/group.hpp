// Slot feasibility test. Represents the two alternatives for each observation
// as sets of the allowed *number of left tokens*, even for a right target.
// Compile on 64-bit Linux using GCC/Clang C++17, do not define NDEBUG.
#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>
#include <cstdint>
using namespace std;
using Set=__uint128_t;
Set one(int k){return Set(1)<<k;}
int first(Set a){return uint64_t(a)?__builtin_ctzll(uint64_t(a)):64+__builtin_ctzll(uint64_t(a>>64));}
int sizeOf(Set a){return __builtin_popcountll(uint64_t(a))+__builtin_popcountll(uint64_t(a>>64));}
const Set symbols=(one(83)-1)-one(66);
struct Rule{Set symbol,mask;int n;};
vector<Rule> rules;
thread_local Set good[83][2];
thread_local long long visited,limit=100000;
#ifdef POSITIVE_TEST
Set planted;
bool guided;
#endif
// For step 41, two records that cannot choose opposite sides are grouped.
// If masks overlap in more tokens than the two respective rank maxima
// can cover together, that pair of opposite choices is impossible.
thread_local Set group[83];
void groups(){
 for(int t=0;t<83;t++)group[t]=one(t);
 int lmax[82],rmax[82];
 for(int n=0;n<=81;n++){
   lmax[n]=rmax[n]=-1;
   for(int k=0;k<=n;k++){
      if(good[n][0]&one(k))lmax[n]=max(lmax[n],k);
      if(good[n][1]&one(k))rmax[n]=max(rmax[n],n-k);
   }
 }
 for(int i=1;i<(int)rules.size();i++)for(int j=1;j<i;j++){
    auto a=rules[i],b=rules[j];int common=sizeOf(a.mask&b.mask);
    if(common>lmax[a.n]+rmax[b.n]&&common>rmax[a.n]+lmax[b.n]){
      int x=first(a.symbol),y=first(b.symbol);
      group[x]|=b.symbol;group[y]|=a.symbol;
    }
 }
 for(int i=0;i<83;i++)for(int j=0;j<83;j++)if(group[j]&one(i))group[j]|=group[i];
}
thread_local int capacity;
bool possible(Set left, Set right){
 if(++visited>limit)return true;
 int rank[83];
 while(true){
   if(left&right)return false;
   if(sizeOf(left)-1>capacity||sizeOf(right)>82-capacity)return false;
   Set before=left|right;
   fill(rank,rank+83,0);
   for(const Rule &r:rules){
     int lower=sizeOf(r.mask & left), upper=r.n-sizeOf(r.mask & right);
     Set range=one(upper+1)-one(lower);
     Set a=(right&r.symbol)?0:good[r.n][0]&range;
     Set b=(left&r.symbol)?0:good[r.n][1]&range;
     if(r.n!=82){
       Set out=symbols&~(r.mask|r.symbol);
       if(sizeOf(out&left)>capacity)return false;
       int low=capacity-(81-r.n-sizeOf(out&right)),high=capacity-sizeOf(out&left);
       Set m=one(high+1)-one(max(0,low));
       Set m2=one(high)-one(max(0,low-1));
       a&=m2;b&=m;
       if(!(a|b))return false;
       Set u=out&~(left|right);
       Set val=(a<<1)|b;
       if(low>=0&&val==one(low))left|=u;
       if(val==one(high))right|=u;
     }
     Set options=a|b;
     if(!options)return false;
     if(!a)right|=r.symbol;
     if(!b)left|=r.symbol;
     Set free=r.mask&~(left|right);
     if(!free)continue;
     if(options==one(lower)){right|=free;continue;}
     if(options==one(upper)){left|=free;continue;}
     if((!a||a==range)&&(!b||b==range))continue;
     int gap=upper-lower;
     if(a&&b)rank[first(r.symbol)]+=500/gap;
     if(gap<9)while(free){rank[first(free)]+=200/(gap*gap);free&=free-1;}
   }
   if(before==(left|right))break;
 }
 Set remain=symbols&~(left|right);
 if(!remain)return true;
 int best=first(remain);
 for(;remain;remain&=remain-1)if(rank[first(remain)]>rank[best])best=first(remain);
#ifdef POSITIVE_TEST
 if(guided)return (planted&one(best))?possible(left|one(best),right):possible(left,right|one(best));
#endif
 return possible(left,right|one(best))||possible(left|one(best),right);
}
// Equivalent to the direct orientation test in V2. Slots are read in
// normal order via one shift in reverse-bit order per observation length.
Set tail[83],front[83];
Set largest[66][66];
void prepare(){
 for(int n=0;n<=65;n++){
   Set component[83]; for(int i=0;i<83;i++)component[i]=one(i);
   vector<pair<int,int>> merge[66];
   for(int i=1;i<(int)rules.size();i++)if(rules[i].n<=n)
   for(int j=1;j<i;j++)if(rules[j].n<=n){
      int k=sizeOf(rules[i].mask&rules[j].mask);
      if(k)merge[k-1].push_back({first(rules[i].symbol),first(rules[j].symbol)});
   }
   for(int k=n-1;k>=0;k--){
     for(auto [a,b]:merge[k])if(component[a]!=component[b]){
       Set x=component[a]|component[b];
       for(Set y=x;y;y&=y-1)component[first(y)]=x;
     }
     Set z=one(0);
     for(int u=0;u<83;u++)if(sizeOf(z)<sizeOf(component[u]))z=component[u];
     largest[n][k]=z;
   }
 }
 for(int i=0;i<82;i++){front[i]=one(i+1)-1;tail[i]=~front[i];}
}
bool solve(Set rev,int d,int mode){
 capacity=d;visited=0;limit=mode;
 Set left=rev>>(83-d),right=rev&((one(82-d))-1);
 // rev has bit 82-i for absolute position i. The right option k at n is
 // valid iff position d+1+n-k exists, i.e. bit 81-d-n+k is on.
 for(int n=0;n<=65;n++){
   int lo=81-d-n;
   good[n][0]=left&front[n]&(lo>=-1?~Set(0):~(one(-lo-1)-1));
   good[n][1]=(lo>=0?right>>lo:right<<(-lo))&front[n]&(one(d+1)-1);
 }
 good[82][0]=one(d);good[82][1]=0;
 Set group=one(0);
 int l=-1,r=-1;
 for(int n=0;n<=65;n++){
   if(left&one(n))l=n;
   if(n<=81-d&&(right&one(81-d-n)))r=n;
   int k=l+r;
   if(k>=0&&k<n&&sizeOf(largest[n][k])>sizeOf(group))group=largest[n][k];
 }
 if(sizeOf(group)>82-d)return false;
 if(sizeOf(group)<=1)return possible(one(83),0);
 if(sizeOf(group)<=d&&possible(one(83)|group,0))return true;
 return possible(one(83),group);
}
