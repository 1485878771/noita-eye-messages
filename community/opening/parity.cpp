#include <iostream>
#include <array>
#include <numeric>
using namespace std;
int main(){
  constexpr long long p=2147483647;
  const int head[]={50,80,36,76,63,34,27,77,33};
  bool hit[83]={};for(int x:head)hit[x]=true;
  long long left[10]={}, ordered[10]={};
  for(long long seed=1;seed<p;seed++){
    long long s=(seed*16807)%p;
    int j=(s*82+p/2)/p;
    if(!hit[j])continue;
    ++left[1];bool good=j==33;ordered[1]+=good;
    int changes[9];changes[0]=j;
    for(int a=1;a<9;a++){
      s=s*16807%p;
      int k=(s*(82-a)+p/2)/p; changes[a]=k;
      int card=k;
      for(int b=a-1;b>=0;b--)if(changes[b]==card)card=82-b;
      if(!hit[card])break;
      ++left[a+1];good=good&&card==head[8-a];ordered[a+1]+=good;
      if(a==8)cout<<"all nine: "<<seed<<" exact order "<<good<<endl;
    }
  }
  for(int a=1;a<=9;a++)cout<<a<<" "<<left[a]<<" "<<ordered[a]<<endl;
}
