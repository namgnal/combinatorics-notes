#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

class Permutations {
    int k,n,low;
    std::vector<int> p;
    std::map<std::vector<int>,std::uint64_t> spectra;
    void search(int i,std::uint64_t used) {
        if (i==n) {
            std::vector<int> h(k+1,0);
            for(int start=0;start<n;++start) {
                int sum=0;
                for(int j=0;j<k;++j) sum+=p[(start+j)%n];
                if(sum<low || sum>low+k) return;
                ++h[sum-low];
            }
            ++spectra[h];return;
        }
        int lo=1,hi=n-1;
        if(i>=k-1) {
            int sum=0;
            for(int j=i+1-k;j<i;++j) sum+=p[j];
            lo=std::max(lo,low-sum);
            hi=std::min(hi,low+k-sum);
            if(i%k==0) hi=std::min(hi,low-sum);
        }
        for(int v=lo;v<=hi;++v){
            auto bit=std::uint64_t{1}<<v;
            if(!(used&bit)){p[i]=v;search(i+1,used|bit);}
        }
    }
public:
    explicit Permutations(int size):k(size),n(k*k+1),low(k*n/2),p(n){p[0]=n;}
    void run(){
        search(1,std::uint64_t{1}<<n);
        for(const auto& [h,t]:spectra){
            std::cout<<k;
            for(int v:h) std::cout<<' '<<v;
            std::cout<<" : "<<t<<'\n';
        }
    }
};
int main(){for(int k=2;k<=4;++k) Permutations(k).run();}
