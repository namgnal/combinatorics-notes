#include <algorithm>
#include <array>
#include <iostream>
#include <set>
#include <string>
#include <vector>

const std::string image="0010001011101000101100010";
std::string complement(std::string w) {
    for (char& c:w) c=c=='0'?'1':'0';
    return w;
}
std::string substitute(const std::string& w) {
    const auto other=complement(image);
    std::string out;
    for (char c:w) out += c=='0'?image:other;
    return out;
}
std::vector<int> prefix(const std::string& w) {
    std::vector<int> out(w.size()+1);
    for (std::size_t i=0;i<w.size();++i) out[i+1]=out[i]+(w[i]=='1');
    return out;
}
bool forbidden(const std::vector<int>& h,int i,int p) {
    int c=h[i+p]-h[i];
    return h[i+2*p]-h[i]==2*c && h[i+3*p]-h[i]==3*c && h[i+4*p]-h[i]==4*c;
}
bool linear(const std::string& w) {
    auto h=prefix(w);int n=w.size();
    for(int p=1;4*p<=n;++p)
        for(int i=0;i+4*p<=n;++i) if(forbidden(h,i,p)) return false;
    return true;
}
bool closes(const std::string& w) {
    auto h=prefix(w+w+w);int n=w.size();
    for(int p=1;2*p<=n;++p)
        for(int i=std::max(0,n-4*p+1);i<n;++i)
            if(forbidden(h,i,p)) return false;
    return true;
}
int main() {
    const auto u=substitute(image);
    const int limit=u.size();
    const std::array<std::string,2> hosts={u+u,u+complement(u)};
    for(const auto& host:hosts) if(!linear(host)) return 1;
    int count=0;std::vector<int> missed_multiples;
    for(int n=1;n<=limit;++n){
        std::set<std::string> tested;bool found=false;
        for(const auto& host:hosts){
            for(int i=0;i<limit;++i){
                auto w=host.substr(i,n);
                if(tested.insert(w).second && closes(w)){found=true;break;}
            }
            if(found)break;
        }
        count+=found;
        if(!found && n%25==0)missed_multiples.push_back(n);
    }
    if(count!=114 || missed_multiples!=std::vector<int>{200,225,400,550,575}) return 1;
    std::cout<<count<<" qualifying factor lengths through "<<limit
             <<"; missing multiples of 25:";
    for(int n:missed_multiples)std::cout<<" "<<n;
    std::cout<<'\n';
}
