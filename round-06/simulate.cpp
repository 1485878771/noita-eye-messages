#include <algorithm>
#include <numeric>
#include <iostream>
#include <string>
#include <array>
#include <random>
#include <vector>
#include <cassert>
using namespace std;
constexpr int N=83,H=9,T=136;
using Row=array<int,T>;using Msg=array<Row,H>;using Deck=array<int,N>;
using Arr=vector<int>;
Msg src,plain,cipher;
int lengths[H],lcp[H][H]; Arr corpus[3];
mt19937 rng;
int pick(int n){return uniform_int_distribution<int>(0,n-1)(rng);}
void perm(Deck& d){iota(d.begin(),d.end(),0);shuffle(d.begin(),d.end(),rng);}
struct Group{int t;vector<Arr> branches;};
vector<Group> splits;
int parent[T*H];
vector<array<int,3>> alignments;
int root(int a){return parent[a]==a?a:parent[a]=root(parent[a]);}
void join(int x,int y){int a=root(x),b=root(y);parent[max(a,b)]=min(a,b);}
void input(){
 for(int i=0;i<H;++i){
  cin>>lengths[i];assert(lengths[i]<=T);
  for(int j=0;j<lengths[i];j++)cin>>src[i][j];
  for(int j=0;j<i;++j){
   int k=0;while(k<min(lengths[i],lengths[j])&&src[i][k]==src[j][k])k++;
   lcp[i][j]=lcp[j][i]=k;assert(k<=24);
  }
  lcp[i][i]=lengths[i];
 }
 for(int t=0;t<=24;t++) {
  bool done[H]={};
  for(int i=0;i<H;++i)if(!done[i]){
   Group g{t,{}};
   for(int j=i;j<H;++j)if(lcp[i][j]>=t){
    done[j]=true;bool added=false;
    for(auto &b:g.branches)if(src[b[0]][t]==src[j][t]){b.push_back(j);added=true;break;}
    if(!added)g.branches.push_back({j});
   }
   if(g.branches.size()>1)splits.push_back(g);
  }
 }
 for(auto &s:corpus){int n;cin>>n;assert(n>1000);s.resize(n);for(int &x:s)cin>>x;}
 iota(parent,parent+T*H,0);
 int n;cin>>n;while(n--){int a,b,c,d;cin>>a>>b>>c>>d;assert(b>=0&&d>=0&&b<lengths[a]&&d<lengths[c]);join(a*T+b,c*T+d);}
 // Tie the two known post-split blocks in the stress condition.
 for(auto ij: {pair{0,5},pair{3,4}}){
  auto [i,j]=ij;
  for(int t=lcp[i][j]+1;t<min(lengths[i],lengths[j]);){
   int u=t;while(u<min(lengths[i],lengths[j]) && src[i][u]==src[j][u])u++;
   if(u-t>=3)for(int k=t;k<u;k++){join(i*T+k,j*T+k);alignments.push_back({i,j,k});}
   t=u+1;
  }
 }
}
void sample(int c,bool tie){
 const auto &v=corpus[c];int at[H];fill(at,at+H,pick(v.size()-T+1));
 for(int i=0;i<H;i++)copy_n(v.begin()+at[i],lengths[i],plain[i].begin());
 for(const auto &g:splits){
  bool used[29]={};
  for(const auto &b:g.branches){
   int k=at[b[0]]+g.t;
   if(used[v[k]] || b[0]!=g.branches[0][0]){
    do{k=pick(v.size()-T+1);}while(used[v[k]]);
    for(int m:b){at[m]=k-g.t;copy_n(v.begin()+k,lengths[m]-g.t,plain[m].begin()+g.t);}
   }
   used[v[k]]=true;
  }
 }
 if(tie)for(int i=0;i<H;i++)for(int j=0;j<lengths[i];j++){
    int q=root(i*T+j);
    plain[i][j]=plain[q/T][q%T];
 }
}
void deck(int s){
 Deck base,start;perm(base);perm(start);
 Deck A[29];Arr pool;
 for(int i=1;i<N;i++)if(base[i]!=0)pool.push_back(i);
 shuffle(pool.begin(),pool.end(),rng);
 for(int i=0;i<29;i++){
  A[i]=base;swap(A[i][0],A[i][pool[i]]);
  for(int j=1;j<s;j++){
    int x=1+pick(82),y;do{y=1+pick(82);}while(y==x);
    swap(A[i][x],A[i][y]);
  }
 }
 for(int m=0;m<H;m++){
   Deck d=start,tmp;
   for(int j=0;j<lengths[m];j++){
    auto& a=A[plain[m][j]];for(int k=0;k<N;k++)tmp[k]=d[a[k]];
    d=tmp;cipher[m][j]=d[0];
   }
 }
}
// Same bank for every phrase, or a new bank for each phrase ordinal.
// The optional injective escape uses column 29 when a symbol would repeat.
void tables(int L,bool escape,bool ordinal){
 Deck bank[16][T];int count[16]={};
 for(int m=0;m<H;m++){
   int k=0,z=0,last=-1;
   for(int j=0;j<lengths[m];j++){
    if(count[z]<=k){perm(bank[z][k]);count[z]++;}
    int v=bank[z][k][plain[m][j]];
    if(escape&&v==last)v=bank[z][k][29];
    cipher[m][j]=last=v;
    if(++k>=L&&plain[m][j]==0){k=0;z+=ordinal;}
   }
 }
}
// Exploratory control. Phrases with identical prior plaintext history share a
// bank. Each reset after a split uses a fresh bank, even at equal phrase ordinals.
void fresh(int L,bool relabel=false){
    Deck alphabet[144]; if(relabel)perm(alphabet[0]);
    static Deck banks[144][T]; int generated[144]={};
    int used=1;
    for(int m=0;m<H;m++){
        int k=0,bank=0,last=-1;
        // Reuse the earlier row's phrase bank for a common history.
        static int id[H][T];
        for(int j=0;j<lengths[m];j++){
            if(j&&k==0){
                int other=-1;
                for(int b=0;b<m;b++)if(j<lengths[b] && equal(plain[m].begin(),plain[m].begin()+j,plain[b].begin())){other=b;break;}
                bank=other<0?used++:id[other][j];
                if(relabel && other<0)perm(alphabet[bank]);
            }
            assert(bank<144);id[m][j]=bank;
            int z=relabel?0:bank;
            if(generated[z]<=k){assert(generated[z]==k);perm(banks[z][k]);generated[z]++;}
            auto &tab=banks[z][k];
            auto val=[&](int x){return relabel?alphabet[bank][tab[x]]:tab[x];};
            int c=val(plain[m][j]); if(c==last)c=val(29);
            cipher[m][j]=last=c;
            if(++k>=L && plain[m][j]==0)k=0;
        }
    }
}
void verify(){
 for(int i=0;i<H;i++) for(int j=0;j<i;j++){
   int k=0;while(k<min(lengths[i],lengths[j]) && plain[i][k]==plain[j][k])k++;
   assert(k==lcp[i][j]);
   for(int t=0;t<=k;t++) assert((cipher[i][t]==cipher[j][t])==(t<k));
 }
}
// Traverse columns before rows so each pair (word, offset) counts once.
int epochs[N*N*N],offsets[N*N*N],stamp=0;
int shifted(const Msg& v,int n,int start){
 ++stamp;int r=0;
 for(int i=start;i<=T-n;i++)for(int j=0;j<H;j++)if(i+n<=lengths[j]){
   int key=v[j][i]*N+v[j][i+1];if(n==3)key=key*N+v[j][i+2];
   if(epochs[key]==stamp&&offsets[key]!=i)r++;
   epochs[key]=stamp;offsets[key]=i;
 }
 return r;
}
#include "pattern.hpp"
void record(string phase,int trial,string model,const Msg& v){
 if(model!="real")verify();
 int freq[N]={},dbl=0;int n=0;
 for(int i=0;i<H;++i)for(int j=0;j<lengths[i];++j){
   freq[v[i][j]]++;n++;
   if(j&&v[i][j-1]==v[i][j])dbl++;
 }
 int coincidences=0;for(int x:freq)coincidences+=x*(x-1)/2;
 if(model!="real" && model.rfind("reset",0)!=0)assert(dbl==0);
 int matched=0; for(auto [i,j,k]:alignments)matched+=v[i][k]==v[j][k];
 assert(alignments.size()==26);
 cout<<phase<<','<<trial<<','<<model<<','<<shifted(v,2,0)<<','<<shifted(v,2,49)<<','<<shifted(v,3,0)<<','<<dbl<<','<<coincidences<<','<<iso26(v)<<','<<matched<<'\n';
}
int main(int argc,char**argv){
 assert(argc==3);input();string mode=argv[1];int trials=stoi(argv[2]);
 cout<<"phase,trial,model,pair,tail,triple,doubles,collisions,iso26,aligned\n";
 if(mode=="real"){record(mode,0,"real",src);return 0;}
 int phase=mode=="cal"?0:mode=="test"?1:mode=="en"?2:mode=="copy"?3:mode=="fi2"?4:mode=="en2"?5:6;assert(phase<6);
 for(int i=0;i<trials;i++){
   rng.seed(5130500+phase*100000+i);
   sample(phase>=3?(phase==5?2:1):phase,phase>=3);
   for(int k:{1,2}){deck(k);record(mode,i,"deck"+to_string(k),cipher);}
   for(int l:{10,20,40}){
     tables(l,false,false);record(mode,i,"reset"+to_string(l),cipher);
     tables(l,true,false);record(mode,i,"escape"+to_string(l),cipher);
     if(l<40){tables(l,true,true);record(mode,i,"ordinal"+to_string(l),cipher);}
   }
   for(int l:{10,20,40}){fresh(l);record(mode,i,"fresh"+to_string(l),cipher);}
   for(int l:{10,20,40}){fresh(l,true);record(mode,i,"permuted"+to_string(l),cipher);}
 }
}
