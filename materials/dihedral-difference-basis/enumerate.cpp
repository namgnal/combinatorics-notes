// Independent exhaustive enumeration for the dihedral group of order 104.
// C++20, standard library only.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <utility>
#include <vector>

using Mask = std::uint64_t;
constexpr int modulus = 52;
constexpr Mask one = 1;
constexpr Mask universe = (one << modulus) - 1;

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
    std::array<Mask, modulus> translates;
    std::uint64_t sum_covers = 0, bases = 0;

    void extend(Mask sums, Mask b, int first_gap, int last, int remaining) {
        if (std::popcount(sums) + a_size * remaining < modulus) return;
        if (remaining == 0) {
            ++sum_covers;
            if ((a_differences | differences(b)) == universe) ++bases;
            return;
        }
        // The wrap-around gap must also be at least first_gap.
        for (int x = last + first_gap; x <= modulus - first_gap * remaining; ++x) {
            extend(sums | translates[x], b | (one << x), first_gap, x, remaining-1);
        }
    }

    void check(Mask a) {
        a_differences = differences(a);
        for (int x = 0; x < modulus; ++x) translates[x] = translate(a, x);
        // Independently translate B so that a shortest cyclic gap begins at 0.
        // This visits at least one translate of any candidate B.
        for (int gap = 1; gap <= modulus/b_size; ++gap) {
            extend(a | translates[gap], one | (one << gap), gap, gap, b_size-2);
        }
    }
};

int main() {
    std::vector<int> units;
    for (int u=1; u<modulus; ++u) if (std::gcd(u,modulus)==1) units.push_back(u);
    std::set<Mask> representatives{one};
    for (int size=2; size<=7; ++size) {
        std::set<Mask> next;
        for (Mask set : representatives) {
            for (int x=0; x<modulus; ++x) {
                if (!(set & (one << x))) next.insert(canonical(set | (one << x), units));
            }
        }
        representatives = std::move(next);
        std::cout << "size " << size << ", affine orbits " << representatives.size() << std::endl;
        if (size >= 6) {
            Enumeration counts{};
            counts.a_size = size;
            counts.b_size = 15 - size;
            for (Mask set : representatives) counts.check(set);
            std::cout << "split " << size << "+" << counts.b_size
                      << ", rooted sum covers " << counts.sum_covers
                      << ", difference bases " << counts.bases << std::endl;
            if (counts.bases) return 1;
        }
    }
}
