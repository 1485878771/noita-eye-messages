// Independent exclusion check using all 83 actual labels. No quotient.
#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <sstream>
#include <cassert>
#include <numeric>
#include <algorithm>
using namespace std;
using Deck=array<int,83>;
struct Search{
  vector<int>a,b;
  int end;
  long long calls=0;
  int lower(int t,const Deck& inverse){
    int root[83],sz[83],sum=0;
    for(int i=0;i<83;i++){root[i]=i;sz[i]=1;}
    for(int i=t;i<end;i++){
       int x=a[i],y=inverse[b[i]];
       while(root[x]!=x)x=root[x];
       while(root[y]!=y)y=root[y];
       if(x==y)continue;
       sum+=(sz[x]%2 && sz[y]%2);
       root[y]=x;sz[x]+=sz[y];
    }
    return sum;
  }
  bool search(int t,int budget,Deck reverse){
    ++calls;
    while(t<end && reverse[b[t]]==a[t])t++;
    if(t==end)return true;
    if(!budget || lower(t,reverse)>budget)return false;
    int x=a[t],y=b[t];
    int old=0;while(reverse[old]!=x)++old;
    // Exchange the partners of x and reverse[y]. This covers a top read.
    swap(reverse[y],reverse[old]);
    if(search(t+1,budget-1,reverse))return true;
    // Each possible third pair gives one three-cycle that now matches x with y.
    for(int k=0;k<83;k++)if(k!=old&&k!=y){
       swap(reverse[old],reverse[k]);
       if(search(t+1,budget-1,reverse))return true;
       swap(reverse[old],reverse[k]);
    }
    return false;
  }
  void run(int start,int stop,int budget){
     Deck init;iota(init.begin(),init.end(),0);end=stop;calls=0;
     bool possible=search(start,budget,init);
     cout<<"window "<<start<<".."<<stop-1<<" budget "<<budget<<" visited "<<calls<<" feasible "<<possible<<endl;
     assert(!possible);
  }
};
int main(){
 ifstream in("raw.csv");string line;getline(in,line);vector<vector<int>> d;
 while(getline(in,line)){
    stringstream ss(line);string item;vector<int> row;
    getline(ss,item,',');getline(ss,item,',');
    while(getline(ss,item,','))if(!item.empty()&&isdigit(item[0]))row.push_back(stoi(item));
    d.push_back(row);
 }
 assert(d.size()==9);
 Search s;
 s.a=d[0];s.b=d[1];assert(s.a[25]==80&&s.b[25]==29);s.run(25,50,6);
 s.a=d[6];s.b=d[8];assert(s.a[21]==77&&s.b[21]==33);s.run(21,43,8);
}
