# Circular binary words avoiding abelian fourth powers

Use the existence witnesses to test circular avoidance; use the growth bound for the counting sequence A334831. One witness proves positivity at a length, not its exact count.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#words) · [Background: OEIS A334831](https://oeis.org/A334831) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/words.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/cyclic-abelian-powers
python3 verify_cyclic_fourths.py
```

## Exponential growth for cyclic abelian-fourth-power avoidance

For the rooted cyclic words in OEIS A334831, the limsup of the nth root of the count is at least 1.1722990024. Each sufficiently late interval of fixed positive relative width contains a length satisfying an exponential lower bound.

[Note](../materials/cyclic-abelian-powers/README.md) · [AUDIT](../materials/cyclic-abelian-powers/AUDIT.md) · [Data or checker · verify_cyclic_fourths.py](../materials/cyclic-abelian-powers/verify_cyclic_fourths.py) · [BibTeX](../citations/words.bib)

## Cyclic abelian-fourth-power-free binary words through length 1000

There is a witness at every length from 1 to 1000 except 8. The archive contains 999 words; the checker tests every start and period and all 256 candidates at length 8. Existence at arbitrary lengths remains open.

[Note](../materials/cyclic-abelian-powers/lengths/LENGTHS.md) · [Data or checker · words-through-1000.txt.gz](../materials/cyclic-abelian-powers/lengths/words-through-1000.txt.gz) · [BibTeX](../citations/cyclic-fourths-witnesses.bib)
