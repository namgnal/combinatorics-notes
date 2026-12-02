// Exact covering search for |A| + |B| = 15 in D_104. Requires C++20.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using Mask = std::uint64_t;
constexpr int n = 52;
constexpr Mask bit(int i) { return Mask{1} << i; }
constexpr Mask all = bit(n) - 1;

Mask shift(Mask x, int i) {
    if (!i) return x;
    return ((x << i) & all) | (x >> (n-i));
}

struct Search {
    int a_size, b_size;
    std::vector<int> a;
    std::array<Mask,n> translates{}, covering_points{};
    std::vector<std::pair<int,int>> units;
    std::uint64_t orbits = 0, nodes = 0;

    Search(int a_size, int b_size) : a_size(a_size), b_size(b_size) {
        for (int u = 1; u < n; ++u) {
            if (std::gcd(u,n) != 1) continue;
            int inverse = 1;
            while ((u*inverse)%n != 1) ++inverse;
            units.emplace_back(u,inverse);
        }
    }

    // Feasible A sets containing two points a unit apart are normalized to
    // contain (0,1). If all points are even, anchor just one at 0.
    bool canonical(Mask base, bool even) const {
        for (int origin : a) {
            for (auto [u,inverse] : units) {
                if (!even && !(base & bit((origin+inverse)%n))) continue;
                Mask image = 0;
                for (int x : a) {
                    image |= bit(((x+n-origin)*u)%n);
                    if (image > base) break;
                }
                if (image < base) return false;
            }
        }
        return true;
    }

    bool cover(Mask covered, Mask allowed, Mask b, Mask differences, int remaining) {
        ++nodes;
        int missing_count = n - std::popcount(covered);
        int overlap_budget = a_size * remaining - missing_count;
        if (overlap_budget < 0 || std::popcount(allowed) < remaining) return false;
        if (!remaining) return covered == all && differences == all;
        if (!missing_count) throw std::logic_error("unexpected early sum cover");

        // A new translate overlapping the current union more than this total
        // budget can never be part of a completed sum cover.
        Mask possible = allowed;
        for (Mask candidates = allowed; candidates; candidates &= candidates-1) {
            int x = std::countr_zero(candidates);
            if (std::popcount(covered & translates[x]) > overlap_budget) possible &= ~bit(x);
        }
        if (std::popcount(possible) < remaining) return false;

        Mask branches = 0;
        int least = n+1;
        for (Mask missing = all ^ covered; missing; missing &= missing-1) {
            int residue = std::countr_zero(missing);
            Mask ways = possible & covering_points[residue];
            int count = std::popcount(ways);
            if (count == 0) return false;
            if (count < least) {
                least = count;
                branches = ways;
            }
        }
        // In each branch choose the first selected translate covering the
        // pivot. Excluding earlier siblings prevents re-enumerating completions.
        while (branches) {
            int x = std::countr_zero(branches);
            branches &= branches-1;
            possible &= ~bit(x);
            Mask extended_differences = differences;
            for (Mask points = b; points; points &= points-1) {
                int y = std::countr_zero(points);
                extended_differences |= bit((x+n-y)%n) | bit((y+n-x)%n);
            }
            if (cover(covered | translates[x], possible, b | bit(x),
                      extended_differences, remaining-1)) return true;
        }
        return false;
    }

    bool inspect(bool even) {
        Mask base = 0, differences = 0;
        for (int x : a) base |= bit(x);
        if (!canonical(base,even)) return false;
        ++orbits;
        covering_points.fill(0);
        for (int x = 0; x < n; ++x) {
            translates[x] = shift(base,x);
            for (int y : a) covering_points[x] |= bit((x+n-y)%n);
        }
        for (int x : a) differences |= shift(base,(n-x)%n);
        return cover(base,all ^ bit(0),bit(0),differences,b_size-1);
    }

    bool generate(int first, int remaining, int stride) {
        if (!remaining) return inspect(stride==2);
        for (int x=first; x<n-(remaining-1)*stride; x+=stride) {
            a.push_back(x);
            if (generate(x+stride, remaining-1, stride)) return true;
            a.pop_back();
        }
        return false;
    }

    bool run() {
        a = {0,1};
        if (generate(2,a_size-2,1)) return true;
        // For an all-even A, both parity classes of B must cover 26 residues.
        if (a_size*(b_size/2) < n/2) return false;
        a = {0};
        return generate(2,a_size-1,2);
    }
};

int main() {
    for (int a : {6,7}) {
        Search search(a,15-a);
        bool found = search.run();
        std::cout << a << "+" << 15-a << ", orbits " << search.orbits
                  << ", nodes " << search.nodes << ", witness " << std::boolalpha << found << '\n';
        if (found) return 1;
    }
}
