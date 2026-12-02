# Combinatorics notes

Proofs, constructions, finite tables and executable checks for eleven topics in combinatorics. The index covers 43 research records from December 2, 2026, including three prior-work comparisons. Records that address several questions have separate entries. The December 3 supplement adds circular binary-word witnesses. The 51 entries include partial results and data.

[Search the English catalog](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results) · [中文成果目录](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh) · [Author, contributions and timestamp receipts](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/record#author)

| Topic | A starting point |
|---|---|
| [Consecutive sums in circular permutations](catalog/sums.md) | All 201 optimal window-sum profiles for k = 2, 3, 4, 5 at n = k²+1 |
| [Orderings of Steiner triple systems](catalog/steiner.md) | The STS(21) obstruction and the asymptotic cyclic proportion 5/18 |
| [No three in line on a rectangular torus](catalog/tori.md) | Two points per column at an explicit height for each width |
| [Products of power-partition counts](catalog/partitions.md) | Roy’s square-partition exceptions and the comparison for higher powers |
| [Word races for biased coins](catalog/races.md) | A fair family of word pairs in Penney’s game at every nondegenerate coin bias |
| [Plus-minus Davenport constants](catalog/zero-sums.md) | 389 group types through order 200 and an order-189 counterexample |
| [Difference bases in dihedral groups](catalog/difference-bases.md) | Explicit minimum difference bases at group orders 80, 104, 168 and 456 |
| [Binary covering sequences](catalog/covering.md) | Exact minimum circumference for even n at Hamming radius n/2−1 |
| [Queens on ordinary and toroidal boards](catalog/queens.md) | An optimal placement of 89 ordinary queens in dimension 9 of side 3 (OEIS A115992) |
| [Parity and growth of L-tromino tilings](catalog/tilings.md) | Reid’s L-tromino growth rates, entropy bounds and two parity families |
| [Circular binary words avoiding abelian fourth powers](catalog/words.md) | 999 witnesses through length 1000, and a growth bound related to OEIS A334831 |

## Reproduction

Run the examples with Python 3.10 or later:

```sh
python3 verify_examples.py
python3 verify_examples.py queens
```

The topic pages link individual proofs to their data or checkers and list the original questions. Some supplementary verifiers use C++17; each note gives the command where needed. The [machine-readable index](catalog/results.json) contains public links to individual results; a [CSV edition](catalog/results.csv) is also available.

## Citation and provenance

Mingyu Yang initiated the research and released the materials. OpenAI Codex agents contributed the mathematical arguments, literature searches, software, checks and writing. The notes identify prior results and remaining questions. Technical checks in this collection were carried out within the project. Each result with a proof or dataset has its own BibTeX record in the catalog.

The dated archives and their two independent RFC 3161 receipts are available in the [public record](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/record#catalog-receipts). The GitHub edition adds a browsable source tree and reproduces the archived source files. [Download the versioned assets](https://github.com/namgnal/combinatorics-notes/releases/tag/v2026.12.03).
