# No three in line on a rectangular torus

Use saturation constructions as cap examples and the explicit period to reduce height searches to a finite calculation.

[中文条目](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/results-zh#tori) · [Background: Skotnica, rectangular tori](https://doi.org/10.1016/j.disc.2019.111611) · [Download source, data and checks](https://mingyu-yang-math-notes.light-heron-3721.chatgpt.site/v1/reuse/tori.zip)

## Reproduce an example

From the repository root:

```sh
cd materials/prime-power-tori
python3 verify_compression.py
```

## Saturation of the toric no-three-in-line bound at every width

Every width z≥2 attains 2z points at some height. For width 2p with prime p≥5, the first such height is 2p². The general minimum height is open.

[Note](../materials/prime-power-tori/PRIMARY-FACTORIZATION.md) · [PRIMARY-FACTORIZATION-AUDIT](../materials/prime-power-tori/PRIMARY-FACTORIZATION-AUDIT.md) · [Data or checker · verify_saturation.py](../materials/prime-power-tori/verify_saturation.py) · [BibTeX](../citations/torus-saturation.bib)

## An effective period for no-three-in-line sets on rectangular tori

For width z≥2, the optimum depends on the height n only through gcd(n,z^(2z−1)). Skotnica previously established periodicity; the explicit period gives a finite search for the least one.

[Note](../materials/prime-power-tori/ALL-WIDTH-PERIOD.md) · [ALL-WIDTH-AUDIT](../materials/prime-power-tori/ALL-WIDTH-AUDIT.md) · [Data or checker · verify_compression.py](../materials/prime-power-tori/verify_compression.py) · [BibTeX](../citations/tori.bib)

## Toric caps at prime-power widths

At width p^a the height p^(3a−1) suffices to attain 2p^a points. This improves the cited sufficient height for p≥5 and a≥2 and leaves the general minimum height open.

[Note](../materials/prime-power-tori/README.md) · [AUDIT](../materials/prime-power-tori/AUDIT.md) · [Data or checker · verify_torus.py](../materials/prime-power-tori/verify_torus.py) · [BibTeX](../citations/prime-power-cap.bib)
