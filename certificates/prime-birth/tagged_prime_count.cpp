// Construct a finite weighted list. Run independently of tagged_prime_verify.cpp.
// Compile with C++17 and run with one argument N. Standard output is the list.
// Rows are (prime, number of copies), strictly increasing, without zero rows.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

using namespace std;
struct Repeat { int n, p; };
double bound_at(int n) { return sqrt(double(n))/log(double(n)); }

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    long long requested = atoll(argv[1]);
    if (requested < 1024 || requested > (1LL<<30)) return 2;
    int n = int(requested);
    vector<unsigned char> composite(n+1);
    vector<int> primes;
    vector<Repeat> repeats;
    for (int p = 2; p <= n; ++p) if (!composite[p]) {
        primes.push_back(p);
        if (p > n/p) continue;
        for (int64_t m=int64_t(p)*p; m<=n; m+=p) composite[m]=1;
        for (int64_t m=int64_t(p)*p; m<=n; m*=p) repeats.push_back({int(m),p});
    }
    sort(repeats.begin(), repeats.end(), [](auto a, auto b){return a.n<b.n;});
    vector<int> small(1+int(sqrt(double(n))), -1);
    size_t next=0, stop=0;
    double d=0, upcoming=0;
    int count=0, max_tag=0;
    long long sum_tags=0;
    for (size_t i=0; i<primes.size(); ++i) {
        const int p=primes[i];
        while (next<repeats.size() && repeats[next].n<p) {
            int r=repeats[next++].p;
            assert(small[r]>=0);
            d+=(small[r]-1)*log(double(r));
        }
        const double lp=log(double(p)), H=bound_at(p);
        if (stop>i) upcoming-=lp;
        else { stop=i+1; upcoming=0; }
        while (stop<primes.size() && upcoming<4*H)
            upcoming+=log(double(primes[stop++]));
        const int right=(stop==primes.size() ? n : primes[stop-1]);
        double reserve_plus=0, reserve_minus=0;
        if (p>1024) {
            for (size_t j=next; j<repeats.size() && repeats[j].n<=right; ++j) {
                const int r=repeats[j].p;
                assert(r<p && small[r]>=0);
                const double jump=(small[r]-1)*log(double(r));
                reserve_plus+=max(0., jump);
                reserve_minus+=max(0., -jump);
            }
        }
        double trial=d-lp;
        int m=0;
        if (p<=1024) m=1;
        else if (trial < -H+reserve_minus)
            m=int(floor((H-reserve_plus-trial)/lp));
        if (m<0 || (trial < -H+reserve_minus && !m)) {
            fprintf(stderr,"No admissible reset at %d\n",p);
            return 1;
        }
        if (p<int(small.size())) small[p]=m;
        if (m) {
            printf("%d %d\n",p,m);
            ++count; sum_tags+=m; max_tag=max(max_tag,m);
        }
        d+=(m-1)*lp;
    }
    fprintf(stderr,"n %d ordinary %zu retained %d copies %lld largest %d\n",
            n,primes.size(),count,sum_tags,max_tag);
}
