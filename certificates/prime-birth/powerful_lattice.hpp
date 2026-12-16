// Arithmetic shared by the powerful-product searches.
// w satisfies w^2 = s*w - c in the ring of integers of Q(sqrt(-D)).
#pragma once
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <boost/multiprecision/cpp_int.hpp>
namespace powerful {
using Z = long long;
using H = __int128_t;
using U = __uint128_t;
using Big = boost::multiprecision::checked_uint256_t;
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

    // J=(a,x+w). Make J^power times (e,z+w) if e>1.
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
            if(e!=1) absorb(ring.prod(v0,{z,1}));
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
    assert(0<=guess && guess<1e25);
    H y=H(guess);
    while (pow_small(Big(y+1),d)<=a) ++y;
    while (pow_small(Big(y),d)>a) --y;
    return y;
}

}  // namespace powerful
