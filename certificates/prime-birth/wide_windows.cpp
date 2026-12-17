// Sum products of sliding-window counts at the requested spacings.
// No event pair enumeration. After constructing the two count functions
// only runs of equal, nonzero counts are visible to the product routine.
// Input: N Q, N sorted (tick, mark) pairs, then Q (width, gap) requests
// sorted by width. Output: width gap after_sum before_sum.
#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <vector>

using I = std::int64_t;
struct Run {
    int start, end, count;
};

using Runs = std::vector<Run>;

Runs windows(const std::vector<int>& times, int n) {
    Runs out;
    if (times.empty()) return out;
    std::size_t enter = 0, leave = 0;
    int at = times[0] - n + 1;
    // Event e contributes to start times in [e-n+1, e+1).
    while (leave < times.size()) {
        while (enter < times.size() && times[enter] - n + 1 == at) ++enter;
        while (leave < times.size() && times[leave] + 1 == at) ++leave;
        if (leave == times.size()) break;
        int next = times[leave] + 1;
        if (enter < times.size()) next = std::min(next, times[enter] - n + 1);
        int value = static_cast<int>(enter - leave);
        if (value) {
            if (!out.empty() && out.back().end == at && out.back().count == value)
                out.back().end = next;
            else
                out.push_back({at, next, value});
        }
        at = next;
    }
    return out;
}

I products(const Runs& marked, const Runs& all, int shift) {
    I total = 0;
    std::size_t low = 0;
    for (const auto& run : marked) {
        int a = run.start + shift, b = run.end + shift;
        while (low < all.size() && all[low].end <= a) ++low;
        for (auto i = low; i < all.size() && all[i].start < b; ++i) {
            int len = std::min(b, all[i].end) - std::max(a, all[i].start);
            total += I(len) * run.count * all[i].count;
        }
    }
    return total;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int count, queries;
    if (!(std::cin >> count >> queries) || count < 0 || count > 10000000 ||
        queries < 0 || queries > 10000)
        return 2;
    std::vector<int> events, selected;
    for (int j = 0; j < count; ++j) {
        int t, mark;
        if (!(std::cin >> t >> mark) || t < -1000000000 || t > 1000000000 ||
            (!events.empty() && t < events.back()) || mark < 0 || mark > 1)
            return 2;
        events.push_back(t);
        if (mark) selected.push_back(t);
    }
    int width = 0;
    Runs all, marked;
    for (int j = 0; j < queries; ++j) {
        int n, gap;
        if (!(std::cin >> n >> gap) || n < 1 || n > 10000 || gap < 0 ||
            gap > 1000000 || n < width)
            return 2;
        if (n != width) {
            all = windows(events, n);
            marked = windows(selected, n);
            width = n;
        }
        std::cout << n << ' ' << gap << ' ' << products(marked, all, n + gap)
                  << ' ' << products(marked, all, -n - gap) << '\n';
    }
}
