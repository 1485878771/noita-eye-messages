// Brute force branch-and-bound over token sides, with deliberately
// necessary-only conditions for equality of the two read positions.
#include <bits/stdc++.h>
using namespace std;
using M=__uint128_t;using U=uint64_t;
M bit(int t){return M(1)<<t;}
int pc(M s){return __builtin_popcountll(s)+__builtin_popcountll(s>>64);}
struct Rule{int i;M t,u;int a,b;M X,Y;};
vector<Rule> rules;
int budget;long long nodes;
set<U> masks;
bool feasible(const Rule& r,M l,M h){
 if((r.t|r.u)&h)return false; // assume both are on side l
 M fixed=l|r.t|r.u;
 int minDelta=pc(fixed&r.X)-pc(r.Y&~h);
 int maxDelta=pc(r.X&~h)-pc(fixed&r.Y);
 if(r.a&&r.b)return minDelta<=0&&maxDelta>=0;
 if(r.a)return maxDelta>=0;
 if(r.b)return minDelta<=0;
 return r.t==r.u||((r.X|r.Y)&~h);
}
void dfs(M L,M R){
 nodes++;int loss=0;U misses=0;M todo=0;int cnt[83]={};
 for(auto &r:rules){
  if(!feasible(r,L,R)&&!feasible(r,R,L)){
     misses|=U(1)<<r.i;if(++loss>budget)return;continue;
  }
  if(!r.a&&!r.b&&r.t==r.u)continue;
  M free=(r.X|r.Y|r.t|r.u)&~(L|R);
  if(!free)continue;
  todo|=free;
  for(int j=0;j<83;j++)if(bit(j)&free)cnt[j]+=1+9*bool((r.t|r.u)&bit(j));
 }
 if(!todo){masks.insert(misses);return;}
 int x=max_element(cnt,cnt+83)-cnt;
 dfs(L|bit(x),R);dfs(L,R|bit(x));
}
int main(){
 string a,b;int lo,hi;
 while(cin>>a>>b>>lo>>hi){
  rules.clear();masks.clear();nodes=0;
  for(int k=lo;k<hi;k++){
    int i,t,u,r,s;U x,y,z,w;
    cin>>i>>t>>u>>r>>s>>x>>y>>z>>w;assert(i==k);
    rules.push_back({i,bit(t),bit(u),r,s,M(x)+(M(y)<<64),M(z)+(M(w)<<64)});
  }
  budget=(a=="E4"?5:2);
  dfs(rules[0].t,0);
  cout<<a<<" "<<b<<" budget "<<budget<<" nodes "<<nodes<<" relaxed patterns "<<masks.size()<<endl;
  for(U m:masks){cout<<__builtin_popcountll(m)<<" misses";for(int i=lo;i<hi;i++)if(m>>i&1)cout<<" "<<i;cout<<endl;}
 }
}
