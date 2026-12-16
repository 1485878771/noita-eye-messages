// Second cover check. Read raw CSV independently. Based on Round 3 certify.cpp.
// In a circle the sign of all offsets may be reversed simultaneously.
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;using M=__uint128_t;
M bit(int i){return M(1)<<i;}
int pc(M m){return __builtin_popcountll((U)m)+__builtin_popcountll(m>>64);}
struct Row{int id;vector<M> choices;};
struct Task{
 int len,k;
 long long nodes=0;
 vector<Row> rows;
 bool feasible(M s,int begin,int need){
    nodes++;
    if(!need)return true;
    int n=rows.size(),room=k-pc(s);
    if(n-begin<need)return false;
    int possible=0,next=-1;
    for(int j=begin;j<n;j++){
      if(n-j+possible<need)return false;
      bool ok=false;
      for(auto m:rows[j].choices)if(pc(m&~s)<=room){ok=true;break;}
      if(ok){possible++;if(next<0)next=j;}
    }
    if(possible<need)return false;
    if(!room||need==1)return true;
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
 void solve(const vector<set<int>>& times){
   for(int id=0;id<83;id++){
     if(times[id].empty())continue;
     M a=0;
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
   if(feasible(0,0,len)){cerr<<"failed certificate "<<len<<" "<<k<<endl;exit(1);}
 }
};
int main(int argc,char**argv){
 vector<set<int>> times(83),first(83);
 string line;ifstream file("raw.csv");getline(file,line);
 int n=0;set<int>gaps;
 while(getline(file,line)){
    stringstream ss(line);string item;vector<int> x;
    getline(ss,item,',');getline(ss,item,',');
    while(getline(ss,item,','))if(!item.empty()&&isdigit(item[0]))x.push_back(stoi(item));
    assert(x[1]==66);vector<int> tok(x.size(),-1);
    for(int t=1;t<(int)x.size();t++){
       n++;
       int p=t-1;while(p>0&&x[p]!=x[t])p--;
       if(!p)first[x[t]].insert(t);
       else gaps.insert(t-p);
       if(t==1)continue;
       assert(p!=t-1);
       tok[t]=p?tok[p+1]:x[t];
       assert(tok[t]>=0&&tok[t]!=66);
       times[tok[t]].insert(t);
    }
 }
 assert(n==1027);
 for(int i=1;i<=83;i++)assert(!gaps.count(i)==(i==1||i==37||i==69||i==74));
 for(int i=0;i<83;i++){assert(!first[i].empty());assert(times[i].empty()==(i==66));}
 int budget=stoi(argv[1]);vector<Task> jobs;
 for(int i=1;i<=82;i++)jobs.push_back(Task{i,budget*i/82});
 for(int i=1;i<=46;i++)jobs.push_back(Task{i,(i-1)/5});
 #pragma omp parallel for num_threads(3) schedule(dynamic,1)
 for(int i=0;i<(int)jobs.size();i++)jobs[i].solve(i<82?times:first);
 for(int i=0;i<(int)jobs.size();i++){
    auto& j=jobs[i];cout<<(i<82?"token ":"first ")<<j.len<<" "<<j.k<<" excluded "<<j.nodes<<"\n";
 }
}
