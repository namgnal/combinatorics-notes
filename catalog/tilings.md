# Parity and growth of L-tromino tilings

Use the parity certificates for the two stretch families and the strip bounds for benchmarking entropy computations.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#tilings) · [Background: Reid, Parity and tiling by trominoes](https://ajc.maths.uq.edu.au/pdf/40/ajc_v40_p115.pdf) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/tilings.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/reid-tromino-parity
python3 reid_certificate.py 10
```

## Certified bounds for rectangular L-tromino entropy

Integer strip certificates give 0.25270<h<0.30716 per lattice site. The exact constant remains open.

[Note](../materials/reid-tromino-parity/strip-bounds/README.md) · [Data or checker · strip_entropy.cpp](../materials/reid-tromino-parity/strip-bounds/strip_entropy.cpp) · [BibTeX](../citations/tilings.bib)

## Two infinite families in Reid's L-tromino parity conjecture

Parity conjecture B holds when one stretch parameter is 10 or 12 for every positive value of the other. The full conjecture remains open.

[Note](../materials/reid-tromino-parity/README.md) · [Data or checker · reid_certificate.py](../materials/reid-tromino-parity/reid_certificate.py) · [BibTeX](../citations/reid-parity.bib)

## Growth-rate limits for Reid's stretched L-tromino regions

The three limits exist and reduce to one rectangular entropy h. With Reid's normalizations the rates are 3h, 3h and 3h/2. Determining h exactly remains open.

[Note](../materials/reid-tromino-parity/GROWTH.md) · [REVIEW](../materials/reid-tromino-parity/REVIEW.md) · [BibTeX](../citations/reid-growth.bib)
