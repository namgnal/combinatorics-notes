# A difference basis for the dihedral group of order 104

The minimum is **16**. Banakh and Gavrylkiv's Proposition 8 confines it to 15 or 16 by substituting the prime power 3. Table 2 of their article covers group orders up to 80. A targeted search for subsequent work on the order-104 case did not locate an exact value. Priority is unverified. [Authors’ paper](https://arxiv.org/abs/1704.02472) · [Journal PDF](https://gavrylkiv.cnu.edu.ua/wp-content/uploads/sites/188/2024/02/ijgt2019-1.pdf)

Write the group elements as rotations $r^i$ and reflections $r^i s$, with indices modulo 52 and $srs=r^{-1}$. Let $A$ list the rotation exponents of a proposed basis and $B$ its reflection exponents. The quotients $xy^{-1}$ cover every group element precisely when $A+B$ contains every residue and $(A-A)\cup(B-B)$ does too. The sumset produces the reflections. Each of the two within-set difference sets produces rotations. The criteria are symmetric in $A$ and $B$ and permit independent translations and simultaneous multiplication by any unit modulo 52.

## A basis of size 16

Take $A=\{0,1,9,13,16,29,40,48\}$ and $B=\{0,4,10,12,26,30,36,38\}$. The short Python checker evaluates the 256 ordered quotients in the group law and checks that their set equals the 104-element group.

## Exclusion of size 15

Covering all 52 reflections requires $|A||B|\ge52$. A total size of at most 14 gives product at most 49. At total size 15, the only splits up to exchange are $6+9$ and $7+8$.

Two C++ programs exhaust these two cases independently. Both use the above group equivalences. They generate the first sets by different algorithms, traverse different search trees for the second sets, and use different pruning rules.

- **cover_search.cpp** anchors each set $A$ with a pair at 0 and 1 if it has a unit difference. If it has no unit difference but has points of both parities, every opposite-parity pair must agree modulo 13. This places the whole set in one residue class modulo 13, containing only four points. Thus the remaining case has one parity and can be translated to all even coordinates. This case in the $6+9$ split is impossible, because four points of the minority parity in $B$ cover at most 24 of its 26 required residues. Allowing a tie in the $7+8$ split, the program includes the even case there. The program keeps the least mask among normalized affine transforms. It translates $B$ to contain zero, then branches on all possible translates $A+b$ covering a chosen missing residue. It only discards a translate if its overlap with already covered residues exceeds the unused pair budget. The $6+9$ and $7+8$ searches enter 547,837 and 11,560,062 recursive nodes and find no basis.
- **enumerate.cpp** generates affine classes of first sets incrementally. Every $(t+1)$-element class arises by adding a point to a representative of a $t$-element class, then taking its least affine image. This covers 17,226 and 110,169 classes at sizes six and seven. For each $A$, translate $B$ so one shortest cyclic gap starts at zero. The program builds the remaining elements in increasing order, respecting that minimum gap including the wrap-around. It abandons a partial set if even disjoint additional translates would leave reflections uncovered. This gives 685 and 3,081 normalized candidates whose sums cover every reflection. Some candidates can represent different rootings of the same configuration. None covers every rotation.

Run the three checks from this directory with a C++20 compiler and Python 3.

```sh
c++ -std=c++20 -O3 cover_search.cpp -o /tmp/d104-cover && /tmp/d104-cover
c++ -std=c++20 -O3 enumerate.cpp -o /tmp/d104-enumerate && /tmp/d104-enumerate
python3 witness.py
```

## Prior work on the global question

Checked on 2026-12-02. A public research note already answers Question 10, the proposition about all dihedral groups. Commit dcdd244 (2026-11-26) includes a finite certificate and a Lean formalization. Running its Python checker confirmed its stated finite coverage. At parameter 52 its interval certificate supplies the upper bound 16. Its exhaustive lower-bound computation concerns the group of order 22. Neither its paper, its certificate nor its verifier gives an exclusion of size 15 at order 104. Such an exclusion is the contribution investigated here. The repository describes the note as awaiting external peer review. [Prior paper and reproducible sources at the inspected revision](https://github.com/dkR10528/dihedral-difference-bases/tree/dcdd244a4f9ca623c7288d9b14cda77108811f7e)
