#include <cstdio>
#include <cmath>
#include <vector>
#include <string>
#include <cstring>
using namespace std;
double val(char*s,int n){char buf[16]={}; memcpy(buf,s,n);return atof(buf);}
struct Hist{vector<double> ra,dec; double t0; string key;};
int main(int argc,char**argv){
 vector<Hist> h;char l[256];int i=0;
 for(int ix=1;ix<argc;ix++){
 Hist k;k.key=argv[ix]; FILE*j=fopen(argv[ix],"r"); fgets(l,sizeof l,j); double t,a,d;
 while(fscanf(j,"%lf,%lf,%lf",&t,&a,&d)==3){if(!k.ra.size())k.t0=t;k.ra.push_back(a);k.dec.push_back(d);}
 fclose(j);h.push_back(k);}
 while(fgets(l,sizeof l,stdin)){
 i++;if(strlen(l)<80||l[14]=='s'||l[14]=='v'||l[14]=='r')continue;
 int y=val(l+15,4),mo=val(l+20,2); double day=val(l+23,9);
 if(y<1990||mo<1||mo>12||day<1||day>=32)continue;
 if(mo<3){mo+=12;--y;}
 double t=floor(365.25*(y+4716))+floor(30.6001*(mo+1))+day+2-y/100+y/400-1524.5;
 double a=15*(val(l+32,2)+val(l+35,2)/60+val(l+38,6)/3600),d=(val(l+45,2)+val(l+48,2)/60+val(l+51,5)/3600)*(l[44]=='-'?-1:1);
 for(auto&k:h){
 double f=(t-k.t0)*4;int j=floor(f);if(j<0||j+1>=k.ra.size())continue;f-=j;
 double x=(a-(1-f)*k.ra[j]-f*k.ra[j+1]);double dy=d-(1-f)*k.dec[j]-f*k.dec[j+1];
 if(abs(x)>.5||abs(dy)>.5)continue;
 double r=hypot(x*cos(d*M_PI/180),dy)*3600;
 if(r<1300)printf("%s %.3f %d %s",k.key.c_str(),r,i,l);
 }}
 fprintf(stderr,"%d rows\n",i);
}
