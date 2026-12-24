// Exterior budgets at 19^3. Compile with C++17 and a signed 128-bit integer type.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>

using namespace std;
using Int = __int128;
constexpr int b = 19, e = 9, f = 10, infinity = 10000;
int residue(int j) { return (j+60)%3; }
int side(int i) { return i==2 ? -1 : i; }

struct Search {
    int D, J[40]{}, cost[3][b*b+1];
    Int unit = 1, sin_table[41]{};
    Int projection(int k) {
        assert(-20<=k && k<=20);
        return sin_table[k+20];
    }
    int tested = 0, least = infinity, at_least = 0, below = 0;

    explicit Search(int d) : D(d) {
        for (int n=0; n<20; n++) unit *= D;
        // unit * (-1)^k sin(k delta)/sin(delta)
        sin_table[21] = -unit;
        for (int k=2; k<=20; k++) {
            assert(projection(k-1)%D==0);
            sin_table[20+k] = -(b-D)*(projection(k-1)/D)-projection(k-2);
        }
        for (int k=1; k<=20; k++) sin_table[20-k] = -projection(k);
        for (int i=0; i<3; i++) {
            fill(cost[i],cost[i]+b*b+1,infinity);
            int length = b*b*(i ? D : b-D);
            for (int A=0; e*D*A<=length; A++) {
                for (int C=D; e*D*A+f*D*C<=length; C++) {
                    int rest = length-e*D*A-f*D*C;
                    if (rest%b) continue;
                    assert((C-A)%b==0);
                    int r=(C-A)/b;
                    int extra = D*A + (D*f-b+2)*(r-1);
                    for (int k=rest/b; k<=b*b; k++)
                        cost[i][k] = min(cost[i][k],extra);
                }
            }
        }
    }

    void profile(int lo, int hi) {
        int a[3]{}, c[3]{}, sum=0;
        Int away_a[3]{}, away_c[3]{};
        for (int j=lo; j<=hi; j++) {
            int u=e*J[20+j]+b*(j>=-1)-sum;
            int v=b*J[20+j]-u;
            sum+=J[20+j];
            if (min(u,v)<0) return;
            if (D==e) swap(u,v);  // u and v are now the A and B step counts
            int ia=residue(j+2), ib=residue(j);
            if (j+2==side(ia)) a[ia]=u;
            if (j+1==side((ib+1)%3)) c[ib]=v;
            auto loss = [&](int i, int axis, int exponent, int count) {
                Int signed_height=projection(exponent-axis)*(i==ia ? 1 : -1);
                return max(Int(0),-signed_height)*count;
            };
            for (int i : {ia,ib}) {
                int exponent=i==ia ? j+2 : j+1;
                int count=i==ia ? u : v;
                away_a[i]+=loss(i,side((i+1)%3),exponent,count);
                away_c[i]+=loss(i,side(i),exponent,count);
            }
        }
        assert(sum==b);
        tested++;
        int best=infinity;
        for (int mask=0; mask<8; mask++) {
            int capacity[3]{};
            for (int i=0; i<3; i++) {
                Int sine = i==1 ? (unit/D)*(b-D) : unit;
                if ((mask>>i)&1) {
                    capacity[i]+=min(a[i],int(away_a[i]/sine));
                    capacity[(i+1)%3]+=c[i];
                } else {
                    capacity[i]+=a[i];
                    capacity[(i+1)%3]+=min(c[i],int(away_c[i]/sine));
                }
            }
            int value=0;
            for (int i=0; i<3; i++) {
                assert(capacity[i]<=b*b);
                value+=cost[i][capacity[i]];
            }
            best=min(best,value);
        }
        if (best<least) { least=best; at_least=0; }
        if (best==least) at_least++;
        if (best<8*D) {
            below++;
            cout << "  cost=" << best << " lo=" << lo << " J=";
            for (int j=lo; j<=hi; j++) cout << " " << J[20+j];
            cout << "\n";
        }
    }

    void extend(int lo, int j, int remaining) {
        if (!remaining) {
            if (j>=-1) profile(lo,j-1);
            return;
        }
        for (int n=1; n<=remaining; n++) {
            J[20+j]=n;
            extend(lo,j+1,remaining-n);
        }
    }

    void run() {
        for (int lo=-20; lo<=-1; lo++) extend(lo,lo,b);
        cout << "D=" << D << " profiles=" << tested << " minimum=" << least
             << " attaining=" << at_least << " below 8D=" << below << "\n";
    }
};

int main() {
    for (int d : {10,9}) Search(d).run();
}
