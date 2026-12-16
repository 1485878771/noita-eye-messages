// Secondary diagnostic. Signature is the distance to the nearest prior occurrence
// inside each window, or zero. A hash only finds candidates, never establishes equality.
#include <cstdint>
int iso26(const Msg& v){
 static constexpr int W=26;
 struct Entry{uint64_t hash;int m,i,next;};
 Entry cells[T*H];
 int head[1024],k=0,best=0,lag[H][T];
 fill(head,head+1024,-1);
 for(int m=0;m<H;m++){
  int seen[N];fill(seen,seen+N,-T);
  for(int t=0;t<lengths[m];t++){
    int x=v[m][t];lag[m][t]=t-seen[x];seen[x]=t;
  }
  for(int i=0;i<=lengths[m]-W;i++){
    uint64_t h=0;int repeats=0;
    for(int t=0;t<W;t++)if(lag[m][i+t]<=t){
      h=h*65537u+32*t+lag[m][i+t];repeats++;
    }
    if(repeats<=best)continue;
    int bucket=(h*11400714819323198485ull)>>54;
    for(int n=head[bucket];n>=0;n=cells[n].next){
      auto e=cells[n];
      if(e.hash!=h||e.i==i||(e.m==m&&i-e.i<W))continue;
      bool ok=true;
      for(int t=0;t<W;t++){
        int a=lag[m][i+t],b=lag[e.m][e.i+t];
        if((a<=t?a:0)!=(b<=t?b:0)){ok=false;break;}
      }
      if(ok){best=repeats;break;}
    }
    cells[k]={h,m,i,head[bucket]};head[bucket]=k++;
  }
 }
 return best;
}
