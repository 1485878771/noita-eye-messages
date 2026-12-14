#include <omp.h>
#include "group.hpp"
#include <fstream>
int main(int argc,char**argv){
 int t;uint64_t lo,hi;
 rules.push_back({one(83),symbols,82});
 while(cin>>t>>lo>>hi){
  Set mask=Set(lo)+(Set(hi)<<64);assert(sizeOf(mask)<=65);
  rules.push_back({one(t),mask,sizeOf(mask)});
 }
 assert(rules.size()==455);
 sort(rules.begin()+1,rules.end(),[](Rule a, Rule b){return a.n<b.n;});
 prepare();
 int low=atoi(argv[1]),high=atoi(argv[2]),bound=atoi(argv[3]);
 #pragma omp parallel for schedule(dynamic,1) num_threads(7)
 for(int depth=high;depth>=low;depth--){
   long long n=0,bad=0,uncertain=0,sat=0,total=0;
   ofstream f(string(argv[5])+to_string(depth));ifstream input(string(argv[4])+to_string(depth));assert(input);
   int a,b,c,i,j,d;
   while(input>>a>>b>>c>>i>>j>>d){
     assert(depth==d);
     int e=30-a-b-c;
     n++;
     Set rev=one(e)-1|((one(c)-1)<<(83-a-i-b-j-c))|((one(b)-1)<<(83-a-i-b))|((one(a)-1)<<(83-a));
     bool ok=solve(rev,d,bound);total+=visited;
     if(ok){
       if(visited>limit)uncertain++;else sat++;
       f<<a<<" "<<b<<" "<<c<<" "<<i<<" "<<j<<" "<<d<<"\n";
     }else bad++;
   }
   #pragma omp critical
   cout<<d<<" "<<n<<" "<<bad<<" "<<uncertain<<" "<<sat<<" "<<total<<endl;
 }
}
