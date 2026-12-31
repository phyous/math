## Abstract

Two hidden binary matrices describe how each item changes type or branches on either of two commands. An experiment chooses up to $p$ initial items, issues a finite command sequence and reads one bit telling whether the final population reaches a threshold. From a specified type, does **some** infinite sequence keep the population bounded? For fixed maximum offspring $k\ge2$ and $n$ types we prove that this one decision requires
$$
 \Theta_k\left(\frac{nb\log n}{\log(1+b)}\right),\qquad b=\lceil n/p\rceil
$$
randomized experiments. This closes the gap for intermediate initial populations in Tang and Zhang's Theorem 9. The lower bound for $p\le n$ holds even if an experiment reveals **every exact prefix total**. For $p\ge n$ the exact-total cost instead becomes $\Theta_k(n\max\{1,\log n/\log(1+p/n)\})$. We prove both bounds separately for systems without deletions and systems with one deleting rule. The decision lower bound uses an automaton that demands a prescribed number of distinct successful tests, and a bound on how accurately an adaptive observer can distinguish neighboring counts.

## A single decision from a specified start

Let $M_0,M_1$ be unknown $n$ by $n$ zero-one matrices, each with at most $k$ ones per column. Type $i$ under bit $a$ produces one item of each type indexed by a one in column $i$ of $M_a$. A **persistent** pair has no zero column. In the **one-deletion** class there is exactly one zero column across both matrices. For a word $w=a_1\cdots a_s$ set $M_w=M_{a_s}\cdots M_{a_1}$ with the empty product the identity. All states are named. Each experiment chooses a new nonnegative integer vector $x$ with $\|x\|_1\le p$ and an arbitrary finite binary word $w$. The following are three observation models.

* A threshold experiment specifies a positive integer $h$ and returns $\mathbf1\{\|M_wx\|_1\ge h\}$.
* A final-total experiment returns $\|M_wx\|_1$ exactly.
* A trace experiment returns all exact totals for the prefixes of $w$.

The decision is whether some infinite binary word has bounded prefix totals starting from $e_i$ for a given $i$. In an all-final nondeterministic automaton those totals count paths with a prescribed input label. Experimental starts may include any states, including internal ones never reached from $i$. The cost is the worst-case number of adaptive experiments with error probability at most $1/3$ on every input. Computation and word length are unrestricted.

