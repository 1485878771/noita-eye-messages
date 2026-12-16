#include <bits/stdc++.h>
using namespace std;
using D=array<int,83>;
using V=array<int,15>;
constexpr int L=74;
int ix[2][12]={{0,2,3,4,5,4,6,5,1,0,3,4},{1,0,3,4,5,4,6,5,0,2,3,4}};
int lab[2][12]={{80,82,40,63,81,21,19,0,40,51,65,26},{29,11,30,52,81,21,19,0,25,26,54,20}};
int f(V v,bool out=false){
 int p[83],q[83];fill(p,p+83,-1);fill(q,q+83,-1);int c=0;
 for(int i=0;i<7;i++)for(int j=0;j<i;j++)if(v[i]==v[j])c+=5;
 for(int i=9;i<15;i+=2)if(v[i]==v[i+1])c+=5;
 int tail[2][2];for(int a:{0,1}){
    D d;iota(d.begin(),d.end(),0);
    for(int j=0;j<12;j++){
      int t=j+25,k=ix[a][j],r=v[k];auto cell=[&](int i){return i<L?(t+i)%L:i;};
      swap(d[t],d[cell(r)]);int x=d[t],y=lab[a][j];
      if(k<3)swap(d[cell(v[9+2*k])],d[cell(v[10+2*k])]);else swap(d[81],d[82]);
      if(x<25&&!(x==19&&y==29))c+=1; if(y==29&&x!=19)c+=2;
      if(p[x]!=-1&&p[x]!=y)c++;
      if(q[y]!=-1&&q[y]!=x)c+=2;
      p[x]=y;q[y]=x;
      if(out)cout<<x<<"="<<y<<" ";
    }
    for(int k:{0,1})tail[a][k]=find(d.begin(),d.end(),q[k?21:19])-d.begin();
    if(out)cout<<endl;
 }
 for(int k:{0,1})if(tail[0][k]!=tail[1][k])c+=2;return c;
}
int main(){
 mt19937 rng(107);int n=0;
 for(int it=0;it<2000;it++){
    V v;for(auto& x:v)x=1+rng()%72;
    v[1]=68;v[9]=v[3]+2;v[13]=v[4]+2;
    int cur=f(v);
    for(int i=0;i<6000;i++){
      V w=v;int j=rng()%15;
      if(j==1||j==7||j==8)continue;
      int z=rng()%3?rng()%72+1:(v[rng()%15]+73+int(rng()%23)-11)%74;
      if(z<1||z>=73)continue;
      w[j]=z;int c=f(w);
      if(!c){
        for(int x:w)cout<<x<<" ";cout<<endl;f(w,true);
        if(++n==40)return 0;
        break;
      }
      if(c<=cur||rng()%10000<10000*exp((cur-c)/(.5*(1-i/6000.)+.04))){v=w;cur=c;}
    }
 }
}
