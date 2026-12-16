// For fixed reinsertion, exhaustive repeat-only lower bound near deck edges.
// Compile with GCC/Clang C++17. Uses 128-bit shift for distances up to 82.
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdlib>
#include <cstdint>
using namespace std;
using U=uint64_t;
using Wide=__uint128_t;
struct Obs {U lo,hi,tl,th;int len;};
vector<Obs> obs;
int pc(U x){return __builtin_popcountll(x);}
long long total[84]; Wide bestmask[84]; int best[84];
void enumerate_sides(int remain,int next,int num,U a,U b){
 if(remain){
   for(int t=next;t<=83-remain;t++)if(t!=66)
     enumerate_sides(remain-1,t+1,num,t<64?a|(U(1)<<t):a,t>=64?b|(U(1)<<(t-64)):b);
   return;
 }
 ++total[num];
 Wide m=0; U n=0;
 for(const Obs &r:obs){
   int j=pc(r.lo&a)+pc(r.hi&b);
   if((a&r.tl)|(b&r.th))n|=U(1)<<j;
   else m|=Wide(1)<<(r.len-j);
 }
 int used=pc(n)+pc(U(m))+pc(U(m>>64));
 if(used<best[num]){best[num]=used;bestmask[num]=a|(Wide(b)<<64);}
}
int main(int argc,char **argv){
 int t;U a,b;
 while(cin>>t>>a>>b)obs.push_back({a,b,t<64?U(1)<<t:0,t>=64?U(1)<<(t-64):0,pc(a)+pc(b)});
 if(obs.size()!=454)return 1;
 int k=argc>1?atoi(argv[1]):5;
 if(k<0||k>41)return 1;
 for(int i=0;i<=k;++i){
    best[i]=84;enumerate_sides(i,0,i,0,0);
    cout<<i<<" "<<total[i]<<" "<<best[i]<<" :";
    for(int j=0;j<83;j++)if((bestmask[i]>>j)&1)cout<<" "<<j;
    cout<<endl;
 }
}