[Tang and Zhang, §5.2, Theorem 9 and Appendices F–H](https://arxiv.org/abs/2612.48572v1) show that recovery of all finite totals by threshold experiments costs $\Theta_k(nb\log n/\log(1+b))$. They obtain a decision lower bound $\Omega(n\log n+n^2/p)$, leaving the order open for some intermediate caps. For instance, at $p=\lfloor n/\log n\rfloor$ their estimates differ by a factor of order $\log n/\log\log n$. Their Appendix H lower bound for recovery uses a family in which every run is bounded. Decision requires a new argument.

**Theorem 1.** Fix $k\ge2$. As $n$ tends to infinity, uniformly in positive integer $p$, the decision cost equals the recovery cost up to factors depending only on $k$. The following orders hold in each of the two deletion classes.
$$
\begin{array}{c|c|c}
 & 1\le p\le n & p\ge n\\ \hline
 \text{Threshold} & nb\log n/\log(1+b) & n\log n\\
 \text{Final total or trace} & nb\log n/\log(1+b) &
 n\max\{1,\log n/\log(1+p/n)\}
\end{array}
$$
Recovery can require the totals for all starts simultaneously, or only for the specified start. The upper bounds use words of length at most $n$. The lower bounds allow arbitrary finite words.

The proof below gives a separate recovery algorithm in all regimes. The lower bound is already valid for $k=2$. Unless otherwise stated logs are base two. The theorem concerns existence from the named type. It leaves open the intermediate-cap cost of **global agreement**, where one asks whether the boundedness verdict is independent of the schedule at every start.

## Requiring many distinct witnesses

Let $m=2^d$ with $d\ge2$. There are $m$ addresses and $m$ targets, each set indexed by $d$-bit strings. A target is empty or holds an ordered pair of distinct addresses $(u,v)$. Pairs must be disjoint across targets. Call $u$ positive and $v$ negative for that target. This is the signed-pair representation from [Tang and Zhang, Appendix H](https://arxiv.org/abs/2612.48572v1). We implement a new task on these data.

**Lemma 2.** For any $1\le t\le m^{1/4}$ there is a persistent two-command system with at most two distinct children per column and $O(m)$ types in which a bounded run exists from a specified type exactly when at least $t$ targets are occupied. Moreover a trace experiment can be simulated with the following information.

1. At most one query with a target $j$ and nonnegative integer address coefficients $c$ of total at most $p$. It returns the whole pair if present and $c_u\ne c_v$, and a null response otherwise.
2. At most $\min(pt,L)$ individual queries of the same form with $c=e_a$ for one address $a$, where $L=t(4d+3)$.

The query choices for the simulation depend only on the start and word. The same holds with one deletion after adding one type.

**Proof.** We give the rules explicitly, since arbitrary internal starts and probes of a partially completed word matter. A fixed type $G$ produces just $G$. A failure type $F$ produces $F$ and $G$ on every bit, so a single failure makes all continuations unbounded.

A clock reads exactly $t$ consecutive slots of length $S=4d+3$ before becoming $G$. The specified state is the initial clock. The bits of each slot are
$$
 a_1\cdots a_d\quad j_1j'_1\cdots j_dj'_d\quad 0^d1\quad **.
$$
The last two bits are arbitrary. Interpret $j,j'$ in lexicographic order with the most significant bit first. Every slot must name a positive address $a$ for target $j$. Except in the last slot, $j'$ must equal the next slot's target and $j<j'$. The clock and its auxiliary checks are as follows, numbering positions from zero.

* A chain of $L$ clock types advances on every bit. Its last step goes to $G$. On the first bit of each slot it also starts a binary address tree with this first bit already read.
* In every nonfinal slot, on the last address bit, the clock also produces a comparator. It reads the next $2d$ bits and yields $G$ if $j<j'$, otherwise $F$. It needs a position, a comparison status determined by the first unequal pair, and one saved bit inside a pair. On each $j'_r$ in these slots the clock also starts a check carrying that bit. The check consumes $S-2$ intervening bits, then compares the next bit with its saved value and becomes $G$ on equality or $F$ otherwise. Matching positions are $S-1$ steps apart. A common countdown suffices for both saved values with separate copies per value.
* On a wrong delimiter bit the clock also produces $F$. These extra children arise on disjoint sets of clock positions because $d\ge2$.

The address branch follows the tree for the remaining address bits. Only the rules at leaves depend on the hidden pairs. Starting on the first target bit, a paired address checks the prescribed $d$ target bits on the first track while skipping the interleaved second track. Carry its sign on a match. A mismatch changes it to a neutral countdown for the remaining positions. An unpaired address is neutral from the outset. Then read $0^d1$, changing any surviving sign to neutral upon a wrong bit. No totals change along the tree or these checks. Implement the first comparison directly at the leaf. For the rest, use a type for each sign and remaining target suffix, distinguishing whether a skipped bit is due, and ordinary countdowns for the delimiter and neutral positions. The number of suffixes is less than $2m$.

On the penultimate slot bit each resulting type of sign $+,0,-$ produces two distinct children private to that sign. On the last bit each child produces a single item. The two outputs together are respectively
$$
 (G,G),\qquad (F,G),\qquad (F,F).
$$
Equal outputs here are from different parents. No column contains a repeated child. Every auxiliary terminates at $F$ or $G$ after finitely many steps. Thus a bounded continuation from the initial clock exists exactly when the first $L$ bits give a correctly formatted list of $t$ strictly increasing targets with positive addresses. Such a list exists precisely at the stated count threshold. The address tree and signed checks take $O(m)$ types, and all other rules take $O(L+d)=O(m)$. Pad with isolated fixed types and if required one isolated type deleted on bit zero and fixed on bit one.

To simulate a trace, first consider occupied tree types, including leaves. Each reaches a uniquely determined address with between zero and $d$ bits of its path left to travel, if enough bits are supplied. A nonneutral result requires a delimiter $0^d1$ starting $2d$ positions after reaching the address. There is at most one such starting position among the $d+1$ possibilities. Two occurrences of $0^d1$ cannot begin within $d$ positions of each other. Thus all potentially influential tree starts read the **same** target and reach the output step together. Let $c_a$ be the total multiplicity of these arrivals at address $a$. Relative to all neutral addresses, at $s$ steps after the last slot bit the difference is
$$
 s(c_v-c_u)
$$
if $j$ contains $(u,v)$, and zero otherwise. Earlier totals agree. The first oracle answer suffices even when the coefficients of both endpoints coincide.

Every clock copy issues at most $t$ address probes. Regardless of how many different clock states are occupied, a launch at one time reads the same address and target. All clocks stop by time $L$, so there are at most $\min(pt,L)$ distinct launch times. Each uses at most one individual query. Other internal starts have no access to an address leaf and give known traces. This proves the lemma. $\square$

## Why a single bit costs all the signatures

Take $m$ a power of two proportional to $n$ small enough for Lemma 2 and padding. All fixed multiplicative constants below allow this choice. We first prove the trace lower bounds.

For $p\le n^{7/8}$ set $t=1$. Compare the empty table with one uniform occupied target containing a uniform ordered distinct pair. Follow any deterministic tester on the empty input. A query with at most $p$ items touches a hidden endpoint at its requested target with probability at most $2p/m^2$. At most $p$ additional individual probes have total hit probability at most $2p/m^2$ by the same union bound. Unless a first hit occurs the two transcripts coincide. Coupling the coins shows that error at most $1/3$ on every input requires $\Omega(m^2/p)$ experiments, as the decision differs and joint correctness has probability at least $1/3$. This is the required order in this range.

For larger $p$, let
$$
 t=\lfloor m^{1/4}\rfloor,\qquad \lambda=t/m.
$$
Temporarily choose the target variables independently. A target is occupied with probability $\lambda$ and then receives a uniform ordered pair of distinct addresses. Let $N$ count occupied targets. We compare the two conditional distributions $N=t$ and $N=t-1$. Under either condition the probability of overlapping pairs is at most $4\binom t2/m=o(1)$. The oracle is defined on all tables even with overlaps. We can truncate a simulation on invalid transcripts at the same experiment cap, returning an arbitrary answer if necessary.

Fix all coins and use the stronger oracle of Lemma 2. Consider a positive-probability complete oracle transcript under the product law. The conditions on each target involve only that target, since along this transcript all query choices are fixed. The posterior target variables are therefore independent. A revealed pair is fixed. At a target with only null replies let the **signature** of address $a$ be the tuple of its coefficients in all queries at that target. If $\rho_j$ is the probability that two uniform distinct addresses have equal signatures there, the conditional probability of occupation is
$$
 r_j=\frac{\lambda\rho_j}{1-\lambda+\lambda\rho_j}.
 \tag{1}
$$
The whole transcript restricts an unrevealed pair exactly to equal signatures.

### Many targets still have uncertain counts

For a uniform address let $H_j$ be the entropy in bits of its signature at target $j$. A nonnegative integer with mean at most $\mu$ has entropy bounded by
$$
 g(\mu)=\log(1+\mu)+\mu\log(1+1/\mu)
$$
by comparison with a geometric law of mean $\mu$ (use $g(0)=0$). Subadditivity bounds $H_j$ by a sum of such terms. A pooled query contributes at most $g(p/m)$, and an individual one at most $g(1/m)=O(\log m/m)$.

Suppose the number of experiments is at most
$$
 q\le c_0 m\max\left\{1,\frac{\log m}{g(p/m)}\right\}
 \tag{2}
$$
for a sufficiently small absolute $c_0>0$. Since $p>n^{7/8}$, $q=O(m^{9/8}\log m)$. The individual queries together contribute at most
$$
 qL g(1/m)=O(m^{3/8}(\log m)^3)=o(m)
$$
bits to the sum of signature entropies. If $g(p/m)\le\log m$, the pooled contribution is at most $c_0m\log m$. If $g(p/m)>\log m$, exclude the at most $c_0m$ targets that received **any** pooled query. Either way at least $3m/4$ targets have $H_j\le(\log m)/16$ for small enough $c_0$ and large $m$.

As in [Tang and Zhang, Appendix H](https://arxiv.org/abs/2612.48572v1), two independent uniform addresses have signature collision probability at least $2^{-H_j}$ by Jensen's inequality. Removing equal addresses gives $\rho_j\ge m^{-1/16}/2$ at each of these targets. On transcripts with at most $t$ revealed pairs, at least $m/2$ of them have only null replies. By (1) these occupations remain independent Bernoulli variables with probabilities between $\lambda m^{-1/16}/2$ and $\lambda$. Consequently
$$
 V=\operatorname{Var}(N\mid\text{transcript})\ \ge\ C m^{3/16}
 \tag{3}
$$
for an absolute $C>0$. On any other transcript both counts $t,t-1$ are impossible.

### From uncertainty to a decision lower bound

Large variance by itself does not preclude distinguishing adjacent counts. Here conditional independence gives the required local estimate. If $Z$ is a sum of independent Bernoulli variables of variance sum $V>0$ plus a fixed integer, then
$$
 \sup_h|\Pr(Z=h)-\Pr(Z=h-1)|\le C'/V.
 \tag{4}
$$
Indeed the squared modulus of one characteristic factor of parameter $r$ equals $1-4r(1-r)\sin^2(\theta/2)$. Multiplication and $1-x\le e^{-x}$ give modulus at most $\exp(-2V\sin^2(\theta/2))$ for the product. Fourier inversion for the mass difference adds the factor $|1-e^{i\theta}|\le|\theta|$. Integrating $|\theta|\exp(-2V\theta^2/\pi^2)$ on $[-\pi,\pi]$ proves (4).

Write $P_s=\Pr(N=s)$ before observing any answers. For $s=t,t-1$ we have $P_s=\Theta(t^{-1/2})$ by Stirling's formula, and $P_t/P_{t-1}=(m-t+1)/(m-t)$. Write $p_s$ for the conditional probability given the transcript. The total variation distance between the two transcript laws at these fixed counts is
$$
 \frac12\mathbb E\left|\frac{p_t}{P_t}-\frac{p_{t-1}}{P_{t-1}}\right|
 \le \frac{\mathbb E|p_t-p_{t-1}|}{2P_t}
       +\frac{|P_t-P_{t-1}|}{2P_t}
 = O(m^{1/8-3/16})+o(1)=o(1).
$$
Here the expectation uses the product law, with (3) and (4) on every relevant transcript. The bound is uniform in the tester's coins, so mixing over them preserves it. Removing the negligible invalid tables changes the distance by $o(1)$. Yet success with error at most $1/3$ on all valid tables forces distance at least $1/3$ by taking the event that the tester outputs yes. This contradiction proves the lower bound in (2).

For $0<\mu\le1$, $g(\mu)=\Theta(\mu\log(1+1/\mu))$, and for $\mu\ge1$ it is $\Theta(\log(1+\mu))$. Thus the two trace regimes of Theorem 1 follow. For threshold experiments with $p\le n$ the same lower bounds apply. For $p>n$ use the unrestricted threshold lower bound $\Omega(n\log n)$ of [Tang and Zhang, Corollary 6](https://arxiv.org/abs/2612.48572v1), valid for the specified-start existence problem in each deletion class. Predicting all finite totals from that start would also determine the answer, since one may enumerate compatible finite tables and decide bounded-run existence on any match.

## A recovery argument for both observation scales

Here is a unified upper bound. It is an experiment bound and can use exponential computation. The one-bit bound with polynomial learning time for fixed $k$ was already obtained by [Tang and Zhang, Theorems 3 and 9](https://arxiv.org/abs/2612.48572v1). The argument here also explains the gain from exact totals when $p$ exceeds $n$.

A candidate table consists of the two matrices. Initially keep all tables obeying the column promises. Their total number $D$ satisfies $\log D=O_k(n\log n)$. Define the observation row $r_w=\mathbf1^\top M_w$. Start with $r_\epsilon=\mathbf1^\top$ and for each accepted row learn its two extensions $r_{aw}=r_wM_a$, $a=0,1$. Accept a new row exactly when it increases the rational span. At most $2n$ extensions are needed and every tested word has length at most $n$. At termination, agreeing on the basis rows and their extensions means agreeing on all rows by linearity. This is the row closure used in Tang and Zhang §4.1 and in weighted-automaton equivalence [Kiefer](https://arxiv.org/abs/2009.01217).

### Random tests of a candidate row

For any two unequal candidate rows there is an independent round of exact final-total experiments that gives different answers except with probability at most $1/B$, as follows.

* When $p\ge n$, choose each coefficient independently and uniformly from $\{0,\ldots,\lfloor p/n\rfloor\}$. This uses one experiment. Conditioning on the coefficients except at one differing coordinate gives $B=1+\lfloor p/n\rfloor$.
* When $p\le n$, permute the $n$ coordinates uniformly and cut into $b$ groups of size $p$ except possibly the last. For each group test both the full group and an independent fair random subset, using at most $2b$ experiments. One may take $B=(1+b)^\gamma$ for some absolute $\gamma>0$.

To verify the second assertion let $u=\lfloor b^{1/4}\rfloor$. A fixed pair lies in the same group with probability at most $(p-1)/(n-1)$. If there are at most $u$ differences, except with probability $O(b^{-1/2})$ all lie in separate groups, so a full group sum must differ. Otherwise apply the same estimate to any $u$ of the differences. Conditional on their separation, at least $u$ groups have nonzero differences. Each random subset detects a difference with probability at least $1/2$, independently across groups. Thus the miss probability is at most $O(b^{-1/2})+2^{-u}$ and always at most $1/2$ by one random subset in an affected group. This proves the claim after choosing a sufficiently small $\gamma$. This regrouping is adapted from Tang and Zhang, Appendix G.

### Paying for the true row only once

For one extension, partition the surviving tables into classes by their entire proposed row. Let $D_0$ be the number of tables now and $D_1$ the number in the true class. These quantities are used to analyze the cost. The learner need not know $D_1$.

Choose
$$
 R=\left\lceil\frac{5\log n}{\log B}\right\rceil.
$$
Predict a largest surviving class, breaking ties deterministically. Make $R$ fresh rounds, discarding every inconsistent table. If the prediction survives, accept its row and discard all other classes. Otherwise repeat, choosing the new largest class. A wrong prediction survives its block of rounds with conditional probability at most $n^{-5}$.

To bound the number of blocks, imagine rejecting every incorrect prediction even if it passes and pre-sample the rounds for this extension. Any class that could be predicted before success must have initial size at least $D_1$, since the true class always survives and tests eliminate whole classes. There are at most $D_0/D_1$ such classes. After
$$
 h=\left\lceil\frac{\log(D_0/D_1)+5\log n}{\log B}\right\rceil
$$
rounds the probability that any eligible wrong class would still survive is at most $n^{-5}$ by a union bound. Hence with this exception the row needs at most $h+2R$ rounds, allowing for a partial block and a final verification. In this ideal process a wrong class that passed a block can remain in the survivor set, so every round still filters by its actual observations.

On the correct path the log ratios telescope to at most $\log D$ over all extensions. Cap the process at
$$
 \left\lceil\frac{\log D}{\log B}\right\rceil+ 2n(3R+1)
$$
rounds and return any answer on overflow or inconsistency. This is $O_k(n\max\{1,\log n/\log B\})$ rounds. The probability of a budget overrun in the ideal process is at most $2n\cdot n^{-5}$ and the probability of any premature wrong acceptance before the cap is $O_k(n\log n)n^{-5}$. Together these are below $1/3$ for sufficiently large $n$. Multiplying by the experiments per round gives the two exact-total upper bounds.

For one-bit queries use the regime $p\le n$, reducing the cap to $n$ if larger. Simulate each exact total by asking at the median prediction among surviving tables, with one vote per table, and one unit higher. A comparison at zero is unnecessary. An unequal result removes at least half the tables. Repeat until the exact total is known. This costs at most twice the number of totals plus $2\log D$ comparisons over the whole procedure, as in Tang and Zhang Appendix A.2. This proves the stated threshold orders.

### Deciding existence from the recovered observations

For completeness, a finite test for a known table follows by enumerating word products with each entry capped at two. Addition and multiplication of nonnegative integers commute with capping when the result is capped too. Hence this enumeration closes on a finite set. Separately record products attainable by nonempty words. Seek a support $S$ reachable from $e_i$ and a nonempty word whose product $P$ sends $S$ back to $S$ and whose powers on $S$ have bounded entries. A bounded run repeats a population, so its intervening product has these properties. Indeed every basis vector on $S$ is dominated by that repeated population. Conversely a prefix reaching $S$ followed by repetitions of the word stays bounded, also inside the finitely many positions of each repetition.

For the power test, draw an edge for each positive entry on $S$ in parent-to-child direction, retaining multiplicity up to two. Every strongly connected component containing a cycle must be a single directed cycle with unit edge weights, and there must be no path between two such components. A violation within a component gives two distinct return walks of equal length after repeating two walks with different first edges to a common length. A path between cycles gives arbitrarily many walks of a common length by distributing whole multiples of both cycle lengths between them. Conversely under the conditions, a walk visits at most one cycle component, has bounded length outside it, and inside it is determined by entrance and duration. Thus counts at any fixed length are uniformly bounded. This includes the empty support. It proves that the capped product suffices. If only the totals from $e_i$ are supplied, agreement on those totals through length $2n$ suffices to find a matching table by the same row closure on a direct sum of two $n$-state systems. Existence is identical for all matches. This completes the proof of Theorem 1.

## Scope and checks

The two observation models have the same experiment order through $p=n$ despite the extra information in a trace. At $p=n^2$ the orders differ by a logarithmic factor. The bounds do not price bit precision, computation or word length. The recovery procedure enumerates tables. The lower bound does not require efficient decoding.

The companion program builds the two binary transition tables, checks the verdict independently on small systems, compares full mixed traces against the proposed oracle and tests conditional count distributions on adaptive transcripts. It also exercises the recovery procedure. The Lean file verifies selected finite algebra in these arguments. Neither check replaces the asymptotic probabilistic proof.

## References

* Rui Tang and Yichi Zhang. [Many Futures, One Fate? Agreement on Boundedness for Nonnegative Integer Matrices](https://arxiv.org/abs/2612.48572v1). December 2026. In particular Corollary 6, Theorem 9 and Appendices A, F, G and H.
* Stefan Kiefer. [Notes on Equivalence and Minimization of Weighted Automata](https://arxiv.org/abs/2009.01217). 2020. Linear representations and equivalence via finite-dimensional spans.
