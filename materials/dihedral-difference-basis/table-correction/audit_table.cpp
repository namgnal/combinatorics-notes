// Recompute the forty difference sizes in Banakh and Gavrylkiv, Table 2.
// C++20, standard library only.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <utility>
#include <vector>

using Mask = std::uint64_t;
int modulus;
constexpr Mask one = 1;
Mask universe;

Mask translate(Mask set, int offset) {
    if (offset == 0) return set;
    return ((set << offset) & universe) | (set >> (modulus - offset));
}

std::vector<int> members(Mask set) {
    std::vector<int> elements;
    while (set) {
        elements.push_back(std::countr_zero(set));
        set &= set - 1;
    }
    return elements;
}

// All affine images of a set can be found by multiplying by a unit and rotating
// the bits. A minimum mask has a point at zero: otherwise shift right by one.
Mask canonical(Mask set, const std::vector<int>& units) {
    Mask best = universe;
    const auto points = members(set);
    for (int u : units) {
        Mask image = 0;
        for (int x : points) image |= one << ((u * x) % modulus);
        Mask origins = image;
        while (origins) {
            int first = std::countr_zero(origins);
            best = std::min(best, translate(image, (modulus - first) % modulus));
            origins &= origins - 1;
        }
    }
    return best;
}

Mask differences(Mask set) {
    Mask result = 0;
    for (int x : members(set)) result |= translate(set, (modulus-x) % modulus);
    return result;
}



struct Enumeration {
    int a_size, b_size;
    Mask a_differences;
    std::array<Mask, 64> translates{};
    Mask solution = 0;

    bool extend(Mask sums, Mask b, int gap, int last, int remaining) {
        if (std::popcount(sums) + a_size*remaining < modulus) return false;
        if (remaining == 0) {
            if ((a_differences | differences(b)) != universe) return false;
            solution = b;
            return true;
        }
        for (int x=last+gap; x<=modulus-gap*remaining; ++x) {
            if (extend(sums | translates[x], b | (one << x), gap, x, remaining-1))
                return true;
        }
        return false;
    }

    bool check(Mask a) {
        a_differences = differences(a);
        for (int x=0; x<modulus; ++x) translates[x] = translate(a,x);
        if (b_size == 1) {
            solution = one;
            return a == universe;
        }
        // Translate B so one of its shortest cyclic gaps begins at zero.
        for (int gap=1; gap<=modulus/b_size; ++gap) {
            if (extend(a | translates[gap], one | (one << gap), gap, gap, b_size-2))
                return true;
        }
        return false;
    }
};

void write_points(Mask set) {
    bool first = true;
    for (int x : members(set)) {
        if (!first) std::cout << ',';
        std::cout << x;
        first = false;
    }
}

void solve() {
    universe = (one << modulus)-1;
    std::vector<int> units;
    for (int u=1; u<=modulus; ++u) {
        if (std::gcd(u,modulus)==1) units.push_back(u);
    }
    std::vector<std::set<Mask>> representatives(2);
    representatives[1].insert(one);
    // Every affine orbit of size s is obtained by extending a representative
    // of size s-1, then canonicalizing. Search totals from smallest upwards.
    for (int total=2; total<=2*modulus; ++total) {
        for (int a=1; a<=total/2; ++a) {
            int b=total-a;
            if (a*b<modulus || b>modulus) continue;
            while (static_cast<int>(representatives.size())<=a) {
                std::set<Mask> next;
                for (Mask prior : representatives.back()) {
                    for (int x=0; x<modulus; ++x) {
                        if (!(prior & (one << x)))
                            next.insert(canonical(prior | (one << x),units));
                    }
                }
                representatives.push_back(std::move(next));
            }

            Enumeration search{};
            search.a_size = a;
            search.b_size = b;
            for (Mask first_set : representatives[a]) {
                if (!search.check(first_set)) continue;
                std::cout << modulus << ' ' << total << ' ';
                write_points(first_set);
                std::cout << ' ';
                write_points(search.solution);
                std::cout << std::endl;
                return;
            }
        }
    }
    throw std::logic_error("no basis found, even at the full-group bound");
}

int main() {
    for (modulus=1; modulus<=40; ++modulus) solve();
}
