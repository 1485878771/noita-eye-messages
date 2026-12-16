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
int extra[9][50][2];
bool edit(int a,int t){return extra[a][t][0]>0;}
void define(int a,int b,int t,int x,int y,int u,int v){
 extra[a][t][0]=x;extra[a][t][1]=y;
 extra[b][t][0]=u;extra[b][t][1]=v;
}
int score(D s,Key& key,int &unique,int &bad,int &diff){
 key.fill({81,82});unique=bad=diff=0;
 // Propose extra swaps from desired post-top pairs. Later replay tests the actual fixed rules.
 bool reserved[83]={};
 int clash=0;
 for(int a:{0,1,6,8}){
   Deck d(s);
   for(int t=1;t<=(a<2?36:37);t++){
     int r=d.read(t,m[a][t]);
     if(edit(a,t)){
       auto v=extra[a][t];P p=v[0]==99?P{81,82}:d.marks(t,v[0],v[1]);
       if(!p.first){clash++;p={81,82};}
       if(reserved[r]&&p!=key[r])clash++;
       reserved[r]=true;key[r]=p;
     }
     d.act(t,key[r]);
   }
 }
 bool seen[83]={};int inp[9][256];
 for(int a:{0,1,6,8,2,3,4,5,7}){
   Deck d(s);
   for(int t=1;t<(int)m[a].size();t++){
     int r=d.read(t,m[a][t]);inp[a][t]=r;
     if(!r||r==L-1)bad++;
     if(((a<=1&&t<=49)||((a==6||a==8)&&t<=42))&&!seen[r]){unique++;seen[r]=true;}
     if((a==1&&t<=49)||(a==8&&t<=42)){
       if((inp[a==1?0:6][t]!=r)!=edit(a,t))diff++;
     }
     d.act(t,key[r]);
   }
 }
 return 30*diff+bad*4+clash;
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
#ifdef FIRST_FOUR
 define(0,1,25,51,26,65,54);
 define(0,1,26,26,20,99,99);
 define(0,1,27,99,99,99,99);
 define(0,1,28,40,25,99,99);
 define(6,8,21,58,79,80,27);
 define(6,8,22,79,5,17,12);
 define(6,8,23,75,49,19,52);
 define(6,8,24,4,38,99,99);
#else
 define(0,1,25,82,11,40,30);
 define(0,1,28,40,25,99,99);
 define(0,1,34,65,54,99,99);
 define(6,8,21,38,59,80,27);
 define(6,8,22,17,12,75,49);
 define(6,8,28,19,52,99,99);
 define(6,8,32,99,99,99,99);
#endif
#ifdef REDUCE
 int id=atoi(argv[1]);mt19937 rng(9000+id);
 D s;ifstream inkey("witness.txt");inkey>>L;for(int& v:s)inkey>>v;
 int best=INT_MAX;D bestS=s;
 for(int run=0;run<30;run++){
   int cur=99999;s=bestS;
   for(int i=0;i<180000;i++){
     D q=s;int x=rng()%83,y=rng()%83;
     swap(q[x],q[y]);
     if(rng()%10==0)swap(q[rng()%83],q[rng()%83]);
     Key key;int w,b,d;
     score(q,key,w,b,d);
     double temp=0.67*(1-i/180000.)+0.04;
     int c=6*d+b*(id%2?2:1)+w;
     if(!d&&!b&&w<best){
       best=w;bestS=q;cout<<run<<" "<<i<<" diff "<<d<<" forbidden "<<b<<" window slots "<<w<<endl;
       ofstream f("reduced"+to_string(id)+".txt");f<<L<<'\n';
       for(int v:q)f<<v<<" "; f<<'\n';
       for(auto [a,b]:key)f<<a<<" "<<b<<'\n';
       if(best<=29)return 0;
     }
     if(c<=cur||rng()/4294967296.<exp((cur-c)/temp)){cur=c;s=q;}
   }
 }
}
#else
 mt19937 rng(234319);
 int best=INT_MAX;
 for(int run=0;run<200;run++){
   D s;iota(s.begin(),s.end(),0);shuffle(s.begin(),s.end(),rng);
   auto setlabel=[&](int t,int x){swap(s[t],*find(s.begin(),s.end(),x));};
   setlabel(34,20);setlabel(22,1);setlabel(32,5);
   int cur=INT_MAX;
   for(int i=0;i<18000;i++){
     D q=s; int x=rng()%83,y=rng()%83;
     if(x==34||y==34||x==22||y==22||x==32||y==32)continue;
     swap(q[x],q[y]);
     Key key;int w,b,d;
     int c=score(q,key,w,b,d);
     if(c<best){
       best=c;cout<<run<<" "<<i<<" cost "<<c<<" diff "<<d<<" forbidden "<<b<<" window slots "<<w<<endl;
       if(!c){
          ofstream f("witness.txt");f<<L<<'\n';
          for(int v:q)f<<v<<" "; f<<'\n';
          for(auto [a,b]:key)f<<a<<" "<<b<<'\n';
          return 0;
       }
     }
     if(c<=cur||rng()%1000<3){cur=c;s=q;}
   }
 }
 return 1;
}
#endif
