## Abstract

How many individual pairwise results suffice to prove that a named contender cannot even tie for first? Contet, Grandi and Mengin [1, §5] conjectured polynomial time for finding a smallest such explanation under Borda and Copeland tournament scoring. We give an exact formula and an algorithm using $O(m^2)$ arithmetic operations for $m$ contenders, independent of the common multiplicity $n$ of each pair. For a loser at or above the mean, a shortest proof can always cite one higher scorer or use the average of all rivals except one. The second option can save $n$ results, and no more. An extension minimizes any additive secondary cost among shortest proofs. Completions are arbitrary weighted tournaments, so the result allows inconsistent comparisons and does not impose transitivity within ballots.

## What constitutes an explanation?

Consider a round robin, with every pair playing $n$ times and one point for each victory. A published table contains entries $a_{ij}$, the number of times $i$ beat $j$. Thus $a_{ii}=0$, $a_{ij}\ge0$, and $a_{ij}+a_{ji}=n$ for $i\ne j$. All counts are integers. The score $s_i=\sum_j a_{ij}$ is the tournament version of Borda. With $n=1$ this is Copeland on an unweighted tournament. The contenders of maximum score all win, including ties.

Fix a loser $\ell$. Reveal just $X_{ij}$ of the victories of $i$ over $j$, with $0\le X_{ij}\le a_{ij}$. A completion can allocate the remaining $n-X_{ij}-X_{ji}$ points of each pair independently to its two endpoints. The support $X$ certifies the loss if $\ell$ loses in every completion. Its size is $\sum_{i,j}X_{ij}$. A minimum-size certificate is automatically minimal under inclusion. It is precisely a smallest destructive minimal support in [1, Definitions 1–3].

The distinction between one rival and a group matters. In a five-team league in which each pair plays 100 times, suppose team 0 has 200 wins. Revealing 200 defeats limits its final score to 200, yet the average is also 200. A single opponent may require another 201 disclosed results to prove it has more. Three rivals already have 300 points among themselves. If the 200 disclosed defeats were all against this group, just 101 more wins against the remaining rival bring their total above 600. We show when this argument is best possible.

Contet, Grandi and Mengin [1, Theorem 6 and Appendix B, pp. 23–25] give the below-average formula, the single-rival bound and an optimization over coalitions. Their Appendix already notes the benefit of retaining the losses of $\ell$. They leave polynomial solvability open in §5 and §6. The issue is how to avoid searching all coalitions. The earlier constructive problem of certifying a winner [2, §4.4] requires that one particular entrant succeed in every completion. Here the rival who finishes ahead may change.

## Exact size

Write $D=n(m-1)$, $t=s_\ell$ and $V=\{i:i\ne\ell\}$. Each contender plays $D$ games and the mean score is $D/2$.

**Theorem 1.** For $t<D/2$ the minimum size is $\lfloor D/2\rfloor+1$. For $t\ge D/2$, put
$$
 M=\max_{i\in V,\ s_i>t} a_{i\ell},\qquad
 B_x=n-(m-2)(t-D/2)-a_{x\ell}.
$$
The minimum size is
$$
 \boxed{L=D+1-\max\left(\{M\}\ \cup\
          \{B_x:x\in V,\ s_x<mD/2-(m-1)t\}\right).}       \tag{1}
$$
The maximum defining $M$ is nonempty. In this second case $m\ge3$, and the product $(m-2)(t-D/2)$ is integral because $(m-2)(m-1)$ is even. The algorithm returns the retained counts as well as their sum.

### A cut characterizes forced losses

For any partial table let $d=\sum_i X_{i\ell}$. For each nonempty $K\subseteq V$ of size $k$, let $e_K=\sum_{i\in K,j\notin K}X_{ij}$. A loss is forced exactly when some $K$ satisfies
$$
 n\binom{k}{2}+e_K>k(D-d).                              \tag{2}
$$
This is the Schwartz criterion [3] in the form of [1, Theorem 2 and Appendix A.2]. The left side is the least total score of $K$. The right side is $k$ times the best possible score of $\ell$, so sufficiency follows.

For necessity give $\ell$ all of its undisclosed games. This can only help a possible win. Each rival now has a fixed number $f_i$ of revealed wins. If some $f_i>D-d$ we have (2) with $k=1$. Otherwise create $D-d-f_i$ slots for each rival and seek to assign each remaining game to one slot of either endpoint. Failure, by Hall's theorem, gives a collection of games with more games than slots at their endpoints. Take these endpoints for $K$. Counting all remaining games inside $K$ can only increase the excess. Their number plus $\sum_{i\in K} f_i$ is exactly $n\binom{k}{2}+e_K$, proving (2). An assignment would instead complete the tournament with $\ell$ a co-winner.

