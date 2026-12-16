// Monte Carlo check of expected widths of nearly optimal thresholds.
// U uniform, Pr(Y=1|U)=U. Scores sorted by normalized exponential spacings.
// Cost comparisons, including irrational ones, use only integers.
// Compile with -std=c++17 -O3, assertions on.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>

using i64=std::int64_t;

struct Moments {
    double sum=0, squares=0;
    void add(double v) { sum+=v; squares+=v*v; }
    double mean(int m) const { return sum/m; }
    double se(int m) const {
        return std::sqrt(std::max(0., (squares-sum*sum/m)/(m*(m-1.))));
    }
};

constexpr std::array<int,5> ticks={0,1,2,4,8};

struct Results {
    Moments train_gain, risk_excess;
    std::array<Moments, ticks.size()> width, volume;
};

// b=1, 3/2, sqrt(2). Does b*pos-neg <= j/4?
template<int code> static inline bool within(int pos, int neg, int j) {
    const i64 v=4LL*neg+j;
    if constexpr (code==0) return 4LL*pos <= v;
    if constexpr (code==1) return 6LL*pos <= v;
    if (pos >= 0) return v >= 0 && 32LL*pos*pos <= v*v;
    return v >= 0 || 32LL*pos*pos >= v*v;
}

static inline double weight(int code) {
    return code==0 ? 1. : (code==1 ? 1.5 : std::sqrt(2.));
}

template<int code>
static void observe(const std::vector<int>& p, const std::vector<double>& u,
                    Results& out, double scale, bool verify) {
    const int n=int(p.size())-1;
    const double b=weight(code), optimum=1/(1+b);
    const int reference=int(std::lower_bound(u.begin(),u.end(),optimum)-u.begin())-1;
    int best=0;
    for (int i=1; i<=n; ++i) {
        int diff=p[i]-p[best];
        if (within<code>(diff,i-best-diff,0)) best=i;
    }
    int lo=0,hi=n;
    auto hit=[&](int i,int j) {
        const int diff=p[i]-p[best];
        return within<code>(diff,i-best-diff,j);
    };
    for (int r=int(ticks.size())-1; r>=0; --r) {
        int d=ticks[r];
        while (!hit(lo,d)) ++lo;
        while (!hit(hi,d)) --hi;
        assert(lo <= best && hi >= best);
        if (verify) {
            auto cost=[&](int i){return b*p[i]-(i-p[i]);};
            for (int i=0;i<=n;++i) {
                assert(cost(i)+1e-8 >= cost(best));
                assert(hit(i,d)==(cost(i) <= cost(best)+d/4.+1e-8));
                assert((lo<=i && i<=hi) || !hit(i,d));
            }
        }
        out.width[r].add((hi-lo)/scale);
        out.volume[r].add((u[hi+1]-u[lo])*scale*scale);
    }
    if constexpr (code==2) assert(lo==hi);
    const double a=u[lo]-optimum, c=u[hi+1]-optimum;
    out.risk_excess.add((1+b)*(a*a+c*c)*scale*scale/4);
    const int diff=p[reference]-p[best];
    out.train_gain.add((b*diff-(reference-best-diff))/scale);
}

static double uniform(std::mt19937_64& rng) {
    return static_cast<double>(((rng()>>12)<<1)|1)*0x1p-53;
}

static void run(int n,int m,std::mt19937_64& rng,bool verify) {
    assert(n>=1 && n<=1000000 && m>=2);
    std::vector<int> p(n+1);
    std::vector<double> u(n+2);
    const double scale=std::cbrt(n);
    std::array<Results,3> results;
    for (int pass=0;pass<m;++pass) {
        double v=0;
        for (int i=1;i<=n+1;++i) u[i]=v-=std::log(uniform(rng));
        for (int i=1;i<=n;++i) {
            u[i]/=v;
            p[i]=p[i-1]+(uniform(rng)<u[i]);
        }
        u[n+1]=1;
        observe<0>(p,u,results[0],scale,verify);
        observe<1>(p,u,results[1],scale,verify);
        observe<2>(p,u,results[2],scale,verify);
    }
    if (verify) return;
    for (int j=0;j<3;++j) {
        double b=weight(j);
        double gain=0.99619301992836*std::cbrt(b*b/(1+b));
        auto& d=results[j];
        for (int i=0;i<int(ticks.size());++i) {
            double span=j==0 ? 2*(ticks[i]/4)+1 :
                (j==1 ? (2*(ticks[i]/2)+1)/2. : ticks[i]/2.);
            double limit=4*gain*span/(3*b);
            std::cout << n << ',' << m << ',' << b << ',' << ticks[i]/4.
                      << ',' << limit << ',' << d.width[i].mean(m) << ',' << d.width[i].se(m)
                      << ',' << d.volume[i].mean(m) << ',' << d.volume[i].se(m)
                      << ',' << gain << ',' << d.train_gain.mean(m) << ',' << d.train_gain.se(m)
                      << ',' << gain/3 << ',' << d.risk_excess.mean(m)
                      << ',' << d.risk_excess.se(m) << '\n';
        }
    }
    std::cout.flush();
}

int main() {
#ifdef NDEBUG
    return 1;
#endif
    std::mt19937_64 checks(103), rng(2026121701ULL);
    for (int n : {1,3,8,25,101}) run(n,200,checks,true);
    std::cout << "n,repetitions,cost,tolerance,limit,width,se_width,volume,se_volume,"
                 "limit_gain,gain,se_gain,limit_excess,excess,se_excess\n";
    std::cout << std::setprecision(11);
    for (int n:{512,4096,32768}) run(n,32768,rng,false);
}
