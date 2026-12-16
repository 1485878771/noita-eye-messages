// Unknown letter and phase values in Z/83. Each equation is F(letter)-G(phase)
// = ciphertext - a*prev - b*prevprev - drift*local_index.
// Trees give expressions for vertex potentials; cycles yield residual equations.
#include <bits/stdc++.h>
using namespace std;
using V=vector<int>;
int inv[83];
int mod(int x){x%=83;return x<0?x+83:x;}
V load(ifstream&f){int n;f>>n;assert(f&&n>0);V v(n);for(int&i:v)f>>i;return v;}
struct Lin{
 int v[4]={};
 Lin operator+(const Lin&o)const{return {{v[0]+o.v[0],v[1]+o.v[1],v[2]+o.v[2],v[3]+o.v[3]}};}
 Lin operator-(const Lin&o)const{return {{v[0]-o.v[0],v[1]-o.v[1],v[2]-o.v[2],v[3]-o.v[3]}};}
};
struct Solver {
 Lin b[3]={};
 bool add(Lin z){
  for(int i=0;i<3;i++){
   int q=mod(z.v[i]);if(!q)continue;
   if(!b[i].v[i]){b[i].v[i]=1;for(int j=i+1;j<4;j++)b[i].v[j]=mod(mod(z.v[j])*inv[q]);return true;}
   for(int j=i+1;j<4;j++)z.v[j]-=q*b[i].v[j];
  }
  return !mod(z.v[3]);
 }
};
struct Edge {int l,p,i;};
using Cycle=vector<pair<int,int>>;
struct Test{
 vector<Cycle> cycles;
 vector<int> last;
 Test(const V&r,int start,int period,int n){
  assert(start>=0&&start+n<=(int)r.size());
  // For each first cycle, use a path in the spanning forest already built.
  vector<pair<int,int>> graph[40];
  for(int i=2;i<n;i++){
   int l=r[start+i],p=32+i%period;
   int parent[40]={},label[40]={},q[40]={l},end=1;parent[l]=-1;
   for(int j=0;j<end&&!parent[p];j++){
    int a=q[j];for(auto [b,id]:graph[a])if(!parent[b]){
     parent[b]=a+1;label[b]=id;q[end++]=b;
    }
   }
   if(parent[p]){
    Cycle c={{i,1}};
    for(int j=p;j!=l;j=parent[j]-1)c.push_back({abs(label[j]),label[j]>0?-1:1});
    cycles.push_back(c);last.push_back(i);
   }else{
    graph[l].push_back({p,i});graph[p].push_back({l,-i});
   }
  }
 }
 int pass(const int*c)const{
  Solver s;
  for(int j=0;j<(int)cycles.size();j++){
   Lin z;
   for(auto [i,sgn]:cycles[j]){
    z.v[0]+=sgn*c[i-1];z.v[1]+=sgn*c[i-2];z.v[2]+=sgn*i;z.v[3]+=sgn*c[i];
   }
   if(!s.add(z))return last[j];
  }
  return 1000;
 }
};
int main(){
 for(int j=1;j<83;j++)for(int k=1;k<83;k++)if(j*k%83==1)inv[j]=k;
 ifstream f("numeric.txt");vector<V>E;for(int i=0;i<9;i++)E.push_back(load(f));
 string names[]={"E1","E2","E3","W1","W2","E4","E5","W3","W4"};
 V group[3][12];for(auto &rows:group)for(auto &r:rows)r=load(f);
 for(int period=1;period<=8;period++){
  auto r=group[0][8];V c(52);c[0]=14;c[1]=11;
  for(int i=2;i<52;i++)c[i]=mod(3*r[i]+7*(i%period)+28*c[i-1]-41*c[i-2]+i);
  Test t(r,0,period,52);assert(t.pass(c.data())==1000);
  c[50]=mod(c[50]+1);assert(t.pass(c.data())==50);
 }
 ofstream o("phrase.csv");
 o<<"period,length,total,passed\n";
 // suffixes of G9 ending in WEAREWATCHINGYOU, before period filtering
 for(int p=1;p<=8;p++)for(int n:{16,20,24,28,32,36,52}){
   Test t(group[0][8],52-n,p,n);
   int all=0,fit=0;
   for(auto&r:E)for(int k=0;k+n<=(int)r.size();k++){all++;if(t.pass(r.data()+k)>=n)fit++;}
   o<<p<<','<<n<<','<<all<<','<<fit<<'\n';
 }
 ofstream h("context.csv");
 h<<"period,length,total,fit,extendable,extend_plus4\n";
 V key=group[0][8];key.insert(key.begin(),2,0);
 for(int p=1;p<=8;p++)for(int n:{16,20,24,28,32,36,52}){
  Test t(key,52-n,p,n+2);
  Test more(key,max(0,52-n-4),p,min(54,n+6));
  int total=0,fit=0,extra=0,win=0;
  for(auto &r:E)for(int k=2;k+n<=(int)r.size();k++){
   total++;
   if(t.pass(r.data()+k-2)<n+2)continue;
   fit++;
   if(k>=6&&n<52){extra++;win+=more.pass(r.data()+k-6)>=n+6;}
  }
  h<<p<<','<<n<<','<<total<<','<<fit<<','<<extra<<','<<win<<'\n';
 }
 long long tries[3][12]={},train[3][12]={},full[3][12]={};
 // family 0 all forward 52-letter windows. family 1 whole G9, both ways and all normalizations.
 // family 2 same as 0 but reversed.
 ofstream hits("crib_hits.csv");
 hits<<"family,mode,id,start,period,eye,position,length\n";
 for(int task=0;task<3;task++)for(int m=0;m<(task==1?3:1);m++)for(int g=0;g<12;g++){
  if(task==1&&g!=8)continue;
  auto r=group[m][g];
  if(task==2)reverse(r.begin(),r.end());
  int n=task==1?r.size():52;
  for(int dir=0;dir<(task==1?2:1);dir++,reverse(r.begin(),r.end()))
  for(int i=0;i+n<=(int)r.size();i++)for(int p=1;p<=8;p++){
   Test t(r,i,p,n);
   for(int j=0;j<9;j++)for(int k=0;k+n<=(int)E[j].size();k++){
    int a=t.pass(E[j].data()+k);tries[task][g]++;
    if(a>=36)train[task][g]++;
    if(a>=n){full[task][g]++;hits<<task<<','<<m<<','<<g+1<<','<<i+1<<','<<p<<','<<names[j]<<','<<k+1<<','<<n<<'\n';}
   }
  }
 }
 cout<<"family,source,total,first36,complete\n";
 for(int j=0;j<3;j++)for(int i=0;i<12;i++)if(tries[j][i])cout<<j<<",G"<<i+1<<","<<tries[j][i]<<","<<train[j][i]<<","<<full[j][i]<<'\n';
}
