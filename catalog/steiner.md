# Orderings of Steiner triple systems

Compare cyclic and linear window guarantees, or test a sequencing algorithm on explicit systems with checked pairs and windows.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#steiner) · [Background: Erskine and Griggs, §4](https://ajc.maths.uq.edu.au/pdf/84/ajc_v84_p431.pdf#page=8) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/steiner.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/steiner-sequencings
python3 verify_21.py
```

## A computable limit for linear block-avoiding Steiner sequencings

The optimal linear-window proportion converges along the admissible orders. A pairwise-independent coupling characterizes the limit and finite linear programs approximate it. Its exact value remains open.

[Note](../materials/steiner-sequencings/linear/SEED-FREE.md) · [SEED-FREE-REVIEW](../materials/steiner-sequencings/linear/SEED-FREE-REVIEW.md) · [Data or checker · fractional_97.txt.gz](../materials/steiner-sequencings/linear/fractional_97.txt.gz) · [BibTeX](../citations/linear-steiner-limit.bib)

## Cyclic Steiner orderings with translation symmetry

Under invariance by a one-position rotation the optimal window is determined for every admissible order v≥13. Six explicit designs illustrate what is possible without that requirement.

[Note](../materials/steiner-sequencings/translation-symmetry/README.md) · [Data or checker · step3-v27.txt](../materials/steiner-sequencings/translation-symmetry/step3-v27.txt) · [BibTeX](../citations/steiner-translation.bib)

## Cyclic Steiner window lengths over all admissible orders

The optimum divided by v tends to 5/18. For v≥13 at most two consecutive values remain; four of six admissible residues modulo 18 have exact formulas.

[Note](../materials/steiner-sequencings/ALL-ADMISSIBLE.md) · [AUDIT](../materials/steiner-sequencings/all-orders-check/AUDIT.md) · [Data or checker · small_tails.txt](../materials/steiner-sequencings/all-orders-check/small_tails.txt) · [BibTeX](../citations/steiner-all-orders.bib)

## Bounds for the linear Steiner window constant

For Blackburn and Etzion's linear Problem 4, the limiting proportion lies between 28/97 and 3/10. Rational templates and upper-bound certificates are available.

[Note](../materials/steiner-sequencings/linear/README.md) · [Data or checker · fractional_43.txt](../materials/steiner-sequencings/linear/fractional_43.txt) · [BibTeX](../citations/linear-steiner-bounds.bib)

## The cyclic Steiner window limsup is 5/18

For Blackburn and Etzion's cyclic Problem 5, the upper limit is 5/18. At orders 18x+7 the optimum is exactly 5x+3.

[Note](../materials/steiner-sequencings/ASYMPTOTIC.md) · [Data or checker · verify_skolem_family.py](../materials/steiner-sequencings/verify_skolem_family.py) · [BibTeX](../citations/steiner-cyclic-limsup.bib)

## No Steiner triple system of order 21 is cyclically 7-good

A pair-weight argument rules out length seven. Erskine and Griggs supplied the sharp cyclically 6-good example.

[Note](../materials/steiner-sequencings/README.md) · [Data or checker · verify_21.py](../materials/steiner-sequencings/verify_21.py) · [BibTeX](../citations/steiner.bib)

## Exact cyclic Steiner window length at orders 18x+3

For x≥1 the optimum is 5x+1. The proof combines a construction with a matching upper bound.

[Note](../materials/steiner-sequencings/FAMILY-18x3.md) · [Data or checker · verify_18x3.py](../materials/steiner-sequencings/verify_18x3.py) · [BibTeX](../citations/steiner-18x3.bib)
