#include<bits/stdc++.h>
using namespace std;
using M=__uint128_t;
M bit(int n){return M(1)<<n;}
static bool openq[6][50][50][83][42];
// Test all ways of shortening one of two surviving holes to make total q.
bool fits(int a,int b,int h,int q,int d,int T){
 for(int z=(q+2)/3*3;z<=T;z+=3){
    int p=z-q;
    int k=(z-33)/3;
    int l=h-a-1,r=83-q-l-2;
    for(int u=0;u<=p;u++){
      int v=p-u;if(u>l||v>r)continue;
      for(int x=0;x<=u;x++)for(int y=0;y<=v;y++){
        if(!openq[k][a+x][b+u-x+y][h-u+x][d])return false;
      }
    }
 }
 return true;
}
int main(int argc,char**argv){
 int T=atoi(argv[1]);
 for(int q=33;q<=T;q+=3){
   ifstream f("t"+to_string(q));string k;int a,b,h,d;
   while(f>>k&&(k=="U"||k=="S")&&f>>a>>b>>h>>d)openq[(q-33)/3][a][b][h][d]=true;
   assert(k=="q");
 }
 #pragma omp parallel for schedule(dynamic,1) num_threads(6)
 for(int d=8;d<=41;d++){
   long long n=0,skip=0,rest=0;ofstream f("rest"+to_string(d));
   for(int a=1;a<=27;a++)for(int b=1;b<=28-a;b++)for(int c=1;c<=29-a-b;c++){
    int e=30-a-b-c;
    for(int i=1;i<52;i++)for(int j=1;j<=52-i;j++){
     int k=53-i-j; n++;
     M S=bit(a)-1|((bit(b)-1)<<(a+i))|((bit(c)-1)<<(a+i+b+j))|((bit(e)-1)<<(83-e));
     if(!(S&(bit(d-1)|bit(d+1)))||!(S&(M(7)<<(d-3)))||!(S&(M(7)<<(d+1)))){skip++;continue;}
     if(fits(a+b+i,c,a+i+b+j,30+i,d,T)&&fits(a,b+c+j,a+i,30+j,d,T)&&fits(a,b,a+i,30+k,d,T)){
        rest++;f<<a<<" "<<b<<" "<<c<<" "<<i<<" "<<j<<" "<<d<<"\n";
     }
    }
   }
   #pragma omp critical
   cout<<d<<" "<<n<<" "<<skip<<" "<<rest<<endl;
 }
}
