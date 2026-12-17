// Exact integer frequencies and a smoothly truncated cosine integral.
// Called by same_pitch.py. Compile with a C++17 compiler, without fast-math.
#include <algorithm>
#include <cstdlib>
#include <string>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

namespace {
using Integer = std::int64_t;
using Size = std::size_t;
constexpr double pi = 3.14159265358979323846;
constexpr double inner = 28;
constexpr double outer = 48;

struct Term {
    Integer product;
    double coefficient;
};

struct Sum {
    double total = 0, correction = 0;
    void add(double v) {
        const double y = v - correction;
        const double t = total + y;
        correction = (t - total) - y;
        total = t;
    }
};

Integer times(Integer a, Integer b) {
    if (a <= 0 || b <= 0 || a > std::numeric_limits<Integer>::max() / b)
        throw std::overflow_error("product outside the checked integer range");
    return a * b;
}

// Enumerate nondecreasing factor lists, including the multinomial coefficient.
void generate(std::vector<Term>& out, const std::vector<Term>& primes,
              int left, Size start, int run, Integer product, double weight) {
    if (!left) {
        out.push_back({product, weight});
        return;
    }
    for (Size i = start; i < primes.size(); ++i) {
        const int mult = i == start ? run + 1 : 1;
        const auto& p = primes[i];
        generate(out, primes, left - 1, i, mult, times(product, p.product),
                 weight * p.coefficient * left / mult);
    }
}

std::vector<Term> read_band() {
    Size n;
    std::cin >> n;
    std::vector<Term> data(n);
    for (auto& x : data) {
        // The edges of a smooth bump can include subnormal doubles.
        std::string number;
        std::cin >> x.product >> number;
        char* end = nullptr;
        x.coefficient = std::strtod(number.c_str(), &end);
        if (end != number.c_str() + number.size() || !std::isfinite(x.coefficient))
            throw std::runtime_error("invalid coefficient");
    }
    return data;
}

// The real transform of the normalized sixteenth power of a sine.
// Cancel the closest removable singularity before any floating division.
double kernel(double z) {
    const int near = int(z + 0.5);
    const double t = z - near;
    const double sign = near % 2 ? -1.0 : 1.0;
    const double sinc = t == 0 ? 1 : std::sin(pi*t)/(pi*t);
    double value = sign * sinc * std::cos(3*pi*z);
    if (near == 0) {
        // sinc(z) is already included.
    } else if (near <= 8) {
        value *= -near * near / (z * (near + z));
    } else {
        value *= t/z;
    }
    for (int j = 1; j <= 8; ++j)
        if (j != near) value *= (j*j)/((j-z)*(j+z));
    return value;
}

void report(const std::vector<Term>& a, const std::vector<Term>& b,
            double scale, bool same) {
    Sum main, extra;
    Size count = 0, start = 0;
    // Guard the prefilter, then impose the exact floating cutoff on z.
    const double maxratio = std::expm1(2*pi*(outer + 0.01)/scale);
    for (Size i = 0; i < a.size(); ++i) {
        const Integer x = a[i].product;
        if (same) start = i + 1;
        else while (start < b.size() && x - b[start].product > maxratio*b[start].product)
            ++start;
        for (Size j = start; j < b.size(); ++j) {
            const Integer y = b[j].product;
            if (y - x > maxratio*x) break;
            if (y == x) throw std::runtime_error("unexpected equal products");
            // Subtract in integer arithmetic before dividing, even for x > 2^53.
            const double z = scale/(2*pi) * std::log1p(double(std::abs(y-x))/std::min(x,y));
            if (z > outer) continue;
            const double v = a[i].coefficient * b[j].coefficient * kernel(z);
            (z <= inner ? main : extra).add(v);
            ++count;
        }
    }
    const double mult = same ? 2 : 1;
    std::cout << count << ' ' << -mult*(main.total + extra.total)
              << ' ' << std::abs(mult*extra.total) << '\n';
}
} // namespace

int main() {
    std::cin.exceptions(std::ios::badbit | std::ios::failbit);
    std::cout << std::setprecision(17);
    int groups;
    double height;
    std::cin >> groups >> height;
    std::vector<std::vector<Term>> rows(groups);
    for (auto& row : rows) {
        int power;
        Size expected;
        std::cin >> power >> expected;
        row.reserve(expected);
        const auto p = read_band();
        if (power) {
            generate(row, p, power, 0, 0, 1, 1.);
        } else {
            const auto q = read_band();
            for (auto x : p)
                for (auto y : q)
                    row.push_back({times(x.product, y.product), x.coefficient * y.coefficient});
        }
        if (row.size() != expected) throw std::runtime_error("wrong product count");
        std::sort(row.begin(), row.end(), [](const Term& a, const Term& b) {
            return a.product < b.product;
        });
        Sum diagonal, norm;
        for (const auto& x : row) {
            diagonal.add(x.coefficient * x.coefficient);
            norm.add(std::abs(x.coefficient));
        }
        std::cout << diagonal.total << ' ' << norm.total << '\n';
    }
    for (int i = 0; i < groups; ++i)
        for (int j = i; j < groups; ++j) report(rows[i], rows[j], height, i == j);
}
