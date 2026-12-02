# Difference bases in dihedral groups

Check the order-80 correction against the original table, or compare search algorithms on the explicit witnesses at orders 104, 168 and 456.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#difference-bases) · [Background: Banakh and Gavrylkiv, Table 2](https://gavrylkiv.cnu.edu.ua/wp-content/uploads/sites/188/2024/02/ijgt2019-1.pdf#page=6) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/difference-bases.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/dihedral-difference-basis/table-correction
python3 verify_table.py
```

## A minimum difference basis for the dihedral group of order 104

The minimum is 16. The upper witness already existed; exhaustive elimination of size 15 supplies the matching lower bound.

[Note](../materials/dihedral-difference-basis/RESULTS.md) · [Data or checker · enumeration.txt](../materials/dihedral-difference-basis/enumeration.txt) · [BibTeX](../citations/difference-basis-104.bib)

## A correction to the difference basis table at group order 80

A 13-element construction meets the published lower bound and corrects the entry 14. The companion notes give exact values at orders 168 and 456.

[Note](../materials/dihedral-difference-basis/table-correction/D80.md) · [Data or checker · table_witnesses.txt](../materials/dihedral-difference-basis/table-correction/table_witnesses.txt) · [BibTeX](../citations/difference-bases.bib)

## A minimum difference basis for the group of order 168

Nineteen elements attain the cited lower bound for the symmetry group of an 84-gon.

[Note](../materials/dihedral-difference-basis/table-correction/D168.md) · [Data or checker · verify_168.py](../materials/dihedral-difference-basis/table-correction/verify_168.py) · [BibTeX](../citations/difference-basis-168.bib)

## A minimum difference basis for the group of order 456

An explicit set of 31 elements covers the group by quotients; 30 elements cannot cover all 228 reflections.

[Note](../materials/dihedral-difference-basis/table-correction/D456.md) · [Data or checker · verify_456.py](../materials/dihedral-difference-basis/table-correction/verify_456.py) · [BibTeX](../citations/difference-basis-456.bib)
