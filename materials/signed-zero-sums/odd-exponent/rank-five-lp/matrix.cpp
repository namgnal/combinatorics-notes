// Fourier transform for scalar orbits of Lee compositions in F_7^13.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

constexpr int length = 13;
using Composition = std::array<int, 3>;
using Residues = std::array<std::int64_t, 7>;
using Polynomial = std::map<Composition, Residues>;

Composition representative(Composition c) {
    Composition clockwise{c[2], c[0], c[1]};
    Composition counterclockwise{c[1], c[2], c[0]};
    return std::min({c, clockwise, counterclockwise});
}

// Adjoin one coordinate x. Choose the corresponding y coordinate to be
// 0 or one of ±1, ±2, ±3; accumulate the exponent x*y of the seventh root.
Polynomial append_coordinate(const Polynomial& current, int x) {
    Polynomial next;
    for (const auto& [composition, counts] : current) {
        for (int y = 0; y <= 3; ++y) {
            Composition target = composition;
            if (y != 0) {
                ++target[y - 1];
            }
            auto& destination = next[target];
            int phase = (x * y) % 7;
            for (int r = 0; r < 7; ++r) {
                destination[(r + phase) % 7] += counts[r];
                if (y != 0) {
                    destination[(r + 7 - phase) % 7] += counts[r];
                }
            }
        }
    }
    return next;
}

int main() {
    std::map<Composition, unsigned> index;
    for (int a = 0; a <= length; ++a) {
        for (int b = 0; a + b <= length; ++b) {
            for (int c = 0; a + b + c <= length; ++c) {
                Composition orbit{a, b, c};
                if (representative(orbit) == orbit) {
                    index.emplace(orbit, index.size());
                }
            }
        }
    }

    for (const auto& entry : index) {
        const auto& x = entry.first;
        Polynomial current;
        current[Composition{}][0] = 1;
        std::array<int, 4> copies{length - x[0] - x[1] - x[2], x[0], x[1], x[2]};
        for (int symbol = 0; symbol <= 3; ++symbol) {
            for (int repeat = 0; repeat < copies[symbol]; ++repeat) {
                current = append_coordinate(current, symbol);
            }
        }

        std::vector<Residues> combined(index.size());
        for (const auto& [composition, counts] : current) {
            auto& orbit = combined[index.at(representative(composition))];
            for (int r = 0; r < 7; ++r) {
                orbit[r] += counts[r];
            }
        }

        std::cout << x[0] << ' ' << x[1] << ' ' << x[2];
        for (const auto& counts : combined) {
            if (!std::all_of(counts.begin() + 1, counts.end(),
                             [&](auto count) { return count == counts[1]; })) {
                throw std::logic_error("Scalar orbit is not Galois invariant");
            }
            // The six nontrivial seventh roots sum to -1.
            std::cout << ' ' << counts[0] - counts[1];
        }
        std::cout << '\n';
    }
}
