// Literal deletion and refit versus two scans of the same sorted observations.
// Reads one raw HTRU_2.csv on standard input. C++17, assertions enabled.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

using Row = std::array<double,9>;
struct Group {
    int neg, pos;
};
using Errors = std::array<int,4>;  // FP and FN for left, then right

static std::vector<Group> tabulate(const std::vector<Row>& data, int col, int sign) {
    std::vector<std::pair<double,int>> records;
    for (const auto& r:data) records.emplace_back(sign*r[col], int(r[8]));
    std::sort(records.begin(),records.end());
    std::vector<Group> out;
    double old = 0;
    for (const auto& [x,y]:records) {
        if (out.empty() || x != old) out.push_back({0,0});
        (y ? out.back().pos:out.back().neg)++;
        old = x;
    }
    return out;
}

static Errors direct(const std::vector<Group>& g, int fn) {
    Errors e = {};
    // Empty groups at a removed score leave both cuts as possibilities.
    const int m = int(g.size());
    for (int i=0; i<m; ++i) {
        for (int y=0; y<=1; ++y) {
            const int how_many = y ? g[i].pos:g[i].neg;
            for (int repeat=0; repeat<how_many; ++repeat) {
                int a=0,b=0,best=0,cost=0;
                for (int j=0; j<m; ++j) {
                    const int pos = g[j].pos - int(j == i && y == 1);
                    const int neg = g[j].neg - int(j == i && y == 0);
                    cost += fn*pos-neg;
                    if (cost < best) a=j+1;
                    if (cost <= best) { b=j+1; best=cost; }
                }
                e[y] += int((a <= i) != y);
                e[2+y] += int((b <= i) != y);
            }
        }
    }
    return e;
}

static Errors fast(const std::vector<Group>& g, int fn) {
    int a=0,b=0,low=0;
    for (auto t:g) {
        a += t.neg;
        b += fn*t.pos-t.neg;
        low=std::min(low,b);
    }
    b=0;
    int pass=0;
    Errors out = {};
    auto visit = [&]() {
        if (b-low <= 1) out[0]=std::max(a,out[0]);
        if (b-low < fn) out[1]=std::max(pass,out[1]);
        if (b-low < 1) out[2]=std::max(a,out[2]);
        if (b-low <= fn) out[3]=std::max(pass,out[3]);
    };
    visit();
    for (auto t:g) {
        a-=t.neg;
        pass+=t.pos;
        b+=fn*t.pos-t.neg;
        visit();
    }
    return out;
}

int main() {
#ifdef NDEBUG
    return 1;
#endif
    std::string line;
    std::vector<Row> data;
    while (std::getline(std::cin,line)) {
        if (line.empty()) continue;
        std::replace(line.begin(),line.end(),',',' ');
        std::istringstream in(line);
        Row r;
        for (double& v:r) if (!(in>>v)) return 2;
        assert(r[8]==0 || r[8]==1);
        data.push_back(r);
    }
    assert(!data.empty());
    using Time = std::chrono::steady_clock;
    std::array<int,8> signs = {-1,-1,1,1,1,1,-1,-1};
    std::cout << "column,fn,groups,fp_left,fn_left,fp_right,fn_right,slow_ms,fast_ms\n";
    for (int col=0; col<8; ++col) {
        auto g=tabulate(data,col,signs[col]);
        for (int fn:{1,10}) {
            auto start=Time::now();
            Errors slow=direct(g,fn);
            auto mid=Time::now();
            Errors (*volatile scan)(const std::vector<Group>&, int) = &fast;
            volatile int sum=0;
            for (int j=0; j<64; ++j) {
                auto test=scan(g,fn);
                assert(slow==test);
                sum = sum+test[j%4];
            }
            auto stop=Time::now();
            std::cout << col+1 << ',' << fn << ',' << g.size();
            for (int v:slow) std::cout << ',' << v;
            std::cout << ',' << std::chrono::duration<double,std::milli>(mid-start).count();
            std::cout << ',' << std::chrono::duration<double,std::milli>(stop-mid).count()/64 << '\n';
        }
    }
}
