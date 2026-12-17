// Fixed point cross-check of the two grid counts and two gap signals.
// Each output field j approximates the j-th moment with unit 2^(-96+bits*j).
// Compile with a C++17 compiler that supports unsigned __int128.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Wide = unsigned __int128;
constexpr int cap = 1 << 26;
struct Weights {
    std::vector<unsigned char> power;
    std::vector<int> denom;
    explicit Weights(int n) : power(n+1, 0), denom(n/2+1, 1) {
        std::vector<bool> prime(n/2+1, true);
        for (long p = 2; p <= n/2; ++p) {
            if (!prime[p]) continue;
            for (long c = p*p; c <= n/2; c += p) prime[c] = false;
            if (p != 2) {
                for (int c = int(p); c <= n/2; c += p) denom[c] *= int(p-2);
            }
            if (p*p > n) continue;
            for (long c = p*p; c <= n; c += p*p) power[c] = std::max<int>(power[c], 2);
            for (long c = p*p*p; c <= n; c += p*p*p) power[c] = 3;
        }
    }
};

std::string decimal(Wide x) {
    std::string s;
    do {
        s.push_back(char('0'+x%10));
        x /= 10;
    } while (x);
    std::reverse(s.begin(), s.end());
    return s;
}

struct Moments {
    std::array<Wide, 4> sum{};
    int terms = 0, bits = 0;
    explicit Moments(int n) {
        while ((1 << bits) < n) ++bits;
    }
    void add(Wide c, Wide k, unsigned int denominator) {
        // Before division each shifted expression is at most k*2^96.
        // The sum of k is at most cap*(1+log(cap)) < 2^31.
        const Wide t = k*(k+1)/2;
        sum[0] += (k << 96)/denominator;
        sum[1] += (c*t << (96-bits))/denominator;
        sum[2] += (c*c*(t*(2*k+1)/3) << (96-2*bits))/denominator;
        sum[3] += (c*c*c*t*t << (96-3*bits))/denominator;
        ++terms;
    }
    void print(int n, const char* name) const {
        std::cout << n << ',' << name << ',' << terms << ',' << bits;
        for (auto x : sum) std::cout << ',' << decimal(x);
        std::cout << '\n';
    }
};
} // namespace

int main(int argc, char** argv) {
    static_assert(sizeof(long) >= 8);
    std::vector<int> endpoints;
    for (int i = 1; i < argc; ++i) {
        int n = std::stoi(argv[i]);
        if (n < 10 || n > cap) throw std::out_of_range("endpoint");
        endpoints.push_back(n);
    }
    if (endpoints.empty()) return 1;
    const Weights weights(*std::max_element(endpoints.begin(), endpoints.end()));
    for (int n : endpoints) {
        Moments square(n), cube(n), all(n/2), multiples(n/10);
        for (int c = 1; c <= n; ++c) {
            if (weights.power[c] < 2) square.add(c, n/c, c);
            if (weights.power[c] < 3) cube.add(c, n/c, c);
            if (c % 2 && c <= n/2 && weights.power[c] < 2) {
                all.add(c, n/(2*c), weights.denom[c]);
                if (c % 5 && c <= n/10)
                    multiples.add(c, n/(10*c), weights.denom[c]);
            }
        }
        square.print(n, "square");
        cube.print(n, "cube");
        all.print(n, "all_gaps");
        multiples.print(n, "multiples");
    }
}