Put $W=|X|$. Both $e_K$ and $d$ are at most $W$, so (2) gives
$$
 2(k+1)W>(k+1)D+n(k-1)(m-1-k)\ge(k+1)D.
$$
When $t<D/2$ the corresponding lower bound is attained by revealing $\lfloor D/2\rfloor+1$ defeats of $\ell$. That forces it below the mean. This proves the first case.

### The right price for a coalition

Now $t\ge D/2$. A witness $K$ must have $\sum_{i\in K}s_i>kt$, because the full table is itself a completion. Call such a set eligible. The whole of $V$ cannot be eligible since the total score is $mD/2$, hence $k\le m-2$.

Set $Y_K=\sum_{i\in K}a_{i\ell}$. At most $Y_K$ entries counted with multiplicity in $e_K$ can also contribute to $d$. Using (2), integrality and $d\le D-t$ gives
$$
\begin{aligned}
 W&\ge d+e_K-Y_K\\
  &\ge D+1-Y_K+(k-1)(t-nk/2)+(k-1)(D-t-d).
\end{aligned}                                                    \tag{3}
$$
For an eligible $K$, its minimum certificate size is exactly
$$
 C_K=D+1-Y_K+(k-1)(t-nk/2).                                 \tag{4}
$$
Indeed, take all $D-t$ defeats and then add
$$
 R_K=kt+1-n\binom{k}{2}-Y_K
$$
wins by $K$ over $V\setminus K$. There are enough by eligibility. Also $R_K\ge1$ since $t\ge n(m-1)/2$, $k\le m-2$ and $Y_K\le kn$. This achieves (4).

### Why only two shapes matter

Pick $i\in K$ with $s_i>t$. At most $n$ defeats of $\ell$ come from any other member, so
$$
 C_K-C_{\{i\}}\ge(k-1)\big(t-n(k+2)/2\big).                  \tag{5}
$$
For $k\le m-3$ this is nonnegative. Thus whenever at least two rivals lie outside the coalition, a single rival does at least as well. The best such singleton costs $D+1-M$.

All that remains is $K=V\setminus\{x\}$. Its eligibility is equivalent to $mD/2-t-s_x>(m-2)t$. Substituting $Y_K=D-t-a_{x\ell}$ into (4) gives $C_K=D+1-B_x$. This proves (1). One pass computes all scores, one scan compares the two kinds of witnesses, and another pass fills the counts in the construction of (4). These take $O(m^2)$ arithmetic operations on $O(\log(mn+1))$-bit integers. The bound concerns the matrix of counts. Printing every game separately could take longer.

For Copeland above or at the mean, the answer is $m-1$ or $m$. The saving of one occurs when a stronger rival beat $\ell$, or when $t=D/2$ and $\ell$ beat a lower scorer. Indeed $B_x$ can reach one only in the latter case. If neither test passes, the answer is $m$. This decides the interval left in [1, Corollary 1] in the at-or-above-average case.

**Boundary corrections.** Two printed inequalities in [1, p. 12] matter for implementing the rule. Theorem 6(ii) asserts a strict lower bound $L>\lceil(D+1)/2\rceil$. With three contenders, let 2 sweep 0, let 0 sweep 1, and let 2 beat 1 at least once. Target 0 has score $n=D/2$. Its $n$ defeats plus a single win of 2 over 1 certify the loss, meeting the universal lower bound $n+1$ exactly. Excluding the whole of $V$ as witness on p. 24 does not exclude equality via a singleton. Also, Corollary 1(i) uses $t<\lfloor(m-1)/2\rfloor$. For even $m$, the below-mean branch includes equality at this floor. In a transitive four-team tournament the third team has one win, and its two defeats certify the loss by forcing its maximum below $3/2$. The printed second branch would give three results.

### A sharp separation

No saving over the best single rival can exceed $n$, since $B_x\le n$ and $M\ge0$. Let $m=2h+1\ge5$. Number the contenders modulo $m$ and have each one sweep its next $h$ opponents. Reverse the sweep of 1 over 2. Now $\ell=0$ has score $hn$, only team 2 has more, and only team 1 has less. Both lost to 0. Thus $M=0$ and $B_1=n$. For $m=5,n=100$ the scores in order are $200,100,300,200,200$. This realizes the opening example, with 301 results necessary and sufficient against 401 for a single rival. The construction uses a tournament and need not be realizable by transitive ballots.

