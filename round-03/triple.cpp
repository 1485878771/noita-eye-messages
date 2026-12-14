#include "heavy.cpp"
// Bound search cost per layout, report unresolved cases explicitly.
// Enumerate spans containing endpoints. b=0 denotes two blocks.
int main(int argc,char**argv){
 int q=atoi(argv[1]),t;assert(q>=30&&q<=50);uint64_t lo,hi;
 rules.push_back({one(83),symbols,82});
 while(cin>>t>>lo>>hi){
  Set mask=Set(lo)+(Set(hi)<<64);
  rules.push_back({one(t),mask,sizeOf(mask)});
 }
 assert(rules.size()==455);
 stable_sort(rules.begin()+1,rules.end(),[](Rule u,Rule v){return u.n<v.n;});
 long long fail=0,unknown=0,sol=0,n=0,root=0;
 // 2 or 3 blocks cover 0 and 82. Symmetry d <= 41. d < 8 handled separately.
 for(int a=1;a<q;a++)for(int b=0;b<q-a;b++){
  int c=q-a-b;
  for(int h=a+1;h+b<83-c&&(b>0||h==a+1);h++){
   Set S=one(a)-1+(one(h+b)-one(h))+(one(83)-one(83-c));
   for(int d=8;d<=41;d++){
    n++;
    if(!(S&(one(d-1)|one(d+1)))||!(S&(7ULL<<(d-3)))||!(S&(Set(7)<<(d+1)))){root++;continue;}
    // t's with a mask too small must be on the other side.
    int l=0,r=0;
    while(!(S&one(d-1-l)))l++;
    while(!(S&one(d+1+r)))r++;
    Set L=0,R=0;for(int i=1;i<(int)rules.size()&&rules[i].n<max(l,r);i++){
      if(rules[i].n<r)L|=rules[i].symbol;
      if(rules[i].n<l)R|=rules[i].symbol;
    }
    if(sizeOf(L)>d||sizeOf(R)>82-d){root++;continue;}
    visited=0;limit=atoi(argv[2]);
    bool ok=test(S,d,false);
    if(visited>limit&&argc>3){
      visited=0;limit=atoi(argv[3]);ok=test(S,d,true);
    }
    if(visited>limit){unknown++;cout<<"U "<<a<<" "<<b<<" "<<h<<" "<<d<<"\n";}
    else if(ok){sol++;cout<<"S "<<a<<" "<<b<<" "<<h<<" "<<d<<"\n";}
    else fail++;
   }
  }
 }
 cout<<"q "<<q<<" total "<<n<<" forced "<<root<<" excluded "<<fail<<" open "<<unknown<<" sat "<<sol<<endl;
}
