#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
constexpr U P=2147483647,A=16807,J=A*A,B=1475608308,K=0xe4bc7e0,L=(P-1)/2;
constexpr U MASK=(1ULL<<60)-1;
static bool ok[48][70];
static U bloom[1<<18];
static unordered_set<U> targets;
U pw(U a,U e){U v=1;for(;e;e>>=1,a=a*a%P)if(e&1)v=v*a%P;return v;}
inline int digit(U x) {
 int i=int(double(x)*4.656612875e-10*70),j=int(double(x*A%P)*4.656612875e-10*48);
 return ok[j][i]?70*j+i:-1;
}
inline U hsh(U key){return (key*11400714819323198485ULL)>>40;}
int main(){
 static_assert(J*B%P==1);
 for(int q:{2,3,7,11,31,151,331})assert(pw(A,(P-1)/q)!=1);
 ifstream f("mask.txt");for(auto &row:ok)for(bool &v:row)f>>v;assert(f.good());
 ifstream in("positions.txt");vector<U> ordered;
 int x,y;
 while(in>>x>>y){
  U key=70*y+x;
  for(int j=1;j<5;j++){in>>x>>y;assert(in);key=(key<<12)|(70*y+x);}
  ordered.push_back(key);targets.insert(key);
  U h=hsh(key);bloom[h>>6]|=1ULL<<(h%64);
 }
 assert(ordered.size()==100000);
 const int blocks=128;
 vector<vector<pair<U,unsigned>>> results(blocks*2);
 U valid=0,scanned=0,groups=0;
 // Walk both residue cycles. Include four additional accepted cells per block.
 #pragma omp parallel for schedule(dynamic) reduction(+:valid,scanned,groups)
 for(int part=0;part<blocks*2;part++){
  U j=part/2,lo=j*L/blocks,hi=(j+1)*L/blocks;
  U t=pw(A,lo*2+(part%2)),key=0,buf[5]={};int idx=0,ext=0;
  for(U k=lo;ext<4;k++,t=t*J%P){
   int d=digit(t);
   if(k<hi)scanned++;
   if(d<0)continue;
   if(k<hi)valid++;else ext++;
   buf[idx]=t;if(++idx==5)idx=0;
   key=((key<<12)|d)&MASK;
   if(buf[idx]==0)continue;
   U h=hsh(key);
   if((bloom[h>>6]>>(h%64)&1)==0||!targets.count(key))continue;
   groups++;
   U u=buf[idx];
   do{
    u=u*B%P;
    U s=u^K;
    if(s>0&&s<P)results[part].push_back({key,unsigned(s)});
   }while(digit(u)<0);
  }
 }
 assert(scanned==P-1);
 unordered_map<U,vector<unsigned>> bykey;
 for(auto &a:results)for(auto [k,s]:a)bykey[k].push_back(s);
 ofstream file("candidates.txt");
 for(U key:ordered){
  auto &v=bykey[key];sort(v.begin(),v.end());
  assert(v.size()&&adjacent_find(v.begin(),v.end())==v.end());
  for(unsigned s:v)file<<s<<' ';
  file<<'\n';
 }
 cout<<"visited "<<scanned<<" first_accept_states "<<valid<<" unique_inputs "<<targets.size()<<" matched_first_states "<<groups<<"\n";
}
