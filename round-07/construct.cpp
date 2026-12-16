// Coordinates fixed before shuffling. At t the deck top is physical cell t mod L.
// Cells outside the cycle are left fixed. The chosen physical cell is unique.
#include <bits/stdc++.h>
using namespace std;
using D=array<int,83>;
vector<vector<int>> msg;
int eval(D start,int L,int bound){
    D inv;
    for(int i=0;i<83;i++)inv[start[i]]=i;
    int choice[9][256],bad=0;
    for(int m:{0,1,6,8,2,3,4,5,7}){
        D deck=start,pos=inv;
        int left=(m==1?7:9);
        for(int t=1;t<(int)msg[m].size();t++){
            int target=msg[m][t],top=t%L,j=pos[target];
            if(j==top && ++bad>bound)return 999;
            choice[m][t]=j;
            if((m==1&&t<=49)||(m==8&&t<=42)){
                if(j!=choice[m==1?0:6][t]&&--left<0)return 999;
            }
            swap(pos[target],pos[deck[top]]);
            swap(deck[top],deck[j]);
        }
        if(m==1||m==8)assert(left==0);
    }
    return bad;
}
int main(){
 ifstream in("raw.csv");string line;getline(in,line);
 while(getline(in,line)){
    stringstream ss(line);string item;vector<int> row;
    getline(ss,item,',');getline(ss,item,',');
    while(getline(ss,item,','))if(!item.empty()&&isdigit(item[0]))row.push_back(stoi(item));
    msg.push_back(row);
 }
 assert(msg.size()==9);
 mt19937 rng(812321);
 D start;ifstream f("seed.txt");for(int& x:start)f>>x;
 int record=999;
 for(int i=0;i<500;i++){
   int L=49+rng()%35;
   D d=start;
   int val=eval(d,L,50);
   if(val==999)continue;
   for(int k=0;k<100000;k++){
      D q=d;
      int a=rng()%L,b=rng()%83;
      swap(q[a],q[b]);
      if(q[0]==66)continue;
      int n=eval(q,L,val+int(rng()%35==0));
      if(n==999)continue;
      val=n;d=q;
      if(val<record){
        record=val;
        cout<<"restart "<<i<<" trial "<<k<<" length "<<L<<" forbidden "<<val<<endl;
        if(!val){
            ofstream s("start.txt"),base("cycle.txt");
            for(int j=0;j<83;j++){
                s<<d[j]<<(j==82?'\n':' ');
                base<<(j<L?(j+1)%L:j)<<(j==82?'\n':' ');
            }
            return 0;
        }
      }
   }
 }
 return 1;
}
