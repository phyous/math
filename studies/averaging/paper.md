## Abstract

In pairwise averaging, a scheduled pair replaces both numbers with their mean. We require the exact global mean at a fixed deadline for every input and every choice of at most $f$ missed pair updates. A missed call leaves both endpoints unchanged. The schedule is fixed in advance, with no feedback, no retries and no memory beyond the one value each agent holds. If a pair could notice a miss and try again, the lower bound below would not apply. On any allowed graph, the minimum number of calls is exactly $f+1$ times the no-failure minimum. This also holds for total nonnegative call cost. For $n=2^k$ agents allowed to pair freely the no-failure minimum is $nk/2$ calls, proved by Shi, Li, Johansson and Johansson (2016), so the robust minimum is $(f+1)nk/2$. We prove a general decomposition for rank-one linear updates. Every robust word contains $f+1$ disjoint successful subsequences. Failure of an entire synchronized round behaves differently. Among $2^k$ agents allowed to pair freely, one lost round costs only one extra round, whereas one lost pair costs $k$ extra rounds.

## Which failures are being counted?

There are $n$ real numbers, one per vertex. A call on edge $ij$ replaces both values by their arithmetic mean, with all others unchanged. Its matrix is
$$
P_{ij}=I-\tfrac12(e_i-e_j)(e_i-e_j)^\mathsf{T}.
$$
A missed call leaves both values unchanged. The schedule is fixed, with no feedback, auxiliary memory or unilateral changes. A successful word has matrix $J=\mathbf1\mathbf1^\mathsf T/n$, hence succeeds on every input. A word is $f$-robust if every deletion of at most $f$ calls leaves product $J$. Each occurrence counts separately, even on the same edge.

Shi et al. [1, Theorem 1] establish the exact no-failure complexity on unrestricted pairs, counting two node updates per call. Failure-tolerant gossiping also has a long history for **dissemination** [2], where every participant may collect and retain messages. A single running mean has different algebra. Other consensus work treats unreliable communications [3] or schedules with time-varying weights [4]. We ask about exact matrix equality under arbitrary deletions of a bounded number of fixed calls.

## A decomposition lemma

A chronological word $P_1,\ldots,P_m$ acts by $P_m\cdots P_1$. Suppose each $P_i$ is a linear map with $\operatorname{rank}(I-P_i)\le1$. Let the target be any fixed linear map $J$, and suppose the product stays equal to $J$ after any $f$ or fewer deletions.

**Lemma.** If $f\ge1$, the positions split into a successful subsequence $E$ and a remaining subsequence $R$ robust to $f-1$ deletions. No contiguity is required.

**Proof.** Put a position $i$ in $E$ exactly when it changes the intact prefix product, so with $A=P_{i-1}\cdots P_1$ we have $P_iA\ne A$. Deleting all other positions leaves the intact product unchanged, by induction on prefixes.

Fix any set of at most $f-1$ missed positions in $R$. Consider an $i\in E$, and let $B$ be the product of the original suffix after $i$ with only the prescribed misses **later** than $i$ deleted. In this comparison leave the prefix intact. Robustness with and without deletion of $i$ gives
$$
BP_iA=BA=J.
$$
The image of $(I-P_i)A$ is a nonzero subspace of the at-most-one-dimensional image of $I-P_i$. These images therefore coincide. Since $B$ kills the former it kills the latter and $BP_i=B$.

Return to the whole word with all prescribed misses in $R$. Remove the positions of $E$ in reverse order. Each deletion leaves its suffix product unchanged by the preceding equality, so when the next position is reached its actual suffix is exactly the required $B$. The equality holds on all inputs, regardless of the earlier omissions. The final product is the product of $R$ with the prescribed misses, and is still $J$. $\square$

## Sharp cost on any graph

Iterating the lemma gives $f+1$ disjoint successful subsequences. If $C_G$ is the minimum ordinary cost on graph $G$, with a fixed nonnegative cost per edge, the robust cost is at least $(f+1)C_G$. For averaging the bound is attained by repeating a minimum-cost ordinary word $f+1$ times. At least one copy is intact. All preceding calls preserve the global sum and all later calls fix a constant vector. If no successful word exists the robust task is impossible already without omissions. The upper bound uses these preservation properties of the averaging target.

