#define main test_main
#include "radial.cpp"
#undef main
#include <numeric>
int main(int argc,char**argv){
 const double a=std::atof(argv[1]);
 const int runs=std::atoi(argv[2]);
 g.seed(std::strtoull(argv[3],nullptr,10));
 std::vector<Point> Q;
 for(int j=4;j<argc;j+=2) Q.push_back({std::atof(argv[j]),std::atof(argv[j+1]),0.});
 std::vector<size_t> order(Q.size());
 std::iota(order.begin(),order.end(),0);
 std::sort(order.begin(),order.end(),[&](auto i,auto j){return Q[i].time<Q[j].time;});
 for(int i=0;i<runs;i++){
   size_t k=0;
   double r=0,t=0;
   while(k<Q.size()){
    const double L=std::pow(uniform(),-1./a);
    const double c=std::cos(3.14159265358979323846*uniform()),u=c*c;
    while(k<Q.size()&&Q[order[k]].time<=t+L){
     auto &p=Q[order[k++]];
     if(advance(r,p.time-t,u)<p.limit)p.hits++;
    }
    if(k==Q.size())break;
    r=advance(r,L,u); t+=L;
   }
 }
 for(auto p:Q)printf("%d\n",p.hits);
}
