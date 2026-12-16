// Four consecutive integers with a powerful product, after excluding triples.
// The new conditions are modulo 9, with unramified twists above 3 in the
// imaginary quadratic order. See the proof alongside the output verifier.
// Adaptation of the lattice method of OpenAI (sections 15 and 16).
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

#include "powerful_lattice.hpp"

namespace four {
using namespace powerful;
constexpr int last_D=21200000;
constexpr int last_a=5316;
constexpr int bins[] = {1024,1089,1160,1234,1314,1398,1488,1584,1686,1795,1910,
                        2033,2164,2304,2452,2610,2778,2957,3147,3350,3565,3795,4039,
                        4299,4576,4870};

// D is squarefree. Its odd part is b. The even upper bound includes 2 || n,
// which can occur because a different member is divisible by four.
Big height(Z D,int bits) {
    Z b=(D%2)?D:D/2;
    Big power=pow_small(Big(b),3);
    if(bits) return (Big(1)<<bits)/power;
    int j=std::bit_width(unsigned(b))-1;
    return ((D%2)?(Big(47)<<134):(Big(17)<<149))/(bins[j]*power);
}

struct Bound {
    int cut=0;
    int width=0;
};
struct Case {
    const Ring& ring;
    Z a,x,e,z;
    int bits,cut,width;
    Totals& totals;

    template<int r> void candidate(Z short_q,H long_q) const {
        if(long_q<1 || long_q<short_q || (r==2 && long_q==short_q)) return;
        const Z D=ring.b;
        const Z b=D%2?D:D/2;
        Big value=pow_small(Big(short_q),5-r)*pow_small(Big(long_q),r);
        Big n=value*e-1;
        if(n<4 || (n&1) || n%9!=(e==1?4:5)) return;
        if(n>height(D,bits) || n%(Big(D)*b*b)!=0) return;
        if((D%2==1) && n%4!=0) return;
        // A norm consistent with D and the real part has n=D h^2.
        // For D=3 (mod 4) the real part 1 forces integral h.
        ++totals.hits;
        std::cout << "hit " << n << ' ' << D << ' ' << a << ' ' << x << ' '
                  << e << ' ' << z << ' ' << r << ' ' << short_q << ' '
                  << Big(long_q) << '\n';
    }

    // Divide early, since (t*s) is in a^2 e J. This also keeps the
    // intermediate products of unreduced mixed terms within signed __int128.
    Point simplify(Point t,Point s) const {
        Point ts=ring.prod(t,s);
        H h=H(a)*a*e;
        assert(ts.x%h==0 && ts.y%h==0);
        return {ts.x/h,ts.y/h};
    }

