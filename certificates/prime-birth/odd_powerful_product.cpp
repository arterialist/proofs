// Odd central term in a putative powerful product (n-1)n(n+1).
// See the accompanying note for the mathematical reduction.
// Uses the ideal-lattice and cone method of OpenAI, The Erdős–Mollin–Walsh
// conjecture and gaps in powerful progressions, sections 15 and 16. Here
// the order is maximal, trace may be odd, and ideals above 2 require twists.
// Compile with assertions and signed-overflow trapping. See the run script.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>
#ifdef NDEBUG
#error "Keep assertions enabled"
#endif

namespace odd {
using Z = long long;
using H = __int128_t;
using U = __uint128_t;
using Big = boost::multiprecision::checked_uint256_t;
constexpr int last_b = 3100000;
constexpr int bins[] = {1024,1089,1160,1234,1314,1398,1488,1584,1686,1795,1910,
                        2033,2164,2304,2452,2610,2778,2957,3147,3350,3565,3795,4039};

template<class T> T pow_small(T x, int k) {
    T out = 1;
    while (k--) out *= x;
    return out;
}

Z small(H x) {
    Z y = static_cast<Z>(x);
    assert(H(y)==x);
    return y;
}

struct Point {
    H x,y;
    Point operator+(Point p) const { return {x+p.x, y+p.y}; }
    Point operator*(H t) const { return {x*t, y*t}; }
    Point operator-() const { return {-x,-y}; }
};

// w^2 = parity*w - constant, w = sqrt(-b) or (1 + sqrt(-b))/2.
struct Ring {
    Z b,parity,constant;
    explicit Ring(Z b) : b(b),parity((b%4)==3),constant(parity?(b+1)/4:b) {}
    Point prod(Point u,Point v) const {
        return {u.x*v.x-constant*u.y*v.y,u.x*v.y+u.y*v.x+parity*u.y*v.y};
    }
    H norm(Point u) const {
        return (u.x+parity*u.y)*u.x+constant*u.y*u.y;
    }
    H polar(Point u,Point v) const {
        return u.x*(2*v.x+parity*v.y)+u.y*(parity*v.x+2*constant*v.y);
    }
    H target(Point p) const { return parity?2*p.x+p.y:p.x; }
};

struct IdealBasis {
    Point u,v;
    Z index;
    Z q0,q1,q2; // N(ju+kv)/index = q0*j^2 + q1*j*k + q2*k^2

    // J=(a,x+w). Make J^power times (e,z+w) if e=2.
    IdealBasis(const Ring& ring, Z a, Z x, int power, Z e, Z z) {
        index = pow_small(a,power)*e;
        // The index and horizontal generator (index,0) are known a priori.
        // Find a lift of the gcd of second coordinates by the Euclidean algorithm.
        Point h{0,0};
        auto absorb = [&](Point t) {
            while(t.y) {
                Point r=h+t*(-(h.y/t.y));
                r.x%=index;
                h=t; t=r;
            }
        };
        H ap=pow_small(H(a),power);
        Point g{1,0};
        for(int i=0;i<=power && h.y!=1 && h.y!=-1;++i) {
            Point v0=g*ap;
            absorb(v0*e);
            if(e==2) absorb(ring.prod(v0,{z,1}));
            if(i<power) { g=ring.prod(g,{x,1}); ap/=a; }
        }
        if(h.y<0) h=-h;
        assert(h.y>0 && index%h.y==0);
        u={index/h.y,0};
        v={h.x%u.x,h.y};
        // Gauss reduction with an obtuse basis.
        for(;;) {
            H nu=ring.norm(u), nv=ring.norm(v);
            if(nu>nv) {std::swap(u,v); std::swap(nu,nv);}
            H t=ring.polar(u,v);
            if(t>0) {v=-v; t=-t;}
            if(-t<=nu) break;
            v=v+u*((nu-t)/(2*nu));
        }
        H det=u.x*v.y-u.y*v.x;
        assert(det==index || det==-H(index));
        q0=small(ring.norm(u)/index);
        q1=small(ring.polar(u,v)/index);
        q2=small(ring.norm(v)/index);
        assert(q2>=q0 && q0>=-q1 && q1<=0 && q0>0);
        assert(H(4)*q0*q2-H(q1)*q1==(ring.parity?ring.b:4*ring.b));
        assert(ring.norm(u)==H(q0)*index && ring.polar(u,v)==H(q1)*index);
    }

