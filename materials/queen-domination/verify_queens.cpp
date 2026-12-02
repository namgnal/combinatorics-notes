// Independent verifier: try every occupancy mask on the three entire base boards.
// For every empty square, sum the occupied neighbors on its eight queen rays.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

using Mask = std::uint32_t;

bool verify(int n, int k, const std::vector<unsigned>& expected) {
    const int squares = n * n;
    const Mask limit = Mask{1} << squares;
    const Mask full = limit - 1;
    std::vector<Mask> ray(squares, 0);
    for (int row = 0; row < n; ++row) {
        for (int col = 0; col < n; ++col) {
            for (int dy = -1; dy <= 1; ++dy) {
                for (int dx = -1; dx <= 1; ++dx) {
                    if (dx == 0 && dy == 0) continue;
                    for (int y = row + dy, x = col + dx;
                         0 <= y && y < n && 0 <= x && x < n;
                         y += dy, x += dx) {
                        ray[row*n + col] |= Mask{1} << (y*n + x);
                    }
                }
            }
        }
    }
    std::vector<unsigned> histogram(squares + 1, 0);
    for (Mask occupied = 0; occupied < limit; ++occupied) {
        Mask empty = full ^ occupied;
        bool feasible = true;
        while (empty != 0) {
            int index = std::countr_zero(empty);
            if (std::popcount(occupied & ray[index]) < k) {
                feasible = false;
                break;
            }
            empty &= empty - 1;
        }
        if (feasible) ++histogram[squares - std::popcount(occupied)];
    }
    while (histogram.back() == 0) histogram.pop_back();
    std::cout << "n=" << n << ", k=" << k << ", masks=" << limit << ", histogram=";
    for (unsigned count : histogram) std::cout << ' ' << count;
    std::cout << '\n';
    return histogram == expected;
}

int main() {
    bool small = verify(3, 3, {1,9,36,84,126,44});
    bool even = verify(4, 8, {1,16,120,248,169,24});
    bool odd = verify(5, 11, {1,25,300,1488,3356,2826,702,40});
    return small && even && odd ? 0 : 1;
}