    template<class T> bool matches(T val) const {
        int goal=1+ring.parity;
        return val==goal || val==-goal;
    }
    // A cheap rigorous overestimate by a power of two. A larger stop
    // merely adds work: the final test compares actual integers with limit.
    template<int r,class T> inline T upper(Z m) const {

        int lo=std::bit_width(static_cast<unsigned long long>(m))-1;
        int power=(width-(5-r)*lo+r-1)/r;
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
            if(!pos || !neg) {
                // For trace target 2 the mediant can itself work with
                // one sign. No other interior point can work.
                if(ring.parity) {
                    T sum=f[0]+f[r];
                    if constexpr (r==2) sum+=2*f[1];
                    else sum+=3*(f[1]+f[2]);
                    if(matches(sum)) candidate<r>(m,middle);
                }
                return;
            }
            std::array<T,r+1> g;
            split(f,g);
            if(matches(f[0])) candidate<r>(m,middle);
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
        if(matches(f[0])) candidate<r>(m,p);
        if(q>stop) return;
        if(matches(f[r])) candidate<r>(m,q);
        T center=p+q+h;
        if(center<=stop) {
            std::array<T,r+1> right=f,left;
            split(right,left);
            if(matches(right[0])) candidate<r>(m,center);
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
        const IdealBasis& t=(r==3)?short_basis:long_basis;
        const IdealBasis& s=(r==3)?long_basis:short_basis;
        const Point grid[2][2]={{simplify(t.u,s.u),simplify(t.u,s.v)},
                                {simplify(t.v,s.u),simplify(t.v,s.v)}};
        H den=H(a)*a;
        std::array<std::array<T,r+1>,k+1> coeff;
        for(int i=0;i<=k;++i) for(int j=0;j<=r;++j) {
            int it=r==3?i:j, is=r==3?j:i;
            Point p=ring.prod(grid[it>=1][is>=1],grid[it>=2][is>=2]);
            H num=ring.target(ring.prod(p,is==3?s.v:s.u));
            H w=num/den;
            assert(w*den==num && T(w)==w);
            coeff[i][j]=T(w);
        }
        auto check=[&](Z j,Z l,Z m) {
            if(!(m%2) || m%3==0) return;
            if constexpr(r==3) {
                // t is short. For n=4 mod 9 we have N(t)^2
                // (normalized) equal to 4 mod 9 since a unit cube is +/-1.
                if(e==1 && m%9!=2 && m%9!=7) return;
            } else {
                // s is short, its cube equals it modulo 8 and modulo 3.
                if(e==3 && m%3!=2) return;
                const Z mod=(e*m-1)%8;
                if(ring.b%2==0) {
                    if(mod!=0 && mod!=ring.b%8) return;
                } else if(mod%4!=0) return;
            }
            if(std::gcd(j,l)!=1 || std::gcd(m,ring.b)!=1) return;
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
        if (width>103) {
            search<3,H>(t,s);
            search<2,H>(s,t);
        } else {
            search<3,Z>(t,s);
            search<2,Z>(s,t);
        }
    }
};

void run(int dmin,int dmax,int amin,int amax,int bits) {
    std::vector<bool> excluded(dmax+1);
    for(int i=2;i*i<=dmax;++i)
        for(int j=i*i;j<=dmax;j+=i*i) excluded[j]=true;
    std::vector<Bound> caps(dmax+1);
    for(Z D=dmin;D<=dmax;++D) {
        if(D%3==0 || excluded[D] || (D%2 && D>2050000)) continue;
        Z b=D%2?D:D/2;
        Big h=height(D,bits);
        if(h<Big(D)*b*b*(D%2?4:1)) continue;
        Big limit=(h+1)/(D%3==1?1:3);
        H root=floor_root<5>(limit);
        assert(root>0 && root<=INT32_MAX);
        caps[D]={int(root),int(boost::multiprecision::msb(limit)+1)};
    }
    for(Z a=amin;a<=amax;++a) {
        Totals total;
        for(int parity=0;parity<=1;++parity) {
            Z stride=parity?4:1;
            int upper=(parity || a%4==0)?std::min(dmax,2050000):dmax;
            for(Z u=parity;u<=a;u+=2) {
                Z sub=parity?u*u:(u*u/4);
                Z c0=std::max(a,(dmin+sub+stride*a-1)/(stride*a));
                // For D=2 (mod 4), a*c=2+(u/2)^2 (mod 4).
                // When a is divisible by four, this class cannot occur.
                for(Z c=c0;;++c) {
                    Z D=stride*a*c-sub;
                    if(D>upper) break;
                    if((D%4==3)!=bool(parity) || !caps[D].cut) continue;
                    Ring ring(D);
                    Z x=(u-parity)/2;
                    assert(std::gcd(std::gcd(a,u),c)==1);
                    ++total.ideals;
                    auto test=[&](int e,int z) {
                        Case{ring,a,x,e,z,bits,caps[D].cut,caps[D].width,total}.run();
                    };
                    if(D%3==1) test(1,0);
                    else {
                        test(3,-1);
                        test(3,1-parity);
                    }
                }
            }
        }
        std::cout << "row " << a << ' ' << total.ideals << ' ' << total.pairs
                  << ' ' << total.shorts << ' ' << total.hits << '\n' << std::flush;
    }
}
}  // namespace four

int main(int argc,char**argv) {
    if(argc!=6) {
        std::cerr<<"usage: four_search D_min D_max a_min a_max small_test_bits_or_0\n";
        return 2;
    }
    int lo=std::stoi(argv[1]),hi=std::stoi(argv[2]);
    int start=std::stoi(argv[3]),end=std::stoi(argv[4]),bits=std::stoi(argv[5]);
    assert(1<=lo && lo<=hi && hi<=four::last_D && 1<=start && start<=end && end<=four::last_a);
    assert(bits==0 || (bits>=8 && bits<=134));
    four::run(lo,hi,start,end,bits);
}
