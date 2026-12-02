# Plus-minus Davenport constants

Use the 389-group table as a benchmark, or inspect explicit witnesses and counterexamples for a specified group.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#zero-sums) · [Background: Perez-Lavin, dissertation](https://doi.org/10.13023/etd.2021.059) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/zero-sums.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/signed-zero-sums/small-orders
python3 verify_table.py
```

## Ternary fibres and the plus-minus Davenport constant at n=29

The named case C₃ ⊕ C₈₇ has constant 8. A short proof also treats n=15 and gives a recursion for subset-sum concentration in a ternary plane.

[Note](../materials/signed-zero-sums/ternary-fibres/README.md) · [Data or checker · verify.py](../materials/signed-zero-sums/ternary-fibres/verify.py) · [BibTeX](../citations/ternary-fibres.bib)

## Four predictions for mixed ternary and quinary groups

The first two values are 7 and 8. The third is 18 and the fourth is 24 or 25, refuting the last two predicted values. The fourth exact value remains open.

[Note](../materials/signed-zero-sums/mixed-three-five/README.md) · [Data or checker · rank-blocks.json](../materials/signed-zero-sums/mixed-three-five/rank-blocks.json) · [BibTeX](../citations/mixed-three-five.bib)

## Odd-exponent Davenport constants from classical coding bounds

Classical packing and coding bounds give D±(C₇³)=8, settle the cited odd-exponent predictions and give D±(C₂₃²)=9. The underlying bounds have earlier sources.

[Note](../materials/signed-zero-sums/odd-exponent/README.md) · [Data or checker · verify_bounds.py](../materials/signed-zero-sums/odd-exponent/verify_bounds.py) · [BibTeX](../citations/odd-exponent.bib)

## Plus-minus Davenport constants through group order 200

Of the 389 types, 381 attain the counting bound and eight do not. The exception C₃ ⊕ C₄₅ has value 7. The data include witnesses; many individual values have earlier sources.

[Note](../materials/signed-zero-sums/small-orders/README.md) · [Data or checker · witnesses-200.json](../materials/signed-zero-sums/small-orders/witnesses-200.json) · [BibTeX](../citations/zero-sums.bib)

## Two binary coordinates in signed zero sums

For C₂² ⊕ C₃ʳ the exact values are given for r=0 through 17 and infinitely many higher-rank intervals. The first uncovered ranks are 18 and 19.

[Note](../materials/signed-zero-sums/two-binary/README.md) · [Data or checker · seed_5_15.txt](../materials/signed-zero-sums/two-binary/seed_5_15.txt) · [BibTeX](../citations/two-binary-coordinates.bib)

## A counterexample in three small plus-minus Davenport groups

For C₃³ ⊕ C₅ and C₃³ ⊕ C₇ the values are 7 and 8. The latter contradicts Perez-Lavin's Conjecture 4.3.2. The note also gives 8 for C₃ ⊕ C₇².

[Note](../materials/signed-zero-sums/THREE-SMALL-GROUPS.md) · [Data or checker · verify_small_groups.py](../materials/signed-zero-sums/verify_small_groups.py) · [BibTeX](../citations/three-small-groups.bib) · [Source 1](https://doi.org/10.13023/etd.2021.059)

## Signed zero sums in direct sums of groups of orders three and nine

The named C₃³ ⊕ C₉ instance has value 8. A block construction reaches the known upper bound r+4s+1 for C₃ʳ ⊕ C₉ˢ when r≥3s.

[Note](../materials/signed-zero-sums/ORDER-NINE.md) · [Data or checker · verify_block.py](../materials/signed-zero-sums/verify_block.py) · [BibTeX](../citations/order-nine.bib) · [Source 1](https://arxiv.org/pdf/1308.3316#page=17)

## Prior formula for signed zero sums with one binary coordinate

A previous research note establishes this full family using equivalent terminology. The concordance records the conventions and the offset between the constants.

[Note](../materials/signed-zero-sums/RANK-ONE-PRIOR.md)

## Bounds for the plus-minus Davenport constant of C₇⁵

The exact value is 13 or 14. The linear-programming and local obstructions narrow the feasible cases for 13 dissociated columns.

[Note](../materials/signed-zero-sums/odd-exponent/rank-five-lp/README.md) · [README](../materials/signed-zero-sums/odd-exponent/rank-five-local/README.md) · [Data or checker · upper.txt](../materials/signed-zero-sums/odd-exponent/rank-five-lp/upper.txt) · [BibTeX](../citations/davenport-rank-five.bib)

## Signed zero sums at fixed binary rank

At fixed s≥1 the constant for C₂ˢ ⊕ C₃ʳ is r+s log₃(r)+Oₛ(1). The exact rank-one formula has separate prior work.

[Note](../materials/signed-zero-sums/FIXED-BINARY-RANK.md) · [BibTeX](../citations/fixed-binary-rank.bib)
