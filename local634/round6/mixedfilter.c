/* Weighted projection cutoff. Run via positions.py. */
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <string.h>
#include <limits.h>
#if defined(NDEBUG) || INT_MAX < 2147483647
#error Run with assertions enabled and at least 32-bit int.
#endif

#define M 2090
#define P 200000
#define S (1LL << 28)
#define K 440
#define HIGH 20

/* For given p and q mod 19, store max(sign(t_k)*q)+P+1. */
static int table[2][2*P+1][19], turns[19], allowed[M+1];
static int mod(int a,int v){int x=a%v; return x<0?x+v:x;}
static int flr(long long x){return x>=0?x/S:-((-x+S-1)/S);}

int main(void){
    /* 19,81,90 generate the smaller monoid after dividing by 10. */
    for(int r=0;r<19;r++)turns[r]=M;
    for(int a=0;a<19;a++)for(int b=0;b<19;b++){
        int m=81*a+90*b;
        if(turns[m%19]>m)turns[m%19]=m;
    }
    for(int r=0;r<19;r++)assert(turns[r]<M);
    /* Unrestricted coefficient at index 1. */
    const int g[5]={171,190,810,900,1000};
    allowed[0]=1;
    for(int i=1;i<=M;i++)for(int j=0;j<5;j++)if(i>=g[j])
        allowed[i]|=allowed[i-g[j]];

    int lo=1, hi=0, b=0, bound=0;
    for(int k=K;k>=2;k--){
        int s,t;
        long long u,v,w;
        assert(scanf("%d%d%lld%lld%lld",&s,&t,&u,&v,&w)==5);
        assert(abs(s)==1 && abs(t)==1);
        assert(0<=u && u<1000000*S);
        assert(llabs(v)<4000*S && llabs(w)<4000*S);
        int l=P,h=-P;
        /* One extra pass with p=q=0 if this can be the highest index. */
        for(int pass=lo;pass<=hi+(k>HIGH);pass++){
            int create=pass>hi;
            int p=create?0:pass;
            int mx=flr(u+p*(p>=0?w:v));
            int c=s*(s*171*mod(s*p,10)+9*p)/10;
            int residue=mod(p,19), code=t*p+P+1;
            for(int i=0;i<(create?1:19);i++)if(create||table[b][p+P][i]){
                int start=create?0:c-(table[b][p+P][i]-P-1);
                for(int r=0;r<19;r++){
                    /* Exclude zero in the extra pass. */
                    int m=turns[r]+(create && !r?19:0);
                    for(int y=start+m;y<=mx;y+=19){
                        int z=s*y;
                        assert(abs(z)<=P);
                        if(l>z)l=z;
                        if(h<z)h=z;
                        int *item=&table[!b][z+P][residue];
                        if(*item<code)*item=code;
                    }
                }
            }
        }
        assert(l<=h);
        if(lo<=hi)memset(table[b]+P+lo,0,(hi-lo+1)*sizeof(*table[b]));
        lo=l;hi=h;b=!b;
        if(bound<abs(l))bound=abs(l);
        if(bound<abs(h))bound=abs(h);
    }
    int possible=0,end=0;
    for(int p=lo;p<=hi;p++)for(int i=0;i<19;i++)if(table[b][p+P][i]){
        int q=table[b][p+P][i]-P-1, d=9*p-10*q;
        assert(d>=0);
        ++end;
        if(d<=M && allowed[M-d])++possible;
    }
    printf("cutoff %d to %d, max |p| %d, terminal %d, feasible %d\n",
           HIGH+1,K,bound,end,possible);
    assert(possible==0);
}
