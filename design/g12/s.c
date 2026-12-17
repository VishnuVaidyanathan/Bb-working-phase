#include <stdio.h>
#include <stdlib.h>
#include <string.h>
// G12 = 1RB1RG_1RC0LB_1LD1LB_1RE0LC_1RZ0RF_0RG1RD_1RA1RF ; print tape at G0 when exactly 7 cells lie left of head
#define N (1<<28)
static unsigned char *t;
int main(int c,char**v){long long lim=atoll(v[1]);t=calloc(N,1);long p=N/8,lo=p,hi=p;int s=0;long long i;
 const char *T="1RB1RG1RC0LB1LD1LB1RE0LC1RZ0RF0RG1RD1RA1RF";long ev=0;
 for(i=0;i<lim;i++){int x=t[p];
  if(s==6&&x==0){ if(p-lo==7){ev++;printf("%ld %lld ",ev,i);for(long q=p;q<=hi;q++)putchar('0'+t[q]);putchar(10);fflush(stdout);} }
  const char*w=T+6*s+3*x; if(w[2]=='Z'){printf("HALT %lld\n",i);break;}
  t[p]=w[0]-'0'; if(t[p]){if(p<lo)lo=p;if(p>hi)hi=p;} p+=(w[1]=='R')?1:-1; s=w[2]-'A'; if(p<=0||p>=N-1){printf("EDGE %lld\n",i);break;}
 } return 0;}
