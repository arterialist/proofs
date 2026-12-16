// Verify the band at every integer with integer intervals, independent of
// the list construction. Compile with C++17, assertions enabled, -ftrapv.
// Reads pairs (prime, tag) from stdin. Argument N is the last integer.
// Optional second argument emits samples for plotting to that file only.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Assertions are part of this verifier
#endif
using namespace std;
using wide=__int128_t;
using uwide=__uint128_t;
using small=uint64_t;
constexpr small S=small(1)<<52;
constexpr small L2=3196577161300663914ULL; // floor(2^62 log 2)
int lg(int n) { assert(n>0); return 31-__builtin_clz((unsigned)n); }

small below_log(int n) {
    const int k=lg(n), a=1<<k;
    small v=small((uwide(n-a)<<62)/(n+int64_t(a)));
    const small square=small((uwide(v)*v)>>62);
    small sum=0;
    for (int j=1;j<=41;j+=2) {
        sum+=v/j;
        v=small((uwide(v)*square)>>62);
    }
    return small((uwide(k)*L2+uwide(2)*sum)>>10);
}
small below_root(int n) {
    const uwide goal=uwide(n)<<96;
    small x=small(1)<<min(63,49+lg(n)/2);
    while (true) {
        const small y=small((x+goal/x)>>1);
        if (y>=x) break;
        x=y;
    }
    assert(uwide(x)*x<=goal && goal<uwide(x+1)*(x+1));
    return x;
}

struct Power { int n, r, j; };
struct Enclosure {
    wide center=0;
    small radius=0;
    void add(int tag, small ell) {
        center+=wide(tag-1)*(ell+1);
        radius+=small(abs(tag-1));
    }
    small magnitude() const {
        const wide value=(center<0?-center:center)+radius;
        assert(value>=0 && value<(wide(1)<<64));
        return small(value);
    }
};

int main(int argc, char **argv) {
    if (argc!=2 && argc!=3) return 2;
    long long requested=atoll(argv[1]);
    if (requested<1024 || requested>(1LL<<30)) return 2;
    const int n=int(requested);
    FILE* chart=argc==3 ? fopen(argv[2],"wx") : nullptr;
    if (argc==3) {assert(chart); fprintf(chart,"x,original,weighted,difference\n");}
    int last=0;
    vector<pair<int,int>> selected;
    while (true) {
        long long p, m;
        const int status=scanf("%lld%lld",&p,&m);
        if (status==EOF) break;
        assert(status==2 && p>last && p<=n && m>=1 && m<=65536);
        last=int(p);
        selected.emplace_back(int(p),int(m));
    }
    assert(feof(stdin));
    // An odd-only sieve. Powers above the first are generated separately.
    vector<bool> sieve(n/2+1,true);
    vector<Power> powers;
    int limit=1;
    while (limit+1<=n/(limit+1)) ++limit;
    vector<int> tag(limit+1,-1);
    for (int r=2;r<=limit;++r) {
        if (r>2 && (!(r&1) || !sieve[r/2])) continue;
        if (r>2) for (int64_t q=int64_t(r)*r;q<=n;q+=2*r) sieve[q/2]=false;
        int j=2;
        for (int64_t q=int64_t(r)*r;q<=n;q*=r) powers.push_back({int(q),r,j++});
    }
    sort(powers.begin(),powers.end(),[](auto a,auto b){return a.n<b.n;});
    vector<int> sample;
    if (chart) for (int j=0;j<=16384;j++) {
        int t=int(llround(exp(log(1024.)+(log(double(n))-log(1024.))*(double(j)/16384))));
        if (sample.empty() || t>sample.back()) sample.push_back(t);
    }

    Enclosure err;
    size_t next=0, entry=0, plotted=0;
    int ordinary=0, worst=0, event_count=0;
    small cap=1, mass=0, largest=0;
    wide psi=0;
    for (int x=2;x<=n;++x) {
        const bool isprime=x==2 || ((x&1) && sieve[x/2]);
        const bool repeated=next<powers.size() && powers[next].n==x;
        if (isprime || repeated) {
            assert(!(isprime && repeated));
            int p=x, j=1, mult=0;
            if (repeated) {
                p=powers[next].r; j=powers[next++].j;
                mult=tag[p];
                assert(mult>=0);
            } else {
                ++ordinary;
                if (entry<selected.size() && selected[entry].first==p) mult=selected[entry++].second;
                if (p<=limit) tag[p]=mult;
            }
            const small ell=below_log(p);
            const small root=below_root(x);
            err.add(mult,ell);
            ++event_count;
            psi+=ell+1;
            if (x<8) assert(err.magnitude()==0);
            else {
                const uwide scaled=uwide(err.magnitude())*(j*(ell+2));
                const uwide threshold=uwide(root)<<56;
                if (scaled>threshold) {
                    fprintf(stderr,"band failure at %d\n",x);
                    return 1;
                }
                // Certified upper comparison to the next millionth of the band.
                const small gran=1000000;
                const uwide unit=threshold/gran;
                const small ratio=small((scaled+unit-1)/unit);
                if (ratio>largest) { largest=ratio; worst=x; }
            }
            if (isprime && p>=23) {
                const small candidate=1+small((uwide(root+1)<<57)/(uwide(ell)*ell));
                cap=max(cap,candidate);
                assert(ell>=3*S && uwide(cap)*(ell+2)<(uwide(1)<<64));
                mass+=(small(1)<<32)/cap;
            }
        }
        if (chart && plotted<sample.size() && sample[plotted]==x) {
            double f=double(psi-wide(S)*x)/double(S)/sqrt(double(x));
            double d=double(err.center)/double(S)/sqrt(double(x));
            fprintf(chart,"%d,%.10f,%.10f,%.10f\n",x,f,f+d,d);
            ++plotted;
        }
    }
    if (chart) { assert(plotted==sample.size()); fclose(chart); }
    assert(entry==selected.size() && next==powers.size());
    const long long mandatory=static_cast<long long>((mass+((small(1)<<32)-1))>>32)-24;
    printf("N %d  primes %d  power events %d  selected %zu  lower %lld\n",
           n,ordinary,event_count,selected.size(),mandatory);
    printf("band checked, max ratio <= %llu / 1000000, first event in top reported bin %d\n",
           (unsigned long long)min(largest,small(1000000)),worst);
    printf("summed harmonic lower numerator %llu / 4294967296, subtract %d\n",
           (unsigned long long)mass,24);
}
