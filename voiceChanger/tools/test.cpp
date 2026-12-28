#include "voice.h"
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#define CHECK(c) do{ if(!(c)){printf("FAIL %d: %s\n",__LINE__,#c); fails++;} }while(0)
int fails=0; const int FS=(1<<23)-1;
double pw(const std::vector<int>&v,double f){double a=0,b=0;for(size_t i=0;i<v.size();i++){a+=v[i]*cos(2*M_PI*f*i/32000);b+=v[i]*sin(2*M_PI*f*i/32000);}return 2*sqrt(a*a+b*b)/v.size();}
std::vector<int> run(Voice&v,double f,double amp,int n,int dc=0){static long t=0;std::vector<int>o;for(int i=0;i<n;i++,t++)o.push_back(v.process(int(amp*FS*sin(2*M_PI*f*t/32000))+dc));return o;}
std::vector<int> tail(std::vector<int>v,int n){return {v.end()-n,v.end()};}
Settings st(int v,int g=0,int gate=-80,int p=75,int r=70){Settings s;s.volume=v;s.gain=g;s.gate=gate;s.pitch=p;s.robot=r;return s;}
int main(){
  {Voice v;v.apply(st(100,36));for(int x:run(v,440,.9,32000))if(x){CHECK(!"mute not silent");break;}}
  // never exceeds 24 bits, at every extreme setting, with square wave, DC steps and noise
  for(int m=1;m<MODE_COUNT;m++)for(int g:{0,36})for(int p:{50,100,160}){Voice v;v.apply(st(100,g,-80,p));v.request(Mode(m));int pk=0;
    for(int i=0;i<48000;i++){int x=i<16000?((i/40)%2?FS:-FS-1):i<32000?((i/4000)%2?FS:-FS-1):(rand()%(2*FS)-FS);pk=std::max(pk,abs(v.process(x)));}
    CHECK(pk<=Voice::CEILING);CHECK(pk>.5*FS);}
  {Voice v;v.apply(st(100));v.request(CLEAN);run(v,1000,.1,64000,400000);auto o=tail(run(v,1000,.1,32000,400000),32000);double s=0;for(int x:o)s+=x;printf("clean %.3f\n",pw(o,1000)/FS);CHECK(fabs(pw(o,1000)/FS-.1)<.005);CHECK(fabs(s/32000/FS)<.001);
   v.apply(st(100,12));run(v,1000,.1,32000);o=tail(run(v,1000,.1,32000),32000);printf("+12 dB %.3f\n",pw(o,1000)/FS);CHECK(fabs(pw(o,1000)/FS-.398)<.02);
   v.apply(st(50,12));run(v,1000,.1,32000);o=tail(run(v,1000,.1,32000),32000);printf("vol 50 %.3f\n",pw(o,1000)/FS);CHECK(fabs(pw(o,1000)/FS-.0995)<.005);}
  for(int p:{50,75,130,160}){Voice v;v.apply(st(100,0,-80,p));v.request(PITCH);run(v,400,.2,40000);auto o=run(v,400,.2,64000);double best=0,bf=0;for(double f=100;f<900;f+=1){double q=pw(o,f);if(q>best)best=q,bf=f;}
   int step=0;for(size_t i=1;i<o.size();i++)step=std::max(step,abs(o[i]-o[i-1]));double lim=.2*2*M_PI*400*std::max(1.,p/100.)/32000*1.35*FS;printf("pitch %d%%: 400 -> %.0f Hz, max step %.4f\n",p,bf,double(step)/FS);CHECK(fabs(bf-4*p)<32);CHECK(step<lim);}
  {Voice v;v.apply(st(100,0,-80,75,100));v.request(ROBOT);run(v,1000,.2,40000);auto o=run(v,1000,.2,32000);CHECK(pw(o,900)>.08*FS&&pw(o,1100)>.08*FS);}
  {Voice v;v.apply(st(100,0,-40));v.request(CLEAN);run(v,1000,.1,64000);CHECK(pw(tail(run(v,1000,.1,32000),32000),1000)>.09*FS);run(v,1000,.005,16000);int pk=0;for(int x:run(v,1000,.005,16000))pk=std::max(pk,abs(x));printf("gated peak %d\n",pk);CHECK(pk==0);auto o=run(v,1000,.1,3200);CHECK(pw(tail(o,1600),1000)>.09*FS);}
  {Voice v;v.apply(st(100));long n=0;int prev=0,step=0;for(int m=1;m<9;m++){v.request(Mode(m%MODE_COUNT));v.apply(st(m%2?100:20,m%3*6));for(int i=0;i<8000;i++,n++){int y=v.process(int(.1*FS*sin(2*M_PI*200*n/32000)));step=std::max(step,abs(y-prev));prev=y;}CHECK(v.active()==m%MODE_COUNT);}printf("switch max step %.4f\n",double(step)/FS);CHECK(step<.03*FS);}
  { Button b;int c=0;uint32_t t=0;auto h=[&](bool d,int ms){while(ms--)c+=b.update(d,t++);};
    h(1,500);CHECK(c==0);h(0,100);CHECK(c==0);h(1,2000);CHECK(c==1);h(0,100);for(int i=0;i<10;i++){h(1,3);h(0,2);}CHECK(c==1);h(1,100);CHECK(c==2);for(int i=0;i<10;i++){h(0,3);h(1,2);}h(0,100);CHECK(c==2);}
  {Settings s=limited(st(999,-5,50,0,9999));CHECK(s.volume==100&&s.gain==0&&s.gate==-10&&s.pitch==50&&s.robot==200);}
  puts(fails?"FAILED":"all passed");return fails;}
