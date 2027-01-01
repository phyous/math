## Abstract

How much of a bin packing instance must be sampled before an adversary chooses the order of the remaining items? Suppose all items must be packed, the uniformly sampled fraction $p$ is packed first, and the offline optimum is $M\ge2$. We prove that the minimax expected number of extra bins, over arbitrary item counts, is of order
$$
                   1+\min\{M,\sqrt{M(1-p)/p}\},\qquad 0<p<1.
$$
Both alternatives in the lower bounds can have the same number of items, total volume and optimum. The threshold for an asymptotically optimal ratio is $pM\to\infty$. We also give sharp square-root bounds with one sample per independent distribution. For random permutation arrivals we obtain expected overhead $O(\sqrt M)$ with known length and $O(\sqrt M\log^{3/4}(2+M))$ with unknown length. The analysis charges forecasting errors by their volume. An algorithm for unknown length releases small copies of a packing gradually, using a two-dimensional matching bound to control all possible stopping points.

## 1. Models, comparisons and results

A bin has capacity one. The input $I$ consists of $n$ labeled items with sizes in $(0,1]$, total volume $V$ and offline optimum $M=\operatorname{OPT}(I)$. An online placement into a bin is irrevocable. There is no restriction on the number of open bins. We call the number of bins used minus the offline optimum the regret. Next Fit, which closes its current bin whenever the next item will not fit, uses at most $2V+1$ bins because each two consecutive bins have combined load greater than one. In particular $V\le M\le2V+1$.

