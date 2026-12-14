// Search for a union of <=k positions covering q distinct time sets under
// individual cyclic shifts. Relax all requirements of unique offsets.
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;using M=__uint128_t;
M bit(int i){return M(1)<<i;}
int pc(M m){return __builtin_popcountll((U)m)+__builtin_popcountll(m>>64);}
struct Row{int id;vector<M> choices;};
struct Task{
 int len,k,q,pool;
 long long nodes=0;
 vector<Row> rows;
 bool feasible(M s,int begin,int need){
    nodes++;
    if(!need)return true;
    int n=rows.size(),room=k-pc(s);
    if(n-begin<need)return false;
    // Count all still possible rows and pick the earliest uncovered one.
    int possible=0,next=-1;
    for(int j=begin;j<n;j++){
      if(n-j+possible<need)return false;
      bool ok=false;
      for(auto m:rows[j].choices)if(pc(m&~s)<=room){ok=true;break;}
      if(ok){possible++;if(next<0)next=j;}
    }
    if(possible<need)return false;
    if(!room||need==1)return true;
    // Iterate over the first row that is included. On the first inclusion
    // fix its translation to zero by rotating the whole pattern.
    for(int j=next;j<n&&n-j>=need;j++){
       bool can=false;
       for(auto m:rows[j].choices){
         M a=m&~s;
         if(pc(a)<=room){
           can=true;
           if(feasible(s|m,j+1,need-1))return true;
           if(!s||!a)break;
         }
       }
       if(can&&--possible<need)return false;
    }
    return false;
 }
 void solve(vector<set<int>>& times,vector<int>&top){
   for(int j=0;j<pool;j++){
     int id=pool==83?j:top[j]; M a=0;
     for(int i:times[id])a|=bit(i%len);
     if(pc(a)>k)continue;
     Row r{id,{}};
     for(int v=0;v<len;v++)r.choices.push_back(((a<<v)|(a>>(len-v)))&(bit(len)-1));
     rows.push_back(r);
   }
   sort(rows.begin(),rows.end(),[](const Row&a,const Row&b){
      int l=pc(a.choices[0]),r=pc(b.choices[0]);
      return l!=r?l>r:a.id>b.id;
   });
   if(feasible(0,0,q)){cerr<<"failed certificate "<<len<<" "<<k<<" "<<q<<" "<<pool<<endl;exit(1);}
 }
};
int main(int argc,char**argv){
 vector<set<int>> times(83);string line;ifstream f("raw.csv");getline(f,line);
 int count=0;while(getline(f,line)){
    stringstream in(line);string s;int i=-3;
    while(getline(in,s,',')){
       if(i>=0&&!s.empty()&&isdigit(s[0])){times.at(stoi(s)).insert(i);count++;}
       i++;
    }
 }
 assert(count==1027);
 vector<Task> jobs;string dummy;cin>>dummy;vector<int> top(14);for(int &x:top)cin>>x;
 Task a;while(cin>>a.len>>a.k>>a.q>>a.pool)jobs.push_back(a);
 #pragma omp parallel for num_threads(5) schedule(dynamic,1)
 for(int i=0;i<(int)jobs.size();i++)jobs[i].solve(times,top);
 for(auto &j:jobs)cout<<j.len<<" "<<j.k<<" "<<j.q<<" "<<j.pool<<" "<<j.nodes<<"\n";
}
