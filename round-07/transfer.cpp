#include <bits/stdc++.h>
using namespace std;
using D=array<int,83>;
constexpr int N=22,R=5000;
using Mask=array<int,N>;
mt19937 rng;
int pick(int n){return uniform_int_distribution<int>(0,n-1)(rng);}
void perm(D& a){iota(a.begin(),a.end(),0);shuffle(a.begin(),a.end(),rng);}
int X[2][60],Y[2][60];
void deck(int length,int k){
 D base,A[29],start;perm(base);perm(start);
 vector<int> pool;for(int j=1;j<83;j++)if(base[j])pool.push_back(j);
 shuffle(pool.begin(),pool.end(),rng);
 for(int j=0;j<29;j++){
    A[j]=base;swap(A[j][0],A[j][pool[j]]);
    if(k==2){int a=1+pick(82),b;do{b=1+pick(82);}while(b==a);swap(A[j][a],A[j][b]);}
 }
 for(int m:{0,1}){
    D d=start,tmp;
    for(int j=0;j<length;j++){
        auto &a=A[X[m][j]];
        for(int v=0;v<83;v++)tmp[v]=d[a[v]];
        d=tmp;Y[m][j]=d[0];
    }
 }
}
void reset(int length,int split,int L,int mode){
 // 0: common bank; 1: fresh position tables; 2: one output relabeling per new phrase.
 // Bank 0 is used until the first new phrase after the split. Resets
 // before divergence have a shared history and use the same generated banks.
 D table[120][60],label[120];int generated[120]={},history[60]={};int next=1;
 perm(label[0]);
 for(int m:{0,1}){
    int k=0,bank=0,last=-1;
    for(int j=0;j<length;j++){
        if(j&&k==0&&mode){
            if(m==1&&j<=split)bank=history[j];
            else{bank=next++;history[j]=bank;perm(label[bank]);}
        }
        int z=mode==1?bank:0;
        if(generated[z]<=k){assert(generated[z]==k);perm(table[z][k]);generated[z]++;}
        auto val=[&](int x){int c=table[z][k][x];return mode==2?label[bank][c]:c;};
        int c=val(X[m][j]);if(c==last)c=val(29);
        Y[m][j]=last=c;
        if(++k>=L&&X[m][j]==0)k=0;
    }
 }
}
void estimate(int train,int stage,const Mask &mask,int split,const vector<int>& corpus,int edit){
 // Only the training mask is supplied. split is the number of equal body symbols.
 int count[2]={},change[2]={},total=0;
 for(int i=1;i<N;i++){int x=mask[i-1];count[x]++;change[x]+=mask[i];total+=mask[i];}
 int length=split+N;
 rng.seed(921674+train*100+stage*10+edit);
 map<string,Mask> pred;
 for(int trial=0;trial<R;trial++){
    int p=pick(corpus.size()-length+1),diff=1;
    for(int j=0;j<length;j++){
        X[1][j]=X[0][j]=corpus[p+j];
        int t=j-split;if(t<0)continue;
        if(t>0)switch(edit){
          case 0:diff=mask[t];break;
          case 1:diff=diff&&mask[t];break;
          case 2:diff=pick(N-1)<total;break;
          case 3:diff=pick(count[diff]+2)<change[diff]+1;break;
        }
        if(diff)while(X[1][j]==X[0][j])X[1][j]=corpus[pick(corpus.size())];
    }
    auto tally=[&](string name){
        auto &ar=pred[name];
        for(int j=0;j<split;j++)assert(Y[0][j]==Y[1][j]);
        assert(Y[0][split]!=Y[1][split]);
        for(int t=0;t<N;t++)ar[t]+=(Y[0][split+t]!=Y[1][split+t]);
    };
    for(int k:{1,2}){deck(length,k);tally("deck"+to_string(k));}
    for(int k:{0,1,2})for(int L:{10,20,40}){
        reset(length,split,L,k);
        tally(string(k==0?"shared":k==1?"fresh":"relabeled")+to_string(L));
    }
 }
 for(auto &[name,arr]:pred){
    cout<<(train?"B":"A")<<","<<stage<<","<<edit<<","<<name<<","<<R;
    for(int n:arr)cout<<","<<n;
    cout<<"\n";
 }
}
int main(){
    vector<int> r[9],text[3];
    for(auto a:{make_pair(r,9),make_pair(text,3)})for(int i=0;i<a.second;i++){
        int n;cin>>n;auto &q=a.first[i];q.resize(n);for(int& x:q)cin>>x;
    }
    cout<<"train,stage,edit,mechanism,trials";for(int k=0;k<N;k++)cout<<",d"<<k;cout<<"\n";
    const int prefix[]={24,20};
    for(int train:{0,1}){
        Mask m;for(int t=0;t<N;t++){int j=t+prefix[train];m[t]=(r[train?3:0][j]!=r[train?4:5][j]);}
        for(int stage:{0,1,2})for(int edit=0;edit<4;edit++)
            estimate(train,stage,m,prefix[stage==0?train:1-train],text[stage],edit);
    }
}
