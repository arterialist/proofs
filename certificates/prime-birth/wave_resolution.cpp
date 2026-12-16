// Upper concave hulls of the three counting models and of Gaussian controls.
// See wave-resolution-test-plan.md. Compile with assertions, without fast math.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <random>
#include <string>
#include <vector>

namespace {
using std::vector;
using std::string;
using i64 = std::int64_t;
using i128 = __int128_t;
#ifdef FRESH_RANGE
constexpr int low = 1<<29, high = 1<<30;
constexpr int curvature_bits = 34;
constexpr std::uint64_t mask_seed = 2026121703ULL;
constexpr std::array<int,1> scales{16};
#else
constexpr int low = 1<<26, high = 1<<27;
constexpr int curvature_bits = 42;
constexpr std::uint64_t mask_seed = 2026121701ULL;
constexpr std::array<int,3> scales{12,14,16};
#endif
constexpr int bins = 17, blocks = 32;
constexpr double log2_const = 0.693147180559945309417232121458;

struct Totals {
    std::array<int, bins> gaps{};
    std::array<double, bins> boxes{};
    int contacts = 0;
    double length = 0;
    void add(double distance) {
        assert(distance > 0);
        ++contacts;
        length += distance;
        for (int j = 0; j < bins; ++j) {
            const double u = distance * (1<<j);
            gaps[j] += (u>1);
            boxes[j] += std::min(1.,u);
        }
    }
    void report(const string& name, int exponent, int block, double window) const {
        for (int j = 0; j < bins; ++j)
            std::cout << name << ',' << exponent << ',' << block << ',' << j
                      << ',' << window << ',' << length << ',' << contacts << ','
                      << gaps[j] << ',' << boxes[j] << '\n';
    }
};

template<class Vertex, class Remove>
void push(vector<Vertex>& hull, Vertex v, Remove remove) {
    while (hull.size() >= 2 && remove(hull[hull.size()-2], hull.back(), v))
        hull.pop_back();
    hull.push_back(v);
}

struct IntegerPoint {
    int x;
    i64 integral;
};

struct IntegerHull {
    static constexpr int bits = curvature_bits;
    i64 numerator;
    vector<IntegerPoint> hull;
    explicit IntegerHull(double curvature) {
        numerator = std::llround(curvature * (1LL<<bits));
        assert(numerator > 0 && numerator < (1LL<<bits));
    }
    void add(IntegerPoint v) {
        // Compare secants of curvature*x^2/2 - integral using exact integer
        // arithmetic for the rounded curvature. Keep a contact even in a tie.
        push(hull, v, [this](IntegerPoint a, IntegerPoint b, IntegerPoint c) {
            const i64 l=b.x-a.x, r=c.x-b.x;
            const i128 diff = i128(c.integral-b.integral)*l-i128(b.integral-a.integral)*r;
            assert(diff>=0);
            return diff*(i128(1)<<(bits+1)) < i128(numerator)*l*r*(l+r);
        });
    }
};

template<class V, class Location, class Width>
std::array<Totals,blocks> summarize(const vector<V>& v, double length, double guard,
                                     Location x, Width distance) {
    std::array<Totals,blocks> sums{};
    // A contact strictly inside each guard protects all contacts between
    // them from changes if the portion beyond the guards is discarded.
    bool left=false, right=false;
    for (size_t i=0; i<v.size(); ++i) {
        const double u=x(v[i]);
        if (-guard<u && u<0) left=true;
        if (length<u && u<length+guard) right=true;
        if (0<=u && u<length) {
            assert(i+1<v.size());
            const int block=int(u/length*blocks);
            assert(block>=0 && block<blocks);
            sums[block].add(distance(v[i], v[i+1]));
        }
    }
    assert(left && right);
    return sums;
}

void integers(int k) {
    // A_k uses the Euler product through p < 10^7, see the driver.
    const double mu = k==3 ? 0.8319073725807075 : 0.6079271018540267;
    const double va = k==2 ? 0.23844336586870632 :
                      k==3 ? 0.2179378006571266 : mu*(1-mu);
    const string name = k==2 ? "squarefree" : k==3 ? "cubefree" : "independent";
    const double nu = k==0 ? 0.5 : 0.5/k;
    constexpr int start=low/2, stop=high+low/2;
    vector<unsigned char> accept(stop-start+1, 1);
    if (k==0) {
        std::mt19937_64 engine(mask_seed);
        const auto cut=std::uint64_t(std::ldexp(mu,53));
        for (auto& z: accept) z=((engine()>>11)<cut);
    } else {
        for (i64 p=2; p*p<=stop; ++p) {
            const i64 power=k==2 ? p*p : p*p*p;
            if (power>stop) break;
            for (i64 n=(start+power-1)/power*power; n<=stop; n+=power)
                accept[n-start]=0;
        }
    }
    for (int j: scales) {
        const double L=1<<j;
        IntegerHull h(mu-std::sqrt(va)*std::pow(L,nu-1));
        i64 count=0, sum=0;
        for (int n=start; n<=stop; ++n) {
            if (!accept[n-start]) continue;
            h.add({n,n*count-sum});
            ++count;
            sum+=n;
        }
        const double length=(high-low)/L;
        auto totals=summarize(h.hull,length,low/(4*L),
             [L](IntegerPoint v) {return (v.x-low)/L;},
             [L](IntegerPoint u, IntegerPoint v) {return (v.x-u.x)/L;});
        for (int i=0; i<blocks; ++i) totals[i].report(name,j,i,length/blocks);
        std::cerr << name << " log2(L) " << j << " numerator " << h.numerator
                  << " accepted " << count << " hull size " << h.hull.size() << '\n';
    }
}

struct Accumulator {
    // A compensated sum. Keep the correction when taking nearby differences.
    double hi=0, lo=0;
    void add(double val) {
        double s=hi+val;
        lo += std::abs(hi)>=std::abs(val) ? (hi-s)+val : (val-s)+hi;
        hi=s;
        const double y=hi+lo;
        lo=(hi-y)+lo;
        hi=y;
    }
    double since(const Accumulator& a) const { return (hi-a.hi)+(lo-a.lo); }
};

struct Point {
    int n;
    Accumulator height;
};

double loggap(int a,int b) {return std::log1p(double(b-a)/a);}

struct PrimeHull {
    double beta;
    Accumulator value, slope;
    vector<Point> hull;
    explicit PrimeHull(double b, double affine=0): beta(b) {slope.add(affine);}
    void add(int n, double g, double root, double step, double smooth, double jump) {
        // On a gap of length g, the second derivative is exp(t/2)-beta,
        // apart from a correction below 2e-19 on the range used here.
        value.add(slope.hi*g);
        value.add(slope.lo*g);
        value.add((root*smooth-beta)*g*g/2);
        slope.add(step);
        slope.add(-beta*g);
        slope.add(-jump);
        push(hull, Point{n,value}, [](const Point& a,const Point& b,const Point& c) {
            return b.height.since(a.height)*loggap(b.n,c.n)
                  < c.height.since(b.height)*loggap(a.n,b.n);
        });
    }
};

void prime_model() {
    constexpr int start=low/2, stop=high+low/2;
    vector<unsigned char> prime(stop+1, 1);
    for (int p=2; p*p<=stop; ++p) if (prime[p])
        for (int t=p*p; t<=stop; t+=p) prime[t]=0;
    vector<std::pair<int,int>> powers;
    for (i64 p=2; p*p<=stop; ++p) if (prime[p])
        for (i64 n=p*p; n<=stop; n*=p)
            if (n>=start) powers.emplace_back(int(n),int(p));
    std::sort(powers.begin(),powers.end());
    auto power=powers.begin();
    vector<PrimeHull> curves;
    for (int j: {10,12,14}) {
        const double b=std::sqrt(j*log2_const*(1<<j));
        curves.emplace_back(b);
        curves.emplace_back(b, 123.456);
        curves.emplace_back(b-1.e-9);
        curves.emplace_back(b+1.e-9);
    }
    int last=start;
    double x=std::sqrt(double(last));
    for (int n=start; n<=stop; ++n) {
        int p=n;
        if (!prime[n]) {
            if (power==powers.end() || power->first!=n) continue;
            p=power->second;
            ++power;
        }
        const double g=loggap(last,n);
        assert(g>=0 && g<1.e-4);
        const double y=std::sqrt(double(n));
        const double step=2*(n-last)/(x+y);
        const double jump=std::log(double(p))/y;
        // 8*(expm1(g/2)-g/2)/g^2.
        const double smooth=1+g*(1./6+g*(1./48+g*(1./480+g/5760)));
        for (auto& curve: curves) curve.add(n,g,x,step,smooth,jump);
        last=n;
        x=y;
    }
    assert(power==powers.end());
    for (int k=0; k<3; ++k) {
        const int j=10+2*k, reciprocal=1<<j;
        const double length=log2_const*reciprocal;
        const auto& v=curves[4*k].hull;
        for (int offset=1; offset<4; ++offset) {
            const auto& other=curves[4*k+offset].hull;
            assert(v.size()==other.size());
            for (size_t i=0; i<v.size(); ++i) assert(v[i].n==other[i].n);
        }
        auto totals=summarize(v,length,0.1*reciprocal,
            [reciprocal](const Point& p) {return loggap(low,p.n)*reciprocal;},
            [reciprocal](const Point& a,const Point& b) {return loggap(a.n,b.n)*reciprocal;});
        for (int i=0; i<blocks; ++i) totals[i].report("prime",-j,i,length/blocks);
        std::cerr << "Prime -log2(h) " << j << " hull size " << v.size()
                  << " affine and curvature checks passed\n";
    }
}

void gaussian(int k, int exponent) {
    const double H=.5/k;
    const int scale=1<<exponent, steps=64*scale;
    const string label=k==1 ? "FBM_1_2" : k==2 ? "FBM_1_4" : "FBM_1_6";
    const double penalty=std::pow(double(scale),H-1);
    vector<double> increments(steps);
    int replicate=0;
    while (std::cin.read(reinterpret_cast<char*>(increments.data()),steps*sizeof(double))) {
        vector<Point> h;
        Accumulator value, slope;
        h.push_back({0,{}});
        for (int i=0; i<steps; ++i) {
            const double diff=increments[i]-penalty;
            value.add(slope.hi+diff/2);
            value.add(slope.lo);
            slope.add(diff);
            push(h,Point{i+1,value},[](const Point& a, const Point& b, const Point& c) {
                return b.height.since(a.height)*(c.n-b.n)<c.height.since(b.height)*(b.n-a.n);
            });
        }
        // Verify there are actual contacts in both guard regions.
        assert(h.size()>2);
        const double begin=16.*scale, end=48.*scale;
        assert(h[1].n<begin && h[h.size()-2].n>end);
        Totals t;
        for (size_t i=0; i+1<h.size(); ++i)
            if (begin<=h[i].n && h[i].n<end)
                t.add(double(h[i+1].n-h[i].n)/scale);
        t.report(label,exponent,replicate++,32.);
    }
    assert(std::cin.eof() && std::cin.gcount()==0);
    std::cerr << label << " grid " << exponent << " replicates " << replicate << '\n';
}
}  // namespace

int main(int argc,char** argv) {
#ifdef NDEBUG
#error "Enable assertions"
#endif
    std::ios_base::sync_with_stdio(false);
    std::cout << std::setprecision(15);
    if (argc==2 && string(argv[1])=="integers") {
        for (int k: {2,3,0}) integers(k);
    } else if (argc==2 && string(argv[1])=="primes") {
        prime_model();
    } else if (argc==4 && string(argv[1])=="gaussian") {
        const int k=std::stoi(argv[2]), exponent=std::stoi(argv[3]);
        assert(k>=1 && k<=3 && exponent>=10 && exponent<=16);
        gaussian(k,exponent);
    } else {
        std::cerr << "Use integers, primes, or gaussian k log2_grid\n";
        return 2;
    }
}
