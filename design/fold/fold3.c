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
// fold3 LIMIT MARGIN < tables : batch form of fold2.  Skips mirror images (first wire moving left).
// Prints a table when it is still running after LIMIT macro steps and log10(steps) >= log10(LIMIT)+MARGIN, i.e. the drags really jump.
int main(int ac,char**av){long lim=atol(av[1]);double margin=atof(av[2]);char tb[128];long seen=0,kept=0,cnt[5]={0};
  while(scanf("%127s",tb)==1){ if(tb[1]=='L')continue; seen++; t=tb; memset(T,0,sizeof T); nl=nr=0;
    int side=1,st=0;long ms=0,cuts=0;double steps=0,lastst=0;int r=0; // 0 END 1 HALT 2 STUCK 3 AWAY 4 WIDE
    while(ms<lim){Run*S=side?L:R;int*n=side?&nl:&nr;int s=0;long c=1;int blank=0;
      if(*n){s=S[*n-1].s;c=S[*n-1].n;}else blank=1;
      Tr*x=tr(st,side,s);if(x->halt){r=x->halt==1?1:2;break;}
      int same=(x->st==st)&&(x->dir==!side);
      if(same&&!blank){(*n)--;if(side)push(R,&nr,x->sym,c);else push(L,&nl,x->sym,c);steps+=(double)c*x->steps;}
      else{ if(same&&blank&&s==0){r=3;break;}
        if(!blank){if(--S[*n-1].n==0)(*n)--;}
        if(x->dir)push(L,&nl,x->sym,1);else push(R,&nr,x->sym,1);steps+=x->steps;side=!x->dir;st=x->st;}
      ms++;
      if(ms%20000==0){if(steps-lastst<20.0*20000){side=recut(side);cuts++;}lastst=steps;}
      if(nl>M-4||nr>M-4){r=4;break;}}
    cnt[r]++;
    if(r==0&&log10(steps+1)>=log10((double)lim)+margin){kept++;printf("%s %.1f %d\n",tb,log10(steps+1),nl+nr);}}
  fprintf(stderr,"seen %ld kept %ld | END %ld HALT %ld STUCK %ld AWAY %ld WIDE %ld\n",seen,kept,cnt[0],cnt[1],cnt[2],cnt[3],cnt[4]);}
