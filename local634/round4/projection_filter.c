/* Compile with cc -O3 projection_filter.c -o projection_filter */
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <limits.h>
#if defined(NDEBUG) || INT_MAX < 2147483647
#error Run with assertions enabled and at least 32-bit int.
#endif
#include <string.h>

#define P 450000
#define SCALE (1LL<<28)
#define MMAX 791
static int tables[2][2*P+1][10];
static int accepted[MMAX+1];
static int mod(int a,int b){int x=a%b; return x<0 ? x+b : x;}
static int maximum(int a,int b){return a>b?a:b;}
static int minimum(int a,int b){return a<b?a:b;}
static int floorfix(long long a){
    return (int)(a>=0 ? a/SCALE : -((-a+SCALE-1)/SCALE));
}
int main(void){
    int u,v,K,M;
    assert(scanf("%d%d%d%d",&u,&v,&K,&M)==4);
    assert(((u==10 && v==9)||(u==9 && v==10)) && M<=MMAX && M>=0);
    int src=0,lo=0,hi=0,peak=0,span=0;
    tables[src][P][0]=P+1;
    for(int k=K;k>=2;--k){
        int s,t;
        long long a,b,c;
        assert(scanf("%d%d%lld%lld%lld",&s,&t,&a,&b,&c)==5);
        assert(abs(s)==1 && abs(t)==1);
        assert(0<=a && a<1000000*SCALE);
        assert(llabs(b)<4000*SCALE && llabs(c)<4000*SCALE);
        int nextlo=P,nexthi=-P,count=0;
        /* For each p, only the greatest s*q in each q class is needed. */
        for(int p=lo;p<=hi;++p){
            int *orig=tables[src][p+P];
            int top=floorfix(a+p*(p>=0?c:b));
            int first=(s*19*mod(-s*p,v)+u*p)/v;
            int residue=mod(p,u), code=t*p+P+1;
            for(int r=0;r<u;++r) if(orig[r]){
                ++count;
                int q=s*(orig[r]-P-1);
                int start=s*(first-q);
                if(start>top)continue;
                assert(-P<=start && top<=P);
                nextlo=minimum(nextlo,s>0 ? start : -top);
                nexthi=maximum(nexthi,s>0 ? top : -start);
                /* Shift the monoid <u,v>, partitioned into u progressions. */
                for(int m=0;m<u*v && start+m<=top;m+=v)
                    for(int z=start+m;z<=top;z+=u){
                        int *item=&tables[1-src][s*z+P][residue];
                        if(*item<code)*item=code;
                    }
            }
        }
        peak=maximum(peak,count);
        span=maximum(span,maximum(abs(lo),abs(hi)));
        assert(nextlo<=nexthi);
        memset(tables[src]+P+lo,0,(hi-lo+1)*sizeof(tables[0][0]));
        lo=nextlo;hi=nexthi;src=1-src;
    }
    int terminal=0,total=0;
#ifdef TANGENT
    int best[MMAX+1]={0};
#endif
    for(int p=lo;p<=hi;++p)for(int r=0;r<u;++r){
        int z=tables[src][p+P][r];
        if(!z)continue;
        ++terminal;
        int q=z-P-1,d=u*p-v*q;
        assert(d>=0);
        if(d<=M) {
            accepted[d]=1;
#ifdef TANGENT
            if(!best[d]||best[d]>1+abs(p))best[d]=1+abs(p);
#endif
        }
    }

    for(int d=0;d<=M;++d){
        if(d>=19)accepted[d]|=accepted[d-19];
        if(d>=u*v)accepted[d]|=accepted[d-u*v];
        if(d>=v*v)accepted[d]|=accepted[d-v*v];
#ifdef TANGENT
        int coins[3]={19,u*v,v*v};
        for(int i=0;i<3;i++){
            int b=d-coins[i];
            if(b>=0&&best[b]&&(!best[d]||best[d]>best[b]))best[d]=best[b];
        }
        assert(accepted[d]==(best[d]!=0));
        if(accepted[d])printf("%d %d\n",d,best[d]-1);
    }
#else
        total+=accepted[d];
        if(accepted[d])printf("%d ",d);
    }
    printf("\nu %d v %d M %d K %d peak %d span %d terminal %d totals %d\n",
           u,v,M,K,peak,span,terminal,total);
#endif
}
