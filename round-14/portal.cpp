#include <bits/stdc++.h>
using namespace std;
const int dx[]={0,0,1,0,-1},dy[]={0,-1,0,1,0};
string readseq(const vector<string>&r,int mode){
 string s;
 if(mode==0||mode==1){int i=0;for(string a:r){if(mode==1&&i++%2)reverse(a.begin(),a.end());s+=a;}}
 if(mode==2)for(int x=0;x<39;x++)for(auto &a:r)if(x<int(a.size()))s+=a[x];
 if(mode==3)for(int i=0;i<int(r.size());i+=2)for(int j=0;j<int(r[i].size());j+=3){
  auto &a=r[i],&b=r[i+1]; s+=a.substr(j,2)+b[j];if(j+2<int(a.size()))s+=string{b[j+2],b[j+1],a[j+2]};
 }
 return s;
}

struct Point{int x,y,m;};
int grid[48][70]; Point target[2][97];
pair<double,double> endpt(const string&s,int hold){
 double x=0,y=0,v=0,w=0;
 for(char c:s)for(int f=0;f<hold;f++){
  int h=c-'0';
  v=(v+3*dx[h])*(1.-0.5/60); w=(w+3*dy[h])*(1.-0.5/60);
  double m=sqrt(v*v+w*w);
  if(m>150){v*=150/m;w*=150/m;}
  x+=v/60;y+=w/60;
 }
 return {x,y};
}
int main(){
 int B=999;
 ifstream fp("more.txt");
 for(auto &row:grid)for(int &q:row)fp>>q;
 for(auto &pts:target)for(auto &t:pts)fp>>t.x>>t.y>>t.m;
 assert(fp.good());
 ifstream in("seq.txt");vector<string> names;vector<vector<string>> lines;
 for(string line;getline(in,line);){istringstream l(line);string k;l>>k;names.push_back(k);lines.emplace_back(istream_iterator<string>(l),istream_iterator<string>());}
 assert(names.size()==9);
 vector<string> logs(2*B+1);
 #pragma omp parallel for schedule(dynamic)
 for(int b=0;b<=2*B;b++){
  ostringstream log,fr;
  mt19937 gen(1731900+b);
  vector<vector<string>> copy=lines;
  for(auto &r:copy)if(b){
   string m=readseq(r,0);
   if(b<=B)shuffle(m.begin(),m.end(),gen);
   else {vector<string> tri; auto q=readseq(r,3);for(int i=0;i<int(q.size());i+=3)tri.push_back(q.substr(i,3));shuffle(tri.begin(),tri.end(),gen);
    int p=0;for(int i=0;i<int(r.size());i+=2)for(int j=0;j<int(r[i].size());j+=3){
     auto &a=r[i],&c=r[i+1];auto z=tri[p++];a[j]=z[0];a[j+1]=z[1];c[j]=z[2];
     if(j+2<int(a.size())){z=tri[p++];c[j+2]=z[0];c[j+1]=z[1];a[j+2]=z[2];}}
    continue;}
   int i=0;for(auto &a:r){a=m.substr(i,a.size());i+=a.size();}
  }
  for(int mode=0;mode<4;mode++){
   vector<string> seq;for(auto &r:copy)seq.push_back(readseq(r,mode));
   for(int h:{1,3,6,10,15,30,60,2,4,5,8,12,20,40}){

    for(int i=0;i<9;i++){
     int id=names[i][0]=='W'; int sx=(id?-35840:35840)-17872;
     auto [x,y]=endpt(seq[i],h);
     for(auto t:target[id])if(t.m==2)for(int ax:{0,1}){ double X=x+208*ax,Y=y+192*ax;
      int u=round((t.x-X-sx)/512),v=round((t.y-Y+7104)/512);
      if(u<0||u>=70||v<0||v>=48||!grid[v][u]) continue;
      double ex=u*512+sx+X-t.x,ey=v*512-7104+Y-t.y; double d=hypot(ex,ey);
      if(d<=128)log<<b<<" "<<names[i]<<" "<<mode<<" "<<h<<" "<<ax<<" "<<d<<" "<<u*512+sx<<" "<<v*512-7104<<" "<<t.x<<" "<<t.y<<" "<<ex<<" "<<ey<<"\n";
     }
    }
   }
  }
  logs[b]=log.str();
 }
 for(auto &l:logs)cout<<l;
}
