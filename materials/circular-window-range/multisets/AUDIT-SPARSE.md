# Extremal sparsity in the Yang–Zhang optimal-window multiset problem

The equality case of the interior-letter bound is valid and admits a complete classification. For every even k≥2 there is exactly one sparse multiset, with multiplicities

    ((k²−k+2)/2, 1, …, 1, (k²−k+2)/2).

Its realizations up to rotation, with orientation retained, number (k²/2)(k−1)!. For every odd k≥3 equality is impossible, so at least k interior letters occur. This concerns the sparse boundary of Problem 1; it does not characterize all optimal multisets. [Yang and Zhang, Mathematics 14 (2026), 1252](https://doi.org/10.3390/math14081252)

## Checking the reduction from permutations to circular words

Let n=k²+1. Write the original permutation as π on Z/n and its k-window sums as sᵢ. If they have the optimal range k, write aᵢ=sᵢ−m with m=min sᵢ. The windows starting at i,i+k,…,i+(k−1)k omit just πᵢ₋₁, so

    Σ_{t=0}^{k−1} a_{i+tk} = n(n+1)/2 − km − π_{i−1}.

The left sides are in [0,k²]. The right sides are n distinct consecutive integers; hence both sides run exactly from 0 to k², and m=kn/2. Read the a in k-step order: xⱼ=a_{jk}. This is a reindexing since gcd(k,n)=1. The ordinary cyclic k-window weights of x are precisely the left sides above.

Conversely, given x on {0,…,k} with all these weights, undo the reindexing to a, set Wᵢ=Σₜa_{i+tk} and take πᵢ₋₁=n−Wᵢ. This defines a permutation. The identity Wᵢ₊₁−Wᵢ₊ₖ₊₁=aᵢ₊₁−aᵢ proves that its k-window sums differ from a by a constant. Their total is kn(n+1)/2 and Σaᵢ=nk/2, so that constant is kn/2. Presence of weights 0 and k² guarantees both extreme letters in x. This bijection also descends to oriented arrangements modulo cyclic rotation because rotation in k-step order permutes the original rotations bijectively.

## The lower bound and its rigidity

Let c count positions of x carrying a letter in {1,…,k−1}, called markers. The k(k−1) nonmultiples of k in [0,k²] must each occur in a window containing a marker. Since each marker occurs in k distinct windows, c≥k−1.

At equality, the windows incident to the markers are precisely those nonmultiples, and each has one marker. For r=1,…,k−1 all k weights congruent to r must then come from a unique marker of value r. The cyclic distance between successive markers is at least k, so each intervening gap has length at least k−1 and contains only endpoints 0,k.

Consider the k windows containing marker r, in order of starting position. Write their weights r+k tⱼ. They visit every integer t from 0 to k−1, without repetition, and successive values differ by at most one. They therefore run monotonically between the two extremes. In the increasing orientation every departing endpoint is 0 and every arriving endpoint k, with the roles reversed in the decreasing orientation. The k−1 letters immediately before the marker are consequently constant, the k−1 immediately after it have the opposite value, and every marker changes the endpoint type.

## The gap which contains a direct transition

In each gap consider its windows containing only endpoint letters, and record their weights divided by k. Their values are all distinct across all gaps, and successive values within a gap differ by at most one. Any gap sequence of at least two such windows is therefore strictly monotone with unit steps.

If the two prescribed end runs of a gap are opposite, then the first and last k−1 letters already give length at least 2k−2. The first k-window in the gap contains either 0 or 1 upper endpoints, and the last either k−1 or k, or conversely. This gap therefore accounts for every t=1,…,k−1. For k=2 the gap has length at least 2; irrespective of the first or last two symbols, a transition of the opposite end values supplies an adjacent pair with t=1. Hence at most one such gap exists.

For k≥3 a gap with equal prescribed ends and a nonconstant interior would have length at least 2k−1. Its k or more windows would have to traverse distinct consecutive t's although both end values lie in {0,1}, or both in {k−1,k}. Their endpoints would differ by at most one, contradicting monotonicity. For k=2 a gap returning to its initial symbol after visiting the other has at least two transitions; each transition would give the same t=1. Thus all same-end gaps are pure for every k≥2. At least one opposite-end gap is required, since some window has normalized weight t=1 and no pure gap produces that value. Each marker changes the endpoint type and the unique mixed gap changes it once from one prescribed end to the other. Returning to the starting type requires an even number of changes, so k=(k−1)+1 is even.

For precision one can also show the mixed gap contains exactly one direct transition. Its length L satisfies 2k−2≤L≤2k: it has L−k+1 windows having only k+1 possible weights. If L is 2k−2 or 2k−1, the two prescribed end blocks leave at most one free letter, giving exactly one transition. If L=2k its k+1 windows take every value 0 through k in monotone order. The first and last windows are then pure and opposite, determining the entire gap. Thus both constant runs in this gap have length k−1 or k. A pure gap has the same two possible lengths because two windows with the same extreme weight are forbidden.

## All equality configurations and their number

The circle therefore has k alternating endpoint runs. There is exactly one unmarked transition, the other k−1 boundaries carrying the k−1 differently valued markers. Exactly one 0-run and exactly one k-run have length k, since weights 0,k² each occur once. Every other run has length k−1. The total length is k(k−1)+2+(k−1)=k²+1. This also proves the stated endpoint multiplicities.

Conversely, start with this description, choosing the locations of the two length-k runs arbitrarily, one in each color. A marker of value r contributes all weights r+kt for 0≤t≤k−1. At the direct boundary the k−1 straddling windows contain 1,…,k−1 upper endpoints. The two length-k monochromatic runs supply weights 0,k². This accounts for all n weights exactly once.

Anchoring at the unique direct boundary gives two choices of orientation of the adjacent endpoint types, (k/2)² choices for the long runs, and (k−1)! orders of the labels. This gives (k²/2)(k−1)! oriented rotation classes. Reversal interchanges the directions of the unique direct boundary, so quotienting also by reversal halves that number. In particular k=2 gives 2 oriented classes and k=4 gives 48. At k=2 a representative is 00221. At k=3 every extremizer has at least three interior letters; the actual small enumeration gives four. The general odd-k lower bound here does not assert attainability of k.

The companion audit script directly generates all classified words for k=2,4,6 and verifies that each has every weight and reconstructs a permutation whose actual cyclic sums give the prescribed word. It also tests the gap lemma on binary gaps up to the theoretical maximum width for k=2,…,7 and compares the k=2,4 class counts to a separate exhaustive equality-case search without using the gap classification.
