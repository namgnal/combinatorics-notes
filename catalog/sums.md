# Consecutive sums in circular permutations

Compare your window-sum optimizer with the 201 exact profiles or reuse the Bézout constructions at neighboring parameters.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#sums) · [Background: Yang and Zhang, Problem 1](https://doi.org/10.3390/math14081252) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/sums.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/circular-window-range/multisets
python3 audit_sparse.py
```

## Window-sum profiles of optimal circular permutations

For n=k²+1, the numbers of optimal profiles for k=2,3,4,5 are 1, 1, 7 and 192. The table gives all 201 profiles; a separate argument characterizes extremal sparsity for general k.

[Note](../materials/circular-window-range/multisets/README.md) · [AUDIT-ENUM](../materials/circular-window-range/multisets/AUDIT-ENUM.md) · [AUDIT-SPARSE](../materials/circular-window-range/multisets/AUDIT-SPARSE.md) · [Data or checker · counts.txt](../materials/circular-window-range/multisets/counts.txt) · [BibTeX](../citations/sums.bib)

## Circular window sums for k congruent to one modulo four

For k≥5, k≡1 mod 4, n≥2k and 2n≡±1 mod k, the optimal range is (k+3)/2 for odd n and (k+1)/2 for even n. The odd-order construction was already known.

[Note](../materials/circular-window-range/inverse-two/FIVE-SEED.md) · [AUDIT-BASE5](../materials/circular-window-range/inverse-two/AUDIT-BASE5.md) · [Data or checker · audit_base5.py](../materials/circular-window-range/inverse-two/audit_base5.py) · [BibTeX](../citations/circular-inverse-two-one.bib)

## Bézout lifts and exact circular window discrepancy

For k≡3 mod 4, even n≥2k and 2n≡±1 mod k, the optimal range is (k+3)/2. The note evaluates an earlier construction and gives a lift along a general Bézout identity.

[Note](../materials/circular-window-range/BEZOUT.md) · [AUDIT](../materials/circular-window-range/AUDIT.md) · [Data or checker · check_bezout.py](../materials/circular-window-range/check_bezout.py) · [BibTeX](../citations/circular-bezout.bib)

## Optimal window-sum ranges for n=qk±1

For n=qk+1 the optimum is k, increasing to k+1 exactly when q is even and k is odd. The proof treats the minus progression and its exceptional boundary case separately, with credit to the earlier arrangements.

[Note](../materials/circular-window-range/README.md) · [AUDIT](../materials/circular-window-range/AUDIT.md) · [Data or checker · verify.py](../materials/circular-window-range/verify.py) · [BibTeX](../citations/ranges-next-to-multiples.bib)
