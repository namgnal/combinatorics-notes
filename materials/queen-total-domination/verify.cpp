// A full-board optimization for (3n-4)-tuple total queen domination.
// Compile with C++20. The requested range can be split between runs.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using Bits = std::vector<std::uint64_t>;

struct Search {
    const int n, cells, words;
    std::vector<std::vector<int>> ray;
    std::vector<int> capacity, observed, chosen, best;
    std::vector<Bits> compatible;
    std::uint64_t nodes = 0;

    explicit Search(int side) : n(side), cells(side*side), words((cells+63)/64),
        ray(cells), capacity(cells), observed(cells,0), compatible(cells, Bits(words)) {
        for (int pos=0; pos<cells; ++pos) {
            for (int dr=-1; dr<=1; ++dr) for (int dc=-1; dc<=1; ++dc) {
                if (!dr && !dc) continue;
                int r=pos/n+dr, c=pos%n+dc;
                while (0<=r && r<n && 0<=c && c<n) {
                    ray[pos].push_back(n*r+c);
                    r+=dr; c+=dc;
                }
            }
            capacity[pos]=static_cast<int>(ray[pos].size())-(3*n-4);
        }
        for (int i=0; i<cells; ++i) {
            for (int j=0; j<cells; ++j) if (j!=i) set(compatible[i],j);
        }
        // No feasible solution can contain a pair seen by an observer
        // whose missing-neighbor capacity is one.
        for (int i=0; i<cells; ++i) if (capacity[i]==1) {
            for (int a:ray[i]) for (int b:ray[i]) clear(compatible[a],b);
        }
    }
    static void set(Bits& b,int v) { b[v/64] |= std::uint64_t{1}<<(v%64); }
    static void clear(Bits& b,int v) { b[v/64] &= ~(std::uint64_t{1}<<(v%64)); }
    int first(const Bits& b) const {
        for (int w=0;w<words;++w) if (b[w]) return 64*w+std::countr_zero(b[w]);
        return -1;
    }
    void visit(Bits available) {
        ++nodes;
        // Color the available compatibility graph. Each color class consists
        // of mutually incompatible holes, so at most one can extend a solution.
        std::vector<std::pair<int,int>> order;
        Bits todo=available;
        for (int color=1;first(todo)>=0;++color) {
            Bits class_left=todo;
            for (int v=first(class_left); v>=0; v=first(class_left)) {
                order.emplace_back(v,color);
                clear(todo,v);
                clear(class_left,v);
                for (int w=0;w<words;++w) class_left[w]&=~compatible[v][w];
            }
        }
        for (auto it=order.rbegin();it!=order.rend();++it) {
            auto [v,colors]=*it;
            if (chosen.size()+colors<=best.size()) return;
            clear(available,v);
            bool valid=true;
            for (int u:ray[v]) if (observed[u]>=capacity[u]) {
                valid=false; break;
            }
            if (!valid) continue;
            for (int u:ray[v]) ++observed[u];
            chosen.push_back(v);
            if (chosen.size()>best.size()) best=chosen;
            Bits next=available;
            for (int w=0;w<words;++w) next[w]&=compatible[v][w];
            if (first(next)>=0) visit(std::move(next));
            chosen.pop_back();
            for (int u:ray[v]) --observed[u];
        }
    }
    void solve() {
        Bits all(words);
        for (int i=0;i<cells;++i) set(all,i);
        visit(std::move(all));
        std::vector<int> misses(cells,0);
        for (int v:best) for (int u:ray[v]) ++misses[u];
        for (int u=0;u<cells;++u) if (misses[u]>capacity[u])
            throw std::runtime_error("invalid optimum witness");
        std::sort(best.begin(),best.end());
        std::cout << n << ',' << best.size() << ',' << cells-best.size() << ',' << nodes << ',';
        for (int v:best) std::cout << " (" << v/n << ',' << v%n << ')';
        std::cout << std::endl;
    }
};

int main(int argc,char** argv) {
    if (argc!=3) return 1;
    int lo=std::atoi(argv[1]), hi=std::atoi(argv[2]);
    if (lo<2 || hi<lo) return 1;
    for (int n=lo;n<=hi;++n) Search(n).solve();
}