    template<int d> auto products(const Ring& ring) const {
        std::array<Point,d+1> mixed;
        for(int i=0;i<=d;++i) {
            Point t{1,0};
            for(int j=0;j<d;++j) t=ring.prod(t,j<i?v:u);
            mixed[i]=t;
        }
        return mixed;
    }
};

struct Totals {
    std::uint64_t ideals=0, pairs=0, shorts=0, hits=0;
};

// Cut at a common height H_b on n. Optional bit bound for direct checks.
Big height(int b, int bits) {
    if(bits) return (Big(1)<<bits)/pow_small(Big(b),3);
    int j=std::bit_width(unsigned(b))-1;
    return (Big(5)<<139)/(bins[j]*pow_small(Big(b),3));
}

// Given two rays, obtain the two pairs of mixed coefficients after
// replacing one ray by their sum. Coefficients here are polar values,
// without binomial multipliers.
template<size_t n,class T>
inline void split(std::array<T,n>& right, std::array<T,n>& left) {
    for(size_t j=0;j<n;++j) {
        left[j]=right[0];
        for(size_t i=0;i+1<n-j;++i) right[i]+=right[i+1];
    }
}

template<int d> inline H floor_root(const Big& a) {
    double guess = d==2?std::sqrt(a.convert_to<double>()):
                   d==3?std::cbrt(a.convert_to<double>()):std::pow(a.convert_to<double>(),.2);
    assert(0<=guess && guess<1e21);
    H y=H(guess);
    while (pow_small(Big(y+1),d)<=a) ++y;
    while (pow_small(Big(y),d)>a) --y;
    return y;
}

struct Case {
    const Ring& ring;
    Z a,x,e,z;
    const Big limit;
    Z cut;
    Z two_factor;
    Totals& totals;

    Case(const Ring& ring, Z a, Z x, Z e, Z z, const Big& height_b, Totals& totals):
       ring(ring),a(a),x(x),e(e),z(z),limit((height_b+1)/((ring.parity?4:1)*e)),
       cut(small(floor_root<5>(limit))),two_factor((ring.parity?4:1)*e),totals(totals) {}

    template<int r> void candidate(Z short_q, H long_q) const {
        if (long_q<1 || long_q<short_q || (r==2 && long_q==short_q)) return;
        Big value=pow_small(Big(short_q),5-r)*pow_small(Big(long_q),r);
        if(value>limit) return;
        Big n=value*two_factor-1;
        if(n<=1 || !(n&1) || n%pow_small(Big(ring.b),3)!=0) return;
        ++totals.hits;
        std::cout << "hit " << n << ' ' << ring.b << ' ' << a << ' ' << x << ' '
                  << e << ' ' << z << ' ' << r << ' ' << short_q << ' '
                  << Big(long_q) << '\n';
    }

    // A cheap rigorous overestimate by a power of two. A larger stop
    // merely adds work: the final test compares actual integers with limit.
    template<int r,class T> inline T upper(Z m) const {
        int bits=boost::multiprecision::msb(limit)+1;
        int lo=std::bit_width(static_cast<unsigned long long>(m))-1;
        int power=(bits-(5-r)*lo+r-1)/r;
        assert(power>=0 && power<int(sizeof(T)*8-2));
        return T(1)<<power;
    }
    template<int r,class T>
    void interior(std::array<T,r+1> f,T a0,T polar,T a2,T stop,Z m) const {
        // The cone is positively oriented for the Euclidean norm (polar>=0).
        // Recurse down the smaller subtree first, loop on the larger one.
        while(true) {
            T middle=a0+polar+a2;
            if(middle>stop) return;
            bool pos=false,neg=false;
            for(T x:f) {pos|=x>0;neg|=x<0;}
            if(!pos || !neg) return;
            std::array<T,r+1> g;
            split(f,g);
            if(f[0]==1 || f[0]==-1) candidate<r>(m,middle);
            if(a0<a2) {
                std::swap(f,g);
                std::swap(a0,a2);
                std::reverse(f.begin(),f.end());
                std::reverse(g.begin(),g.end());
            }
            // g now goes from the larger-norm endpoint to the sum.
            if(a0+middle<=stop) {
                interior<r>(g,a0,2*a0+polar,middle,stop,m);
            }
            polar+=2*a2;
            a0=middle;
        }
    }

    template<int r,class T> void long_vectors(const IdealBasis& long_basis, Z m,
                                                std::array<T,r+1> f) const {
        ++totals.shorts;
        const T stop=upper<r,T>(m);
        const T p=long_basis.q0, q=long_basis.q2, h=long_basis.q1;
        if(p>stop) return;
        if(f[0]==1 || f[0]==-1) candidate<r>(m,p);
        if(q>stop) return;
        if(f[r]==1 || f[r]==-1) candidate<r>(m,q);
        T center=p+q+h;
        if(center<=stop) {
            std::array<T,r+1> right=f,left;
            split(right,left);
            if(right[0]==1 || right[0]==-1) candidate<r>(m,center);
            interior<r>(left,p,2*p+h,center,stop,m);
            interior<r>(right,center,2*q+h,q,stop,m);
        }
        // Cone from u to -v.
        for(int i=1;i<=r;i+=2) f[i]=-f[i];
        interior<r>(f,p,-h,q,stop,m);
    }

