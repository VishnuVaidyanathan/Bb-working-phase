#include <stdio.h>
#include <stdlib.h>
#include <string.h>
// G12 from a hand tape: h LIMIT Lcells Rcells [mode]. Starts in state G with head on first cell of R.
// prints tape (R side) at every G0 event where exactly 7 cells lie left of head (mode 0) or at every G0 event (mode 1)
#define N (1<<27)
static unsigned char *t;
int main(int c,char**v){long long lim=atoll(v[1]);t=calloc(N,1);long p=N/4;int mode=c>4?atoi(v[4]):0;
 long ll=strlen(v[2]),rl=strlen(v[3]);for(long q=0;q<ll;q++)t[p-ll+q]=v[2][q]-'0';for(long q=0;q<rl;q++)t[p+q]=v[3][q]-'0';
 long lo=p-ll,hi=p+rl;int s=6;long long i;const char *T="1RB1RG1RC0LB1LD1LB1RE0LC1RZ0RF0RG1RD1RA1RF";long ev=0;
 for(i=0;i<lim;i++){int x=t[p];
  if(s==6&&x==0){ while(lo<p&&!t[lo])lo++; while(hi>p&&!t[hi])hi--; if(mode||p-lo==7){ev++;printf("%ld %lld ",ev,i);if(mode){for(long q=lo;q<p;q++)putchar('0'+t[q]);putchar(' ');}for(long q=p;q<=hi;q++)putchar('0'+t[q]);putchar(10);fflush(stdout);} }
  const char*w=T+6*s+3*x; if(w[2]=='Z'){while(lo>0&&t[lo-1])lo--;long ones=1;for(long q=0;q<N;q++)ones+=t[q];ones-=t[p];printf("HALT step %lld ones %ld\n",i+1,ones);break;}
  t[p]=w[0]-'0'; if(t[p]){if(p<lo)lo=p;if(p>hi)hi=p;} p+=(w[1]=='R')?1:-1; s=w[2]-'A'; if(p<=0||p>=N-1){printf("EDGE %lld\n",i);break;}
 } if(i>=lim)printf("LIMIT\n"); return 0;}
