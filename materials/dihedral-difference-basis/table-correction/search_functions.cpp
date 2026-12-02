// Search graph transversals in Z_b x Z_a for which every nontrivial
// cyclic shift of f has all a possible differences.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

class Search {
public:
    Search(int a, int b, unsigned seed)
        : alphabet(a), period(b), half_period(b/2), rng(seed),
          values(b), counts(half_period+1, std::vector<int>(a)) {}

    bool run(int trials) {
        for (int trial=0; trial<trials; ++trial) {
            initialize(trial);
            const int length=15000;
            for (int step=0; step<length; ++step) {
                if (missing < best_missing) {
                    best_missing=missing;
                    best_values=values;
                    if (missing==0) {
                        std::cout << alphabet << " " << period;
                        for (int value : values) std::cout << " " << value;
                        std::cout << '\n';
                        return true;
                    }
                }
                int index=rng()%period;
                int proposed=rng()%alphabet;
                int original=values[index];
                if (proposed==original) continue;
                int previous_missing=missing;
                replace(index,proposed);
                double temperature=1.3-0.99*step/length;
                if (missing>previous_missing &&
                    std::generate_canonical<double,32>(rng)>std::exp((previous_missing-missing)/temperature))
                    replace(index,original);
            }
        }
        std::cerr << "Best total number of missing shift values: " << best_missing << '\n';
        return false;
    }

private:
    int alphabet,period,half_period;
    std::mt19937 rng;
    std::vector<int> values;
    std::vector<std::vector<int>> counts;
    int missing=0, best_missing=1000000;
    std::vector<int> best_values;

    void record(int h,int left,int right,int change) {
        int difference=(left-right+alphabet)%alphabet;
        int& count=counts[h][difference];
        if (count==0) --missing;
        count+=change;
        if (count==0) ++missing;
    }

    void initialize(int trial) {
        for (int& x : values) x=rng()%alphabet;
        if (trial==0) {
            for (int i=0; i<period; ++i) values[i]=i*i%alphabet;
        } else if (trial%3 && !best_values.empty()) {
            values=best_values;
            for (int k=0; k<2+trial%5; ++k) values[rng()%period]=rng()%alphabet;
        }
        for (auto& row : counts) std::fill(row.begin(),row.end(),0);
        missing=alphabet*half_period;
        for (int i=0; i<period; ++i)
            for (int h=1; h<=half_period; ++h)
                record(h,values[(i+h)%period],values[i],1);
    }

    void replace(int index,int proposed) {
        for (int h=1; h<=half_period; ++h) {
            int left=values[(index-h+period)%period];
            int right=values[(index+h)%period];
            record(h,values[index],left,-1);
            record(h,right,values[index],-1);
            record(h,proposed,left,1);
            record(h,right,proposed,1);
        }
        values[index]=proposed;
    }
};

int main(int argc,char** argv) {
    if (argc!=5) {
        std::cerr << "usage: search_functions alphabet period trials seed\n";
        return 2;
    }
    int a=std::atoi(argv[1]), b=std::atoi(argv[2]), trials=std::atoi(argv[3]);
    if (a<2 || b<a || b>2000 || trials<1 || std::gcd(a,b)!=1) return 2;
    return Search(a,b,std::strtoul(argv[4],nullptr,10)).run(trials) ? 0 : 1;
}
