# Queens on ordinary and toroidal boards

Use coordinates as test cases for packing or domination. The ordinary side-three result gives the dimension-nine case relevant to OEIS A115992 and the upper bound A115993.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#queens) · [Background: OEIS A115992 and its cited bound](https://oeis.org/A115992) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/queens.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/hypercube-queens/side-three
python3 check_witness.py
```

## Nonattacking queens on the ordinary hypercube of side four

For every d≥4 the maximum is 2^d. The note combines earlier bounds and finite placements and supplies a direct construction. The separate first public note has its own timestamp.

[Note](../materials/hypercube-queens/PRODUCT.md) · [PROOF.zh](../materials/hypercube-queens/PROOF.zh.md) · [LITERATURE.zh](../materials/hypercube-queens/LITERATURE.zh.md) · [Data or checker · seed5.txt](../materials/hypercube-queens/seed5.txt) · [BibTeX](../citations/queens-side-four.bib) · [Source 1](https://side-four-queens-preprint.light-heron-3721.chatgpt.site/)

## Two high-multiplicity queen domination numbers

For even n≥4 the threshold 4n−8 gives n²−5 occupied squares. For odd n≥5 the threshold 4n−9 gives n²−7. The small boundary case is treated in the note.

[Note](../materials/queen-domination/QUEENS.md) · [README](../materials/queen-domination/README.md) · [Data or checker · results.json](../materials/queen-domination/results.json) · [BibTeX](../citations/queen-domination.bib)

## Total queen domination on boards of side 17^a+1

For positive a, the threshold 3n−4 requires n²−(n−2)/2 queens at n=17^a+1. The note gives the exact construction.

[Note](../materials/queen-total-domination/POWER-BOARDS.md) · [Data or checker · power_boards.py](../materials/queen-total-domination/power_boards.py) · [BibTeX](../citations/queen-power-boards.bib)

## Prime-indexed families for total queen domination

Two prime-factor conditions give exact infinite families, with a separate table for 2≤n≤31. Earlier constructions of Yuan and Watson are identified in the prior-work note.

[Note](../materials/queen-total-domination/PRIME-FAMILIES.md) · [RESULTS](../materials/queen-total-domination/RESULTS.md) · [REVIEW](../materials/queen-total-domination/REVIEW.md) · [PRIOR](../materials/queen-total-domination/PRIOR.md) · [Data or checker · small-primes-certified.txt](../materials/queen-total-domination/small-primes-certified.txt) · [BibTeX](../citations/queen-prime-families.bib)

## Asymptotically sharp total queen domination

At threshold 3n−4 the maximum number of empty squares divided by n tends to 1/2. A sublinear error bound covers all board sizes.

[Note](../materials/queen-total-domination/ASYMPTOTIC.md) · [PRIOR](../materials/queen-total-domination/PRIOR.md) · [Data or checker · border-30.txt](../materials/queen-total-domination/border-30.txt) · [BibTeX](../citations/total-domination-limit.bib)

## Toroidal queens on boards of side nine

For d≥3 the maximum is 3^d and the queen graph has chromatic number 3^d. The certificates give placements in the dimensions needed for the product construction.

[Note](../materials/modular-queens-nine/README.md) · [Data or checker · verify_nine.py](../materials/modular-queens-nine/verify_nine.py) · [BibTeX](../citations/modular-queens-nine.bib)

## Toroidal queens on boards of side twelve

At side twelve the maximum is 4^d and the chromatic number is 3^d for all d≥3. Three is the first stabilization dimension.

[Note](../materials/modular-queens/side-twelve/README.md) · [Data or checker · side12_words.txt](../materials/modular-queens/side-twelve/side12_words.txt) · [BibTeX](../citations/queens.bib)

## High-dimensional modular queens at sides divisible by three

For every fixed side 3m the maximum is m^d and the chromatic number is 3^d for all sufficiently large dimensions. The dimension threshold can depend on the side.

[Note](../materials/modular-queens/MULTIPLES-OF-THREE.md) · [REVIEW](../materials/modular-queens/REVIEW.md) · [BibTeX](../citations/queens-multiples-three.bib)

## Earlier constructions for chessboard domination and difference bases

The even-board bishop double-domination argument, general dihedral difference-basis upper bound and several small toroidal queen placements had public predecessors. See the original sources.

[Source 1](https://www.lennart.page/publications/distance-shell-geometric-certificates/) · [Source 2](https://github.com/dkR10528/dihedral-difference-bases/tree/dcdd244a4f9ca623c7288d9b14cda77108811f7e) · [Source 3](https://github.com/Caleshu/math-conjectures/blob/7e649546fc5da1c853dbfdb4688d4c768de56dbf/ResearchNotes/ModularQueensSmallBoards.md)

## Earlier capacity results for side-three queens

The leading exponential rate follows from earlier deterministic relay-channel and graph-family capacity results. Finite-dimensional certificates are listed separately.

[Note](../materials/hypercube-queens/SIDE-THREE-PRIOR.md)

## An 89-queen ordinary side-three board in dimension nine

A verified placement meets the known upper bound of 89. Under nontrivial board symmetry the optimum is 88. A separate note gives finite-dimensional face-packing bounds.

[Note](../materials/hypercube-queens/side-three/README.md) · [disjoint-faces](../materials/hypercube-queens/side-three/disjoint-faces.md) · [sources](../materials/hypercube-queens/side-three/sources.md) · [Data or checker · witness-89.txt](../materials/hypercube-queens/side-three/witness-89.txt) · [BibTeX](../citations/queens-side-three-nine-dimensions.bib)

## Total queen domination at sides 2·13^a+1

For positive a the maximum number of empty squares at threshold 3n−4 equals (n−1)/2.

[Note](../materials/queen-total-domination/ODD-INFINITE.md) · [Data or checker · construct.py](../materials/queen-total-domination/construct.py) · [BibTeX](../citations/queen-13-powers.bib)

## Packing disjoint cube faces with distinct directions

For disjoint k-faces with distinct free-coordinate sets, the maximum is within an absolute constant factor of the smaller of the direction and volume bounds.

[Note](../materials/hypercube-queens/side-three/disjoint-faces.md) · [Data or checker · check_disjoint_faces.py](../materials/hypercube-queens/side-three/check_disjoint_faces.py) · [BibTeX](../citations/disjoint-cube-faces.bib)
