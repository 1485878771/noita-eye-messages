// Given a candidate second-move schedule, all 82 label phases can be
// refitted by exact bipartite matching. Reject wrong trigger decisions.
#include <bits/stdc++.h>
using namespace std;
using M=__uint128_t;using D=array<int,82>;
int lo(M a){return (uint64_t)a?__builtin_ctzll(a):64+__builtin_ctzll(a>>64);}
int pc(M a){return __builtin_popcountll(a)+__builtin_popcountll(a>>64);}
constexpr M full=(M(1)<<82)-1;
M rot(M a,int t){return (a<<t&full)|(a>>(82-t));}
M bit(int j){return M(1)<<j;}
int L,X[9][140];M R[140],E[140],can[82],seen;
D order,owner;
int amount[82],trigger[9][140],countT[9],p[9][140];
mt19937 rng;
bool dfs(int x){
 while(M y=can[x]&~seen){
   int j=lo(y);seen|=bit(j);
   if(owner[j]<0||dfs(owner[j])){owner[j]=x;return true;}
 }
 return false;
}
int fit(int limit){
 int free=82;
 for(M v:can)free-=!v;
 if(free<limit)return free;
 owner.fill(-1);int n=0;
 for(int v:order)if(can[v]){
   seen=0;if(dfs(v))n++;else if(--free<limit)return free;
 }
 return n;
}
void fillGaps(D &inv){
 vector<int> free;for(int i=0;i<82;i++)if(owner[i]<0)free.push_back(i);else inv[owner[i]]=i;
 for(int u:order)if(inv[u]<0){
    int top=-1000,j=-1;
    for(int a:free){
       int c=0;
       for(int l=0;l<9;l++)for(int t=1;t<L;t++)if(X[l][t]==u&&!(R[t]&bit(a)))c--;
       if(c>top)top=c,j=a;
    }
    inv[u]=j;free.erase(find(free.begin(),free.end(),j));
 }
}
void makeSched(D &inv,M extra){
 for(int l=0;l<9;l++){
   int n=0;
   for(int t=1;t<L;t++){
      p[l][t]=inv[X[l][t]];
      if(rot(extra,t)&bit(p[l][t]))trigger[l][n++]=t;
   }
   trigger[l][n]=L;countT[l]=n;
 }
}
int test(int a,int b,int c,int d,int limit){
 fill(can,can+82,full);
 for(int l=0;l<9;l++){
   int start=1;
   M v[140];for(int t=1;t<L;t++)v[t]=R[t]^E[t];
   for(int i=0;i<countT[l];i++)v[trigger[l][i]]=E[trigger[l][i]];
   // Pull future masks back through each extra move in reverse order.
   for(int i=countT[l]-1;i>=0;i--){
      int t=trigger[l][i],u=(a+t)%82,j=(b+t)%82,x=(c+t)%82,y=(d+t)%82;
      M f=bit(x)|bit(y),g=bit(u)|bit(j);
      for(int k=t+1;k<L;k++){
        M z=v[k];
        if((z>>x^z>>y)&1)z^=f;
        if((z>>u^z>>j)&1)z^=g;
        v[k]=z;
      }
   }
   for(int t=1;t<L;t++)can[X[l][t]]&=v[t];
 }
 return fit(limit);
}
bool trySoft(int x){
 vector<pair<int,int>> m;
 for(int i=0;i<82;i++){
   int miss=0;
   for(int l=0;l<9;l++)for(int t=1;t<L;t++)if(X[l][t]==x&&!(R[t]&bit(i)))miss++;
   m.push_back({miss*1000+int(rng()%999),i});
 }
 sort(m.begin(),m.end());
 for(auto [n,j]:m){
   seen=bit(j);
   if(owner[j]<0||dfs(owner[j])){
      owner[j]=x;can[x]=bit(j);return true;
   }
 }
 return false;
}

int main(int argc,char**argv){
 L=atoi(argv[1]);rng.seed(atoi(argv[2]));ifstream f("raw.csv");string line;getline(f,line);
 int l=0;while(getline(f,line)){
   stringstream ss(line);string item;getline(ss,item,',');getline(ss,item,',');
   vector<int> q;while(getline(ss,item,','))if(item.size()&&isdigit(item[0]))q.push_back(stoi(item));
   D unused;int now[83];iota(now,now+83,0);
   for(int t=1;t<L;t++){
      int u=now[q[t+1]];X[l][t]=u-(u>66);amount[X[l][t]]++;now[q[t]]=u;
   }
   l++;
 }
 assert(l==9);
 iota(order.begin(),order.end(),0);
 sort(order.begin(),order.end(),[](int i,int j){return amount[i]<amount[j];});
 struct Rec{M s;int n;};vector<Rec> bank;
 uint64_t i,j;int n;while(cin>>i>>j>>n)bank.push_back({M(i)|(M(j)<<64),n});
 stable_sort(bank.begin(),bank.end(),[](Rec x,Rec y){return x.n>y.n;});
 int best=0;
 for(int rep=0;rep<atoi(argv[3]);rep++)for(auto rec:bank){
   M s=rec.s;
   if(rep)shuffle(order.begin(),order.end(),rng);
   fill(can,can+82,full);
   for(int t=1;t<L;t++){R[t]=rot(s,t);for(int l=0;l<9;l++)can[X[l][t]]&=R[t];}
   int baseline=fit(0);assert(baseline==rec.n);
   for(int x:order)if(find(owner.begin(),owner.end(),x)==owner.end())assert(trySoft(x));
   D inv;
   for(int i=0;i<82;i++)inv[owner[i]]=i;
   for(M r=s;r;r&=r-1){
      M tr=r&-r;
      for(int t=1;t<L;t++)E[t]=rot(tr,t);
      makeSched(inv,tr);vector<int> affected;
      for(int l=0;l<9;l++)for(int t=1;t<L;t++)if(!(R[t]&bit(p[l][t]))){
         for(int h=0;h<countT[l]&&trigger[l][h]<t;h++)affected.push_back((p[l][t]+82-trigger[l][h])%82);
      }
      if(affected.empty())continue;

      sort(affected.begin(),affected.end());affected.erase(unique(affected.begin(),affected.end()),affected.end());
      vector<pair<int,int>> winners,backup;
      for(int a:affected)for(int b=0;b<82;b++)if(a!=b){
         int m=test(a,b,a,a,baseline);
         if(m>baseline)winners.emplace_back(a,b);
         if(m==baseline)backup.emplace_back(a,b);
      }
      for(int i=0;i<(int)winners.size();i++){
         auto [a,b]=winners[i];
         int cnt=winners.size()+min(int(backup.size()),atoi(argv[4]));
         for(int j=i+1;j<cnt;j++){
           auto [c,d]=j<int(winners.size())?winners[j]:backup[j-winners.size()];
           if(a==c||a==d||b==c||b==d)continue;
           int m=test(a,b,c,d,best+1);
           if(m>best){
              best=m;cerr<<rep<<" "<<baseline<<" "<<best<<endl;
              if(best==82){
                 cerr<<"mask "<<(uint64_t)s<<" "<<(uint64_t)(s>>64)<<" "<<rec.n<<endl;
                 cout<<L<<" "<<a<<" "<<b<<" "<<c<<" "<<d<<" "<<lo(tr)<<endl;
                 for(int v:owner)cout<<v+(v>=66)<<" ";cout<<endl;return 0;
              }
           }
         }
      }
   }
 }
}
