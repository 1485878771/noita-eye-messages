#include <algorithm>
#include <array>
#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <random>
using namespace std;
constexpr int N=83;
int val[83],id[83][83];double score[83][83];
struct Edge{int a,b;};
int main(){
 int size,n;
 cin>>size;
 for(auto &i:val)cin>>i;
 for(int i=0;i<size;i++)for(int j=0;j<size;j++)cin>>score[i][j];
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)id[i][j]=i*j%N;
 mt19937 rng(44716);
 int rounds; cin>>rounds;
 for(int run=0;run<rounds;run++){
     cin>>n;
     vector<Edge> e(n);
     for(auto &v:e)cin>>v.a>>v.b;
     int key[83];copy(val,val+N,key);
     vector<double> fw,full;double obs=0,base=0;
     for(int r=0;r<=499;r++){
         if(r)shuffle(key,key+N,rng);
         double best=-1e30;
         int bi=0,bj=0;
         double s[83][83];
         for(int i=0;i<N;i++)for(int j=0;j<N;j++)s[i][j]=score[key[i]][key[j]];
         for(int a=1;a<N;a++)for(int b=0;b<N;b++){
             int m[83];
             for(int z=0;z<N;z++)m[z]=(id[a][z]+b)%N;
             double ans=0;
             for(Edge g:e)ans+=s[m[g.a]][m[g.b]];
             if(ans>best){best=ans;bi=a;bj=b;}
             if(a==1&&b==0){if(!r)base=ans;else fw.push_back(ans);}
         }
         if(!r){obs=best;cout<<"test "<<run<<" edges "<<n<<" a b "<<bi<<" "<<bj<<endl;}
         else full.push_back(best);
     }
     for(int j=0;j<2;j++){
         auto &v=j?full:fw;
         sort(v.begin(),v.end());
         double t=j?obs:base;
         int rank=1+(v.end()-lower_bound(v.begin(),v.end(),t-1e-8));
         cout<<setprecision(8)<<"observed, random median, 95%, p "<<t<<" "<<v[249]<<" "<<v[474]<<" "<<rank/500.0<<endl;
     }
 }
}
