// Exhaustive shortest simultaneous balanced schedules on small grids.
// clang++ -std=c++17 -O3 check_clock_span.cpp -o /tmp/span
// /tmp/span 12 11 160  (largest clock, samples, one upper bound to test)
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
constexpr int max_d = 20;
using Mask = std::uint32_t;
using Row = std::array<Mask, max_d + 1>;
int D, n;
Row initial{};
std::array<Row, max_d + 1> extra{};
std::array<std::array<int, max_d + 1>, max_d + 1> count{};
std::vector<Row> residues;
std::vector<int> points;
std::uint64_t nodes = 0;

bool arcs(Mask bits, int k) {
    // Every singleton count must be floor(n/k), or that integer plus one.
    // Enumerate all binary possibilities for these extras. Check every arc.
    int total = 0;
    for (int i = 0; i < k; ++i) total += (bits >> i) & 1U;
    if (total != n % k) return false;
    for (int i = 0; i < k; ++i) {
        int sum = 0;
        for (int j = 0; j < k; ++j) {
            sum += n / k + ((bits >> ((i+j)%k)) & 1U);
            if (std::abs(k*sum - (j+1)*n) >= k) return false;
        }
    }
    return true;
}

void prepare(int cap) {
    for (int k = 2; k <= D; ++k) {
        int found = 0;
        for (Mask b = 0; b < (1U << k); ++b) {
            if (!arcs(b, k)) continue;
            if (found >= 32) throw std::runtime_error("Too many patterns");
            Mask which = 1U << found++;
            initial[k] |= which;
            for (int i = 0; i < k; ++i) if ((b >> i) & 1U) extra[k][i] |= which;
        }
    }
    residues.resize(cap+1);
    for (int i = 0; i <= cap; ++i)
        for (int k = 2; k <= D; ++k) residues[i][k] = i % k;
}

bool legal(int x, const Row &allowed) {
    for (int k = D; k >= 2; --k) {
        int a = residues[x][k], t = count[k][a];
        if (t > n/k || (t == n/k && !(extra[k][a] & allowed[k]))) return false;
    }
    return true;
}

bool visit(int x, Mask remain, Row allowed, int cap) {
    ++nodes;
    points.push_back(x);
    for (int k = 2; k <= D; ++k) {
        auto a = residues[x][k];
        if (count[k][a]++ == n/k) allowed[k] &= extra[k][a];
    }
    bool success = !remain;
    if (remain) {
        // The clock of size n forces exactly one point in each residue.
        // Search the unplaced class with the fewest legal placements first.
        int best = cap+2, which = -1;
        for (int r = 1; r < n; ++r) {
            if (!(remain & (1U << r))) continue;
            int options = 0;
            for (int t = r; t <= cap && options < best; t += n)
                if (legal(t, allowed)) ++options;
            if (options < best) {
                best = options;
                which = r;
                if (!best) break;
            }
        }
        if (best) {
            if (which < 1) throw std::runtime_error("Empty residue search");
            for (int t = which; t <= cap; t += n) {
                if (legal(t, allowed) &&
                    visit(t, remain ^ (1U << which), allowed, cap)) {
                    success = true;
                    break;
                }
            }
        }
    }
    for (int k = 2; k <= D; ++k) --count[k][residues[x][k]];
    if (!success) points.pop_back();
    return success;
}

bool feasible(int cap) {
    nodes = 0;
    points.clear();
    // Normalize the least point to zero, which fixes the zero residue.
    bool yes = legal(0, initial) && visit(0, (1U << n)-2, initial, cap);
    std::sort(points.begin(), points.end());
    return yes;
}
} // namespace

int main(int argc, char **argv) {
    if (argc != 4) return 2;
    D = std::atoi(argv[1]);
    n = std::atoi(argv[2]);
    int cap = std::atoi(argv[3]);
    if (n < 2 || D < n || D > max_d || cap < n-1 || cap > 100000) return 2;
    prepare(cap);
    if (!feasible(cap)) {
        std::cout << "No span <= " << cap << " (" << nodes << " nodes)\n";
        return 0;
    }
    int lo = n-2, hi = points.back();
    while (lo + 1 < hi) {
        int m = (lo+hi)/2;
        if (feasible(m)) hi = points.back();
        else lo = m;
    }
    if (feasible(hi-1)) return 1;
    auto negative = nodes;
    if (!feasible(hi) || points.back() != hi) return 1;
    std::cout << D << " " << n << " " << hi << " " << negative << " " << nodes;
    for (int x : points) std::cout << " " << x;
    std::cout << "\n";
}
