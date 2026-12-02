// Integer transfer certificates for closed and cut L-tromino strips.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Wide = unsigned __int128;
using Counts = std::vector<Wide>;

std::string decimal(Wide value) {
    std::string result;
    do {
        result += static_cast<char>('0' + value % 10);
        value /= 10;
    } while (value);
    std::reverse(result.begin(), result.end());
    return result;
}

class ClosedStrip {
    unsigned width;
    std::size_t size;
    Counts next, after_two, after_three;

public:
    explicit ClosedStrip(unsigned w)
        : width(w), size(std::size_t(1) << w),
          next(size), after_two(size), after_three(size) {}

    // Process a pair of adjacent physical columns from one end of the strip
    // to the other. A bit in 'current' marks a square already filled.
    void apply(Counts& current) {
        for (unsigned row = 0; row < width; ++row) {
            const std::size_t bit = std::size_t(1) << row;
            for (std::size_t start = 0; start < size; start += 2 * bit)
                for (std::size_t i = start; i < start + bit; ++i)
                    next[i] += current[i + bit];

            if (row + 1 < width) {
                for (std::size_t start = 0; start < size; start += 4 * bit) {
                    for (std::size_t i = start; i < start + bit; ++i) {
                        after_two[i + bit] += current[i];
                        after_two[i + 2 * bit] += current[i];
                        after_two[i + 3 * bit] += current[i + bit] + current[i + 2 * bit];
                    }
                }
            }

            if (row + 2 < width)
                for (std::size_t start = 0; start < size; start += 8 * bit)
                    for (std::size_t i = start; i < start + bit; ++i)
                        after_three[i + 7 * bit] += 2 * current[i];

            current.swap(next);
            next.swap(after_two);
            after_two.swap(after_three);
            std::fill(after_three.begin(), after_three.end(), 0);
        }
    }
};

class CutStrip {
    ClosedStrip closed;
    unsigned width, p, q;
    Counts partial, total;

public:
    CutStrip(unsigned w, unsigned numerator, unsigned denominator)
        : closed(w), width(w), p(numerator), q(denominator),
          partial(std::size_t(1) << w), total(partial.size()) {}

    // Scale each column by (pq)^2. At either edge, absence of a fragment
    // costs pq, a singleton costs p^2 and a longitudinal dimer costs q^2.
    void apply(Counts& current) {
        const std::size_t edges[] = {1, std::size_t(1) << (width - 1)};
        std::fill(total.begin(), total.end(), 0);
        for (unsigned dimers = 0; dimers < 4; ++dimers) {
            std::copy(current.begin(), current.end(), partial.begin());
            std::size_t tips = 0;
            for (unsigned side = 0; side < 2; ++side) {
                const std::size_t bit = edges[side];
                const bool place_dimer = (dimers >> side) & 1;
                if (place_dimer) tips |= bit;
                for (std::size_t start = 0; start < current.size(); start += 2 * bit) {
                    for (std::size_t i = start; i < start + bit; ++i) {
                        if (place_dimer) {
                            partial[i + bit] = partial[i] * q * q;
                            partial[i] = 0;
                        } else {
                            partial[i + bit] = partial[i + bit] * p * q + partial[i] * p * p;
                            partial[i] *= p * q;
                        }
                    }
                }
            }
            closed.apply(partial);
            for (std::size_t i = 0; i < current.size(); ++i)
                if ((i & tips) == 0) total[i | tips] += partial[i];
        }
        total.swap(current);
    }
};

unsigned rescale(Counts& v, unsigned bits, bool keep_positive) {
    Wide maximum = *std::max_element(v.begin(), v.end());
    unsigned shift = 0;
    while ((maximum >> shift) >= (Wide(1) << bits)) ++shift;
    for (auto& x : v) {
        x >>= shift;
        if (keep_positive && x == 0) x = 1;
    }
    return shift;
}

void lower_bound(unsigned width, unsigned rounds) {
    ClosedStrip strip(width);
    Counts v(std::size_t(1) << width);
    v[0] = Wide(1) << 48;
    for (unsigned n = 0; n < 3 * rounds; ++n) {
        strip.apply(v);
        rescale(v, 48, false);
    }
    if (!v[0]) throw std::runtime_error("empty profile absent");

    Counts u = v;
    unsigned shifts = 0;
    for (unsigned n = 0; n < 3; ++n) {
        strip.apply(u);
        shifts += rescale(u, 48, false);
    }
    Wide numerator = u[0], denominator = v[0];
    for (std::size_t i = 0; i < v.size(); ++i) {
        if (v[i] && u[i] * denominator < v[i] * numerator) {
            numerator = u[i];
            denominator = v[i];
        }
    }
    std::cout << decimal(numerator) << ' ' << decimal(denominator) << ' ' << shifts << '\n';
}

void upper_bound(unsigned width, unsigned rounds, unsigned p, unsigned q) {
    CutStrip cut(width, p, q);
    Counts v(std::size_t(1) << width, Wide(1) << 41);
    for (unsigned n = 0; n < rounds; ++n) {
        cut.apply(v);
        rescale(v, 42, true);
    }

    Counts u = v;
    cut.apply(u);
    Wide maximum = 0;
    for (std::size_t i = 0; i < v.size(); ++i)
        maximum = std::max(maximum, (u[i] + v[i] - 1) / v[i]);
    std::cout << decimal(maximum) << ' ' << p*p*q*q << '\n';
}

template<class Transfer> void dump(Transfer& transfer, unsigned width) {
    const std::size_t size = std::size_t(1) << width;
    for (std::size_t input = 0; input < size; ++input) {
        Counts v(size);
        v[input] = 1;
        transfer.apply(v);
        for (std::size_t output = 0; output < size; ++output)
            if (v[output]) std::cout << input << ' ' << output << ' ' << decimal(v[output]) << '\n';
    }
}

int main(int argc, char** argv) {
    if (argc < 3) return 1;
    const std::string mode(argv[1]);
    const auto width = std::stoul(argv[2]);
    if (width < 2 || width > 22) return 1;
    if ((mode == "closed-matrix" || mode == "cut-matrix") && width > 7) return 1;

    if (mode == "closed-matrix" && argc == 3) {
        ClosedStrip strip(width);
        dump(strip, width);
        return 0;
    }
    if (mode == "cut-matrix" && argc == 5) {
        auto p = std::stoul(argv[3]), q = std::stoul(argv[4]);
        if (p < 1 || q < 1 || std::max(p,q) > 24) return 1;
        CutStrip cut(width, p, q);
        dump(cut, width);
        return 0;
    }
    if (argc < 4) return 1;
    const auto rounds = std::stoul(argv[3]);
    if (!rounds || rounds > 1000) return 1;
    if (mode == "lower" && argc == 4) {
        lower_bound(width, rounds);
        return 0;
    }
    if (mode == "upper" && argc == 6) {
        const auto p = std::stoul(argv[4]), q = std::stoul(argv[5]);
        if (p < 1 || q < 1 || std::max(p,q) > 24) return 1;
        upper_bound(width, rounds, p, q);
        return 0;
    }
    return 1;
}
