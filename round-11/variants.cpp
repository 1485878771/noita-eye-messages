// Find fixed-top keys for specified edit masks via tag equalities.
// Relative cell indexing starts at zero immediately after the first output.
#include <bits/stdc++.h>
using namespace std;
using D=array<int,82>;
mt19937 rng;
int pick(int n=82){return rng()%n;}
int x[4][55],last[4]={49,49,42,42};
int F[4][55][82],V[4][55][82];
bool edit[2][55],tr[4][55];int a,b,c,d;
int used[82],ph[82];
struct Edge{int r,t,y;};
vector<Edge> link1[82];
vector<pair<int,int>> obs[82];
vector<int> assigned;
int fuel;
bool place(int u,int i){
  if(ph[u]!=-1)return ph[u]==i;
  if(used[i]>=0)return false;
  ph[u]=i;used[i]=u;assigned.push_back(u);
  for(auto [r,t]:obs[u])if((F[r][t][i]==0)!=tr[r][t])return false;
  for(auto [r,t,y]:link1[u])if(!place(y,V[r^1][t][F[r][t][i]]))return false;
  return true;
}
vector<int> variables;
bool solve(int p){
  while(p<(int)variables.size()&&ph[variables[p]]>=0)++p;
  if(p==int(variables.size()))return true;
  int n=assigned.size(),start=pick();
  if(--fuel<0)return false;
  for(int j=0;j<82;j++){
    if(place(variables[p],(start+j)%82)&&solve(p+1))return true;
    while(int(assigned.size())>n){int u=assigned.back();assigned.pop_back();used[ph[u]]=-1;ph[u]=-1;}
    if(fuel<0)return false;
  }
  return false;
}
int cost(){
  bool flag[82]={};
  for(int u=0;u<82;u++)for(auto [r,t]:obs[u])flag[F[r][t][ph[u]]]=true;
  return count(flag,flag+82,true);
}
int main(int argc,char**argv){
 rng.seed(atoi(argv[1]));int mask=atoi(argv[2]);int mode=atoi(argv[3]);
 ifstream f("raw.csv");string line;getline(f,line);
 for(int l=0;l<9;l++){
   getline(f,line);
   int i=l==0?0:l==1?1:l==6?2:l==8?3:-1;
   if(i<0)continue;
   stringstream ss(line);string item;getline(ss,item,',');getline(ss,item,',');
   vector<int> q;while(getline(ss,item,','))if(item.size()&&isdigit(item[0]))q.push_back(stoi(item));
   int now[83];iota(now,now+83,0);
   for(int t=2;t<=last[i];t++){
     int u=now[q[t]];x[i][t]=u-(u>66);now[q[t-1]]=u;
   }
 }
 if(!(mask&1))last[0]=last[1]=1;
 if(!(mask&2))last[2]=last[3]=1;
 vector<int> A=mode==0?vector<int>{25,26,28}:mode==1?vector<int>{25,26,27,28}:vector<int>{25,27,28};
 vector<int> B={21,22,23,24};
 for(int t:A)edit[0][t]=true;
 for(int t:B)edit[1][t]=true;
 for(int r=0;r<4;r++)for(int t=2;t<=last[r];t++){
   int u=x[r][t],v=x[r^1][t];obs[u].push_back({r,t});
   if(!edit[r/2][t]&&(u!=v||t>=(r<2?25:21)))link1[u].push_back({r,t,v});
 }
 for(int u=0;u<82;u++)if(!link1[u].empty())variables.push_back(u);
 auto degree=[](int u){int s=0;for(auto e:link1[u])if(e.y!=u)s++;return s;};
 sort(variables.begin(),variables.end(),[&](int u,int v){return degree(u)>degree(v);});
 int record=83,nok=0;
 for(int iter=0;iter<15000;iter++){
   int delta=A.back()-A.front();
   a=(82-pick(5))%82; b=pick(); c=(b+3)%82;d=pick(); if(iter%2){a=pick();c=(b+1+pick(3))%82;d=(82-pick(5))%82;}
   if(pick(2))swap(b,d);
   if(pick(4)==0)a=pick();
   if(atoi(argv[5])==8||atoi(argv[5])==9){a=1;b=3;c=pick();d=pick();}
   if(a==b||a==c||a==d||b==c||b==d||c==d)continue;
   memset(tr,0,sizeof(tr));
   for(int t:A)tr[pick(2)][t]=true;
   for(int t:B)tr[2+((atoi(argv[5])>>(t-21))&1)][t]=true;
   for(int r=0;r<4;r++){
     D z;iota(z.begin(),z.end(),0);
     for(int t=2;t<=last[r];t++){
        for(int k=0;k<82;k++)F[r][t][V[r][t][k]=z[(k+t-1)%82]]=k;
        if(tr[r][t]){
          swap(z[(a+t-1)%82],z[(b+t-1)%82]);
          swap(z[(c+t-1)%82],z[(d+t-1)%82]);
        }
     }
   }
   assigned.clear();fill(used,used+82,-1);fill(ph,ph+82,-1);
   bool ok=true;
   for(int r=0;r<4&&ok;r++)for(int t=2;t<=last[r];t++)if(tr[r][t]&&!place(x[r][t],V[r][t][0])){ok=false;break;}
   if(!ok)continue;
   fuel=160;if(!solve(0))continue;
   vector<int> free;
   for(int u=0;u<82;u++)if(ph[u]<0)free.push_back(u);
   shuffle(free.begin(),free.end(),rng);
   for(int u:free){
      int k=pick();int i=0;while(i<82&&!place(u,(k+i)%82)){
        if(ph[u]>=0){used[ph[u]]=-1;ph[u]=-1;assigned.pop_back();}
        ++i;
      }
      if(i==82){ok=false;break;}
   }
   if(!ok)continue;
   ++nok;
   free.clear();
   for(int u=0;u<82;u++){
      bool anchored=false;
      for(auto z:link1[u])if(z.y!=u)anchored=true;
      for(auto [r,t]:obs[u])if(tr[r][t])anchored=true;
      if(!anchored)free.push_back(u);
   }
   int cur=cost();
   for(int j=0;j<100000;j++){
      int u=free[pick(free.size())],v=free[pick(free.size())];
      bool legal=true;
      for(auto [r,t]:obs[u])if(!F[r][t][ph[v]])legal=false;
      for(auto [r,t]:obs[v])if(!F[r][t][ph[u]])legal=false;
      for(auto z:link1[u])if(F[z.r][z.t][ph[v]]!=F[z.r^1][z.t][ph[v]])legal=false;
      for(auto z:link1[v])if(F[z.r][z.t][ph[u]]!=F[z.r^1][z.t][ph[u]])legal=false;
      if(!legal)continue;
      swap(ph[u],ph[v]);int val=cost();
      if(val<record){
         record=val;cerr<<iter<<" "<<nok<<" "<<j<<" "<<record<<endl;
         ofstream g(argv[4]);g<<mask<<" "<<mode<<" "<<a<<" "<<b<<" "<<c<<" "<<d<<endl;
         D out;for(int z=0;z<82;z++)out[ph[z]]=z+(z>=66);for(int z:out)g<<z<<" ";g<<endl;
         if(record<=29)return 0;
      }
      if(val<=cur||rng()/4294967296.<exp((cur-val)/(.04+.60*(1-j/100000.))))cur=val;else swap(ph[u],ph[v]);
   }
   if(nok>=500)break;
 }
}
