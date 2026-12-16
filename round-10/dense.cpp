#include <bits/stdc++.h>
using namespace std;
using M=__uint128_t;
int pc(M s){return __builtin_popcountll(s)+__builtin_popcountll(s>>64);}
int lo(M s){return (uint64_t)s?__builtin_ctzll(s):64+__builtin_ctzll(s>>64);}
M full=(M(1)<<82)-1,can[82],seen;
M rotate82(M x,int t){return (x<<t&full)|(x>>(82-t));}
int owner[82],order[82],len[82],T[82][32];
bool visit(int i){
 M y=can[i]&~seen;
 while(y){
   int j=lo(y);seen|=M(1)<<j;
   if(owner[j]<0||visit(owner[j])){owner[j]=i;return true;}
   y&=~seen;
 }
 return false;
}
int mode,penalty;
int score(M s){
 penalty=0;int possible=0,total=0,ready=0,nearby=0;M all=0;
 fill(owner,owner+82,-1);
 for(int i=0;i<82;i++){
   M ok=full,almost=full;
   for(int j=0;j<len[i];j++){
      M x=rotate82(s,T[i][j]);almost=(almost&x)|ok;ok&=x;
   }
   can[i]=ok;all|=ok;
   int c=pc(ok);
   if(c){possible++;total+=min(4,c);}
   else {penalty+=(!almost);nearby+=min(10,pc(almost));}
 }
 for(int i:order)if(can[i]){
    seen=0;if(visit(i))ready++;
 }
 if(ready==82)return 1000000;
 return ready*1000 - penalty*(500+mode*300) + (mode==0?65*possible+7*total+16*pc(all)+12*nearby:
     mode==1?300*possible+9*total+45*pc(all)+21*nearby:220*possible+pc(all)*70+4*total+50*nearby);
}
int main(int argc,char** argv){
 int seed=atoi(argv[1]),L=atoi(argv[2]),k=atoi(argv[3]),reps=atoi(argv[4]),N=atoi(argv[5]);
 mt19937 rng(seed);string line;ifstream f("raw.csv");getline(f,line);
 set<int> t[82];
 while(getline(f,line)){
   stringstream ss(line);string item;getline(ss,item,',');getline(ss,item,',');
   vector<int> q;while(getline(ss,item,','))if(item.size()&&isdigit(item[0]))q.push_back(stoi(item));
   int now[83];iota(now,now+83,0);
   for(int j=2;j<(int)q.size()&&j<=L;j++){
     int u=now[q[j]];assert(u!=66);t[u-(u>66)].insert((j-1)%82);now[q[j-1]]=u;
   }
 }
 for(int i=0;i<82;i++){
   order[i]=i;len[i]=t[i].size();assert(len[i]<=32);
   copy(t[i].begin(),t[i].end(),T[i]);
 }
 sort(order,order+82,[](int a,int b){return len[a]<len[b];});
 auto pick=[&](M y){int i=rng()%pc(y);while(i--)y&=y-1;return y&(-y);};
 int best=0;M champion=0;
 set<M> saved;int quota=atoi(argv[6]);int target=atoi(argv[7]);
 for(int rep=0;rep<reps;rep++){
    mode=rep%3;
    M cur=0;
    for(int i=0;i<k;i++)cur|=pick(full^cur);
    if(rep%4==3)cur=champion;
    int sc=score(cur);
    double start=230+(rng()%480);
    for(int i=0;i<N;i++){
       M add=pick(full^cur);M rem=pick(cur);
       M next=cur^add^rem;
       if(rng()%20==0){M u=pick(full^next);M v=pick(next);next^=u^v;}
       int z=score(next);
       int matches=82-count(owner,owner+82,-1);
       if(matches>=target&&penalty<=82-target-1&&saved.insert(next).second){
             cout<<(uint64_t)next<<" "<<(uint64_t)(next>>64)<<" "<<matches<<"\n";
             if((int)saved.size()>=quota)return 0;
          }
          if(matches>best){
          best=matches;champion=next;
          cerr<<rep<<" "<<i<<" "<<matches<<endl;
          
       }
       double x=1.-double(i)/N;
       if(z>=sc||rng()/4294967296.<exp((z-sc)/(5+start*x*x))){sc=z;cur=next;}
    }
 }
 return 0;
}
