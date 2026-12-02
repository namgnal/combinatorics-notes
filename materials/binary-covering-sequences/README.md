# The exact minimum length of a binary covering sequence at radius n/2−1

For even n≥2, let M(n) denote the shortest circular binary string whose n-symbol windows cover every binary n-tuple to Hamming radius n/2−1. Windows wrap around the circle, including when their length exceeds its circumference. If u(a) is the smallest positive integer that does not divide a, then

    M(n) = 2u(n/2).

An even length m supports such a sequence if and only if m does not divide n. The construction at every feasible even length is the single cyclic word consisting of m/2 zeros followed by m/2 ones.

Chung and Cooper introduced covering sequences in 2004. Section 5, Observation 4 gives the exact minimum two for radii at least floor(n/2) and below n. Section 6 asks which intermediate lengths are feasible, using (n,R)=(10,4) as its worked example. The formulas here address the immediately preceding radius for every even dimension and determine the entire even part of its feasible-length spectrum. [Chung and Cooper, *De Bruijn cycles for covering codes*, Random Structures & Algorithms 25 (2004), 421–431](https://doi.org/10.1002/rsa.20033) · [Author-posted version, §§5–6](https://arxiv.org/abs/math/0310385)

## Proof

Write the bits as signs. The correlation of x and w is n−2d(x,w). Thus a window covers a target at the asserted radius exactly when their correlation is positive, since n is even.

**Even lengths which divide n are impossible.** If m divides n, every window has exactly n/m copies of the circular word's sign sum. These constants have the same sign, so one of the two constant targets has nonpositive correlation with every window. This case also follows from Observation 6 of Chung and Cooper.

**All other even lengths work.** Let m=2k and write a circular word with k plus signs followed by k minus signs. For a target x, let b_i be the sum of its signs at positions congruent to i modulo m, with i indexed cyclically. The correlation with the aligned shift having its plus interval [j,j+k−1] is

    C_j = 2(b_j+⋯+b_{j+k−1}) − Σ_i b_i.

We have C_{j+k}=−C_j. If no window covers this target, then all C_j vanish. Subtract adjacent equations to obtain b_{j+k}=b_j for every j. In particular their parities have period k. But n=qm+r, 0<r<m, so the first r residue classes of [0,n−1] have q+1 representatives and the rest have q. Each b_i has the parity of its class size. A nonempty proper cyclic interval cannot be invariant under translation by k: its first point is uniquely characterized by belonging to the interval with its predecessor outside, and the shift would have to fix this point. This contradiction proves coverage.

**Odd lengths below the first good even length fail.** Let m≥3 be odd, and suppose m−1 divides n. Choose the sign convention in which the sum of the m letters of the circular word is positive, hence at least one. Every block of m−1 consecutive letters has nonnegative sum, since it omits a single letter. Each n-window concatenates n/(m−1) such blocks, so the all-minus target is uncovered. Length one also fails. If m is below the first even nondivisor of n then the even number m−1 divides n. This excludes all shorter odd lengths, and completes the proof of the minimum.

The proof gives all even candidate lengths, including m>n. Some odd lengths above the minimum may also work. The formula recovers Chung and Cooper's table values at n=2,4,6,8,10,12 as 4,6,4,6,4,8 respectively (their table omits R=0). For n=120 the minimum jumps to 14: 2,4,6,8,10,12 divide 120. More generally the minimum is unbounded along even n, since one may take n=2 lcm(1,2,…,j). Unrestricted binary covering codes at the same radius have an explicit four-word cover: take the all-zero and all-one words, the first unit vector and its complement. A target of weight n/2 is covered by one of the last two according to its first bit.

## Priority and reproducibility

I checked the 2004 article and the first author's numerical table, the 2005 fixed-radius result of Vu, the 2025 constructions of Chee et al., and June/July 2026 preprints. The recent asymptotic results assume fixed covering radius as n varies. Public searches across “de Bruijn covering code”, “covering sequence”, “large radius”, “least nondivisor”, and “half radius” did not locate the displayed general formula. This is a dated literature check, not a priority certificate. The argument for divisible periods is classical, and the original study supplied the small numerical optima. The exact general minimum and even-length construction are the contributions under review. [Cooper's tables](https://people.math.sc.edu/cooper/dbcc.html) · [Vu (2005)](https://doi.org/10.1016/j.aam.2004.05.004) · [Chee et al. (2025)](https://doi.org/10.1007/s10623-025-01726-5) · [Fixed-radius construction, June 2026](https://arxiv.org/abs/2606.29236) · [Covering sequences and sequence codes, July 2026](https://arxiv.org/abs/2607.14840)

The [independent checker](check_near_half.py) computes Hamming coverage directly by target enumeration for all short circular words through n=12,m=10. It also checks the explicit square wave through n=16,m=20. No solver or third-party libraries are needed.

For odd circumferences above the target length, the full classification is also available. [Odd circumferences, constructions and remaining cases](odd/README.md)
