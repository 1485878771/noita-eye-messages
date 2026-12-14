// Test range solver on known realizable, unevenly spaced sets of 30 slots.
#define POSITIVE_TEST
#include "group.hpp"
#include <random>
#include <numeric>
int main(){
 std::mt19937 rng(72627);
 for(int it=0;it<100;it++){
    int d=8+rng()%34, a=1+rng()%27,b=1+rng()%(29-a),c=30-a-b,h=a+1+rng()%52;
    Set S=one(a)-1+(one(h+b)-one(h))+(one(83)-one(83-c));
    vector<int> slots,deck(83);iota(deck.begin(),deck.end(),0);
    for(int j=0;j<83;j++)if((S&one(j))&&j!=d)slots.push_back(j);
    shuffle(deck.begin(),deck.end(),rng);
    iter_swap(deck.begin()+d,find(deck.begin(),deck.end(),66));
    planted=0;for(int j=0;j<d;j++)planted|=one(deck[j]);
    rules={{one(83),symbols,82}};
    for(int m=0;m<9;m++){
       vector<int> p=deck,t(83),last(83,-1);
       iota(t.begin(),t.end(),0);
       for(int i=0;i<67;i++){
          int j=slots[rng()%slots.size()],x=p[j],u=t[x];
          if(last[u]>=0){
             Set a=0;
             for(int k=0;k<83;k++)if(last[k]>last[u])a|=one(k);
             if(sizeOf(a)<=65)rules.push_back({one(u),a,sizeOf(a)});
          }
          last[u]=i;t[p[d]]=u;p.erase(p.begin()+j);p.insert(p.begin()+d,x);
       }
    }
    guided=true;visited=0;limit=10000;
    Set rev=0;for(int i=0;i<83;i++)if(S&one(i))rev|=one(82-i);
    for(int j=0;j<66;j++)for(int k=0;k<66;k++)largest[j][k]=0;
    prepare();
    assert(solve(rev,d,10000)&&visited<=limit);
    for(int n=0;n<=65;n++)for(int k=0;k<=n;k++){
        bool l=(d-1-k>=0&&n-k<=82-d&&(S&one(d-1-k)));
        bool r=(k<=d&&d+1+n-k<=82&&(S&one(d+1+n-k)));
        assert(l==bool(good[n][0]&one(k))&&r==bool(good[n][1]&one(k)));
    }
    assert(possible(planted|one(83),symbols^planted));
 }
 cout<<"PASS 100 planted layout paths and direct position comparisons"<<endl;
}
