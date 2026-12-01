// fold2 TABLE OFFSET MACROSTEPS FROM TO : run a table on a tape cut in blocks of 2 cells, each drag over equal blocks taken as one jump.
// Optional 6th argument: a starting tape left of the head (blocks like "11 01 11^2 01^8"), head in state A entering blank tape.
// When the jumps stop paying, the block cut is shifted by one cell (the head stays on the same cell).
// FROM = -N prints only the first N tapes where the head is in state A at the right end (start of a doubling).
// The summary ends with big = the most runs of 100+ equal blocks seen side by side.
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

static Run TL[M],TR[M];
// shift the block cut by one cell, keeping the head on the same cell
static int recut(int side){int tl=0,tr2=0;int carry=0;
  for(int i=0;i<nl;i++){int a=L[i].s>>1,b=L[i].s&1;push(TL,&tl,carry*2+a,1);push(TL,&tl,b*2+a,L[i].n-1);carry=b;}
  int x=carry;int a0=0;int have=0;carry=0;
  // R from the head outward
  for(int i=nr-1;i>=0;i--){int a=R[i].s>>1,b=R[i].s&1;long n=R[i].n;
    if(!have){a0=a;have=1;}else{push(TR,&tr2,carry*2+a,1);}
    push(TR,&tr2,b*2+a,n-1);carry=b;}
  if(have)push(TR,&tr2,carry*2+0,1);
  // rebuild: TL is far-left first (same order as L); TR is head-outward, R wants far end first
  { int i0=0; while(i0<tl&&TL[i0].s==0)i0++; nl=0; for(int i=i0;i<tl;i++)push(L,&nl,TL[i].s,TL[i].n); }
  nr=0;for(int i=tr2-1;i>=0;i--)push(R,&nr,TR[i].s,TR[i].n);
  // drop blank blocks at the far ends
  while(nr&&R[0].s==0){memmove(R,R+1,(nr-1)*sizeof(Run));nr--;}
  int blk=x*2+a0;
  if(side==0){push(L,&nl,blk,1);return 1;}else{push(R,&nr,blk,1);return 0;}}
static int nbig(void){int c=0;for(int i=0;i<nl;i++)if(L[i].n>=100)c++;for(int i=0;i<nr;i++)if(R[i].n>=100)c++;return c;}
#define BIG {int b_=nbig();if(b_>big)big=b_;}
int main(int ac,char**av){t=av[1];int side=atoi(av[2]);long lim=atol(av[3]),from=atol(av[4]),to=atol(av[5]);
  int st=0;long ms=0,ev=0,cuts=0,shown=0;int big=0;double lastst=0;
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
    if(ms%50000==0){BIG;if(steps-lastst<20.0*50000){side=recut(side);cuts++;}lastst=steps;}
    if(x->ev){ev++;if(from<0){if(st==0&&side==0&&nr==0&&shown<-from){shown++;printf("%ld: ",ev);show(st,side);}}else if(ev>=from&&ev<=to){printf("%ld: ",ev);show(st,side);}}
    if(nl>M-4||nr>M-4){res="WIDE";break;}}
  BIG;
  printf("%s macro steps %ld events %ld log10 steps %.1f runs %d recuts %ld big %d\n",res,ms,ev,log10(steps+1),nl+nr,cuts,big);}