For unrestricted pairs, $n$ must be a power of two because every coefficient is dyadic. For $n=2^k$, the ordinary call minimum is $nk/2$ [1]. To recall the lower bound, regard every row of the current averaging matrix as a probability distribution. Its entropy in bits starts at zero and must end at $k$. Replacing two rows by their common mean increases the total by at most two bits, because sampling from an equal mixture requires at most one extra bit to select the component. A sequence of $k$ perfect matchings along successive coordinates of a binary cube reaches the bound. Consequently the sharp call count is
$$
(f+1)nk/2.
$$
Even with parallel execution, at most $n/2$ disjoint calls fit in one round. Repeated cube schedules attain the resulting lower bound of $(f+1)k$ rounds.

## Losing an entire round instead

Suppose a failure now suppresses **all** calls of a round, with no partial losses. A round consists of a matching. Allow any pairing and take $k\ge1$.

**One failure.** The optimum is $k+1$ rounds. One input can influence at most twice as many outputs per round, so $k$ surviving rounds are necessary. For sufficiency, label the agents by $k$ bits. Use the $k$ matchings that flip one coordinate, followed by the matching that flips all bits together. Any $k$ of these flip vectors form a basis over the binary field. After their averaging steps every agent holds an equal mixture over all subset sums of those vectors translated by its label. Each label occurs once. With no deletion the last matching preserves the mean.

**Two or more failures.** For $k\ge2$ and $f\ge2$, at least $k+f+1$ rounds are needed. Suppose $k+f$ suffice. Keep the first $k-2$ rounds and any two of the remaining $f+2$. For a particular input, let $S$ be the set influenced by it after the prefix. Then $|S|\le n/4$. Represent each remaining matching by its swap permutation $M_i$, fixing idle agents. To reach everyone after rounds $i<j$, the sets
$$
S,\qquad M_iS,\qquad M_jS,\qquad M_j M_i S
$$
must cover all vertices. They therefore have size $n/4$ each and are disjoint. Considering every pair forces $S$ and all $f+2$ sets $M_iS$ to be pairwise disjoint. There are at least five such quarter-sized sets, which is impossible.

For eight agents and two missing rounds, the lower bound of six rounds is tight. Choose six of the seven nonzero flip vectors on three bits. Any four span, since a plane has only three nonzero vectors. The surviving subset sums are uniform because every label has equally many preimages.

For example, 1,024 participants need 10 perfect rounds without losses, 11 with one complete round missing, or 20 if a single pair might miss its call. These models are incomparable. An all-or-nothing round is an additional coordination assumption. The shorter protocol relies on it.

## Replay and boundaries

The Python program checks all 2,015,539 ordered call words of length at most eight on four agents with exact dyadic matrices. Of the 1,679,616 words of length eight, 188,376 are exact and 888 handle every single missed call. None of the shorter words tolerates one deletion. The script verifies the decomposition for every one of the 888, tests all omissions of up to two calls from a 36-call eight-agent protocol and all omissions of up to two rounds from its six-round counterpart. The three-round four-agent design survives any whole-round loss but fails on two of its six possible single-call misses.

Lean proves the deletion counting theorem for arbitrary words and targets under the displayed local redundancy rule, and verifies that a rational rank-one linear response implies that rule. The entropy lower bound, identification of that response with averaging, round constructions and upper bounds are analytical.

The results do not cover retry feedback, unequal unilateral packet delivery, auxiliary state, randomized success probabilities, or a tolerance on the final error. In particular, a guarantee for a fixed number of deleted **occurrences** is different from withstanding a link permanently disappearing.

## References

1. G. Shi, B. Li, M. Johansson and K. H. Johansson, [Finite-Time Convergent Gossiping](https://arxiv.org/abs/1206.0992), IEEE/ACM Transactions on Networking 24 (2016), Theorem 1.
2. Z. Hóu and M. Shigeno, [New bounds on the minimum number of calls in failure-tolerant gossiping](https://doi.org/10.1002/net.20259), Networks (2008).
3. B. Oróstica and F. Núñez, [Robust Gossiping for Distributed Average Consensus in IoT Environments](https://doi.org/10.1109/ACCESS.2018.2886130), IEEE Access (2018).
4. A. Falsone, K. Margellos, S. Garatti and M. Prandini, [Finite time distributed averaging over ring networks](https://arxiv.org/abs/1608.08358), author manuscript (2016).
