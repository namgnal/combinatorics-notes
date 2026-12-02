# Constant symmetry in Penney's word race

Drexel, Peng and Richey, *Word Length, Bias and Bijections in Penney's Ante*, Electronic Journal of Combinatorics 32(4), P4.57 (2025), Problem 27, ask for a large class of word pairs outside their families R and E and an explicit bijection explaining the even or constant symmetry of the race. The construction below gives constant symmetry and positive asymptotic density among all ordered equal-weight pairs. The bijection extends the terminal-block replacement in their Lemma 20 and Theorem 15 to a family in which the words are never cyclic shifts of one another. [Published paper](https://doi.org/10.37236/13609) · [Author preprint](https://arxiv.org/abs/2409.19195)

## Construction

Set d=5, A=00011 and B=00101. The markers A and B are distinct and have two ones apiece. No nonempty proper suffix of either marker is a prefix of either marker. Take n>10. Let Fₙ be the ordered pairs (v,w) of binary length-n words satisfying all three conditions below.

1. The prefix and suffix of v of length d are A and B. The corresponding ends of w are B and A.
2. The numbers of ones in v and w agree.
3. Neither word has a nonempty proper border. In each direction the only nonempty proper suffix-to-prefix overlap between the two words has length d.

The pair (00011000101, 00101000011) belongs to F₁₁. For every pair in this family, the first occurrence of v precedes the first occurrence of w with probability 1/2 under independent Bernoulli(p) bits for every 0<p<1.

## A bijection on stopped words

A history is a finite word containing neither v nor w. A v-winning stopped word is a history followed by enough bits that its first occurrence of either pattern is the terminal v. Put V=v[1..n−d], W=w[1..n−d], so v=VB and w=WA. The two blocks V and W are distinct, have equal length and contain the same numbers of zeros and ones.

If y is a history, yv is a v-winning stopped word precisely when y does not end in W. Indeed, any earlier hit must cross the boundary between y and v. The portion to the right of that boundary is a proper suffix of the earlier pattern and a prefix of v. The only possible earlier pattern is w, with overlap d, which requires exactly the suffix W in y. The identical reasoning shows that yV is a history precisely when y does not end in W. Here n−d≥d guarantees that the overlap fits inside V. Exchanging v and w gives both converse-side tests, with V and W interchanged.

In a v-winning word yv remove the maximal number j of trailing copies of V from y, writing y=xV^j. Then x is a history ending in neither V nor W. Maximality excludes V. If j>0 the fact that xV is a history excludes W, and if j=0 legality of xv excludes W. Conversely, for every such x and every j≥0, xV^jv is v-winning and xW^jw is w-winning. This follows by applying the preceding tests at successive block boundaries and using V≠W. The same decomposition on the w side is unique. The map

    x V^j v  ↔  x W^j w

is consequently an explicit bijection. It preserves both length and number of ones, so each paired pair of stopped words has the same probability p^a(1−p)^b. At least one pattern appears almost surely, as follows by sampling independent, disjoint length-n blocks. The two winning events thus each have probability 1/2. The proof also gives identical joint distributions of stopping time and number of ones for the two winners.

## Why the original two families exclude these pairs

The paper's property R allows replacing the terminal v by w in every winning stopped word with the same preceding history. Take y=V, a history because its length is less than n. The boundary tests show that Vv is v-winning and Vw contains an earlier v. Hence (v,w) lies outside R.

Definition 21(ii) of property E requires v=ab and w=ba. Since v≠w, neither factor is empty. Such a representation gives directed overlaps of lengths |a| and |b|, both proper. Our only overlap length in either direction is d, so n=2d would follow, whereas n>2d. Hence the pair lies outside E.

## Asymptotic count

There is a constant q for which

    |Fₙ| ∼ q binom(2n,n) ∼ (q/√π) 4^n/√n,
    (127/128)·2^−20 ≤ q ≤ 2^−20.

Thus the family occupies the order of magnitude asked for in Problem 27. Taken literally with unit leading coefficient, the expression ∼4^n/√n in the paper is impossible for any class consisting of even- or constant-symmetry pairs. Such pairs require the same number of ones by the paper's Proposition 12 and the two endpoint limits as p→0,1, while there are only binom(2n,n) ordered pairs of this kind.

Here is the proof. Choose two independent uniform binary words of length n and let Eₙ be the event that their numbers of ones agree. By Vandermonde's identity, P(Eₙ)=4^−n binom(2n,n). For any fixed T, the first and last T bits of both words conditioned on Eₙ converge jointly to four independent sequences of T fair bits. Indeed, for a specified boundary pattern, its conditional probability is its unconditioned probability 2^−4T times a factor of the form

    [4^−(n−2T) binom(2(n−2T), n−2T+s)] / [4^−n binom(2n,n)],

where the signed weight difference s is bounded in terms of T. This ratio tends to 1 by Stirling's formula.

We may pass from fixed overlap length to all proper overlaps, uniformly as n grows. Without Eₙ, the probability of any specified directed overlap of length t<n is 2^−t. This is immediate for two different words. A length-t self-overlap leaves exactly the first n−t bits free, even if the overlapping portions meet. For t≤n/4, condition on the first and last t bits of both words. The remaining two independent interiors have length m=n−2t, so the conditional probability of Eₙ is at most bₘ=4^−m binom(2m,m). As bₘ/bₙ is uniformly bounded in m≥n/2, the probability of the overlap given Eₙ is at most C·2^−t for an absolute C in this range. For t>n/4, the crude bound for the same probability is 2^−t/bₙ=O(√n·2^−t). Summing over the four overlap types shows that, given Eₙ, the limsup probability of any overlap exceeding T is O(2^−T). This proves that |Fₙ|/binom(2n,n) tends to the probability q of the indicated infinite-boundary event. In this event each word has an infinite rightward prefix and a separate infinite leftward suffix, with the four sequences independent. Prefixes and suffixes of each finite length retain their original left-to-right reading order.

The probability of the four prescribed markers in this limit is 2^−4d. Conditional on the markers, overlap lengths below d are impossible because of the marker check. At length d only the two desired cross-overlaps occur. For d<t<2d the first and last d positions of the prospective common t-letter word would overlap in 2d−t places, forcing a forbidden proper suffix-to-prefix match between markers. For t≥2d, comparing a suffix and prefix compares independent t-bit boundary blocks. The last d bits of the suffix and first d bits of the prefix are pinned in disjoint comparison positions. Therefore exactly t independent equality constraints still have to succeed, with conditional probability 2^−t. The union bound over all four types and t≥2d is 4·2^(1−2d)=1/128. Multiplying by the marker probability proves the stated bounds.

## Verification and scope

Run `python verify.py` in this directory. It enumerates all middle words for lengths 11 through 18, checks the overlap and equal-weight predicates, and tests the direct bijection in both directions on histories for two small examples. It also independently compares exact biased-race probabilities using the correlation formula in the source and gives counts of paths on a prefix automaton. The finite checks supplement the all-length arguments above.

Searches for the paper, Problem 27, the named symmetry families, overlapping word-race bijections and subsequent 2026 work located the source and related results, including a public proof of the distinct density Conjecture 14. They did not locate an earlier treatment of this construction or a solution to Problem 27. This is a bounded priority check. The construction answers the constant-symmetry option in the problem. [Related Conjecture 14 work](https://github.com/discord9/penney-property-r-density)
