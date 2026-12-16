// Test range solver on known realizable, unevenly spaced sets of 30 slots.
#define POSITIVE_TEST
#include "heavy.cpp"
#include <random>
#include <numeric>
int main(){
 std::mt19937 rng(72627);
 for(int it=0;it<200;it++){
    int d=8+rng()%67, a=1+rng()%27,b=1+rng()%(29-a),c=30-a-b,h=a+1+rng()%52;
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
       for(int i=0;i<120;i++){
          int j=slots[rng()%slots.size()],x=p[j],u=t[x];
          if(last[u]>=0){
             Set a=0;
             for(int k=0;k<83;k++)if(last[k]>last[u])a|=one(k);
             rules.push_back({one(u),a,sizeOf(a)});
          }
          last[u]=i;t[p[d]]=u;p.erase(p.begin()+j);p.insert(p.begin()+d,x);
       }
    }
    guided=true;visited=0;limit=10000;
    assert(test(S,d,true)&&visited<=limit);
    assert(possible(planted|one(83),symbols^planted));
 }
 cout<<"PASS 200 planted layout paths"<<endl;
}
