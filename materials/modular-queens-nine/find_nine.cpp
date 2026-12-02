// Search the compact certificate classes used in the side-nine proof.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <random>
#include <stdexcept>
#include <vector>

using Rule = std::array<int, 3>;
using Transitions = std::array<std::array<unsigned, 6>, 3>;
using Pair = std::array<int, 2>;

static int coordinate(const Rule& rule, int digit, int previous) {
    int h = rule[digit];
    return digit + 3 * (((1 + h / 3) * previous + h) % 3);
}

static Transitions transitions(const Rule& rule, const std::vector<Pair>& states) {
    Transitions result{};
    for (int from = 0; from < 6; ++from) {
        for (int to = 0; to < 6; ++to) {
            int left = coordinate(rule, states[to][0], states[from][0]);
            int right = coordinate(rule, states[to][1], states[from][1]);
            int distance = std::abs(left - right);
            distance = std::min(distance, 9 - distance);
            // Since the current residues differ, distance is 1, 2, or 4.
            int index = distance == 4 ? 2 : distance - 1;
            result[index][from] |= 1U << to;
        }
    }
    return result;
}

static bool has_attacking_cycle(const std::vector<int>& ids,
                                const std::vector<Transitions>& rules) {
    for (int step = 0; step < 3; ++step) {
        for (int start = 0; start < 6; ++start) {
            unsigned reachable = 1U << start;
            for (auto id : ids) {
                unsigned next = 0;
                while (reachable) {
                    int state = std::countr_zero(reachable);
                    next |= rules[id][step][state];
                    reachable &= reachable - 1;
                }
                reachable = next;
            }
            if (reachable & (1U << start)) return true;
        }
    }
    return false;
}

static void search_cyclic(int d) {
    std::vector<Pair> states;
    for (int a = 0; a < 3; ++a)
        for (int b = 0; b < 3; ++b)
            if (a != b) states.push_back({a, b});
    std::vector<Rule> rows;
    std::vector<Transitions> rules;
    for (int i = 0; i < 6; ++i)
        for (int j = 0; j < 6; ++j)
            for (int k = 0; k < 6; ++k) {
                rows.push_back({i, j, k});
                rules.push_back(transitions(rows.back(), states));
            }
    std::mt19937 rng(59);
    std::vector<int> ids(d);
    for (int trial = 0; trial < 10000; ++trial) {
        for (int& id : ids) id = static_cast<int>(rng() % rows.size());
        if (has_attacking_cycle(ids, rules)) continue;
        std::cout << "d=" << d << ", trial " << trial << ':';
        for (int id : ids) {
            std::cout << ' ';
            for (int x : rows[id]) std::cout << x;
        }
        std::cout << '\n';
        return;
    }
    throw std::runtime_error("cyclic search exhausted");
}

using Matrix = std::array<std::array<int, 4>, 4>;

static bool excludes(const Matrix& matrix, const std::array<int, 4>& v) {
    unsigned ratios = 0;
    for (int i = 0; i < 4; ++i) {
        int image = 0;
        for (int j = 0; j < 4; ++j) image += matrix[i][j] * v[j];
        image %= 3;
        if (v[i] == 0 && image != 0) return true;
        if (v[i] != 0) ratios |= 1U << ((image * v[i]) % 3);
    }
    return ratios == 7U;
}

static void search_matrix() {
    std::vector<std::array<int, 4>> directions;
    for (int code = 1; code < 81; ++code) {
        int work = code, first_nonzero = 0;
        std::array<int, 4> v{};
        for (int& x : v) {
            x = work % 3;
            work /= 3;
            if (!first_nonzero) first_nonzero = x;
        }
        if (first_nonzero == 1) directions.push_back(v);
    }
    std::mt19937 rng(988);
    for (int trial = 0; trial < 10000; ++trial) {
        Matrix matrix;
        for (auto& row : matrix)
            for (int& x : row) x = static_cast<int>(rng() % 3);
        bool valid = true;
        for (const auto& v : directions) {
            if (!excludes(matrix, v)) { valid = false; break; }
        }
        if (!valid) continue;
        std::cout << "d=4, trial " << trial << ':';
        for (auto& row : matrix) {
            std::cout << ' ';
            for (int x : row) std::cout << x;
        }
        std::cout << '\n';
        return;
    }
    throw std::runtime_error("matrix search exhausted");
}

int main() {
    search_cyclic(3);
    search_matrix();
    search_cyclic(5);
}
