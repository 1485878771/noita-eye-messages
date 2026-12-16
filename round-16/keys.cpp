#include <bits/stdc++.h>
using namespace std;
using V=vector<int>;
V get(ifstream& f){int n;f>>n;assert(f&&n>0);V a(n);for(int &x:a)f>>x;return a;}
using Table=array<bitset<83>,32>;
int bound(const vector<V>& E,const V&key,int off,int a,int n,int cut){
 Table t{};int mx=0;
 int idx[140];for(int i=0;i<137;i++)idx[i]=key[(i+off)%key.size()];
 for(int j=0;j<n;j++){
  const auto& row=E[j];
  for(int i=1;i<(int)row.size();++i){
   int v=(row[i]+83*82-a*row[i-1])%83;
   auto &z=t[idx[i]];
   if(!z[v]){
    z.set(v);mx=max(mx,int(z.count()));if(mx>cut)return mx;
   }
  }
 }
 return mx;
}
int main(){
 ifstream fin("numeric.txt");vector<V>E;for(int i=0;i<9;i++)E.push_back(get(fin));
 // Positive control with 26 plaintext letters, an arbitrary per-key-letter injection and feedback a=7
 auto syn=E; V test={1,2,3,1,1};mt19937 g(4512);
 for(auto&r:syn)for(int i=1;i<(int)r.size();i++)r[i]=(7*r[i-1]+(g()%26)*3+test[i%5]*7)%83;
 assert(bound(syn,test,0,7,9,83)==26);
 cerr<<"mode,key,dir,offset,a,train_bound,all_bound\n";
 cout<<"mode,key,tests,first5_le32,all9_le32,minimum_all,dir,offset,feedback,min_no_feedback\n";
 for(int m=0;m<3;m++){
  vector<V> pool;for(int i=0;i<12;i++)pool.push_back(get(fin));
  V concat;for(auto &s:pool)concat.insert(concat.end(),s.begin(),s.end());pool.push_back(concat);
  for(int j=0;j<13;j++){
   auto k=pool[j];int best=84,d=-1,loc=-1,coef=-1,na=0,nb=0,trials=0,basic=84;
   for(int z=0;z<2;z++,reverse(k.begin(),k.end())){
    for(int off=0;off<(int)k.size();off++)for(int a=0;a<83;a++){
     trials++;int v=bound(E,k,off,a,5,32);
     if(v<=32){
      na++;cerr<<m<<","<<j+1<<","<<z<<","<<off<<","<<a<<","<<v<<","<<bound(E,k,off,a,9,83)<<"\n";
     }
     int w=bound(E,k,off,a,9,max(32,a==0?max(best,basic):best));
     if(w<=32)nb++;
     if(a==0)basic=min(basic,w);
     if(w<best){best=w;d=z;loc=off;coef=a;}
    }
   }
   cout<<m<<","<<j+1<<","<<trials<<","<<na<<","<<nb<<","<<best<<","<<d<<","<<loc<<","<<coef<<","<<basic<<"\n";
  }
 }
}
