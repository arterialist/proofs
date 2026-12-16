// Differences in the optimal sizes of two families of periodic measurements.
// C++17 with a 128-bit integer type. No simulation of a full cycle.
// Stream "integer ceiling, number of readings saved" as whitespace separated
// pairs. Keep one request per line. Use assertions when reproducing the checks.

#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <utility>
#include <vector>

using i64 = std::int64_t;
using i128 = __int128_t;

static int isqrt(i64 n) {
    int x = static_cast<int>(std::sqrt(static_cast<long double>(n)));
    while (i64(x+1)*(x+1) <= n) ++x;
    while (i64(x)*x > n) --x;
    return x;
}

struct Power { int r, p; };

struct Table {
    std::vector<int> primes;
    std::vector<Power> powers;
    std::vector<long double> psi;
    explicit Table(int root, int prime_limit) {
        std::vector<bool> sieve(prime_limit+1, true);
        for (int p=2; p<=prime_limit; ++p) {
            if (!sieve[p]) continue;
            primes.push_back(p);
            if (p <= prime_limit/p) {
                for (i64 j=i64(p)*p; j<=prime_limit; j+=p) sieve[j]=false;
            }
            for (i64 r=p; r<=root; r*=p) powers.push_back({int(r),p});
        }
        std::sort(powers.begin(), powers.end(),
            [](Power a, Power b){ return a.r < b.r; });
        psi.push_back(0);
        for (auto v: powers) psi.push_back(psi.back()+std::log((long double)v.p));
    }

    int count(int v) const {
        return int(std::upper_bound(primes.begin(), primes.end(), v)-primes.begin());
    }

    int power_count(int v) const {
        return int(std::upper_bound(powers.begin(), powers.end(), v,
            [](int a, Power b){ return a < b.r; })-powers.begin());
    }

    void price(i64 n, int k) const {
        const int x = isqrt(n);
        const int start = count(x);
        if (start+k > int(primes.size()) || primes[start+k-1] > n ||
            i128(primes[start+k-1])*primes[start+k-1]*primes[start+k-1] > i128(n)*n)
            throw std::invalid_argument("outside the proved strip");
        const int t = int(n/primes[start+k-1]);
        const int total = count(t);
        const int first = power_count(t);
        const int rx = power_count(x);
        const int floor_sqrt = isqrt(t);
        // Each forced product containing a prime q>x accounts for
        // its representation. Higher powers can also supply a small demand.
        int represented = 0, automatic = 0, paired = 0;
        for (int j=0; j<k-1; ++j) {
            const int cap = int(n/primes[start+j]);
            if (first >= rx || powers[first].r > cap) continue;
            ++represented;
            // At most one automatic link per base for this q.
            for (int b=first; b<rx && powers[b].r<=cap; ++b)
                automatic += powers[b].r/powers[b].p <= t && powers[b].p <= t;
            if (i64(floor_sqrt+1)*(floor_sqrt+2) > cap) continue;
            std::vector<int> small;
            for (int i=0; i<first; ++i) {
                const auto [u,p] = powers[i];
                if (u > cap/(floor_sqrt+1)) break;
                if (i64(u)*p > cap) small.push_back(u);
            }
            for (int i=0, b=int(small.size())-1; i<b; --b) {
                if (i64(small[i])*small[b] <= cap) { ++i; ++paired; }
            }
        }
        // All represented q form an initial segment. Greedy matching on
        // the remaining primary primes. A missed large demand contributes
        // to the lower bound. Reject when a smaller demand also goes unmet.
        int used = start+represented;
        int shortfall = 0;
        int demands = total*k-automatic;
        if (used+demands > int(primes.size()))
            throw std::runtime_error("increase the prime table limit");
        int cutoff = demands ? int(n/primes[used+demands-1]) : t;
        int threshold = 0;
        int seen = 0;
        for (int b=first-1; b>=0; --b) {
            const auto [u,p] = powers[b];
            if (u <= cutoff) break;  // all remaining demands fit
            const i64 next = i64(u)*p;
            if (next <= t) continue;
            int need = k;
            if (next <= x) {
                for (int j=0; j<represented; ++j)
                    need -= next*primes[start+j] <= n;
            }
            seen += need;
            assert(seen <= demands);
            while (need && i64(u)*primes[used] <= n) { ++used; --need; }
            if (need) {
                if (i128(u)*u*u < n)
                    throw std::runtime_error("lower and upper bounds have not met");
                shortfall += need;
                threshold = u;
            }
        }
        const int saving = demands - paired + represented - shortfall;
        std::cout << n << ',' << k << ',' << saving << ',' << shortfall
                  << ',' << t << ',' << represented << ',' << automatic
                  << ',' << paired << ',' << threshold << ',' << start
                  << ',' << psi[rx] << '\n';
    }
};

int main() try {
    std::vector<std::pair<i64,int>> queries;
    i64 n;
    int k, root=0;
    i64 limit = 100000;
    while (std::cin >> n >> k) {
        if (n < 3 || n > 10000000000000000LL || k<1 || k>100)
            throw std::invalid_argument("out of range");
        root = std::max(root, isqrt(n));
        limit = std::max(limit, i64(k+3)*(isqrt(n)+1));
        queries.push_back({n,k});
    }
    if (queries.empty() || !std::cin.eof()) return 2;
    if (limit > 500000000) throw std::invalid_argument("requested table too large");
    Table table(root, int(limit));
    std::cout << std::setprecision(std::numeric_limits<long double>::max_digits10);
    std::cout << "N,k,saving,shortfall,t,represented,automatic,paired,threshold,pi,psi\n";
    for (auto [v,j]:queries) table.price(v,j);
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 1;
}