## Choosing among shortest explanations

Suppose each directed result $i$ over $j$ has a secondary price $p_{ij}$. We can minimize $\sum p_{ij}X_{ij}$ among all size-$L$ certificates using $O(m^2\log m)$ comparisons and arithmetic operations. This allows, for example, a preference for disclosing results that are easy to document. The prices may be signed. No price trades away minimum cardinality.

Each family below specifies mandatory counts and a pool from which to fill to size $L$. Use the cheapest available units, sorting by price and taking counts in blocks. Exchanging one expensive unit for a cheaper unused one proves optimality within a family.

* If $t<D/2$, take any $L$ defeats. There is just one possible exception to this form. When $m=3$, a rival $i$ that swept $\ell$ may use all $n$ of those wins plus one victory over the third contender, if available. To see completeness, suppose $d<L$. Then $2d\le D$ and $2e_K\le D+2$. In (2) these imply $nk(m-k)\le D$, forcing $k=1$ or $m-1$. The latter fails since $e_V=d$. For a singleton, $e_K+d\ge D+1$ forces even $D$, $d=D/2$, $e_K=L$. All results are wins of that singleton, of which $D/2$ are over $\ell$. Consequently $D/2\le n$, leaving only $m=3$ since for two contenders $e_K=d$.
* Otherwise, for each eligible singleton $i$ of optimal cost, require its $a_{i\ell}$ wins over $\ell$. The pool consists of other wins of $i$ and other defeats of $\ell$. Equality in (3) requires the full overlap and no unrelated results. Conversely, filling the pool gives $e_K+d=D+1$ as required.
* For each eligible optimal witness with $k\ge2$, (3) forces $d=D-t$ and all remaining results to be wins of $K$ over $V\setminus K$. These form the pool. It suffices to examine $k=m-2$ and, only when $m\le7$, $k=m-3$. Indeed (5) is strictly positive for $2\le k<m-3$. Equality for $k=m-3\ge2$ requires $t=D/2$ and $Y_K=a_{i\ell}+(m-4)n$. Since $Y_K\le D/2$, necessarily $m\le7$.

After computing scores there are $O(m)$ families with $O(m)$ counts each, including the bounded exceptions. This proves the secondary claim. Arbitrary prices as the sole objective could select larger certificates. That problem is outside the result.

## Replication and scope

Run `python3 check.py`. The program constructs certificates and compares their sizes and secondary prices with exhaustive searches. It designates contender 0 by symmetry, enumerates full tables for seven $(m,n)$ pairs up to five contenders, then tests every subtable of each losing table. A recursion fills one undecided pair at a time to check whether a co-win is possible, without using (2). The run covers 1,336 losing tables and 1,424,798 table–subtable pairs. Separate checks enumerate every coalition in larger samples, buying the most effective units first for that fixed coalition. The cyclic family tests include multiplicities of $10^{80}$.

The accompanying Lean file checks the overlap inequality, singleton replacement, the complementary cost identity and the exclusion of interior cuts when a smallest below-average explanation omits a loss unit. The matching argument, enumeration of families and implementations are outside that formal check.

The independent pair convention is essential. A disclosed comparison carries no voter identity and implies no other result by transitivity. This theorem gives no bound on the smallest number of entire ballots to reveal.

## References

1. C. Contet, U. Grandi and J. Mengin, [Characterizing Necessary Losers to Explain Tournaments Solutions](https://arxiv.org/abs/2608.23446v2) (2026). See §§2–3 for the model, [p. 12](https://arxiv.org/pdf/2608.23446v2#page=12) for the conjecture, [pp. 17–19](https://arxiv.org/pdf/2608.23446v2#page=17) for the cut criterion and [pp. 23–25](https://arxiv.org/pdf/2608.23446v2#page=23) for existing size bounds and the optimization step.
2. C. Contet, U. Grandi and J. Mengin, [Explaining Tournament Solutions with Minimal Supports](https://arxiv.org/abs/2509.09312), §4.4, on certifying winners.
3. B. L. Schwartz, [Possible Winners in Partially Completed Tournaments](https://doi.org/10.1137/1008062), SIAM Review 8 (1966), 302–308. We use the formulation in [1] and included its matching proof above.
