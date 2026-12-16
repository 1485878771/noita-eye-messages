#ifdef NDEBUG
#error Enable assertions
#endif
// Exact decision for fixed common rotation, two swaps and one trigger.
// Explore both trigger decisions whenever ambiguous. An unconstrained
// per-token suffix test and a perfect matching are necessary at every node.
#include <bits/stdc++.h>
using namespace std;
using M=__uint128_t;
using V=array<M,82>;
const M all=(M(1)<<82)-1;
M bit(int j){return M(1)<<j;}
M rot(M s,int t){return ((s<<t)&all)|(s>>(82-t));}
int lo(M s){return (uint64_t)s?__builtin_ctzll(s):64+__builtin_ctzll(s>>64);}
M swapbits(M s,int a,int b){return ((s>>a^s>>b)&1)?s^(bit(a)|bit(b)):s;}
int strategy;int L,a,b,c,d,e,tag[9][60],slot[82],where[82],own[82];M A,seen;
long long nodes,cap;
V suf[9][61];
struct State{int hist[9][60]={};int t[9]={}; M ownerAt[9][82];};
bool aug(int x,const V& dom){
 while(M y=dom[x]&~seen){
   int q=lo(y);seen|=bit(q);
   if(own[q]<0||aug(own[q],dom)){own[q]=x;return true;}
 }
 return false;
}
bool check(const V& dom){
 fill(own,own+82,-1);
 for(int i=0;i<82;i++){seen=0;if(!aug(i,dom))return false;}
 return true;
}
void propagate(State& s,V& dom,int l,int t,bool trig){
 int v=tag[l][t];s.hist[l][t]=trig;
 M f=s.ownerAt[l][(e+t)%82];
 dom[v]&=trig?f:(all^f);
 if(trig){
    swap(s.ownerAt[l][(a+t)%82],s.ownerAt[l][(b+t)%82]);
    swap(s.ownerAt[l][(c+t)%82],s.ownerAt[l][(d+t)%82]);
 }
 s.t[l]=t;
 for(int u=0;u<82;u++){
    M y=suf[l][t+1][u]; if(y==all)continue;
    M m=0;while(y){int q=lo(y);y&=y-1;m|=s.ownerAt[l][q];}
    dom[u]&=m;
 }
}
// At a leaf the alternate schedule is known. Count exchanges which
// are impossible even if individual pair tests ignore other assignments.
int missed(const State& s,const V& dom){
 int phase[2][12][82];
 for(int l=0;l<2;l++){
   int v[82];iota(v,v+82,0);
   for(int t=1;t<=35;t++){
     if(t>=24)for(int r=0;r<82;r++)phase[l][t-24][r]=v[(t+r)%82];
     if(s.hist[l][t]){
       swap(v[(t+a)%82],v[(t+b)%82]);swap(v[(t+c)%82],v[(t+d)%82]);
     }
   }
 }
 int misses=0;
 for(int i:{0,1,2,3,8,9,10,11}){
    int j=i^8;
    int x=tag[0][i+24],y=tag[1][j+24];
    bool ok=false;
    for(int r=0;r<82;r++){
       int p=phase[0][i][r],q=phase[1][j][r];
       if((dom[x]&bit(p))&&(dom[y]&bit(q))&&((x==y)==(p==q)))ok=true;
    }
    if(!ok)misses++;
 }
 return misses;
}
int solve(State s,V dom){
 if(++nodes>cap)return -1;
 while(true){
   for(M row:dom)if(!row)return 0;
   int l=-1,forced=-1,best=10000;
   for(int r=0;r<9;r++)if(s.t[r]+1<L){
     int t=s.t[r]+1,x=tag[r][t];M p=s.ownerAt[r][(e+t)%82];
     if(!(dom[x]&p)||dom[x]==p){l=r;forced=(dom[x]==p);break;}
     int k=__builtin_popcountll(dom[x])+__builtin_popcountll(dom[x]>>64);
     if(k<best){best=k;l=r;}
   }
   if(l<0||forced<0){
      if(!check(dom))return 0;
      if(l<0){if(strategy&&missed(s,dom)>=strategy)return 0;if(cap>100) {cout<<"layout";for(int x:own)cout<<" "<<x+(x>=66);cout<<endl;}return 1;}
   }
   if(forced<0){
      State t=s;V m=dom;propagate(t,m,l,s.t[l]+1,true);
      int ret=solve(t,m);if(ret)return ret;forced=0;
   }
   propagate(s,dom,l,s.t[l]+1,forced);
 }
}
int main(int argc,char**argv){
 ifstream in(argv[1]);int prev;in>>prev>>a>>b>>c>>d>>e;
 L=atoi(argv[2]);strategy=atoi(argv[3]);assert(L>=48);
 assert(in&&L<=55&&prev==48);assert(argc==4);
 for(int i=0;i<82;i++){int v;in>>v;where[v-(v>66)]=i;}
 string line;ifstream f("raw.csv");getline(f,line);
 int l=0;while(getline(f,line)){
   stringstream ss(line);string item;getline(ss,item,',');getline(ss,item,',');
   vector<int> q;while(getline(ss,item,','))if(item.size()&&isdigit(item[0]))q.push_back(stoi(item));
   int now[83];iota(now,now+83,0);int direct[82];iota(direct,direct+82,0);
   for(int t=1;t<max(prev,L);t++){
      int u=now[q[t+1]];tag[l][t]=u-(u>66);now[q[t]]=u;
      if(t>=prev)continue;
      int j=find(direct,direct+82,where[tag[l][t]])-direct;
      int r=(j+82-t)%82; A|=bit(r);
      if(r==e){swap(direct[(a+t)%82],direct[(b+t)%82]);swap(direct[(c+t)%82],direct[(d+t)%82]);}
   }
   ++l;
 }
 assert(l==9&&(__builtin_popcountll(A)+__builtin_popcountll(A>>64))==29);
 M start=A;
 int num=0,success=0,unknown=0,cuts=0; long long total=0;
 auto decide=[&](M mask,long long maxnodes){
 A=mask;nodes=0;cap=maxnodes;
 State s;V dom;dom.fill(all);
 for(int l=0;l<9;l++){
   for(int j=0;j<82;j++)s.ownerAt[l][j]=bit(j);
   suf[l][L].fill(all);
   for(int t=L-1;t>=1;t--)for(int u=0;u<82;u++){
     M norm=suf[l][t+1][u];
     M alt=swapbits(swapbits(norm,(c+t)%82,(d+t)%82),(a+t)%82,(b+t)%82);
     M tr=rot(bit(e)&A,t);
     suf[l][t][u]=(tag[l][t]==u)?((norm&(rot(A,t)^tr))|(alt&tr)):(tr?(norm|alt):norm);
   }
   for(int j=0;j<82;j++)dom[j]&=suf[l][1][j];
 }
 int ans=solve(s,dom);total+=nodes;return ans;
 };
 if(L==48){
    int k=decide(start,1000000);
    cout<<"prefix "<<L<<" mismatch threshold "<<strategy<<" passes necessary test "<<k<<" visited "<<nodes<<endl;
    if(!strategy)assert(k==1);return 0;
 }
 assert(!strategy);
 int baseok=decide(start,200000);assert(baseok==0);
 cout<<"prefix "<<L<<" original "<<baseok<<endl;
 for(int u=0;u<82;u++)if(start&bit(u))for(int v=0;v<82;v++)if(!(start&bit(v))){
    int k=decide(start^bit(u)^bit(v),200000);if(k)cout<<"one "<<u<<" "<<v<<" "<<k<<endl;success+=k==1;unknown+=k<0;num++;
 }
 cout<<"one replacement "<<num<<" hits "<<success<<" unknown "<<unknown<<endl;assert(num==1537);num=0;
 for(int i=0;i<82;i++)if(!(start&bit(i)))for(int j=i+1;j<82;j++)if(!(start&bit(j))){
    M plus=start|bit(i)|bit(j);
    if(decide(plus,80)==0){num+=406;cuts+=406;continue;}
    for(int u=0;u<82;u++)if(start&bit(u)){
        M mid=plus^bit(u);
        if(decide(mid,60)==0){int delta=__builtin_popcountll((uint64_t)(start>>(u+1)))+__builtin_popcountll((start>>(u+1))>>64);num+=delta;cuts+=delta;continue;}
        for(int v=u+1;v<82;v++)if(start&bit(v)){
          int ans=decide(mid^bit(v),200000);num++;success+=(ans==1);unknown+=(ans<0);
          if(ans!=0)cout<<i<<" "<<j<<" "<<u<<" "<<v<<" "<<ans<<endl;
        }
    }
 }
 assert(num==559468);cout<<L<<" two replacements "<<num<<" supersetCuts "<<cuts<<" successes "<<success<<" unresolved "<<unknown<<" nodes "<<total<<endl;
}
