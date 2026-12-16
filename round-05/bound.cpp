#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
using B=__uint128_t;
int cap,goal,best;
uint64_t visits;
B ne[83];
inline int count(B x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
void dfs(const int* items,int n,B mask,int taken){
    visits++;
    best=std::max(best,taken);
    if (best>=goal||n+taken<=best)return;
    int cand[83],k=0;
    for(int i=0;i<n;i++)if(count(mask|ne[items[i]])<=cap)cand[k++]=items[i];
    for(int i=0;i<k&&k-i+taken>best&&best<goal;i++)
        dfs(cand+i+1,k-i-1,mask|ne[cand[i]],taken+1);
}
int main(){
    int a,b;
    while(std::cin>>cap>>goal){
        int items[83];
        for(int i=0;i<83;i++){
            uint64_t lo,hi;std::cin>>lo>>hi;
            ne[i]=lo|((B)hi<<64);items[i]=i;
        }
        std::sort(items,items+83,[](int i,int j){return count(ne[i])<count(ne[j]);});
        visits=best=0;dfs(items,83,0,0);
        std::cout<<cap<<" "<<goal<<" "<<best<<" "<<visits<<std::endl;
    }
}
