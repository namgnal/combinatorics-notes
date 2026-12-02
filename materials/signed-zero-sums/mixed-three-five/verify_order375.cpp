// Compile with c++ -O3 -std=c++17 verify_order375.cpp -o verify375
// The group is C3 x C5^3. The induction invariant is the full signed span.
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

constexpr int size = 375;
using Word = std::array<int,4>;
using Span = std::array<bool,size>;
std::array<int,size> inverse_id;
std::array<std::array<int,size>,size> sum_id;
std::vector<int> candidates;
std::array<std::uint64_t,9> calls{};
constexpr Word modulus = {3,5,5,5};

int encode(Word g) {
    return ((g[0]*5 + g[1])*5 + g[2])*5 + g[3];
}

Word decode(int id) {
    Word g;
    for (int j = 3; j >= 0; --j) {
        g[j] = id % modulus[j];
        id /= modulus[j];
    }
    return g;
}

void initialize() {
    for (int a = 0; a < size; ++a) {
        auto ga = decode(a);
        Word inverse;
        for (int j = 0; j < 4; ++j) inverse[j] = (modulus[j]-ga[j]) % modulus[j];
        inverse_id[a] = encode(inverse);
        for (int b = 0; b < size; ++b) {
            auto gb = decode(b);
            Word sum;
            for (int j = 0; j < 4; ++j) sum[j] = (ga[j]+gb[j]) % modulus[j];
            sum_id[a][b] = encode(sum);
        }
    }
}

Span add_term(const Span& span, int term) {
    Span enlarged = span;
    for (int h = 0; h < size; ++h) {
        if (!span[h]) continue;
        enlarged[sum_id[h][term]] = true;
        enlarged[sum_id[h][inverse_id[term]]] = true;
    }
    return enlarged;
}

bool extend(const Span& span, int first, int remaining) {
    ++calls[8-remaining];
    for (int i = first; i+remaining <= static_cast<int>(candidates.size()); ++i) {
        int g = candidates[i];
        if (span[g]) continue;
        if (remaining == 1 || extend(add_term(span,g),i+1,remaining-1)) return true;
    }
    return false;
}

int main() {
    initialize();
    for (int num_zero = 0; num_zero <= 3; ++num_zero) {
        std::array<int,3> basis;
        Span span{};
        span[0] = true;
        for (int j = 0; j < 3; ++j) {
            Word g{};
            g[0] = j < num_zero ? 0 : 1;
            g[1+j] = 1;
            basis[j] = encode(g);
            span = add_term(span,basis[j]);
        }
        candidates.clear();
        for (int i = 1; i < size; ++i) {
            if (i > inverse_id[i]) continue;
            bool is_basis_term = false;
            for (int g : basis) {
                if (g == i || inverse_id[g] == i) is_basis_term = true;
            }
            if (!is_basis_term) candidates.push_back(i);
        }
        if (extend(span,0,5)) {
            std::cout << "Found a length-eight sequence\n";
            return 1;
        }
        std::cout << "Excluded profile with " << num_zero << " zero C3 labels\n";
    }
    for (int depth = 3; depth <= 7; ++depth) {
        std::cout << "Depth " << depth << " visited " << calls[depth] << " nodes\n";
    }
}
