// Independent checker. Represents the two alternatives for each observation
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
Set good[83][2];
long long visited;
#ifdef POSITIVE_TEST
Set planted;
bool guided;
#endif
// For step 41, two records that cannot choose opposite sides are grouped.
// If masks overlap in more tokens than the two respective rank maxima
// can cover together, that pair of opposite choices is impossible.
Set group[83];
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
bool possible(Set left, Set right){
 ++visited;
 int rank[83];
 while(true){
   if(left&right)return false;
   Set before=left|right;
   fill(rank,rank+83,0);
   for(const Rule &r:rules){
     int lower=sizeOf(r.mask & left), upper=r.n-sizeOf(r.mask & right);
     Set range=one(upper+1)-one(lower);
     Set a=(right&r.symbol)?0:good[r.n][0]&range;
     Set b=(left&r.symbol)?0:good[r.n][1]&range;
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
bool test(Set slots,int d,bool extra=false){
 for(int n=0;n<=81;n++){
   Set a=0,b=0;
   for(int k=0;k<=n;k++){
     if(d-k-1>=0 && n-k<=82-d && (slots&one(d-k-1)))a|=one(k);
     if(k<=d && d+1+n-k<=82 && (slots&one(d+1+n-k)))b|=one(k);
   }
   good[n][0]=a;good[n][1]=b;
 }
 // A dummy target outside the universe, always assigned left. Its mask
 // includes every token and enforces exactly d left tokens.
 good[82][0]=one(d);good[82][1]=0;
 if(extra){
    groups();Set same=one(0);
    for(auto g:group)if(sizeOf(g)>sizeOf(same))same=g;
#ifdef POSITIVE_TEST
    if(guided){assert((same&planted)==0||(same&planted)==same);return (same&planted)?possible(one(83)|same,0):possible(one(83),same);}
#endif
    return possible(one(83)|same,0)||possible(one(83),same);
 }
 return possible(one(83),0);
}
int main(int argc,char **argv){
 int q=argc>1?atoi(argv[1]):30;assert(q==30||q==32);
 int t,n;uint64_t lo,hi;
 rules.push_back({one(83),symbols,82});
 while(cin>>t>>lo>>hi){
  Set mask=Set(lo)+(Set(hi)<<64);
  assert(!(mask&one(t))&&!(mask&~symbols)&&(symbols&one(t)));
  rules.push_back({one(t),mask,sizeOf(mask)});
 }
 assert(rules.size()==455);
 stable_sort(rules.begin()+1,rules.end(),[](Rule u,Rule v){return u.n<v.n;});
 int checked=0,skipped=0;
 for(int step=1;step<=41;step++)for(int end=0;end<83;end++){
   Set slots=0;
   for(int j=0;j<q;j++)slots|=one((end+83*30-j*step)%83);
   for(int d=0;d<=41;d++){
      if(!((slots|one(d))&1)||!((slots|one(d))&one(82))){skipped+=1+(d!=41);continue;}
      if(test(slots,d,q==32&&step==41&&((slots>>d)&1))){cout<<"possible "<<step<<" "<<end<<" "<<d<<endl;return 1;}
      checked+=1+(d!=41);
   }
 }
 cout<<"q="<<q<<" mirror-expanded span="<<skipped<<" impossible="<<checked<<" nodes="<<visited<<endl;
 return 0;
}
