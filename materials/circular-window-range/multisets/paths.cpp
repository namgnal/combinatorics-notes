#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using Mask = std::uint32_t;
using Histogram = std::array<int,6>;
using Counts = std::map<Histogram, std::uint64_t>;

class Paths {
    int k;
    int max_sum;
    Mask all;
    std::array<int,27> word{};
    Histogram histogram{};
    bool collecting;
    std::map<Mask,Counts> short_paths;
    Counts *destination;
    Counts cycles;

    void path(int free, int finish, int pos, int state_sum, Mask available) {
        if (pos==free+finish) {
            if (collecting)
                ++short_paths[all^available][histogram];
            else {
                assert(available==0);
                ++(*destination)[histogram];
            }
            return;
        }
        const int leaving = pos < k-1 ? 0 : word[pos-k+1];
        const int lo = pos<free ? 0 : k;
        for (int d=lo; d<=k; ++d) {
            const int weight = state_sum+d;
            const Mask bit = Mask{1}<<weight;
            if ((available & bit)==0) continue;
            word[pos] = d;
            if (pos<free) ++histogram[d];
            path(free,finish,pos+1,weight-leaving,available^bit);
            if (pos<free) --histogram[d];
        }
    }
public:
    explicit Paths(int width) : k(width), max_sum(k*k),
        all((Mask{1}<<max_sum)-2) {}

    void run() {
        const int free_total = max_sum+1-2*k;
        int matched_lengths=0;
        std::uint64_t total=0;
        std::size_t short_masks=0;
        for (int a=0; a<=free_total/2; ++a) {
            const int b=free_total-a;
            short_paths.clear();
            collecting=true;
            path(a,k-1,0,0,all);
            short_masks+=short_paths.size();
            for (auto &[first_mask,first_counts]:short_paths) {
                const Mask second_mask=all^first_mask;
                Counts second_counts;
                if (a==b) {
                    auto match=short_paths.find(second_mask);
                    if (match==short_paths.end()) continue;
                    second_counts=match->second;
                } else {
                    collecting=false;
                    destination=&second_counts;
                    path(b,k-1,0,0,second_mask);
                }
                if (!second_counts.empty()) ++matched_lengths;
                for (const auto &[first,num_first]: first_counts) {
                    for (const auto &[second,num_second]:second_counts) {
                        Histogram joined{};
                        for (int d=0;d<=k;++d) joined[d]=first[d]+second[d];
                        joined[0]+=k;
                        joined[k]+=k;
                        cycles[joined]+=num_first*num_second*(a==b ? 1 : 2);
                    }
                }
            }
        }
        for (const auto &[hist,count]:cycles) {
            std::cout<<k;
            for (int d=0;d<=k;++d) std::cout<<' '<<hist[d];
            std::cout<<" : "<<count<<'\n';
            total+=count;
        }
        std::cerr<<"k="<<k<<" short masks="<<short_masks
                 <<" matched masks="<<matched_lengths
                 <<" histograms="<<cycles.size()<<" cycles="<<total<<'\n';
    }
};

int main() {
    for (int k=2;k<=5;++k) Paths(k).run();
}
