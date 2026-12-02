# Products of power-partition counts

Use the exception tables and sharp thresholds to check partition-counting algorithms or multiplicative inequalities.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#partitions) · [Background: Roy's square-partition conjecture](https://doi.org/10.1007/s00026-026-00847-5) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/partitions.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/power-partitions
python3 verify_cubic_table.py
```

## Multiplicative inequalities for partitions into positive kth powers

All comparisons are classified for positive arguments and k≥2. The sharp common thresholds are 8, 24 and 2^(k+1) for squares, cubes and higher powers respectively.

[Note](../materials/power-partitions/README.md) · [Data or checker · verify_cubic_table.py](../materials/power-partitions/verify_cubic_table.py) · [BibTeX](../citations/partitions.bib)

## Roy's square-partition conjecture

The remaining rows with the smaller argument from 1 through 11 complete Roy's comparison for every pair of positive integers. Gajdzica settled the range with both arguments at least 12.

[Note](../materials/square-partitions/README.md) · [Data or checker · verify_period3600.py](../materials/square-partitions/verify_period3600.py) · [BibTeX](../citations/roy-square-partitions.bib) · [Source 1](https://doi.org/10.1007/s00026-026-00847-5)
