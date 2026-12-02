// Check prescribed multiplicative-character templates below the Weil thresholds.
// Reports any prime requiring a separate, finite, signed-coordinate template.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

using Word = std::uint64_t;

int power(int x, int exp, int p) {
    Word value=1, base=x;
    while(exp){
        if(exp&1) value=value*base%p;
        base=base*base%p;
        exp/=2;
    }
    return static_cast<int>(value);
}

bool feasible(int p,int d) {
    int exponent=(p-1)/d;
    int unit=2, z;
    while(true){
        z=power(unit,exponent,p);
        if(power(z,d/2,p)!=1 && (d!=6 || power(z,d/3,p)!=1)) break;
        ++unit;
    }
    std::array<int,6> roots{};
    roots[0]=1;
    for(int i=1;i<d;++i) roots[i]=Word(roots[i-1])*z%p;
    std::vector<int> chi(p,-1);
    const auto label=[&](int x){
        if(chi[x]==-1){
            int w=power(x,exponent,p);
            auto it=std::find(roots.begin(),roots.begin()+d,w);
            chi[x]=int(it-roots.begin());
        }
        return chi[x];
    };
    std::array<bool,3> found{};
    for(int s=2;s<p-1;++s){
        auto b=label(s), c=label(s+1), e=label(s-1);
        if(d==4){
            if(b && c && e && b!=c && b!=e && c!=e) return true;
        }else{
            // Each row of (class(r),class(c),class(r+c),class(r-c))
            // is specified up to a common shift via multiplication.
            // (+/-slope and swapping the two diagonal roles preserve parity.)
            if(b==5 && std::min(c,e)==1 && std::max(c,e)==5) found[0]=true;
            if(b==4 && std::min(c,e)==1 && std::max(c,e)==2) found[1]=true;
            if(b==1 && std::min(c,e)==2 && std::max(c,e)==3) found[2]=true;
            if(found[0] && found[1] && found[2]) return true;
        }
    }
    return false;
}

int main(){
    constexpr int limit=200000;
    std::vector<bool> prime(limit+1,true);
    prime[0]=prime[1]=false;
    for(int i=2;i*i<=limit;++i) if(prime[i]){
        for(int j=i*i;j<=limit;j+=i) prime[j]=false;
    }
    for(int d:{4,6}){
        int trials=0, misses=0;
        for(int p=2;p<=(d==4?20000:limit);++p) if(prime[p] && (p-1)%(2*d)==0){
            ++trials;
            if(!feasible(p,d)){std::cout<<"exception d="<<d<<" p="<<p<<'\n';++misses;}
        }
        std::cout<<"d="<<d<<" primes="<<trials<<" exceptions="<<misses<<std::endl;
    }
}
