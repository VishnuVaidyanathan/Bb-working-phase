// fold2 TABLE OFFSET MACROSTEPS FROM TO : run a table on a tape cut in blocks of 2 cells, each drag over equal blocks taken as one jump.
// Optional 6th argument: a starting tape left of the head (blocks like "11 01 11^2 01^8"), head in state A entering blank tape.
// Prints the folded tape at each firing of F0 (digit a), for event numbers FROM..TO, and a summary.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{int s;long n;}Run;
#define M 2000000
static Run L[M],R[M];int nl,nr;
static void push(Run*S,int*n,int s,long c){if(c==0)return;if(*n&&S[*n-1].s==s)S[*n-1].n+=c;else{S[*n].s=s;S[*n].n=c;(*n)++;}}
typedef struct{int done,sym,dir,st,steps,ev,halt;}Tr;
static Tr T[7][2][4];const char*t;
static Tr*tr(int st,int side,int s){Tr*x=&T[st][side][s];if(x->done)return x;
  int c[2]={s>>1,s&1};int p=side;int k=0,ev=0;x->halt=0;
  while(p>=0&&p<2){const char*e=t+st*7+c[p]*3;if(e[2]=='Z'||e[2]=='-'){x->halt=1;break;}
    if(st==5&&c[p]==0)ev=1;c[p]=e[0]-'0';p+=e[1]=='R'?1:-1;st=e[2]-'A';if(++k>10000){x->halt=2;break;}}
  x->done=1;x->sym=c[0]*2+c[1];x->dir=p>=2;x->st=st;x->steps=k;x->ev=ev;return x;}
static void show(int st,int side){const char*nm[4]={"00","01","10","11"};
  for(int i=0;i<nl;i++){if(L[i].n==1)printf("%s ",nm[L[i].s]);else printf("%s^%ld ",nm[L[i].s],L[i].n);}
  printf(side?"<%c ":"%c> ",65+st);
  for(int i=nr-1;i>=0;i--){if(R[i].n==1)printf("%s ",nm[R[i].s]);else printf("%s^%ld ",nm[R[i].s],R[i].n);}puts("");}
int main(int ac,char**av){t=av[1];int side=atoi(av[2]);long lim=atol(av[3]),from=atol(av[4]),to=atol(av[5]);
  int st=0;long ms=0,ev=0;
  if(ac>6){char*q=strtok(av[6]," ");while(q){int sy=(q[0]-'0')*2+(q[1]-'0');long c=q[2]=='^'?atol(q+3):1;push(L,&nl,sy,c);q=strtok(NULL," ");}side=0;}double steps=0;const char*res="END";
  while(ms<lim){Run*S=side?L:R;int*n=side?&nl:&nr;int s=0;long c=1;int blank=0;
    if(*n){s=S[*n-1].s;c=S[*n-1].n;}else blank=1;
    Tr*x=tr(st,side,s);if(x->halt){res=x->halt==1?"HALT":"STUCK";break;}
    int same=(x->st==st)&&(x->dir==!side);
    if(same&&!blank){(*n)--;if(side)push(R,&nr,x->sym,c);else push(L,&nl,x->sym,c);steps+=(double)c*x->steps;}
    else{ if(same&&blank&&s==0){res="AWAY";break;}
      if(!blank){if(--S[*n-1].n==0)(*n)--;}
      if(x->dir)push(L,&nl,x->sym,1);else push(R,&nr,x->sym,1);steps+=x->steps;side=!x->dir;st=x->st;}
    ms++;
    if(x->ev){ev++;if(ev>=from&&ev<=to){printf("%ld: ",ev);show(st,side);}}
    if(nl>M-4||nr>M-4){res="WIDE";break;}}
  printf("%s macro steps %ld events %ld log10 steps %.1f runs %d\n",res,ms,ev,log10(steps+1),nl+nr);}