We use the three models in [Darmasubramanian, Jha, Khan and Sreenivas, pp. 3–5](https://arxiv.org/abs/2612.34286v1), abbreviated DJKS. Their common construction learns a grouping from data and reserves places in an approximate offline packing. We use a related packing idea with different error estimates, in order to ask for the sharp amount of information and the cost in extra bins.

### Adversarial order with a sample

A uniformly random subset of exactly $pn$ items is available offline, where $p$ is a known rational in $[0,1]$ and $pn$ is an integer. The algorithm knows $n$. In the **sample-first** convention, the sample is packed before the unsampled items arrive, possibly in an order depending on the sample. We charge for the entire packing and compare with $M$ on the entire input. This specifies the timing of the offline placements. We address two alternative conventions in §5.

Write $R(M,p)$ for the infimum over algorithms of the worst expected regret, allowing any $n$ with $pn$ integral, any such input of optimum $M$ and any order of the remainder. Expectation includes the sample and any algorithm randomness. Set
$$
 D(M,p)=\min\{M,\sqrt{M(1-p)/p}\},\qquad D(M,0)=M.
$$

**Theorem 1.** With absolute positive constants, uniformly over integers $M\ge2$ and rationals $0\le p<1$,
$$
                     R(M,p)=\Theta(1+D(M,p)).
\tag{1}
$$
At $p=1$ the regret is zero with exact offline packing. The lower bound holds even when the algorithm is told $M$ and $V$. The upper bound does not require that information. On rational inputs a randomized expected polynomial-time algorithm achieves $O(D(M,p)+\log(2+M))$.

The supremum over $n$ matters at small error scales. With only one unsampled item one could choose an optimal sample packing having a largest possible single gap, which would always extend optimally. The constant in (1) for $p$ close to one uses many very small items.

DJKS Theorem 1.3 gives $M+o(M)$ for $p=\Omega(V^{-1/20})$. Their Appendix F gives a ratio bounded away from one when $p=o(1/M)$. Equation (1) identifies the intervening threshold. As $M$ tends to infinity, expected regret uniformly $o(M)$ is possible precisely when $pM\to\infty$. This conclusion also holds for the efficient upper bound. We do not claim an optimal constant ratio below the threshold.

### Independent distributions and random order

In the **prophet model**, sizes are independent with possibly different distributions. Before any arrival the algorithm receives one independent sample from each distribution. The number of distributions, hence the length, is known. Those samples are advice only. Put $\bar M=\mathbb E\operatorname{OPT}(I)$.

**Theorem 2.** With one sample per distribution, expected regret is $O(1+\sqrt{\bar M})$. There are families with $\bar M$ arbitrarily large requiring $\Omega(\sqrt{\bar M})$ even for randomized algorithms given the distributions themselves.

In **random order**, a fixed multiset of items arrives in a uniform permutation. The algorithm can be given $n$ or can be required to work with no advance knowledge of when arrivals end.

**Theorem 3.** For every fixed multiset, the following expected regret guarantees hold.
$$
\begin{array}{ll}
 \text{Known length}& O(\sqrt M),\\
 \text{Unknown length}& O(\sqrt M\,\log^{3/4}(2+M)).
\end{array}
\tag{2}
$$
The latter algorithm is the same for all lengths. It is evaluated at the end of any fixed input under a random permutation. It requires neither the item count nor a volume estimate in advance. The upper bounds of Theorems 2 and 3 are attainable in randomized expected polynomial time on rational inputs.

DJKS Theorems 1.1 and 1.4 give sublinear regret relative to the optimum. [Liu and Li, Theorems 2 and 4](https://arxiv.org/abs/2112.03200v1) already give $O(\sqrt n)$ for known-length random permutations by solving packings at geometric times. That work uses a least-fitting-slot algorithm and exchangeable random variables. We retain both ideas. The dependence on $M$ matters, for example, when $M$ grows much more slowly than $n$. In the unknown-length case [Rhee and Talagrand, 1993, abstract](https://doi.org/10.1137/0222074) give the order $\sqrt n\log^{3/4} n$ for independent identically distributed sizes with unknown distribution. Our second bound in (2) covers arbitrary fixed populations, with the optimum controlling the scale and no independence assumption on the arrivals.

These horizon conventions matter in comparing lower bounds. DJKS discuss [Shor's 1986 bound](https://doi.org/10.1007/BF02579171) of order $\sqrt{n\log n}$ for uniform sizes. As emphasized by Liu and Li on pp. 1–2, the lack of a known horizon is essential there. Applying such a lower bound to known-length inputs would contradict their theorems. We do not determine the optimal logarithmic factor for unknown length.

[Coffman et al., Theorem 3, pp. 96–97 and 102–105](https://www.dpmms.cam.ac.uk/~rrw1/research/BP1r.pdf#page=3) show that even for uniform sizes on $(0,u]$, $0<u<1$, online expected waste cannot be $o(\sqrt n)$ when the rule is unaware of the length. Offline expected waste is bounded there, so the same obstruction applies to regret. Their argument averages waste over prefixes of a common rule. A costly prefix need not be costly for a rule told its exact terminal length. Our prophet lower bound permits a known horizon and full knowledge of the distributions, and uses nonidentical arrivals. [Gupta and Radovanović, §5](https://arxiv.org/pdf/1211.2687v2#page=25) study independent nonidentical arrivals without a sample under a different benchmark.

Throughout, constants in the bounds are absolute. The first two proofs use only one-dimensional counting estimates beyond standard packing facts. The unknown-length algorithm additionally uses the stochastic upward matching theorem of Rhee and Talagrand.

## 2. Slots and volume discrepancies

Separate sizes into classes
$$
              J_j=(w_j/2,w_j],\qquad w_j=2^{-j},\quad j\ge0.
$$
Only nonempty classes need to be stored. Within a class write $A_j(x)$ for the number of items of a multiset $A$ of size at least $x$. We use thresholds $x$ in the class, including its lower endpoint for the purpose of counting every item of the class. Put
$$
        \mathcal D(A,B)=\sum_{j\ge0}w_j\sup_x|A_j(x)-B_j(x)|.
\tag{3}
$$
Fractional multiplicities are allowed in (3). Two useful elementary bounds are
$$
       \sum_j w_j=2,\qquad
       \sum_j w_j\sqrt{N_j}\le2\sqrt V ,
\tag{4}
$$
where $N_j$ are the class counts of a population of volume $V$. The second uses $\sum_j w_j N_j\le2V$ and Cauchy–Schwarz.

### Online assignment

A packing of a forecast gives one slot per forecast item, of that size. A slot may be released at a prescribed time. On each arrival take the smallest unused, already released slot in the same class that fits. If there is none, spill the item into a separate Next Fit stream shared across all classes and phases.

**Lemma 4.** On any fixed sequence, this greedy assignment has maximum cardinality among matchings respecting classes, sizes and release times. If all slots $B$ are available initially, the aggregate volume spilled on arrivals $A$ is at most $\mathcal D(A,B)$. For ordinary item lists,
$$
          \operatorname{OPT}(A)\le\operatorname{OPT}(B)+2\mathcal D(A,B)+1 .
\tag{5}
$$

**Proof.** Compare with a maximum matching agreeing through the preceding arrivals. If greedy takes a slot that a later arrival uses there, give that later arrival the current arrival's slot in the comparison matching, if one exists. It is at least as large and is already available. If the current arrival had no slot, just move the match to the current arrival. An unused greedy choice is even simpler. If greedy spills, no available slot remains consistent with the fixed earlier choices. This proves the claim by induction.

For initially released slots, the number of unmatched arrivals in class $j$ is $\sup_x(A_j(x)-B_j(x))_+$ by the deficiency form of Hall's theorem. In fact for any nonempty subset of arrivals, its neighbors are precisely the slots fitting its smallest item. Include all larger arrivals to maximize deficiency at that threshold. Multiply by $w_j$ to bound spilled volume, sum, and apply Next Fit for (5). $\square$

### Fractional templates

Let $F(A)$ be the Gilmore–Gomory fractional packing value. A pattern is a multiset of sizes fitting one bin, allowing arbitrary multiplicities even if the input has fewer copies. Nonnegative fractional numbers of patterns must cover each size's demand. We minimize their sum. See [Hoberg and Rothvoss, equation (1) and Theorem 2](https://arxiv.org/abs/1503.08796), who give a randomized expected polynomial-time packing of cost
$$
                        F(A)+O(\log(2+F(A)))
\tag{6}
$$
or less for integral demands. In particular the same upper bound holds for the offline optimum. We can use $F(A)\le2\operatorname{vol}(A)$ by paying separately for each size $x$ using patterns with $\lfloor1/x\rfloor\ge1/(2x)$ copies.

For any nonnegative fractional demands,
$$
                    F(A)\le F(B)+2\mathcal D(A,B).
\tag{7}
$$
Indeed the matching argument with all slots available holds for fractional multiplicities by scaling rational amounts to integers, or directly by divisible flow. Fractional slots can be replaced by smaller items assigned to them. To justify this within the pattern LP, distribute each occurrence of a slot over the proportions of sizes replacing it, deleting unused portions. Take the product of these distributions within each pattern and split its weight accordingly. All resulting patterns fit. Remaining demand of volume $v$ costs at most $2v$ as above. We need (7) only for rational multiplicities. The argument also shows $F(A)\le c F(B)$ whenever every class tail count of $A$ is at most $c$ times its counterpart in $B$, since the unmatched mass on the demand side is then zero.

For a sample $S$ and a nonnegative multiplier $c$, define a forecast $B_c(S)$ by sorting each class in decreasing size. For its $i$th item make
$$
                     \lfloor ci\rfloor-\lfloor c(i-1)\rfloor
$$
copies of that size. Every class tail count of the forecast is exactly the floor of $c$ times the corresponding sample count. This statement holds at ties because a threshold takes the entire tie. It implies
$$
    F(B_c(S))\le c F(S),\qquad
    \mathcal D(B_c(S),c S)\le2 .
\tag{8}
$$
No one has to enumerate tiny unobserved sizes in this construction.

## 3. Finite population estimates and the sample-first upper bound

Let $S$ be a uniformly selected subset of an $n$-item list $I$, of size $pn$. Write $q=1-p$.

**Lemma 5.** There is an absolute $C$ such that
$$
           \mathbb E\,\mathcal D(S,pI)\le C\sqrt{p q V}.
\tag{9}
$$
Also $\mathbb E|\operatorname{vol}(S)-pV|\le\sqrt{p q V}$.

**Proof.** In one class put its $N$ labels first in decreasing size, then list the other labels. In this order the sample indicators form a uniform binary string with $pn$ ones. Put $Z_i$ equal to their sum through position $i$ minus $pi$. For $i<n$, $Z_i/(n-i)$ is a martingale since the conditional chance of a one at the next position is $p-Z_i/(n-i)$. Also $\mathbb E Z_i^2\le i p q$ by negative pairwise covariances. For $N\le n/2$, Doob's square-integrable maximal inequality gives
$$
       \mathbb E\max_{i\le N}|Z_i|
         \le 2n\sqrt{Npq}/(n-N)\le4\sqrt{Npq}.
$$
Otherwise apply the same bound through $\lfloor n/2\rfloor$ from both ends, using $Z_n=0$. The trivial one-item case has no discrepancy. Every class tail is one of these prefixes. Apply (4). For the volume use the same covariance bound and $\sum_i x_i^2\le V$ for the actual sizes $x_i$. $\square$

For $p>0$, make a joint packing of the offline sample $S$ and the forecast $B=B_{q/p}(S)$. Place $S$ exactly as indicated. Match arrivals of the remaining items $U$ to the reserved slots $B$ by Lemma 4. For every sample,
$$
  \mathcal D(S+B,I)=\mathcal D(B,U)
       \le 2+p^{-1}\mathcal D(S,pI).
$$
Here addition means multiset union. An exact joint packing costs at most $M+2\mathcal D(B,U)+1$ by (5). The separate spill costs at most $2\mathcal D(B,U)+1$ more. By (9), the expected regret is $O(1+\sqrt{qV/p})$. The same procedure has expected cost $O(1+V)$, since $\mathbb E\operatorname{vol}(S+B)\le V$ by the tail floors and spilled volume is at most $V$. This gives the minimum in (1) without estimating $V$. At $p=0$ use Next Fit directly.

All these comparisons hold for every order after observing the sample. For an efficient implementation use (6) in the joint packing. The expected extra term is $O(\log(2+M))$ by Jensen's inequality and the same expected volume bound. The total number of forecast items is at most $qn$. This proves the upper statements of Theorem 1.

## 4. Two sample-first lower bounds

The first construction controls growing errors and the second supplies the constant in (1), even when $1-p$ is very small. For both, items can be given a random labeling independent of the uniform sample. Conditional on sample counts by type, label information is then generated by a common randomization under both alternatives. An average lower bound over labelings implies a worst-case lower bound. In particular we do not encode the population in the labels.

### A sampling comparison

Let two population types have counts $a,b\ge1$. Replace them by $a+1,b-1$, leaving all other counts fixed. Write $i,j$ for their sample counts. At points of positive probability under the first law the second-to-first likelihood ratio is
$$
                  \frac{(a+1)(b-j)}{(a+1-i)b}.
$$
This follows from the two changed binomial coefficients in the hypergeometric law. Total variation is the first-law expectation of the positive part of one minus this ratio, including when the supports differ. Outside the event $a+1-i<qa/2$ the positive part is bounded above by
$$
       \frac{2\big((a+1)|j-pb|+b|i-pa|+pb\big)}{qab}.
$$
The excluded event has probability at most $4p/(qa)$ by the variance bound in Lemma 5. Using that bound again in the numerator, and the trivial total variation bound of one, proves that for $p<1$ the change in the sample law is at most
$$
                      C_1\sqrt{\frac p{q\min(a,b)}} .
\tag{10}
$$
In particular, an absolute number of small changes can be hidden in sufficiently large type counts even at a very high sampling rate.

### Pairing before the large items arrive

For now take $M\ge5$. Put $R=\lfloor M/5\rfloor$, $d=M-5R$, and choose $n\ge10R+10$ with $pn$ integral. Use $\tau=1/(100n)$. For an integer $0\le h\le R/10$, take the following list.

| Size | Count |
|---|---:|
| $0.4$ | $4R$ |
| $0.6$ | $2R+2h$ |
| $0.8$ | $R+d+2h$ |
| $0.8+(0.4-\tau)/3$ | $R-3h$ |
| $\tau$ | all remaining items |

The total volume is independent of $h$, since adding one to $h$ changes it by
$$
               2(0.6)+2(0.8)-3(0.8+(0.4-\tau)/3)-\tau=0.
$$
Write $F_0=4R$ and $L_0=2R+2h$. Let $G_0=2R+d-h$ be the total count in the two rows starting at $0.8$. Each of those last $G_0$ items needs a different bin and can share only with tiny items. All tiny items fit in the slack of a single such bin. Each $0.6$ can take one $0.4$, and remaining $0.4$ items fit two to a bin. The optimum is exactly
$$
                G_0+L_0+(F_0-L_0)/2=5R+d=M .
$$

Present all unsampled $0.4$ items first. At that point the number $P$ of bins with two $0.4$ items is final, since all sampled items were packed in advance. There must be at least $F_0-P$ bins containing $0.4$ items, and the $P$ doubles cannot be used by the $L_0$ items. Hence total cost is at least
$$
           G_0+\max\{F_0-P,L_0+P\}
              = M+|P-(R-h)|.
\tag{11}
$$
The lower bound is unaffected by early mixing with the sampled larger items.

Compare $h=0$ with
$$
       h=\left\lfloor c\min\{R,\sqrt{Rq/p}\}\right\rfloor ,
\tag{12}
$$
taking the minimum to be $R$ at $p=0$. The populations differ by $4h$ single substitutions among types whose counts stay at least a fixed multiple of $R$. By (10) and the triangle inequality, the total variation of sample laws is at most $1/4$ for a sufficiently small absolute $c>0$, also ensuring $h\le R/10$. Conditional on common sample data, the count of remaining $0.4$ items is the same. We may present them in random label order, so their labels as well as the algorithm's coins can be coupled identically. The expected sum of the regrets in the two worlds is then at least $3h/4$ by (11), since a common value of $P$ is at distance totaling at least $h$ from the two targets. We used the elementary coupling that puts mass equal to the minimum of the two laws at every common sample. This proves a lower bound $c_2 D(M,p)-O(1)$.

### Two small items that must switch places

A bound only up to a subtractive constant can miss an effect when almost the entire instance is sampled. For any $M\ge2$ and $p<1$, choose $n$ arbitrarily large with $pn$ integral. Choose $N_1,N_2$ differing by at most one with $N_1+N_2=n-M-2$. Put $a=\lfloor N_1/2\rfloor$, $b=\lfloor N_2/2\rfloor$, and take an integer $T>10n$. For convenience measure sizes in integer units with bin capacity $K=10n T^3$, then divide all sizes by $K$.

There are $M-2$ full-bin items and two large items, called anchors, of sizes $K-W_1,K-W_2$, where
$$
        W_1=N_1 T^3+a+T+1,\qquad W_2=N_2 T^2-b+T.
$$
Both anchors exceed half a bin. Two single items, called keys, have sizes $T$ and $T+1$. The remaining types depend on a hidden $t\in\{0,1\}$.

| Size | Count |
|---|---:|
| $T^3+1$ | $a+t$ |
| $T^3$ | $N_1-a-t$ |
| $T^2-1$ | $b+t$ |
| $T^2$ | $N_2-b-t$ |

In each world, all items of the first two rows fit exactly with the first anchor and one key, and all items of the last two rows fit with the second anchor and the other key. Total volume and optimum both equal $M$ after normalizing capacity. Every optimal solution must fill the first anchor's bin exactly. Comparing its residual contents with $W_1$, subtract and read coefficients of $1,T,T^2,T^3$ successively. Each coefficient difference has absolute value below $T$, so each vanishes by reduction modulo $T$ and division. Thus this bin contains all $N_1$ items from the first two rows, none from the last two and exactly one key. The constant term forces
$$
         \text{the key of size }T\text{ shares the first anchor's bin}
                             \quad\Longleftrightarrow\quad t=1.
\tag{13}
$$

Present the remaining anchors and keys before any further items of the four variable types. The decision in (13) has then been made irreversibly. The two population laws differ by two substitutions among types of order $n$. Their sample laws have total variation tending to zero by (10), at fixed $p<1$. On common samples we can couple all data through the decision identically. At least one solution must use an extra bin. This proves a uniform positive lower bound, by taking $n$ sufficiently large for the variation to be at most $1/4$. Together with (11)–(12) this proves Theorem 1, including small $M$.

## 5. Advice only and delayed packing

The phrase “with a sample” can also mean that only unsampled items are packed and charged. This is the alternative in DJKS footnote 3. Retain $M,V$ for the size parameters of the original population and measure regret against $\operatorname{OPT}(U)$ for the unsampled items.

**Corollary 6.** With the sample as advice only, the worst expected regret at fixed $M,p$ lies between $c_3D(M,p)-C_3$ and $C_3(1+D(M,p))$ for absolute $c_3,C_3>0$. Here the upper bound uses exact offline packing, with the same logarithmic addition as in Theorem 1 for an efficient algorithm.

**Proof.** For the upper bound simply pack the forecast alone and compare it to $U$ by (5). For the lower bound repeat (11)–(12). On common samples with counts $s_F,s_L$ of the first two types, the corresponding remaining counts are $F'=4R-s_F$ and $L'=2R+2h-s_L$. The optimal number of double bins before integer rounding, provided $F'\ge L'$, is now
$$
                (F'-L')/2=R-h-(s_F-s_L)/2 .
$$
Thus the two targets still differ by $h$. The regret is at least the absolute deviation from this target minus two bins, allowing ceiling rounding and an extra bin for all tiny items. Indeed when $F'\ge L'$, match all possible complementary pairs and pack the remaining $0.4$ items two per bin for an offline upper bound.

In either world $F'-L'$ has mean at least $qR$ and variance $O(pqR)$ by the individual count bounds and Cauchy–Schwarz. Thus the probability of $F'<L'$ is $O(p/(qR))$ when $q>0$. For $Rq/p$ above a sufficiently large constant, intersecting the common-sample event with both favorable count events still leaves probability at least $1/2$. Coupling the early arrivals as before gives the stated bound after adjusting constants. At smaller $Rq/p$ or at small $M$ the subtractive constant suffices. The endpoints $p=0,1$ follow directly. $\square$

A third possible convention charges the whole population but lets the algorithm **delay** placing sampled items until the end. The upper bound of Theorem 1 remains valid. Its threshold for sublinear regret in $M$ remains necessary as well. Along any subsequence with $pM$ bounded, (12) gives $h=\Omega(M)$, with the implicit constant depending on that bound. At the end of the unsampled $0.4$ arrivals there can be at most $s_F$ additional double bins created later. Their expected number is at most $4Rp=O(1)$. In the coupling for (11) this reduces the lower bound on the sum of regrets by at most twice that expectation. We do not assert the full curve (1) for this delayed convention.

## 6. Prophet bin packing

Use the independent samples as the forecast. The packing of these slots costs $\bar M$ in expectation with an exact offline oracle because the sample list has the same law as the input. With (6) add at most $O(\log(2+\bar M))$ in expectation.

To estimate the spill, generate both lists of sizes and then independently swap the two entries at each index by a fair coin. This preserves the joint law even when all distributions differ. Fix the two lists before swapping. In any size class and above any size threshold, the difference of the two final counts is
$$
        \sum_i \sigma_i\left(\mathbf 1_{\{x_i\text{ counted}\}}
                                 -\mathbf 1_{\{y_i\text{ counted}\}}\right)
$$
for independent uniform signs $\sigma_i$, where $x_i,y_i$ are the two original entries. Sort each list separately by size within the class. Its signed partial sums have expected maximum absolute value at most twice the square root of its class count by Doob's inequality. We can add these two bounds even though the same signs occur in both lists. Weight by $w_j$, sum using (4), and take expectations. The result is $O(\sqrt{\mathbb E V})$ by Jensen's inequality. Lemma 4 proves the upper bound.

For the lower bound take $4R$ fixed items of size $0.4$, followed by $4R$ independent fair draws between $0.6$ and $0.8$. Let $L_0$ be the number of $0.6$ items and let $P$ be the number of double bins just before these draws. Then (11), allowing for rounding, gives regret at least $|P-(4R-L_0)/2|-1$. Even with full distributional knowledge $P$ is independent of $L_0$. The latter is symmetric about $2R$, which is therefore a median minimizing expected absolute error. Its mean absolute deviation is $\Omega(\sqrt R)$. For instance $Z=L_0-2R$ satisfies $\mathbb E Z^2=R$ and $\mathbb E Z^4\le3R^2$ by expanding the independent sign sum. Cauchy–Schwarz on $Z^2\mathbf1_{\{Z^2\ge R/2\}}$ gives $\Pr(Z^2\ge R/2)\ge1/12$. Since $\bar M$ is between $4R$ and $8R$, this proves Theorem 2.

## 7. Random order with known length

Pack the first item in the global spill stream. At each prefix length $m=1,2,4,\dots<n$, let $S$ be the first $m$ items and $U$ the next $\ell=\min(m,n-m)$ items. Write
$$
            \beta=\ell/m,\qquad f=m/n,\qquad H=\operatorname{vol}(S).
$$
We plan for $U$ using $S$ as data only. Each item belongs to exactly one block to be packed, except the separately handled first item. For known $n$ the algorithm knows $\beta$.

The prefix $S$ and the next block $U$ are marginally uniform subsets of fractions $f$ and $\beta f$. Lemma 5 and the triangle inequality give
$$
 \begin{aligned}
    \mathbb E\,\mathcal D(U,\beta S)&=O(\sqrt{f V}),\\
    \mathbb E|\operatorname{vol}(U)-\beta H|&=O(\sqrt{f V}),\\
    \mathbb E F(S)&\le f M + O(\sqrt{f V}).
 \end{aligned}
\tag{14}
$$
For the last line apply (7) to $S$ and $fI$, using a fractional $f$ multiple of the optimal packing of the full population. None of (14) conditions on what the algorithm has observed.

When $H<1$, spill the entire next block. Its expected contribution to spilled volume on this event, with the event indicator included, is at most
$$
    \mathbb E|\operatorname{vol}(U)-\beta H|
            +\beta\mathbb E\min(H,1)
                =O(\sqrt{fV}),
\tag{15}
$$
since $\mathbb E H=f V$. This step prevents a charge of one bin per block when there are enormous numbers of items of negligible size.

For $H\ge1$, pack $B_\beta(S)$ by (6), release all its slots immediately and use Lemma 4. By (8) its fractional cost is at most $\beta F(S)$ and its logarithmic overhead is $O(\log(2+H))$. Expected overhead including the activity indicator is $O(\sqrt{fV})$ since $\log(2+H)=O(\sqrt H)$ for $H\ge1$. Spilled volume is bounded by $\mathcal D(U,\beta S)+2$ on this event. The expected contribution of the two is also $O(\sqrt{fV})$ by $\Pr(H\ge1)\le\min(fV,1)$.

Sum over epochs. The leading terms in (14) multiplied by $\beta$ sum to $(1-1/n)M$. Since $\sum_m\sqrt{m/n}=O(1)$ over the geometric prefixes, expected total rounding overhead and spilled volume are $O(\sqrt V)$, apart from the first item. The global Next Fit stream costs at most twice the total spill volume plus one. This proves the known-length part of (2).

## 8. Random order with no end time supplied

If we prepare slots for the whole next doubling period, an input that ends early can leave many of the planned bins barely occupied. We instead release small groups of bins during the period. To control the spill we need a joint estimate in time and size.

### A random-order discrepancy estimate

**Lemma 7.** Let $s\le\ell$ specified items be placed at uniformly chosen distinct positions $i_1,\dots,i_s$ of a list of length $\ell$, with labels in any fixed order. Then
$$
  \mathbb E\sup_{0\le h_1\le\cdots\le h_s\le1}
  \left|\sum_{a=1}^s
       \left(\mathbf1_{\{i_a/\ell\le h_a\}}-h_a\right)\right|
         = O\big(\sqrt s\,\log^{3/4}(2+s)\big).
\tag{16}
$$

**Proof.** We use the upper bound in [Rhee and Talagrand, Exact bounds for the stochastic upward matching problem, 1988](https://doi.org/10.1090/S0002-9947-1988-0936807-0). For two independent sets of $s$ uniform points in the unit square, the number of points of the first set left unmatched by a maximum matching to points of the second set weakly above and to the right is $O(\sqrt s\log^{3/4}(2+s))$ with probability tending to one. The expectation satisfies the same bound. Indeed changing one point changes the maximum matching size by at most one, so the lower tail below the expectation has the bounded differences bound $\exp(-t^2/s)$ at distance $t$. A bound holding with probability at least $1/2$ is thus within $O(\sqrt s)$ on the lower side of the mean, or already above it.

Consider sets in the square of the form
$$
               D_g=\{(x,y):y\le g(x)\}
$$
for nondecreasing $g$ with values in $[0,1]$. It suffices to use step functions. After reflecting the second coordinate these sets are upward closed. The difference of the counts of two point sets on any such region is bounded above by the unmatched count in one direction, and below by minus that in the reverse direction. Replacing the second count by its conditional expectation given the first set, we obtain
$$
     \mathbb E\sup_g\left|\,\#\{(X_a,Y_a)\in D_g\}
                       -s\operatorname{area}(D_g)\right|
          =O(\sqrt s\log^{3/4}(2+s))
\tag{17}
$$
for $s$ independent uniform points. Here one can take rational step data and their one-sided limits to resolve boundary choices.

Give all $\ell$ items independent uniform times, and denote those of the specified items by $Y_a$. Their ranks among all $\ell$ give the positions. Give the specified items independent uniform first coordinates $X_a$, independent of all times, and now index these items in order of increasing $X_a$. This relabeling preserves the ordered joint law of their time ranks. The points before relabeling are an independent uniform sample in the square.

Let $e_x$ be the uniform error of the empirical distribution of the $s$ first coordinates from the uniform distribution, and $e_y$ the corresponding error for all $\ell$ times. Their expectations are $O(1/\sqrt s)$ and $O(1/\sqrt\ell)$ for $s>0$. For example compare with a second independent sample by conditional expectation, swap pairs by fair coins and apply the signed partial-sum bound as in §6. Each point moves at most $e_x,e_y$ respectively when replaced by $(a/s,i_a/\ell)$.

For any sequence in (16) take $g$ equal to $h_a$ on $((a-1)/s,a/s]$, so $s\operatorname{area}(D_g)=\sum h_a$. The rank points counted there correspond to original points between the two tests obtained by shifting $g$ horizontally by $\pm e_x$ and vertically by $\pm e_y$ in the enlarging and shrinking directions, clipping to the square. Explicitly the upper test has height $\min(1,g(\min(1,x+e_x))+e_y)$ and the lower has height $\max(0,g(\max(0,x-e_x))-e_y)$, taking $g(0)=h_1$. Continuous input times are positive almost surely. Both areas differ from the original by at most $e_x+e_y$ by monotonicity. Apply (17) and add $s\mathbb E(e_x+e_y)$, proving (16). The case $s=0$ is empty. $\square$

### Releasing repeated packings

Use the same geometric prefixes as in §7. At prefix $m$ plan for another $m$ arrivals. Only in the analysis let $\ell$ be the actual number of arrivals in this period and $\beta=\ell/m$. If $H<1$, spill as before. Otherwise choose
$$
           r=\left\lceil\sqrt{H/\lceil \log_2(2+H)\rceil}\right\rceil
$$
and compute one packing of $B_{1/r}(S)$ by (6). Its slots are the items at ranks $r,2r,\dots$ within each sample class in decreasing order. At relative time $t=i/m$ just before the $i$th new item, release enough copies of this packing to bring the total number of copies released to $\lceil rt\rceil$. Keep **all** previously released unused slots available. Match greedily as in §2.

At the actual end of this period the cost of released copies is at most
$$
 \begin{aligned}
  \lceil r\beta\rceil\left(F(S)/r+O(\log(2+H))\right)
      &\le \beta F(S)+O\left(\sqrt{H\log(2+H)}\right).
 \end{aligned}
\tag{18}
$$
Indeed the last partial copy incurs at most $F(S)/r\le 2H/r$ in additional fractional cost and we pay the rounding cost at most $r$ times. By Cauchy–Schwarz and Jensen, the expected error in (18) including the activity indicator is $O(\sqrt{fV\log(2+V)})$. It remains to bound the spill. Controlling the total supply at the end alone would miss requests arriving before suitable slots are released.

### The Hall sets over time

Fix one class in one period with $s$ actual items. For a subset of its arrivals define
$$
    h(x)=\max\{i/m:\text{the item at position }i
                 \text{ is in the subset and has size }\le x\},
$$
using zero when the set is empty. This function is nondecreasing and lies in $[0,\beta]$. The subset size is bounded by the number of all actual items arriving by their respective times $h(x)$. Its neighboring slots of size $x$ are exactly those released by time $h(x)$. In copy $k$, for $1\le k\le r$, this means $h(x)>(k-1)/r$. This is an upper tail in size. The copy has at least $1/r$ of the sample tail count minus one in that tail by (8). Thus the number of neighbors is at least
$$
  \sum_{x\in S\cap J_j}\frac{\lceil r h(x)\rceil}{r}-r
           \ \ge\ \sum_{x\in S\cap J_j} h(x)-r .
\tag{19}
$$
All item sums include multiplicities. For copies that have yet to be released by the stop, their tail in this calculation is empty.

Sort the $s$ actual items of this class by increasing size, breaking ties by fixed labels, and denote their positions by $i_a$. The number arriving by the boundaries just described is at most
$$
              \sum_{x\in U\cap J_j} h(x)/\beta+Z_j ,
$$
where $Z_j$ is the supremum in (16) on these items. Conditional on the sets in the prefix and the actual block, the block is a random permutation, so Lemma 7 applies. By writing $h/\beta$ as an integral of indicators of upper tails,
$$
 \sum_{x\in U\cap J_j} h(x)/\beta -
          \sum_{x\in S\cap J_j} h(x)
         \le \sup_x |U_j(x)-\beta S_j(x)|.
$$
The estimates are uniform over all subsets, including subsets chosen after the arrivals are known. By (19), Hall's theorem and Lemma 4 the total volume spilled in an active period is at most
$$
                   \mathcal D(U,\beta S)+2r+\sum_j w_j Z_j .
\tag{20}
$$

### Summing over classes and periods

Let $s_j$ be the actual count in the class in this period and $N_j$ its count in the full input. Since $\mathbb E s_j=\beta f N_j$ and $s_j\le N_j$, Lemma 7 gives
$$
              \mathbb E Z_j
                  \le C_4\sqrt{f N_j}\,\log^{3/4}(2+N_j).
$$
We have $N_j\le 2^{j+1} V$ and $\sqrt{N_j} w_j\le\sqrt{2V}\,2^{-j/2}$. Thus
$$
  \sum_j w_j\,\mathbb E Z_j
  \le C_5\sqrt{f V}\sum_{j\ge0}2^{-j/2}
                   (\log(2+V)+j+1)^{3/4}
  = O\big(\sqrt{f V}\log^{3/4}(2+V)\big).
$$
This estimate is uniform even with arbitrarily many occupied size scales. The first term of (20) is controlled by (14), and the $2r$ term with its activity indicator by $O(\mathbb E\sqrt H)=O(\sqrt{fV})$. Inactive periods satisfy (15) exactly as before. Summing as in §7 proves the second part of (2).

All class assignments and ranks can be maintained in polynomial time by direct sorting and scanning. For rational inputs the dyadic class of an item and the integer $r$ above can be found by integer comparisons. The number and size of packing calls are polynomial on every realized list. The only randomized offline subroutine needed for the stated efficient bounds is (6). This completes the proof of Theorem 3.

## 9. Scope

Equation (1) is an information bound for irrevocable, sample-first packing, allowing arbitrarily large item counts at fixed optimum. It is insensitive to whether the adversary selects the remaining order before or after sampling. The lower constructions use a fixed priority order of types, and the upper proof is pathwise given a sample. The algorithmic variant of (1) leaves a logarithmic overhead when the target regret is very small. The prophet lower bound uses independent later fluctuations even when their distribution is known. It says nothing about what a finite list of exact distribution moments can reveal. For random order, Theorem 3 is an upper bound and leaves room to reduce regret. In particular we make no claim of a new lower bound on uniform independent arrivals.

## 10. Reproducibility

Run the accompanying `python3 check.py` using Python 3.10 or later. The first experiment enumerates 109,866 small sample and arrival lists, exhaustively optimizes the joint offline packing, replays the assignment into its slots and checks the class deficits and regret bound. A second experiment exhausts the Hall deficiencies of the time-dependent matching on 46,638 instances. It uses all sample multisets of sizes $9,11,14$ in units of $1/32$, every possible next sequence through the planned length $m\le5$ and every copy count from one through $m$. It checks the greedy count, (19) and the class contribution to (20) against an independently enumerated time discrepancy. Of these instances, 37,680 have a spill. These tests use small exact packings and do not measure the running time of (6).

The script also enumerates the possible first anchor fillings for 242 parameter choices in (13). For a quantitative example set $M=2$, $N_1=N_2=N$, and sample all but four items. For each world enumerate all ways to omit four items by type, weighted by their multivariate hypergeometric probabilities. The four common items can be combined into one type in this calculation since their conditional identities have the same law. If the resulting sample-count laws are $P_0$ and $P_1$, the expected excess under equal prior odds is at least
$$
             \tfrac12\sum_u \min\{P_0(u),P_1(u)\}.
$$
This is the common probability mass argument of §4. At $N=512$ the sample contains 1,024 of the 1,028 items. The lower bound is $6845459584/46261908225$, about $0.148$ of an extra bin in expectation. This is a bound for the two specified populations. Sampling a larger fraction of a *fixed* input is a different comparison.

There is a simple limit for this lower bound. As $N$ grows, the four omitted labels miss both anchors and both keys with probability tending to one. Their four variable-type counts $u$ tend to a multinomial law with equal probabilities, by the fixed-length sampling formula. Matching a common observation in the other world requires the omitted counts to change by $(1,-1,1,-1)$. Write $a(u)=4!/\prod u_i!$ on nonnegative counts summing to four and zero elsewhere. Summing $\min(a(u),a(u+(1,-1,1,-1)))$ gives 76 by enumeration. The error bound tends to $76/(2\cdot4^4)=19/128$. The separate check also tests (19) and (20) on 3,000 blocks with multiple size ranges, using augmenting paths and dynamic programming over time boundaries.

The Lean file verifies the deterministic count in (19) on integer time ticks, in fact with loss at most $r-1$. It also verifies the signed coefficient comparison and the forced key decision in (13) given the coefficient bounds. It does not formalize the stochastic estimates or the complete algorithms.
