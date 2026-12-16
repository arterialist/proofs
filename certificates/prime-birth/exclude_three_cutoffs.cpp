// Exhaustively exclude triples of fixed exact readings within the given pool.
// Standard C++20. Input is the signed-byte matrix produced by reading_tree.py.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>

namespace {
constexpr int rows = 86;
constexpr int positions = 4096;
constexpr int pairs = rows * (rows - 1) / 2;
constexpr int pair_words = (pairs + 63) / 64;
constexpr int position_words = positions / 64;
using Word = std::uint64_t;
using Columns = std::array<Word, position_words>;
static_assert(positions % 64 == 0);

signed char counts[rows][positions];
Word missed[positions][pair_words]{};
Columns separates[pairs]{};

void build_tables() {
    int pair = 0;
    for (int a = 0; a < rows; ++a) {
        for (int b = 0; b < a; ++b, ++pair) {
            for (int j = 0; j < positions; ++j) {
                if (counts[a][j] == counts[b][j]) {
                    missed[j][pair / 64] |= Word{1} << (pair % 64);
                } else {
                    separates[pair][j / 64] |= Word{1} << (j % 64);
                }
            }
        }
    }
}

// Positions k>j must distinguish every pair missed by both i and j.
// Intersect their admissible sets, stopping when the result becomes empty.
int possible_third(int i, int j) {
    Columns possible;
    const int first = (j + 1) / 64;
    possible.fill(~Word{0});
    possible[first] <<= (j + 1) % 64;
    for (int block = 0; block < pair_words; ++block) {
        Word pending = missed[i][block] & missed[j][block];
        while (pending) {
            const int pair = 64 * block + std::countr_zero(pending);
            pending &= pending - 1;
            Word any = 0;
            for (int w = first; w < position_words; ++w) {
                possible[w] &= separates[pair][w];
                any |= possible[w];
            }
            if (!any) return -1;
        }
    }
    for (int w = first; w < position_words; ++w) {
        if (possible[w]) return w * 64 + std::countr_zero(possible[w]);
    }
    return -1;
}
}  // namespace

int main() {
    if (!std::cin.read(reinterpret_cast<char*>(counts), sizeof(counts))
        || std::cin.peek() != std::char_traits<char>::eof()) {
        std::cerr << "expected the exact 86 by 4096 offset matrix on stdin\n";
        return 2;
    }
    for (const auto& row : counts) {
        for (auto x : row) if (x < -4 || x > 5) return 2;
    }
    build_tables();
    std::uint64_t checked = 0;
    for (int i = 0; i < positions - 2; ++i) {
        for (int j = i + 1; j < positions - 1; ++j) {
            const int k = possible_third(i, j);
            if (k >= 0) {
                std::cout << "distinguishing triple " << i << ' ' << j << ' ' << k << '\n';
                return 1;
            }
            ++checked;
        }
    }
    std::cout << checked << " choices of first two positions, no distinguishing triple\n";
}
