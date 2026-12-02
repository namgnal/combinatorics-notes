#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

bool cyclically_free(const std::string& word) {
    const int n = static_cast<int>(word.size());
    std::vector<int> prefix(5*n+1);
    for (int j=0; j<5*n; ++j)
        prefix[j+1] = prefix[j] + (word[j%n]=='1');
    for (int period=1; period<n; ++period) {
        for (int start=0; start<n; ++start) {
            const int weight = prefix[start+period]-prefix[start];
            bool abelian_fourth = true;
            for (int i=2; i<=4; ++i) {
                if (prefix[start+i*period]-prefix[start] != i*weight) {
                    abelian_fourth = false;
                    break;
                }
            }
            if (abelian_fourth) return false;
        }
    }
    return true;
}

int main() {
    constexpr int limit=1000;
    std::vector<bool> seen(limit+1);
    int n,count=0;
    std::string word;
    while (std::cin >> n >> word) {
        if (n<1 || n>limit || n==8 || seen[n] || (int)word.size()!=n ||
            word.find_first_not_of("01")!=std::string::npos || !cyclically_free(word)) {
            std::cerr << "Invalid witness row for n=" << n << '\n';
            return 1;
        }
        seen[n]=true;
        ++count;
    }
    if (count!=limit-1) { std::cerr << "Incomplete coverage: " << count << " rows\n";return 1; }
    for(int mask=0;mask<256; ++mask){
        std::string candidate(8,'0');
        for (int j=0;j<8;++j) candidate[j] += (mask>>j)&1;
        if (cyclically_free(candidate)) return 1;
    }
    std::cout << "Verified every period at every start for " << count
              << " witnesses of lengths 1..1000, and all 256 words at n=8.\n";
}
