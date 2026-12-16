// Revisit only the cases marked unknown by ap.cpp. Two sets A, B obey
// countL(A) <= countL(B) + |A minus B|. Incompatible conditional bounds
// therefore give binary implications between the chosen sides of two tokens.
#include <bitset>
#include <string>
#define main solve_all
#include "ap.cpp"
#undef main
using Bits=bitset<166>;
Bits reach[166];
struct Interval {int v;M a;int lo,hi;};
int check(M layout,int d){
 vector<Interval> bounds;
 for(int v=0;v<166;v++){reach[v].reset();reach[v][v]=true;}
 for(auto [t,a]:obs){
    int n=pop(a);
    for(int side=0;side<2;side++){
      int lo=100,hi=-1,v=2*low(t)+side;
      for(int k=0;k<=n;k++){
         int pos=side?d+1+n-k:d-1-k;
         if(pos>=0&&pos<83&&(layout&bit(pos))){lo=min(lo,k);hi=max(hi,k);}
      }
      if(hi<0)reach[v][v^1]=true;
      else bounds.push_back({v,a,lo,hi});
    }
 }
 for(auto i:bounds)for(auto j:bounds)if(i.lo>j.hi+pop(i.a&~j.a)){
   reach[i.v][j.v^1]=true;reach[j.v][i.v^1]=true;
 }
 for(int k=0;k<166;k++)for(auto &r:reach)if(r[k])r|=reach[k];
 int branch=0;
 for(int t=0;t<83;t++)if(t!=66){
    if(reach[2*t][2*t+1]&&reach[2*t+1][2*t])return 0;
    if(min(reach[2*t].count(),reach[2*t+1].count())>min(reach[branch].count(),reach[branch+1].count()))branch=2*t;
 }
 cap[0]=d;cap[1]=82-d;slots[0]=slots[1]=0;
 for(int i=0;i<83;i++)if(i!=d&&(layout&bit(i)))slots[i>d]|=bit(abs(i-d)-1);
 for(int side=0;side<2;side++){
   Bits r=reach[branch+side]; M l=0,h=0;
   for(int t=0;t<83;t++)if(t!=66){
      if(r[2*t]||reach[2*t+1][2*t])l|=bit(t);
      if(r[2*t+1]||reach[2*t][2*t+1])h|=bit(t);
   }
#ifdef POSITIVE_TEST
   if(guided&&((l&~planted)||(h&planted)))continue;
#endif
   if(l&h)continue;
   int x=dfs(l,h);if(x)return x;
 }
 return 0;
}
#ifndef POSITIVE_TEST
int main(int argc,char**argv){
 assert(argc==3);
 int t;U a,b;
 while(scanf("%d%lu%lu",&t,&a,&b)==3)obs.push_back({bit(t),M(a)|(M(b)<<64)});
 assert(obs.size()==454);
 sort(obs.begin(),obs.end(),[](C a,C b){return pop(a.a)<pop(b.a);});
 int q=atoi(argv[1]),s,off,d,n=0,bad=0;
 FILE *f=fopen(argv[2],"r");assert(f);
 char line[200];limit=2000000;
 while(fgets(line,sizeof(line),f))if(sscanf(line,"status -1 step %d offset %d depth %d",&s,&off,&d)==3){
   M layout=0;for(int i=0;i<q;i++)layout|=bit((off+s*i)%83);
   nodes=0;int res=check(layout,d);++n;bad+=res!=0;
   printf("step %d offset %d depth %d result %d nodes %lld\n",s,off,d,res,nodes);fflush(stdout);
 }
 printf("q=%d revisited=%d unresolved_or_possible=%d\n",q,n,bad);
}
#endif
