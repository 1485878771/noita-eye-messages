// Search for a common key. Physical cells 0..L-1 rotate, others stay put.
#include <bits/stdc++.h>
using namespace std;
using D=array<int,83>;
using P=pair<int,int>;
using Key=array<P,83>;
vector<vector<int>> m;
int L=74;
struct Deck {
 D d,pos;
 Deck(D s):d(s){for(int i=0;i<83;i++)pos[d[i]]=i;}
 void flip(int a,int b){swap(pos[d[a]],pos[d[b]]);swap(d[a],d[b]);}
 int read(int t,int x){
   int j=pos[x];flip(t%L,j);
   return j<L?(j+L-t%L)%L:j;
 }
 int cell(int t,int j){return j<L?(t+j)%L:j;}
 void act(int t,P a){flip(cell(t,a.first),cell(t,a.second));}
 P marks(int t,int x,int y){
   auto coord=[&](int z){int j=pos[z];return j<L?(j+L-t%L)%L:j;};
   int a=coord(x),b=coord(y);
   return {min(a,b),max(a,b)};
 }
};
#ifdef GOLD
constexpr int distinct=9, special=9;
int V[27]={};
int ix[2][12]={{0,1,2,3,4,1,5,4,2,6,7,8},{2,6,7,8,4,1,5,4,0,1,2,3}};
#else
constexpr int distinct=7, special=3;
int V[15]={};
int ix[2][12]={{0,2,3,4,5,4,6,5,1,0,3,4},{1,0,3,4,5,4,6,5,0,2,3,4}};
#endif
Key rules(int R){
  Key key; key.fill({81,82});
  for(int i=0;i<special;i++)key[V[i]]={V[9+2*i],V[10+2*i]};
  key[R]={69,71};
  return key;
}
int scoreWord(D s,Key &key,int &w,int &b,int &d){
  int p[2][50];bool seen[83]={};w=b=d=0;
  for(int a=0;a<9;a++){
    Deck u(s);
    for(int t=1;t<(int)m[a].size();t++){
       int r=u.read(t,m[a][t]);b+=(!r||r==73);
       if(a<2&&t<=49){
         if(!seen[r])seen[r]=true,w++;
         p[a][t]=r;
         if(t>=25&&t<=36)d+=r!=V[ix[a][t-25]];
         if(t>=37&&a)d+=r!=p[0][t];
       }
       u.act(t,key[r]);
    }
  }
  return 5*d+b;
}
int main(int argc,char**argv){
 ifstream in("raw.csv");string line;getline(in,line);
 while(getline(in,line)){
    stringstream ss(line);string item;vector<int> row;
    getline(ss,item,',');getline(ss,item,',');
    while(getline(ss,item,','))if(!item.empty()&&isdigit(item[0]))row.push_back(stoi(item));
    m.push_back(row);
 }
 assert(m.size()==9);
 int idx=atoi(argv[1]);
 mt19937 rng(12902+idx);
 ifstream file("candidates.txt");
 for(int i=0;i<idx*3;i++)getline(file,line);
 for(int& z:V)file>>z;
 map<int,int> pins;
 for(int i=0;i<24;i++){int j,x;char sep;file>>j>>sep>>x; if(j!=19)pins[j]=x;}
 int best=9999,small=99;
 for(int run=0;run<4;run++){
   D s;iota(s.begin(),s.end(),0);shuffle(s.begin(),s.end(),rng);
   set<int> fixed;
   auto pin=[&](int j,int x){fixed.insert(j);swap(s[j],*find(s.begin(),s.end(),x));};
   for(auto [j,x]:pins)pin(j,x);
   int j;do{j=25+rng()%48;}while(fixed.count(j)||count(V,V+distinct,j-24));
   int R=j-24;pin(j,1);
   auto key=rules(R);
   int h;do{h=25+rng()%48;}while(fixed.count(h)||count(V,V+distinct,h-23)||h-23==R);
   pin(h,49);
   for(auto [k,x]:pins)if(x==81)key[h-23]={67,k-23};
   int cur=9999;
   for(int i=0;i<25000;i++){
     D q=s;int x=rng()%83,y=rng()%83;if(fixed.count(x)||fixed.count(y))continue;
     swap(q[x],q[y]);
     int w,b,d;
     int p=scoreWord(q,key,w,b,d);
     int c=p*10+w;
     if(c<best){
       best=c;cout<<run<<" "<<i<<" cost "<<c<<" diff "<<d<<" forbidden "<<b<<" window slots "<<w<<endl;
     }
     if(!p&&w<small){
       small=w;
       ofstream f("word"+to_string(idx)+".txt");f<<L<<'\n';
       for(int v:q)f<<v<<" "; f<<'\n';
       for(auto [a,b]:key)f<<a<<" "<<b<<'\n';
       if(small<=29)return 0;
     }
     if(c<=cur||rng()%1000<1000*exp((cur-c)/(.7*(1-i/40000.)+.04))){cur=c;s=q;}
   }
 }
 return 1;
}
