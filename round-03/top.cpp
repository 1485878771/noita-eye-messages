#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;using M=__uint128_t;
int pc(M w){return __builtin_popcountll(w)+__builtin_popcountll(w>>64);}
M one(int x){return M(1)<<x;}
struct Label{M raw;int id,n;vector<M> spins;};
int m,k; vector<Label> items;
long long nodes,cap;
int coverTest(int start,int need,M mask){
 if(++nodes>cap)return -1;
 if(!need)return 1;
 if(start+need>int(items.size()))return 0;
 int room=k-pc(mask);
 if(!room){
  for(int i=start;need&&i+need<=int(items.size());i++)
   for(M a:items[i].spins)if(!(a&~mask)){need--;break;}
  return !need;
 }
 // A label already covered uses no new positions. If a solution skipped it,
 // replace any remaining selected label with it.
 while(start+need<=int(items.size())){
   auto &x=items[start++];
   if(x.n>k)continue;
   if(!mask){int s=coverTest(start,need-1,x.raw);if(s)return s;continue;}
   vector<M> choices;
   for(auto a:x.spins){
     M b=a&~mask;
     if(!b)return coverTest(start,need-1,mask);
     if(pc(b)<=room)choices.push_back(b);
   }
   if(choices.empty())continue;
   int count=need-1;
   for(int i=start;count&&i+count<=int(items.size());i++){
      for(M a:items[i].spins)if(pc(a&~mask)<=room){count--;break;}
   }
   if(count)return 0;
   for(M b:choices){int s=coverTest(start,need-1,mask|b);if(s)return s;}
 }
 return 0;
}

int main(int argc,char**argv){
 cap=atoll(argv[1]);int N,low,high;
 cin>>N;vector<int>top(N);for(int &t:top)cin>>t;
 while(cin>>m>>low>>high){
   items.clear();
   for(int t:top){
      U a,b;cin>>a>>b;M s=M(b)<<64|a;
      Label x{s,t,pc(s),{}};
      for(int j=0;j<m;j++)x.spins.push_back(((s<<j)|(s>>(m-j)))&(one(m)-1));
      items.push_back(x);
   }
   sort(items.begin(),items.end(),[](auto &x,auto &y){return x.n!=y.n?x.n>y.n:x.id<y.id;});
   int j=1;
   for(k=low;k<=high&&j<=min(N,m);k++){
      for(;j<=min(N,m);j++){
        nodes=0;int z=coverTest(0,j,0);
        cout<<m<<" "<<k<<" "<<j<<" "<<z<<" "<<nodes<<endl;
        if(z==0)break;
      }
   }
 }
}
