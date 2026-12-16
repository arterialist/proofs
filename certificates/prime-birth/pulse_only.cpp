// Recover the transitions from repeated pulses and equality of states.
// The experiment has no table of primes, factoring, gcd, lcm, division,
// remainder, logarithms or floating-point optimization. C++17, assertions on.
//
// Compile: c++ -std=c++17 -O3 pulse_only.cpp -o pulse_only
// Run: ./pulse_only
// Optional: ./pulse_only 22     (more pulses, same checks)

#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <utility>
#include <vector>

using Mask = std::uint32_t;
using Tick = std::uint64_t;

struct Pattern {
    Mask different;
    Tick witness;
};

static Mask bit(int d) { return Mask{1} << (d-1); }

static int first(Mask s) {
    assert(s);
    for (int d = 1; ; ++d) if (s & bit(d)) return d;
}

static std::vector<Pattern> minimal(const std::vector<Pattern>& seen, int n) {
    // Restrict to the first n counters and retain inclusion-minimal supports.
    Mask prefix = bit(n+1)-1;
    std::vector<Pattern> best;
    for (auto p : seen) {
        p.different &= prefix;
        bool covered = false;
        for (auto q : best) {
            if ((q.different & p.different) == q.different) {
                covered = true;
                break;
            }
        }
        if (covered) continue;
        best.erase(std::remove_if(best.begin(), best.end(), [p](Pattern q) {
            return (q.different & p.different) == p.different;
        }), best.end());
        best.push_back(p);
    }
    return best;
}

struct Report {
    Tick limit = 0;
    std::vector<Pattern> sets;
};

static std::vector<Report> experiment(int top) {
    std::vector<int> state(top+1, 0);
    const Mask full = bit(top+1)-1;
    std::vector<unsigned char> present(full+1);
    std::vector<Pattern> seen;
    std::vector<Report> report(top+1);
    Tick next = 1;
    // Run all counters together. One pulse updates every counter once.
    for (Tick t = 1; ; ++t) {
        Mask diff = full;
        for (int d = 1; d <= top; ++d) {
            if (++state[d] == d) {
                state[d] = 0;
                diff ^= bit(d);
            }
        }
        if (!present[diff]) {
            present[diff] = 1;
            seen.push_back({diff, t});
        }
        if (t != next) continue;
        bool all_returned = true;
        for (int n = 2; n <= top; ++n) {
            auto best = minimal(seen, n);
            if (best.front().different == 0) {
                assert(best.size() == 1);
                continue;
            }
            all_returned = false;
            report[n] = {t, std::move(best)};
        }
        if (all_returned) break;
        next += next;
    }
    // Certify the previous dyadic experiment for each prefix.
    for (int n = 2; n <= top; ++n) {
        const auto& r = report[n];
        Mask prefix = bit(n+1)-1;
        Mask used = 0, plan = 0;
        for (auto p : r.sets) {
            assert(p.different != 0 && p.witness <= r.limit);
            assert((p.different & used) == 0);
            used |= p.different;
            plan |= bit(first(p.different));
        }
        bool next_return = false;
        for (auto p : seen) {
            if (p.witness <= r.limit) assert(p.different & plan);
            if (p.witness <= r.limit+r.limit && !(p.different & prefix))
                next_return = true;
        }
        assert(r.limit && next_return);
    }
    return report;
}

static void decode(const std::vector<Report>& reports) {
    // This stage only receives the sets and the last dyadic test limit.
    // Each entry in active carries the label inherited from its first birth.
    std::map<int,int> active;
    std::cout << "N limit best_miss dropped added gain first_members\n";
    for (int n = 2; n < static_cast<int>(reports.size()); ++n) {
        const auto& r = reports[n];
        std::set<int> now;
        for (auto p : r.sets) now.insert(first(p.different));
        int removed = 0, added = 0, gain = 1;
        for (auto [d,label] : active) {
            if (!now.count(d)) {
                assert(!removed);
                removed = d;
                gain = label;
            }
        }
        for (int d : now) if (!active.count(d)) {
            assert(!added && d == n);
            added = d;
        }
        if (removed) {
            assert(added);
            active.erase(removed);
        } else if (added) {
            gain = added;
        }
        if (added) active[added] = gain;
        std::size_t k = r.sets.size();
        assert(k == active.size() && k);
        std::cout << n << ' ' << r.limit << ' ' << k-1 << '/' << k << ' '
                  << removed << ' ' << added << ' ' << gain;
        for (auto [d,label] : active) std::cout << ' ' << d;
        std::cout << '\n';
    }
}

int main(int argc, char** argv) {
#ifdef NDEBUG
    std::cerr << "Recompile with assertions enabled.\n";
    return 2;
#endif
    int n = argc == 1 ? 18 : std::stoi(argv[1]);
    if (n < 2 || n > 22 || argc > 2) {
        std::cerr << "Choose a state limit from 2 through 22.\n";
        return 2;
    }
    decode(experiment(n));
}
