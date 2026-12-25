// 1,000,000 simulated computers each press one random key of 88 per step (10 presses a second). Stop when one plays G4 G4 G4 Eb4 in a row.
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
static uint64_t s[4]; static inline uint64_t rl(uint64_t x,int k){return x<<k|x>>(64-k);}
static inline uint64_t nx(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline uint32_t k88(){return (uint32_t)(((nx()>>32)*88)>>32);}
#define N 1000000
static uint8_t h[N];
int main(int c,char**v){uint64_t z=strtoull(v[1],0,10);for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t q=z;q=(q^q>>30)*0xbf58476d1ce4e5b9ULL;q=(q^q>>27)*0x94d049bb133111ebULL;s[i]=q^q>>31;}
 int G=67-21,E=63-21;int runs=atoi(v[2]);double tot=0;
 for(int r=0;r<runs;r++){for(int i=0;i<N;i++)h[i]=0;long st=0;int w=-1;while(w<0){st++;for(int i=0;i<N;i++){uint32_t k=k88();if(h[i]==3&&k==E){w=i;break;}h[i]=k==G?(h[i]<3?h[i]+1:3):0;}}
  tot+=st;if(r==0)printf("FIRST RUN seed %s: step %ld = %.1f s, presses %ld, computer #%d\n",v[1],st,st/10.,(st-1)*(long)N+w+1,w+1);}
 printf("average over %d runs: %.1f steps\n",runs,tot/runs);}
