#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using Histogram = std::vector<int>;

class Enumerator {
    int k, n;
    std::vector<int> digit;
    std::map<Histogram,std::uint64_t> counts;
    void extend(int pos, int max_start, int last_sum, std::uint64_t seen) {
        if (pos == n+k-1) {
            Histogram histogram(k+1);
            for (int i=0; i<n; ++i) ++histogram[digit[i]];
            ++counts[histogram];
            return;
        }
        int low=0, high=k;
        if (pos >= n) high=0;
        else if (pos >= max_start && pos < max_start+k) low=k;
        for (int a=low; a<=high; ++a) {
            int weight=last_sum-digit[pos-k]+a;
            std::uint64_t bit=std::uint64_t{1} << weight;
            if (!(seen & bit)) {
                digit[pos]=a;
                extend(pos+1,max_start,weight,seen|bit);
            }
        }
    }
public:
    explicit Enumerator(int width):k(width),n(k*k+1),digit(n+k-1,0){}
    void run(){
        for(int p=k;p<=n-k;++p) extend(k,p,0,1);
        std::uint64_t total=0;
        for (const auto& [hist,count]:counts) {
            std::cout<<k;
            for (int v:hist) std::cout<<' '<<v;
            std::cout<<" : "<<count<<'\n';
            total+=count;
        }
        std::cerr<<"k="<<k<<" histograms="<<counts.size()<<" oriented anchored words="<<total<<'\n';
    }
};
int main(){ for (int k=2;k<=5;++k) Enumerator(k).run(); }
