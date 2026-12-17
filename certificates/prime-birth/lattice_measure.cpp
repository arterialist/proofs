// Exact integer profiles for full-rank subgroups of Z^d without a common scale.
// Requires a C++17 compiler with 128-bit integers and GMP, including gmpxx.
// Example: c++ -O3 -std=c++17 lattice_measure.cpp -lgmpxx -lgmp -o /tmp/grids
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <map>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
using Wide = unsigned __int128;
using Counts = std::array<Wide, 3>;
constexpr int max_index = 66000000;
constexpr int last = 896;

// At any n <= max_index, the unrestricted count in dimension four
// is at most n^3*zeta(3)*zeta(2)*(1+log n) < 2^84. Lower dimensions
// are smaller. Larger accumulations use arbitrary-precision integers.
Counts local(int p, int e) {
    const Wide q = p, q2 = q*q, q3 = q*q2;
    if (e == 1) return {1+q, 1+q+q2, 1+q+q2+q3};
    Wide b[5][27] = {};
    for (int r = 0; r <= e; ++r) b[1][r] = 1;
    Wide power = 1;
    Counts a;
    for (int d = 2; d <= 4; ++d) {
        power *= q;
        b[d][0] = 1;
        for (int i = 1; i <= e; ++i)
            b[d][i] = b[d-1][i]+power*b[d][i-1];
        a[d-2] = b[d][e]-(e >= d ? b[d][e-d] : 0);
    }
    return a;
}

std::vector<std::uint16_t> sieve(int n) {
    std::vector<std::uint16_t> first(n+1, 0);
    for (int p = 2; p*p <= n; ++p) {
        if (first[p]) continue;
        for (int k = p*p; k <= n; k += p)
            if (!first[k]) first[k] = static_cast<std::uint16_t>(p);
    }
    return first;
}

Counts count(int n, const std::vector<std::uint16_t>& first) {
    Counts result = {1, 1, 1};
    while (n > 1) {
        const int p = first[n] ? first[n] : n;
        int e = 1;
        n /= p;
        while (first[n] == p || n == p) {
            n /= p;
            ++e;
        }
        const auto a = local(p, e);
        for (int i = 0; i < 3; ++i) result[i] *= a[i];
    }
    return result;
}

int power_index(int m, int d, int limit) {
    std::int64_t x = 1;
    for (int j = 0; j < d; ++j) {
        x *= m;
        if (x > limit) return 0;
    }
    return int(x);
}

struct Sample {
    int index, log_step, root;
    mpz_class value;
};

struct Profile {
    int d, degree;
    std::vector<Sample> rows;
    std::map<int, std::vector<std::pair<int, int>>> requests;
    std::vector<mpz_class> moments;
    std::vector<long> filter, choose;
    mpz_class term;

    Profile(int d, const std::vector<int>& axis)
        : d(d), degree(d*d), moments(degree+1), filter(d+2), choose(degree+1) {
        filter[0] = 1;
        for (int j = 0; j <= d; ++j)
            for (int i = j+1; i >= 1; --i) filter[i] -= (1L << j)*filter[i-1];
        choose[0] = 1;
        for (int j = 1; j <= degree; ++j)
            choose[j] = choose[j-1]*(degree-j+1)/j;
        for (int j = 0; j <= last; ++j) record(axis[j], j, 0);
        for (int m = 1; ; ++m) {
            const int x = power_index(m, d, axis.back());
            if (!x) break;
            record(x, -1, m);
        }
        for (auto& a : moments) mpz_realloc2(a.get_mpz_t(), 640);
        mpz_realloc2(term.get_mpz_t(), 640);
    }

    void record(int x, int j, int m) {
        const int idx = int(rows.size());
        rows.push_back({x, j, m, 0});
        for (int i = 0; i <= d+1; ++i)
            if (x >> i) requests[x >> i].emplace_back(idx, i);
    }

    void add(int n, Wide value) {
        // Set the term exactly even when it exceeds a machine word.
        auto t = term.get_mpz_t();
        if (value >> 64) {
            mpz_set_ui(t, static_cast<unsigned long>(value >> 64));
            mpz_mul_2exp(t, t, 64);
            mpz_add_ui(t, t, static_cast<unsigned long>(value));
        } else {
            mpz_set_ui(t, static_cast<unsigned long>(value));
        }
        mpz_add(moments[0].get_mpz_t(), moments[0].get_mpz_t(), t);
        for (int k = 1; k <= degree; ++k) {
            mpz_mul_ui(t, t, n);
            auto s = moments[k].get_mpz_t();
            mpz_add(s, s, t);
        }
    }

    void evaluate(int n) {
        auto where = requests.find(n);
        if (where == requests.end()) return;
        for (auto [k, i] : where->second) {
            auto& row = rows[k];
            mpz_class total = moments[0];
            for (int j = 1; j <= degree; ++j) {
                total *= row.index;
                total += ((j & 1 ? -choose[j] : choose[j])*moments[j]) << (i*j);
            }
            if (total < 0) throw std::logic_error("negative unfiltered weight");
            row.value += filter[i]*total;
        }
    }

    void print() const {
        for (const auto& row : rows)
            std::cout << d << ',' << row.index << ',' << row.log_step << ','
                      << row.root << ',' << row.value << '\n';
    }
};
} // namespace

int main(int argc, char**) {
    static_assert(sizeof(unsigned long) == 8);
    std::vector<int> axis;
    for (int i = 0; i <= last; ++i)
        axis.push_back(int(std::floor(std::exp(4+i/64.)+.5)));
    const int limit = axis.back();
    if (limit > max_index) throw std::out_of_range("larger than checked range");
    const auto first = sieve(argc == 1 ? limit : 400);
    if (argc > 1) {
        for (int n = 1; n <= 400; ++n) {
            auto a = count(n, first);
            std::cout << n;
            for (Wide v : a) std::cout << ',' << static_cast<unsigned long>(v);
            std::cout << '\n';
        }
        return 0;
    }
    std::vector<Profile> profiles;
    for (int d = 2; d <= 4; ++d) profiles.emplace_back(d, axis);
    std::vector<int> stops;
    for (const auto& p : profiles)
        for (const auto& entry : p.requests) stops.push_back(entry.first);
    std::sort(stops.begin(), stops.end());
    stops.erase(std::unique(stops.begin(), stops.end()), stops.end());
    int n = 0;
    for (int stop : stops) {
        while (n < stop) {
            ++n;
            const auto a = count(n, first);
            for (const auto& p : profiles) {
                if ((a[p.d-2] == local(n, 1)[p.d-2]) != (n > 1 && !first[n]))
                    throw std::logic_error("lower-bound check failed");
            }
            for (auto& p : profiles) p.add(n, a[p.d-2]);
        }
        for (auto& p : profiles) p.evaluate(stop);
    }
    std::cout << "dimension,index,step,root,integer\n";
    for (const auto& p : profiles) p.print();
}
