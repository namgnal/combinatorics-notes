# Sharp stabilization dimension for the toroidal board of side twelve

For every $d\ge3$, the independence number of the modular queen graph on $(\mathbb Z/12)^d$ equals $4^d$, and its chromatic number equals $3^d$. The independence numbers in dimensions one and two are $1$ and $10$, respectively, so the stabilization dimension is three. The two-dimensional value follows from the known modular queen theorem of Monsky and Williams. [Williams, appendix on the two-dimensional problem](https://arxiv.org/abs/2404.18237) · [General modular packing question](https://arxiv.org/html/2611.14754v1#S4)

**Proof.** Reducing every coordinate modulo four partitions the board into $4^d$ sets of $3^d$ vertices. Each set is a clique, since the nonzero coordinate differences of two of its vertices have cyclic magnitude four. The file side12_words.txt contains a transversal of these cliques in each of dimensions 3, 4 and 5. The three lines contain words over the digits 0 through 9, A and B, with digit values 0 through 11. For each pair of words at least two distinct nonzero cyclic magnitudes occur. These checks are finite and independent of the search algorithm.

| Dimension | Distinct residue tuples | Pairs checked |
|---:|---:|---:|
| 3 | 64 | 2,016 |
| 4 | 256 | 32,640 |
| 5 | 1,024 | 523,776 |

A Cartesian product of nonattacking placements is nonattacking. A hypothetical attack would restrict to an attack in any factor where the two vertices differ. By induction on $d$ in steps of three, the placements in dimensions $3,4,5$ therefore give $4^d$ points for every $d\ge3$. This attains the clique-partition bound. Translating the placement by the $3^d$ elements of $(4\mathbb Z/12)^d$ partitions the board into independent sets. Since each residue class is a clique, this coloring also attains the lower bound.

Run the independent pairwise and residue verification from this directory with the following command.

~~~sh
python3 verify_twelve.py
~~~

The search algorithm maintains one candidate in every residue class. It picks a class involved in a conflict and usually replaces its candidate by one minimizing its number of current conflicts. The deterministic C++17 program reproduces the certificate words from seeds 41, 22 and 35. The three runs reached zero conflicts at trial/iteration 1/140399, 0/631 and 0/1022, counting from zero. The program was built with GCC and outputs one word per line. To compare every word to the stored copy, run the following commands.

~~~sh
g++ -std=c++17 -Wall -Wextra -O3 search_twelve.cpp -o /tmp/search-twelve
for d in 3 4 5; do /tmp/search-twelve "$d" > "/tmp/rebuilt-twelve-$d.txt"; done
python3 - <<'PY'
from pathlib import Path
for d, section in enumerate(Path('side12_words.txt').read_text().splitlines(), 3):
    assert section.split() == Path(f'/tmp/rebuilt-twelve-{d}.txt').read_text().split()
PY
~~~

A second verifier grouped positions by cosets of every legal line direction and independently compared the signed-ray and cyclic-distance predicates on all displacements. The dimensions had 13, 40 and 121 directions up to reversal. In each dimension the translates covered the board exactly once. The SHA-256 digest of the witness file was `6acc86c0c7d5ff6e75ab94bef22c6597f11723c6684c202977e336db8eeffc86`. This was an independent AI check. No external peer review or priority determination has taken place.
