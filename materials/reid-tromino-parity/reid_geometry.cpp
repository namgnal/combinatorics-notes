// Independent F2 transfer, obtained by placing actual L trominoes at the
// next unfilled cell of a row. Build: c++ -O3 -std=c++17 reid_geometry.cpp -o /tmp/reid-check
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
#ifdef __BMI2__
#include <immintrin.h>
#endif

using Word = std::uint64_t;
using Vec = std::vector<Word>;
constexpr Word alternate = 0x5555555555555555ULL;

Word extract_even(Word v) {
#ifdef __BMI2__
    return _pext_u64(v, alternate);
#else
    v &= alternate;
    v = (v | (v >> 1)) & 0x3333333333333333ULL;
    v = (v | (v >> 2)) & 0x0f0f0f0f0f0f0f0fULL;
    v = (v | (v >> 4)) & 0x00ff00ff00ff00ffULL;
    v = (v | (v >> 8)) & 0x0000ffff0000ffffULL;
    return (v | (v >> 16)) & 0xffffffffULL;
#endif
}

class Geometry {
    const unsigned width;
    const std::size_t words;
    Vec cur, out;
public:
    explicit Geometry(unsigned w):
        width(w), words(std::size_t(1) << (w - 6)), cur(2*words), out(2*words) {
        cur[0] = 1;
    }
    const Vec& profile() const { return cur; }
    void row() {
        for (unsigned col = 0; col < width; ++col) {
            std::fill(out.begin(), out.end(), 0);
            for (std::size_t i = 0; i < words; ++i) {
                // Split masks according as current cell is filled or empty;
                // then drop that cell from the sliding window.
                Word a = cur[2*i], b = cur[2*i+1];
                Word filled = extract_even(a >> 1) | (extract_even(b >> 1) << 32);
                Word empty = extract_even(a) | (extract_even(b) << 32);
                out[i] ^= filled;
                if (col + 1 < width) {
                    // Relative offsets before removing current cell:
                    // {0,1,width+1}, {0,1,width}, {0,width,width+1}.
                    Word with_right = (empty & alternate) << 1;
                    out[i + words] ^= with_right;
                    if (i < words/2) {
                        out[i + words/2] ^= with_right;
                        out[i + words + words/2] ^= empty;
                    }
                }
                if (col > 0 && i < words/4) {
                    // Fourth orientation: {0,width-1,width}.
                    out[i + 3*words/4] ^= empty;
                }
            }
            cur.swap(out);
        }
        if (std::any_of(cur.begin()+words, cur.end(), [](Word x){return x != 0;}))
            throw std::runtime_error("profile crosses more than one row");
    }
};

const std::map<int,std::vector<int>> relations = {
    {10,{5,11}}, {12,{4,8}},
    {20,{10,16,40,58,64,76,82,88,94,100}},
    {24,{34,40,42,52,58,60,64,72,78,80,82,84,92,94,96,98,100,106,108,112}}
};

std::vector<Vec> profiles(int w, int m, int length) {
    Geometry strip(w);
    const std::vector<int>& exponents = relations.at(w);
    const int degree = exponents.back();
    const std::size_t words = (std::size_t(1) << m) / 64;
    Vec identity((std::size_t(1) << w)/64);
    std::vector<Vec> rows;
    for (int n = 0; n <= degree; ++n) {
        const Vec& full = strip.profile();
        if (std::binary_search(exponents.begin(), exponents.end(), n))
            for (std::size_t k = 0; k < identity.size(); ++k) identity[k] ^= full[k];
        if (n < degree) {
            rows.emplace_back(full.begin(), full.begin()+words);
            strip.row();
        }
    }
    if (std::any_of(identity.begin(), identity.end(), [](Word x){return x != 0;}))
        throw std::runtime_error("non-zero residual for width "+std::to_string(w));
    for (int n = degree; n <= length; ++n) {
        Vec row(words);
        for (int e: exponents) if (e != degree) {
            const Vec& old = rows[n-degree+e];
            for (std::size_t j=0; j<words; ++j) row[j] ^= old[j];
        }
        rows.push_back(std::move(row));
    }
    return rows;
}

int main(int argc, char** argv) {
    for (int arg=1; arg<argc; ++arg) {
        int m=std::stoi(argv[arg]);
        int length=relations.at(m).back()*relations.at(2*m).back();
        auto a=profiles(m,m,length), b=profiles(2*m,m,length);
        int size=1<<m;
        for (int n=1;n<=length;++n) {
            int parity=0;
            for (int x=0; x<size; ++x) {
                int other=size-1-x;
                parity ^= (a[n-1][x/64] >> (x%64)) & (b[n][other/64] >> (other%64)) & 1;
            }
            if(parity) throw std::runtime_error("odd result at n="+std::to_string(n));
        }
        std::cout<<"Geometry check passed for m="<<m<<", n=1.."<<length
                 <<" and both full-vector identities.\n";
    }
}
