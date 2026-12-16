#include <bits/stdc++.h>
using namespace std;
unsigned char walls[3][512*512];
const int dx[]={0,0,1,0,-1},dy[]={0,-1,0,1,0};
struct Track {
 bool started=false,exit=false,scored=false,lap=false;
 int mask=0,gates=0,t=0,contacts=0;
 double x=167,y=352,v=0,w=0;
};
struct Config {int rad; double damping; bool smooth; int halfw,halfh;};
const Config cfg[]={{0,1.-.5/60,false,5,20},{2,1.-.5/60,false,5,20},{0,1.-.5/60,true,5,20},{0,1.-.25/60,false,10,40},{0,1.-1./60,false,10,40}};
Track simulate(const string &s,int hold,int prof,ostream *out=nullptr){
 Track a;
 auto [r,d,smooth,xh,yh]=cfg[prof];
 const auto *wall=walls[r];
 auto solid=[&](double x,double y){return wall[int(y+.5)*512+int(x+.5)];};
 for(char ch:s){
  int h=ch-'0';
  for(int f=0;f<hold;++f){
   a.t++;
   double &x=a.x,&y=a.y,&vx=a.v,&vy=a.w;
   vx=(vx+dx[h]*3)*d; vy=(vy+dy[h]*3)*d;
   double mag=vx*vx+vy*vy;
   if(mag>22500){double z=150/sqrt(mag);vx*=z;vy*=z;}
   double nx=x+vx/60.,ny=y+vy/60.;
   if(!solid(nx,ny)){x=nx;y=ny;}
   else{
    a.contacts++;
    bool bx=solid(nx,y),by=solid(x,ny);
    if(!bx&&!by)bx=by=true;
    if(bx)vx*=-.5;else {x=nx;if(!smooth)vx*=.5;}
    if(by)vy*=-.5;else {y=ny;if(!smooth)vy*=.5;}
   }
   if(out)(*out)<<' '<<x<<' '<<y;
   if(y>390.5||x<11||x>370||y<130){a.exit=true;return a;}
   if(abs(x-235)<=xh&&abs(y-168)<=yh)a.mask|=1,a.gates|=1;
   if(abs(x-65)<=xh&&abs(y-238)<=yh)a.mask|=2,a.gates|=2;
   if(abs(x-267)<=xh&&abs(y-326)<=yh){
    a.gates|=4;
    if(a.mask==3){a.scored=true; if(a.started){a.lap=true;if(out)return a;}}
    a.started=true;a.mask=0;
   }
  }
 }
 return a;
}
string readseq(const vector<string>&r,int mode){
 string s;
 if(mode==0||mode==1){int i=0;for(string a:r){if(mode==1&&i++%2)reverse(a.begin(),a.end());s+=a;}}
 if(mode==2)for(int x=0;x<39;x++)for(auto &a:r)if(x<int(a.size()))s+=a[x];
 if(mode==3)for(int i=0;i<int(r.size());i+=2)for(int j=0;j<int(r[i].size());j+=3){
  auto &a=r[i],&b=r[i+1]; s+=a.substr(j,2)+b[j];if(j+2<int(a.size()))s+=string{b[j+2],b[j+1],a[j+2]};
 }
 return s;
}
struct Free {
 double close,thin;
};
Free freepath(const string&s,int hold,ostream *o){
 double x=0,y=0,v=0,w=0,dist=0,xx=0,xy=0,yy=0,sx=0,sy=0;
 for(char c:s){
  int h=c-'0';
  for(int f=0;f<hold;f++){
   v=(v+3*dx[h])*cfg[0].damping; w=(w+3*dy[h])*cfg[0].damping;
   double m=sqrt(v*v+w*w);
   if(m>150){v*=150/m;w*=150/m;m=150;}
   x+=v/60;y+=w/60;dist+=m/60;
  }
  if(o)(*o)<<' '<<x<<' '<<y;
  sx+=x;sy+=y;xx+=x*x;yy+=y*y;xy+=x*y;
 }
 double n=s.size()+1;
 xx-=sx*sx/n;yy-=sy*sy/n;xy-=sx*sy/n;
 return {hypot(x,y)/dist, hypot(xx-yy,2*xy)/(xx+yy)};
}

int main(int argc,char**argv){
 int B=argc>1?atoi(argv[1]):999;
 ifstream w("walls.txt");int y,x0,x1;
 while(w>>y>>x0>>x1)for(int x=x0;x<x1;x++)for(int r:{0,2})for(int i=-r;i<=r;i++)for(int j=-r;j<=r;j++)if(i*i+j*j<=r*r)walls[r][(y+i)*512+x+j]=1;
 assert(accumulate(walls[0],walls[0]+512*512,0)==20728);
 ifstream in("seq.txt");vector<string> names;vector<vector<string>> lines;
 for(string line;getline(in,line);){istringstream l(line);string k;l>>k;names.push_back(k);lines.emplace_back(istream_iterator<string>(l),istream_iterator<string>());}
 assert(names.size()==9);
 ofstream res("runs.csv"),tr("paths.txt"),ctrl("controls.csv");
 res<<"profile,id,mode,frames,lap,score,gates,exit,hits,ticks,x,y\n";
 ctrl<<"batch,mode,frames,laps,scores,bothCP,exit\n";
 ofstream freeout("free.csv"),freevis("free.txt");freeout<<"batch,mode,frames,closure,anisotropy\n";vector<string> logs(2*B+1),flogs(2*B+1);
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
   for(int h:{1,3,6,10,15,30,60}){
    double c=0,t=0;
    for(int i=0;i<9;i++){
     if(!b)freevis<<names[i]<<' '<<mode<<' '<<h<<" 0 0";
     auto f=freepath(seq[i],h,b?nullptr:&freevis);
     if(!b)freevis<<'\n';
     c+=f.close;t+=f.thin;
    }
    fr<<b<<','<<mode<<','<<h<<','<<c/9<<','<<t/9<<'\n';
   }
   for(int hold=1;hold<=60;hold++){
    int laps=0,scores=0,both=0,ex=0;
    for(int i=0;i<9;i++)for(int prof=0;prof<(b?1:5);prof++){
     auto a=simulate(seq[i],hold,prof);
     if(prof==0){laps+=a.lap;scores+=a.scored;both+=((a.gates&3)==3);ex+=a.exit;}
     if(!b){
      res<<prof<<','<<names[i]<<','<<mode<<','<<hold<<','<<a.lap<<','<<a.scored<<','<<a.gates<<','<<a.exit<<','<<a.contacts<<','<<a.t<<','<<a.x<<','<<a.y<<'\n';
      if(!prof&&mode==0&&hold==29&&i==4){tr<<names[i]<<' '<<mode<<' '<<hold<<" 167 352";simulate(seq[i],hold,prof,&tr);tr<<'\n';}
     }
    }
    log<<b<<','<<mode<<','<<hold<<','<<laps<<','<<scores<<','<<both<<','<<ex<<'\n';
   }
  }
  logs[b]=log.str();
  flogs[b]=fr.str();
 }
 for(auto &l:logs)ctrl<<l;for(auto &l:flogs)freeout<<l;
}
