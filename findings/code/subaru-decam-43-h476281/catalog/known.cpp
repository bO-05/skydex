#include <cmath>
#include <cstdio>
#include <string>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std;
const double rad=M_PI/180;
int number(char c){return c<='9'?c-'0':c-'A'+10;}
double epoch(char*s){
 int y=number(*s)*100+(s[1]-'0')*10+s[2]-'0',m=number(s[3]),d=number(s[4]);
 if(m<3){m+=12;y--;}
 return floor(365.25*(y+4716))+floor(30.6001*(m+1))+d+2-y/100+y/400-1524.5-2450000;
}
struct Field {double t,x,y,z,a,b,c;};
int main(){
 vector<Field> f;Field z;while(scanf("%lf%lf%lf%lf%lf%lf%lf",&z.t,&z.x,&z.y,&z.z,&z.a,&z.b,&z.c)==7) f.push_back(z);
 FILE*fi=fopen("mpcorb.dat","r");char l[512];int count=0,skips=0;
 while(fgets(l,512,fi)){
 if(strlen(l)<160||l[0]=='-')continue;
 double a=atof(l+92),e=atof(l+70);
 if(a<=0||e>=1||e<0){skips++;continue;} count++;
 double M=atof(l+26)*rad,w=atof(l+37)*rad,O=atof(l+48)*rad,i=atof(l+59)*rad,n=atof(l+80)*rad,T=epoch(l+20),root=sqrt(1-e*e);
 double cw=cos(w),sw=sin(w),co=cos(O),so=sin(O),ci=cos(i),si=sin(i);
 int k=-1;
 for(auto u:f){
    k++;double time=u.t-T,d=0,X,Y,Z,A=0;
    for(int it=0;it<3;it++){
      double m=remainder(M+n*(time-d/173.14463),2*M_PI),E=m+copysign(.85*e,sin(m));
      for(int iter=0;iter<16;iter++){double h=(m-E+e*sin(E))/(1-e*cos(E));E+=h;if(abs(h)<1e-12)break;}
      double x=a*(cos(E)-e),y=a*root*sin(E),p=cw*x-sw*y,q=sw*x+cw*y;
      X=co*p-so*q*ci-u.x;Y=so*p+co*q*ci-u.y;Z=q*si-u.z;d=sqrt(X*X+Y*Y+Z*Z);
      A=(X*u.a+Y*u.b+Z*u.c)/d;
      if(it==0&&A<.9998&&d>.04)break;
    }
    if(A>.99984769)printf("%d %.4f %.4f %.3f %.7s %.28s\n",k,acos(min(1.,A))/rad*3600,d,a,l,l+166);
 }
 }
 fprintf(stderr,"%d checked, %d invalid\n",count,skips);
}
