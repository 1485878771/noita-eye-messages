#include "group.hpp"
#include <fstream>
#include <omp.h>
struct Search {
 int d,H,cap;
 long long n=0,reject=0,unk=0,sat=0,nodes=0;
 ofstream f;
 vector<int> free;
 void go(int start,int k,Set rev){
  if(k==0){
   bool ok=solve(rev,d,cap);n++;nodes+=visited;
   if(!ok)reject++;
   else{
     if(visited>cap)unk++;else sat++;
     f<<d<<" "<<(uint64_t)rev<<" "<<(uint64_t)(rev>>64)<<" "<<(visited>cap?-1:1)<<"\n";
   }
   return;
  }
  for(int j=start;j+k<=(int)free.size();j++)go(j+1,k-1,rev|one(free[j]));
 }
 void init(int depth,int h,int required,int bound,string prefix){
    d=depth;H=h;cap=bound;f.open(prefix+to_string(d));
    Set s=one(82)|one(0);
    for(int i=1;i<82;i++){
       if(abs(82-d-i)<=h)s|=one(i);
       else free.push_back(i);
    }
    int q=required-1-(d>h);go(0,q,s);
    #pragma omp critical
    cout<<d<<" "<<n<<" "<<reject<<" "<<unk<<" "<<sat<<" "<<nodes<<endl;
 }
};
int main(int argc,char**argv){
 int t;uint64_t lo,hi;
 rules.push_back({one(83),symbols,82});
 while(cin>>t>>lo>>hi){Set mask=Set(lo)+(Set(hi)<<64);assert(sizeOf(mask)<=65);rules.push_back({one(t),mask,sizeOf(mask)});}
 assert(rules.size()==455);sort(rules.begin()+1,rules.end(),[](auto a,auto b){return a.n>b.n;});
 prepare();
 #pragma omp parallel for num_threads(6) schedule(dynamic,1)
 for(int d=atoi(argv[1]);d<=atoi(argv[2]);d++){Search s;s.init(d,atoi(argv[3]),atoi(argv[4]),atoi(argv[5]),argv[6]);}
}
