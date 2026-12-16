#define POSITIVE_TEST
// Compile both solvers into separate namespaces. Feed directly encrypted cases.
#include <bits/stdc++.h>
namespace A {
#include "refine.cpp"
}
namespace B {
#define main audit_main
#include "audit.cpp"
#undef main
}
int main(){
 using namespace std;
 mt19937 rng(19373);
 int full=0;
 for(int rep=0;rep<400;rep++){
    int s=rep<200? rng()%41+1 : 41, off=rng()%83,d=rng()%83;
    A::M layout=0,left=0;
    vector<int>slots;
    for(int i=0;i<(rep<200?30:32);i++){
       int k=(s*i+off)%83;layout|=A::bit(k);
       if(k!=d)slots.push_back(k);
    }
    vector<int>initial(83);iota(initial.begin(),initial.end(),0);
    shuffle(initial.begin(),initial.end(),rng);
    iter_swap(find(initial.begin(),initial.end(),66),initial.begin()+d);
    for(int j=0;j<d;j++)left|=A::bit(initial[j]);
    A::obs.clear();B::rules={{B::one(83),B::symbols,82}};
    for(int m=0;m<9;m++){
       vector<int>deck=initial,token(83),times(83,-1);iota(token.begin(),token.end(),0);
       int pivot=66;
       for(int i=0;i<120;i++){
          int p=slots[rng()%slots.size()],c=deck[p];
          int t=token[c];
          if(times[t]>=0){
             A::M mask=0;
             for(int r=0;r<83;r++)if(times[r]>times[t])mask|=A::bit(r);
             A::obs.push_back({A::bit(t),mask});
             B::rules.push_back({B::one(t),mask,B::sizeOf(mask)});
          }
          deck.erase(deck.begin()+p);deck.insert(deck.begin()+d,c);
          token[pivot]=t;times[t]=i;pivot=c;
       }
    }
    A::planted=left;B::planted=left;A::guided=B::guided=rep>=200;
    A::limit=100000;
    assert(A::solve(layout,d)==1);
    assert(B::test(layout,d,true));
    A::nodes=0;assert(A::check(layout,d)==1);A::nodes=0;
    assert(A::dfs(left,A::ALL^left)==1);
    assert(B::possible(left|B::one(83),B::symbols^left));
    full++;
 }
 cout<<"Both solvers accepted "<<full<<" synthetic cases: 200 blind q=30 and 200 guided q=32 step 41. Exact assignments checked for all."<<endl;
}
