#include <cmath>
#include <cstdio>
#include <vector>
#include <thread>
#include <algorithm>
using namespace std;
struct vec{
 double x,y,z;
 vec operator+(vec a)const{return{x+a.x,y+a.y,z+a.z};}
 vec operator-(vec a)const{return{x-a.x,y-a.y,z-a.z};}
 vec operator*(double m)const{return{x*m,y*m,z*m};}
 double norm2()const{return x*x+y*y+z*z;}
};
struct state{vec x,v;};
struct step{double h;vec b[3][9];};
struct field{vec obs,tar;};
static double gm[9];
static vec acc(vec x,const vec *b){
 vec a={0,0,0};
 for(int i=0;i<9;i++){
  vec r=b[i]-x;double d=r.norm2();
  a=a+r*(gm[i]/(d*sqrt(d)));
 }
 return a;
}
static state rk(state s,const step& p){
 double h=p.h,h2=h*.5;
 vec x=s.x,v=s.v;
 vec a=acc(x,p.b[0]),v2=v+a*h2;
 vec b=acc(x+v*h2,p.b[1]),v3=v+b*h2;
 vec c=acc(x+v2*h2,p.b[1]),v4=v+c*h;
 vec d=acc(x+v3*h,p.b[2]);
 return {x+(v+v2*2+v3*2+v4)*(h/6),v+(a+b*2+c*2+d)*(h/6)};
}
extern "C" void move_all(state* a,int n,double* m,step* path,int nsteps,field* fs,int* ix,int nf,double* out){
 copy(m,m+9,gm);vector<thread>pool;
 for(int th=0;th<3;th++)pool.emplace_back([=]{
  for(int j=th;j<n;j+=3){
   state s=a[j];int t=0;
   for(int k=0;k<nf;k++){
    for(;t<ix[k];t++)s=rk(s,path[t]);
    vec v=s.x-fs[k].obs,r=v,ac=acc(s.x,path[t-1].b[2]);
    for(int h=0;h<3;h++){double dt=sqrt(r.norm2())/173.144632674;r=v-s.v*dt+ac*(.5*dt*dt);}
    vec diff=r*(1/sqrt(r.norm2()))-fs[k].tar;
    out[j*nf+k]=sqrt(diff.norm2())*206264.806247;
   }
  }
 });
 for(auto& t:pool)t.join();
}
