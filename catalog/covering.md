# Binary covering sequences

Compare candidate binary cycles with the exact minimum at Hamming radius n/2−1 and test odd circumferences separately.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#covering) · [Background: Chung and Cooper, covering codes](https://doi.org/10.1002/rsa.20033) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/covering.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/binary-covering-sequences
python3 check_near_half.py
```

## Odd circumferences for binary covering sequences

For even n and radius n/2−1, an odd circumference m>n is feasible exactly when m≥n+3. The full spectrum of shorter odd lengths remains open.

[Note](../materials/binary-covering-sequences/odd/README.md) · [Data or checker · verify.py](../materials/binary-covering-sequences/odd/verify.py) · [BibTeX](../citations/covering-odd.bib)

## Shortest binary covering cycles at Hamming radius n/2−1

For every positive even n the shortest circumference is the smallest positive even integer that does not divide n. Every feasible even circumference has an explicit two-run construction.

[Note](../materials/binary-covering-sequences/README.md) · [AUDIT](../materials/binary-covering-sequences/AUDIT.md) · [Data or checker · check_near_half.py](../materials/binary-covering-sequences/check_near_half.py) · [BibTeX](../citations/covering.bib)
