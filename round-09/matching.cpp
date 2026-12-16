// One 82-cycle. Choose an allowed mask and seek a perfect matching
// from tokens to initial phases which put every read inside the mask.
#include <bits/stdc++.h>
using namespace std;
using M=__uint128_t;using D=array<int,82>;
int low(M b){return uint64_t(b)?__builtin_ctzll(b):64+__builtin_ctzll(b>>64);}
int pc(M b){return __builtin_popcountll(b)+__builtin_popcountll(b>>64);}
M full=(M(1)<<82)-1,can[82],seen;
M rot(M a,int t){return ((a<<t)|(a>>(82-t)))&full;}
D owner;
vector<int> timeset[82];
bool assignToken(int v){
 while(M y=can[v]&~seen){
   int j=low(y);seen|=M(1)<<j;
   if(owner[j]==-1||assignToken(owner[j])){owner[j]=v;return true;}
 }
 return false;
}
int score(M mask){
 int n=0,total=0;M all=0;
 owner.fill(-1);
 for(int v=0;v<82;v++){
    M y=full;
    for(int h:timeset[v]){y&=rot(mask,h);if(!y)break;}
    can[v]=y;all|=y;int num=pc(y);
    if(num)total+=min(5,num);
 }
 for(int v=0;v<82;v++){seen=0;if(can[v]&&assignToken(v))n++;}
 return 5000*n+12*total+60*pc(all);
}
int main(int argc,char** argv){
 ifstream f("raw.csv");string line;getline(f,line);mt19937 rng(atoi(argv[1]));
 set<int> ts[82];
 while(getline(f,line)){
   stringstream ss(line);string item;getline(ss,item,',');getline(ss,item,',');
   vector<int> q;while(getline(ss,item,','))if(item.size()&&isdigit(item[0]))q.push_back(stoi(item));
   int now[83];iota(now,now+83,0);
   for(int j=2;j<(int)q.size()&&j<=atoi(argv[3]);j++){int u=now[q[j]];assert(u!=66);ts[u-(u>66)].insert((j-1)%82);now[q[j-1]]=u;}
 }
 for(int i=0;i<82;i++)timeset[i].assign(ts[i].begin(),ts[i].end());
 M champ=full;
 auto pick=[&](M y){int index=rng()%pc(y);while(index--)y&=y-1;return y&(-y);};
 for(int size=atoi(argv[4]);size>=atoi(argv[5]);size--){
    M best=0;int mx=-1;
    for(int rep=0;rep<atoi(argv[6]);rep++){
       M cur=rep%2?best:champ;while(pc(cur)>size)cur^=pick(cur);
       int sc=score(cur);
       for(int i=0;i<42000;i++){
          M next=cur^pick(cur)^pick(full^cur);
          int ns=score(next);
          if(ns>mx||count(owner.begin(),owner.end(),-1)==0){
             best=next;mx=ns;
             if(count(owner.begin(),owner.end(),-1)==0){
                ofstream g(string(argv[2])+"-"+to_string(size));
                for(int a:owner)g<<a+(a>=66)<<" ";g<<"\n";
                cout<<size<<" "<<rep<<" "<<i<<endl;
                champ=best;goto solved;
             }
          }
          double x=1.-i/42000.;
          if(ns>=sc||rng()/4294967296.<exp((ns-sc)/(5+2600*x*x))){sc=ns;cur=next;}
       }
    }
    break;
    solved:;
 }
}
