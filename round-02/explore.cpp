#include <bits/stdc++.h>
using namespace std;
using M=__uint128_t;
M b(int i){return M(1)<<i;}
int pc(M x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
struct R{M t,a;int n;};vector<R> V;
int eval(M L){
 M left=0,right=0;
 for(auto [t,a,n]:V){
    int x=pc(L&a);
    if(L&t)left|=b(x);else right|=b(n-x);
 }
 int k=pc(L); if(k)left|=b(k-1); if(k<82)right|=b(81-k);
 return pc(left)+pc(right);
}
int main(int argc,char**argv){
 int t;unsigned long long a,c;while(cin>>t>>a>>c){M m=M(c)<<64|a;V.push_back({b(t),m,pc(m)});}
 mt19937_64 rng(atoi(argv[1]));
 int best=99;M all=(b(83)-1)^b(66);
 for(int r=0;r<atoi(argv[2]);r++){
 M L=(M(rng())<<64|rng())&all;int val=eval(L);
 for(int i=0;i<16000;++i){
   double temp=1.65*exp(-2.9*i/16000.);
   M l=L^b(rng()%83);if(rng()%3==0)l^=b(rng()%83);l&=all;
   int n=eval(l);
   if(n<=val||generate_canonical<double,52>(rng)<exp((val-n)/temp)){val=n;L=l;}
   if(val<best){
    best=val;cout<<best<<" "<<r<<" "<<i<<" "<<pc(L)<<" "<<(uint64_t)L<<" "<<(uint64_t)(L>>64)<<endl;
   }
 }
 }
}