    template<int r,class T> void search(const IdealBasis& short_basis,
                                         const IdealBasis& long_basis) const {
        constexpr int k=5-r;
        if(short_basis.q0>cut) return;
        auto S=short_basis.products<k>(ring);
        auto L=long_basis.products<r>(ring);
        H den=pow_small(H(a),6)*e*e;
        std::array<std::array<T,r+1>,k+1> coeff;
        for(int i=0;i<=k;++i) for(int j=0;j<=r;++j) {
            H num=ring.target(ring.prod(S[i],L[j]));
            H w=num/den;
            assert(w*den==num && T(w)==w);
            coeff[i][j]=T(w);
        }
        auto check=[&](Z j,Z l,Z m) {
            if(std::gcd(j,l)!=1 || std::gcd(m,ring.b)!=1) return;
            // When the dyadic valuation has been removed or the norm is
            // odd, both normalized norms must be odd.
            if((m%2==0) && (e==2 || (ring.b%8)==3)) return;
            std::array<T,r+1> f;
            for(int i=0;i<=r;++i) {
                T p=coeff[0][i], q=coeff[1][i], s=coeff[2][i];
                if constexpr(k==2)
                    f[i]=p*j*j+2*q*j*l+s*l*l;
                else
                    f[i]=p*j*j*j+3*q*j*j*l+3*s*j*l*l+coeff[3][i]*l*l*l;
            }
            long_vectors<r,T>(long_basis,m,f);
        };
        Z A=short_basis.q0,B=short_basis.q1,C=short_basis.q2;
        // One primitive representative up to sign: l>0 or (j,l)=(1,0).
        check(1,0,A);
        for(Z l=1; (4*C-A)*l*l<=4*cut; ++l) {
            Z j0=(-B*l)/(2*A);
            for(Z j=j0;j>=-cut;--j) {
                Z m=A*j*j+B*j*l+C*l*l;
                if(m>cut) break;
                check(j,l,m);
            }
            for(Z j=j0+1;;++j) {
                Z m=A*j*j+B*j*l+C*l*l;
                if(m>cut) break;
                check(j,l,m);
            }
        }
    }

    void run() const {
        if(!cut) return;
        ++totals.pairs;
        // t in J^3 conjugate(I), s in conjugate(J)^2 I.
        IdealBasis t(ring,a,x,3,e,-z-ring.parity);
        IdealBasis s(ring,a,-x-ring.parity,2,e,z);
        if (boost::multiprecision::msb(limit)>104) {
            search<3,H>(t,s);
            search<2,H>(s,t);
        } else {
            search<3,Z>(t,s);
            search<2,Z>(s,t);
        }
    }
};

void run(int bmin, int bmax, int amin, int amax, int bits) {
    std::vector<bool> excluded(bmax+1);
    for(int i=2;i*i<=bmax;++i)
        for(int j=i*i;j<=bmax;j+=i*i) excluded[j]=true;
    std::vector<Big> caps(bmax+1);
    for(int b=bmin|1;b<=bmax;b+=2)
        if(!excluded[b]) caps[b]=height(b,bits);
    for(Z a=amin;a<=amax;++a) {
        Totals total;
        for(int parity=0;parity<=1;++parity) {
            Z stride=parity?4:1;
            for(Z u=parity;u<=a;u+=2) {
                Z sub=parity?u*u:(u*u/4);
                Z c0=std::max(a,(bmin+sub+stride*a-1)/(stride*a));
                for(Z c=c0;;++c) {
                    Z b=stride*a*c-sub;
                    if(b>bmax) break;
                    if(b%4!=(parity?3:1) || excluded[b]) continue;
                    if(caps[b]<pow_small(Big(b),3)) continue;
                    Ring ring(b);
                    Z x=(u-parity)/2;
                    assert(std::gcd(std::gcd(a,u),c)==1);
                    ++total.ideals;
                    if(!parity) {
                        Case(ring,a,x,2,1,caps[b],total).run();
                    } else {
                        Case(ring,a,x,1,0,caps[b],total).run();
                        if(b%8==7) {
                            Case(ring,a,x,2,0,caps[b],total).run();
                            Case(ring,a,x,2,1,caps[b],total).run();
                        }
                    }
                }
            }
        }
        std::cout << "row " << a << ' ' << total.ideals << ' ' << total.pairs
                  << ' ' << total.shorts << ' ' << total.hits << '\n' << std::flush;
    }
}
}  // namespace odd

int main(int argc,char**argv) {
    if(argc!=6) {
        std::cerr<<"usage: odd_search b_min b_max a_min a_max small_test_bits_or_0\n";
        return 2;
    }
    int lo=std::stoi(argv[1]),hi=std::stoi(argv[2]);
    int start=std::stoi(argv[3]),end=std::stoi(argv[4]),bits=std::stoi(argv[5]);
    assert(1<=lo && lo<=hi && hi<=odd::last_b && 1<=start && start<=end && end<=2100);
    assert(bits==0 || (bits>=8 && bits<=132));
    odd::run(lo,hi,start,end,bits);
}
