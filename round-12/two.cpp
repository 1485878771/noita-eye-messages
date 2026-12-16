// Fixed-top 82-cycle. Static wire domains and conditional exchanges.
#ifdef NDEBUG
#error assertions required
#endif
#include <bits/stdc++.h>
using namespace std;
using M=__uint128_t;
constexpr M ALL=(M(1)<<82)-1;
M bit(int x){return M(1)<<x;}
int low(M x){return uint64_t(x)?__builtin_ctzll(x):64+__builtin_ctzll(x>>64);}
bool single(M x){return !(x&(x-1));}
int sizeM(M x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
const int MAXN=2100;
using D=array<int,82>;
struct Gate{int x,s,z,p[4],q[4],allowed[29];};
struct State{M dom[MAXN];unsigned char flag[500]={};};
int X[9][55];M allowed;int a,b;
void load(){
 ifstream f("raw.csv");string line;getline(f,line);
 int z=0;while(getline(f,line)){
    stringstream ss(line);string s;getline(ss,s,',');getline(ss,s,',');
    vector<int> v;
    while(getline(ss,s,','))if(s.size()&&isdigit(s[0]))v.push_back(stoi(s));
    assert(v[1]==66);
    for(int t=1;t<=48;t++){
      int j=t;
      while(j>0&&v[j]!=v[t+1])j--;
      assert(j!=t);
      X[z][t]=j?X[z][j]:v[t+1]-(v[t+1]>66);
    }
    z++;
 }
 assert(z==9);
 ifstream k("prefix.txt");int n,c,d,e; k>>n>>a>>b>>c>>d>>e;
 D start;for(auto& u:start){k>>u;u-=u>66;}
 assert(k&&n==48);
 for(int l=0;l<9;l++){auto& row=X[l];
    D q=start;
    for(int t=1;t<n;t++){
       int j=find(q.begin(),q.end(),row[t])-q.begin();
       int r=(j+82-t)%82; allowed|=bit(r);
       if(r==e){swap(q[(a+t)%82],q[(b+t)%82]);swap(q[(c+t)%82],q[(d+t)%82]);}
    }
 }
 assert(sizeM(allowed)==29);
}
struct Solver{
 Gate G[500];int n=0,w=82;
 long long nodes=0,cap;
 D owner;M seen;
 int create(State& s,int L,int c,int d,int e,int f,int subset=511){
   assert(c!=d&&c!=a&&c!=b&&d!=a&&d!=b&&allowed&bit(e));
   assert(e!=f&&(allowed&bit(f)));fill(s.dom,s.dom+MAXN,ALL);map<pair<int,int>,int> edges;
   vector<D> after(1);iota(after[0].begin(),after[0].end(),0);
   for(int l=0;l<9;l++){auto& row=X[l];
      int node=0;
      for(int t=1;t<L-(L==49&&!(subset>>l&1));t++){
         int x=row[t];auto key=make_pair(node,x);
         if(edges.count(key)){node=edges[key];continue;}
         D pred=after[node];node=edges[key]=++n;
         auto &g=G[n-1];g.x=x;g.s=pred[(e+t)%82];g.z=pred[(f+t)%82];
         int h=0;for(int r=0;r<82;r++){
             int wire=pred[(r+t)%82];
             if(allowed&bit(r))g.allowed[h++]=wire;
             else s.dom[wire]&=~bit(x);
         }
         assert(h==29);
         int i=0;
         for(int j:{a,b,c,d}){
            g.p[i]=pred[(j+t)%82];g.q[i]=pred[(j+t)%82]=w++;i++;
         }
         after.push_back(pred);
      }
   }
   assert(n<500&&w<MAXN);return w;
 }
 bool aug(int j,M* dom){
   while(M h=dom[j]&~seen){
     int x=low(h);seen|=bit(x);
     if(owner[x]<0||aug(owner[x],dom)){owner[x]=j;return true;}
   }
   return false;
 }
 bool match(M* dom){
   owner.fill(-1);seen=0;
   for(int i=0;i<82;i++){seen=0;if(!aug(i,dom))return false;}
   return true;
 }
 int solve(State &st){
   ++nodes;if(cap&&nodes>cap)return -1;
   M* D=st.dom;
   int best=-1;
   for(int it=0;;it++){
      bool changed=false;
      auto set=[&](int j,M x){
        M& old=D[j]; M y=old&x;if(y!=old){changed=true;old=y;}
        return bool(y);
      };
      M singles=0,u=0,dup=0;
      for(int i=0;i<82;i++){
         M r=D[i];if(!r)return 0;
         if(single(r)){if(singles&r)return 0;singles|=r;}
         dup|=r&u;u|=r;
      }
      if(u!=ALL)return 0;
      for(int i=0;i<82;i++)if(!single(D[i])){
         M only=D[i]&~dup;
         if(only&&!single(only))return 0;
         if(!set(i,only?only:~singles))return 0;
      }
      best=-1;int score=INT_MAX;
      for(int k=0;k<n;k++){
        int h=it%2?n-1-k:k;auto& g=G[h];M x=bit(g.x);
        bool off=st.flag[h]!=2,on=st.flag[h]!=1;
        int possible=0,j=-1;
        for(int i:g.allowed)if(D[i]&x){
           possible++;j=i;
           if(D[i]==x){j=i;possible=-1;break;}
        }
        if(!possible)return 0;
        if(possible==-1||possible==1){
           if(!set(j,x))return 0;
           for(int i:g.allowed)if(i!=j&&!set(i,~x))return 0;
        }
        int nalt=!!(D[g.s]&x)+!!(D[g.z]&x);
        off&=possible<0? (j!=g.s&&j!=g.z) : possible>nalt;
        on&=nalt!=0;
        for(int i=0;i<4;i++){
            auto t=D[g.p[i]];
            off&=bool(t&D[g.q[i]]);
            on&=bool(t&D[g.q[i^1]]);
        }
        if(!off&&!on)return 0;
        if(!on||!off){
           st.flag[h]=on?2:1;
           if(on){
             for(int i:g.allowed)if(i!=g.s&&i!=g.z&&!set(i,~x))return 0;
           }else if(!set(g.s,~x)||!set(g.z,~x))return 0;
           for(int i=0;i<4;i++){
             int p=g.p[i],q=g.q[i^on];M r=D[p]&D[q];
             if(!set(p,r)||!set(q,r))return 0;
           }
        }else{
           for(int i=0;i<4;i+=2){
              M prev=D[g.p[i]]|D[g.p[i+1]],next=D[g.q[i]]|D[g.q[i+1]];
              for(int j:{i,i+1})if(!set(g.p[j],next)||!set(g.q[j],prev))return 0;
           }
           int v=possible*8+sizeM(D[g.s])+sizeM(D[g.z]);
           if(v<score){score=v;best=h;}
        }
      }
      if(!changed)break;
   }
   if(!match(D))return 0;
   if(best<0)return 1;
   State sub=st;sub.flag[best]=2;
   int ans=solve(sub);if(ans)return ans;
   st.flag[best]=1;return solve(st);
 }
};
int main(int argc,char**argv){
 load();int c,d,e,f;int L=atoi(argv[1]);assert(L==48||L==49);
 int subset=511;while(cin>>c>>d>>e>>f){if(argc==4)cin>>subset;
    if(argc==5){for(auto& row:X)for(int i=1;i<=48;i++){cin>>row[i];assert(cin&&row[i]>=0&&row[i]<82);}}
    State s;Solver z;z.cap=atoll(argv[2]);z.create(s,L,c,d,e,f,subset);
    int ans=z.solve(s);
    if(argc==4)cout<<subset<<" ";cout<<c<<" "<<d<<" "<<e<<" "<<f<<" "<<ans<<" "<<z.nodes;
    if(ans==1){
      D x;for(int i=0;i<82;i++)x[z.owner[i]]=i+(i>=66);
      for(int j:x)cout<<" "<<j;
    }
    cout<<endl;
 }
}
