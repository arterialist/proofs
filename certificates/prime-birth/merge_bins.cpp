// Build the averaged bin-merge observations from every alignment separately.
// Input text: D N, then N chronological pairs tick marked (0 or 1).
// Output per edge: child width, parent width, two integer sums over offsets.
// Use clang++ -O3 -std=c++17. The signed counts fit for the stated data.
#include <cassert>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <vector>

using I = std::int64_t;

struct Event {
    int tick;
    int marked;
};

struct Pair {
    I first = 0;
    I second = 0;
};

Pair measure(const std::vector<Event>& events, int h, int k) {
    assert(k % h == 0 && h < k);
    Pair total;
    for (int origin = 0; origin < k; ++origin) {
        int current = -1;
        int parent = -1;
        int past_all = 0, past_marked = 0;
        int child_all = 0, child_marked = 0;
        auto flush = [&]() {
            total.first += I(past_marked) * child_all;
            total.second += I(past_all) * child_marked;
            past_all += child_all;
            past_marked += child_marked;
            child_all = child_marked = 0;
        };
        for (const auto& event : events) {
            int t = event.tick + origin;
            int c = t / h;
            if (c != current) {
                flush();
                int p = t / k;
                if (p != parent) {
                    past_all = past_marked = 0;
                    parent = p;
                }
                current = c;
            }
            ++child_all;
            child_marked += event.marked;
        }
        flush();
    }
    return total;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int D, n;
    if (!(std::cin >> D >> n) || D < 2 || D > 256 || n < 0 || n > 10000000)
        return 2;
    std::vector<Event> events(static_cast<std::size_t>(n));
    int last = 0;
    for (auto& e : events) {
        if (!(std::cin >> e.tick >> e.marked) ||
                e.tick < last || e.tick > 2000000000 ||
                (e.marked != 0 && e.marked != 1))
            return 2;
        last = e.tick;
    }
    for (int k = 2; k <= D; ++k) {
        int p = 2;
        while (k % p) ++p;
        int h = k / p;
        Pair sums = measure(events, h, k);
        std::cout << h << " " << k << " " << sums.first << " "
                  << sums.second << '\n';
    }
}
