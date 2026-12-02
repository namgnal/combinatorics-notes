// Deterministic min-conflicts search for the side-12 transversal certificates.
// Build with C++17. Run once for each dimension 3, 4, and 5.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <random>
#include <stdexcept>
#include <vector>

using Point = std::array<int, 5>;

class Search {
    const int dimension;
    const int part_count;
    const int part_size;
    const int vertex_count;
    std::mt19937 rng;
    std::vector<Point> coordinates;
    std::vector<std::vector<int>> parts;
    std::vector<Point> offsets;
    std::vector<std::vector<int>> neighbors;
    std::vector<int> penalties, chosen, last_move;

    static int power(int base, int exp) {
        int result = 1;
        while (exp--) result *= base;
        return result;
    }

    void build_board() {
        for (int x = 0; x < vertex_count; ++x) {
            int remaining = x, part = 0, first_distance = 0;
            bool attack = true;
            for (int j = 0; j < dimension; ++j) {
                const int a = coordinates[x][j] = remaining % 12;
                remaining /= 12;
                const int distance = std::min(a, 12 - a);
                if (distance && first_distance && distance != first_distance)
                    attack = false;
                if (distance) first_distance = distance;
            }
            for (int j = dimension - 1; j >= 0; --j)
                part = 4 * part + coordinates[x][j] % 4;
            parts[part].push_back(x);
            if (part && attack) offsets.push_back(coordinates[x]);
        }
    }

    const std::vector<int>& adjacent(int x) {
        auto& list = neighbors[x];
        if (!list.empty()) return list;
        list.reserve(offsets.size());
        for (const Point& offset : offsets) {
            int y = 0;
            for (int j = dimension - 1; j >= 0; --j) {
                const int a = coordinates[x][j] + offset[j];
                y = 12 * y + (a >= 12 ? a - 12 : a);
            }
            list.push_back(y);
        }
        return list;
    }

    int initial_state() {
        int cost = 0;
        std::fill(penalties.begin(), penalties.end(), 0);
        std::fill(last_move.begin(), last_move.end(), -100);
        for (int part = 0; part < part_count; ++part) {
            int x = chosen[part] = parts[part][rng() % part_size];
            cost += penalties[x];
            for (int y : adjacent(x)) ++penalties[y];
        }
        return cost;
    }

    int pick_part(int iteration) {
        const int first = rng() % part_count;
        int selected = -1, largest = -1;
        for (int k = 0; k < part_count; ++k) {
            const int part = (first + k) % part_count;
            const int conflicts = penalties[chosen[part]];
            if (conflicts && last_move[part] + 2 < iteration && rng() % 6 == 0)
                return part;
            if (conflicts > largest) {
                largest = conflicts;
                selected = part;
            }
        }
        return selected;
    }

    int pick_vertex(int part) {
        int best = -1, score = vertex_count, ties = 0;
        for (int x : parts[part]) {
            if (x == chosen[part]) continue;
            if (penalties[x] < score) {
                score = penalties[x];
                best = x;
                ties = 1;
            } else if (penalties[x] == score && rng() % ++ties == 0) {
                best = x;
            }
        }
        if (rng() % 17 == 0) return parts[part][rng() % part_size];
        return best;
    }

public:
    Search(int d, unsigned seed)
        : dimension(d), part_count(power(4, d)), part_size(power(3, d)),
          vertex_count(power(12, d)), rng(seed), coordinates(vertex_count),
          parts(part_count), neighbors(vertex_count), penalties(vertex_count),
          chosen(part_count), last_move(part_count) {
        build_board();
    }

    void run() {
        for (int trial = 0; trial < 3; ++trial) {
            int cost = initial_state();
            for (int i = 0; i < 3000000; ++i) {
                if (!cost) {
                    std::cerr << "dimension " << dimension << ", trial "
                              << trial << ", iteration " << i << '\n';
                    const char digits[] = "0123456789AB";
                    for (int x : chosen) {
                        for (int j = 0; j < dimension; ++j)
                            std::cout << digits[coordinates[x][j]];
                        std::cout << '\n';
                    }
                    return;
                }
                const int part = pick_part(i);
                const int old = chosen[part], next = pick_vertex(part);
                cost += penalties[next] - penalties[old];
                last_move[part] = i;
                chosen[part] = next;
                for (int y : adjacent(old)) --penalties[y];
                for (int y : adjacent(next)) ++penalties[y];
            }
        }
        throw std::runtime_error("Search exhausted");
    }
};

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    const int dimension = std::atoi(argv[1]);
    if (dimension < 3 || dimension > 5) return 1;
    const unsigned seeds[] = {41, 22, 35};
    Search(dimension, seeds[dimension - 3]).run();
}
