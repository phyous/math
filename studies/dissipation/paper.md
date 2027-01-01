## Abstract

We prove the conjectured mixed-event entropy bound of Maier, Kunz and Seifert, Eqs. (46)–(47) and (C10), for finite stationary Markov jump networks. They proved it when recorded jumps cannot follow one another in the sequence of events. The conjectured case, proved here, allows consecutive visible jumps separated by arbitrarily many hidden transitions. In a waiting-time divergence built from pairs of consecutive detections, pairs of state visits receive full weight and all other pairs receive half weight. The proof isolates the entropy of complete state-to-state segments avoiding visible jumps. A forward and backward hitting-probability identity writes the remaining hidden entropy as a sum of nonnegative terms. Each of the three universal coefficients is sharp. The bounded quantity is an entropy production rate, the time asymmetry of the stationary jump process. Reading it as heat needs further physical assumptions.

## What counts as a detection

An instrument can sometimes tell which state a fluctuating system visited. It may also record particular jumps, such as a transfer through one monitored link. Consecutive detections then overlap in a specific way. A recorded jump can appear in both neighboring intervals. A state visit does not itself carry a jump. This distinction matters when using time asymmetry to lower-bound dissipation.

Use a finite irreducible continuous-time Markov chain with fixed rates $k_{ij}$ and stationary probabilities $\pi_i$. Assume paired support $k_{ij}>0$ if and only if $k_{ji}>0$. We omit absent edges and take no self-jumps. Put
$$
 f_{ij}=\pi_i k_{ij},\qquad d_i=\sum_j f_{ij}=\sum_j f_{ji},\qquad
 \sigma=\sum_{ij} f_{ij}\log(f_{ij}/f_{ji}).
$$
The sums are over ordered pairs. The units set Boltzmann's constant to one. Everything below concerns this rate $\sigma$, which is defined by the jump rates alone. For a device in contact with one heat bath it equals the heat released per unit time divided by the temperature only under extra assumptions. Every ratio $k_{ij}/k_{ji}$ must obey local detailed balance with the surroundings, and the network must leave out no other dissipative process. Distinguishable parallel channels can instead be indexed separately and paired under reversal.

Specify a set $S$ of monitored states and a reversal-closed set $V$ of monitored directed jumps. At least one detection has positive rate. A state event corresponds to one visit. The segment following it starts on departure and the segment preceding it stops on entrance. A monitored jump belongs to both adjacent segments. In particular a departure by a monitored jump can give a zero-duration state-to-jump interval. Use the reverse convention on arrival. A direct unmonitored jump between monitored states is a zero-duration state-to-state segment. These are the waiting-time conventions of [1, Eqs. (6), (11), §III.F]. Full residence times of the unmonitored interior states count towards duration.

For microscopic events $I,J$ the rate measure of consecutive pairs with duration in $dt$ is $q_{IJ}(dt)=\nu_I\psi_{I\to J}(dt)$. The occurrence rate is $d_i$ for state $i$ and $f_{ij}$ for jump $ij$. Combine state labels with other state labels, and jump labels with other jump labels, using a partition compatible with reversal. Write $\alpha,\beta$ for the resulting labels, $\tilde\alpha$ for reversal and $q_{\alpha\beta}$ for the sum of the corresponding microscopic measures. Define
$$
 K_{\mathcal A}=
 \sum_{(\alpha,\beta)\in\mathcal A}
 \int \log\left(\frac{dq_{\alpha\beta}}{dq_{\tilde\beta\tilde\alpha}}\right)dq_{\alpha\beta}.
$$
Here $\mathcal A$ is closed under reversing a pair. This includes atoms. A common binning of time in both directions is allowed. Split the pairs into state-state, mixed in either order, and jump-jump. Denote the three nonnegative divergences by $K_{SS},K_M,K_{TT}$. They use joint **rates**, including the factor $\nu_I$, which would be absent from conditional waiting-time probabilities.

**A click without a direction is still a jump.** Some detectors fire when a link is crossed and do not say which way. In our notation the two directions $ij$ and $ji$ then share one label, which is its own reversal. Such clicks belong to the jump events and their pairs get half weight, as in [1, §III.F], where current-like events may be even under time reversal. They must not be counted as state visits. Take a driven triangle with uniform stationary probability, forward rate $p$ and backward rate $q$ on every link, and let each link click without a direction. The link just crossed is followed by the next link forward at rate $p^2/(p+q)$ in total and by the next link backward at rate $q^2/(p+q)$. Exit rates are equal everywhere, so the timing adds nothing, and the pair divergence is
$$
 K_{TT}=\frac{p^2-q^2}{p+q}\log\frac{p^2}{q^2}=2(p-q)\log\frac pq=2\sigma .
$$
Full weight would report twice the true rate. Half weight gives it exactly.

**Theorem.** For arbitrary such observations
$$
 \boxed{\quad K_{SS}+\tfrac12 K_M+\tfrac12 K_{TT}\ \le\ \sigma.\quad} \tag{1}
$$
Moreover, writing $\sigma_V$ for the entropy from the monitored directed jumps alone, we have $K_{SS}\le\sigma-\sigma_V$ also for the fully resolved state-to-state path measure. Each coefficient in (1) is maximal among universal nonnegative weights for the three pair types.

Ertel and Seifert [2, Eqs. (24)–(28)] establish a bound for blurred transitions. Degünther, van der Meer and Seifert [3, §II] develop trajectory segmentation using Markovian events. Maier, Kunz and Seifert (7 December 2026) [1] give the half-weight bound, Eq. (14), and prove the extra weight for pairs of state events when transition-type events cannot follow each other in the observed sequence. At the end of Appendix C they conjecture (C10) for the general case, where recorded jumps may follow one another with hidden jumps in between. We remove this restriction. The estimator, the weights and the reduction of (1) to (C10) are theirs. We add the proof of (C10) in the general case, the exact remainder (6) and the limiting example for the mixed coefficient.

The closest earlier theorem we know is by Wen (26 November 2026) [5, Theorem 3.1]. For a finite stationary network with reciprocal jumps and individually visible states, it bounds the Dirichlet energy of the difference between the forward and backward probabilities of hitting a given visible state by the total entropy production. A form of the same kind, $w^\top Mw$, appears in (6). The purpose there is a lower limit on the number of hidden states. Recorded jumps are not events of their own in that setting, and the theorem does not bound the entropy carried by the selected state-to-state segments, which is what (C10) needs.

Like [1, Eq. (46)], the theorem uses ideal or correctly inferred pair measures. Missing detections caused by instrument downtime can change those measures. We do not infer them from an arbitrary raw record.

## Accounting at path level

Let $J$ be the divergence of the full measure of microscopic segments against their reversals, including all traversed jumps. Each segment has at least one jump. Its integrated rate along a specified path $i_0,\dots,i_m$ is
$$
 w=\frac{\prod_{\ell=1}^m f_{i_{\ell-1}i_\ell}}
          {\prod_{\ell=1}^{m-1} d_{i_\ell}} . \tag{2}
$$
Indeed the first jump has its stationary rate, and successive choices use the transition probabilities of the embedded chain. The allowed endpoint types specify whether each boundary jump is monitored. Interior residence-time densities multiply (2) by unit-mass exponential densities and reverse with the path. The log rate ratio is therefore the sum of $\log(f_{ij}/f_{ji})$ on the traversed jumps. All expectations are finite because waiting for any detection in this finite irreducible system has a geometric tail in jump count.

Every unmonitored jump appears once in these segments, every monitored jump twice. This gives
$$
 K_{SS}+K_M+K_{TT}\le J=\sigma+\sigma_V.              \tag{3}
$$
The inequality is log-sum under forgetting the hidden path and grouping labels. If $J_{SS}$ is the corresponding full divergence restricted to consecutive state events, then $K_{SS}\le J_{SS}$. Every jump on such a segment is unmonitored. It is nevertheless insufficient just to discard other segments from the hidden entropy sum, since individual hidden jump log ratios can have either sign.

## The missing inequality

Set $H_{ij}=f_{ij}$ for unmonitored jumps and zero otherwise, $D=\operatorname{diag}(d_i)$ and $M=D-H$. Define $a_i,b_i$ as follows. Put $a_i=b_i=1$ on $S$. At all other sites, $b_i$ is the probability of seeing a monitored state before a monitored jump, going forward from $i$. Stop at the jump if it itself enters $S$. Use the same rule going backwards for $a_i$ with the stationary reversed chain. First-step conditioning gives
$$
 (Mb)_i=0,\qquad (M^\top a)_i=0\qquad(i\notin S).     \tag{4}
$$
These probabilities include the limiting cases $S=\varnothing$ or $V=\varnothing$. The forward and backward probabilities are often called committors in transition path theory [4].

Given an unmonitored jump $i\to j$ in the stationary process, its past and future are independent with the endpoint states specified. It belongs to a state-to-state segment exactly when the previous and next events are states. Its rate in such segments is $a_i H_{ij}b_j$. Hence
$$
 J_{SS}=\sum_{ij} a_i H_{ij} b_j \log(H_{ij}/H_{ji}). \tag{5}
$$
As usual only positive $H_{ij}$ enter logarithms. Parallel channels in (5) use their own rate ratios and the endpoint committors.

**Exact remainder.** Write $w=a-b$. With $\sigma_H=\sigma-\sigma_V$,
$$
 \begin{aligned}
 \sigma_H-J_{SS}={}& w^\top M w\\
 &+\sum_{ij}(1-a_i b_j)H_{ij}
 \left(\log\frac{H_{ij}}{H_{ji}}-1+\frac{H_{ji}}{H_{ij}}\right).
 \end{aligned}                                      \tag{6}
$$
To see this, subtract the sum on the right from $\sigma_H-J_{SS}$. The remainder is
$$
 \sum_{ij}(1-a_i b_j)(H_{ij}-H_{ji})
 =b^\top H a-a^\top H b
 =a^\top M b-b^\top M a .
$$
Since $w$ vanishes on $S$, (4) gives $w^\top M b=a^\top M w=0$. Expanding $w^\top M w$ proves (6). The logarithmic bracket is nonnegative by $\log t\le t-1$ at $t=H_{ji}/H_{ij}$. The first term is nonnegative as well, since
$$
 2w^\top M w=\sum_{ij}H_{ij}(w_i-w_j)^2+
 \sum_i\left(2d_i-\sum_j(H_{ij}+H_{ji})\right)w_i^2.
$$
The last coefficient is the sum of the monitored incoming and outgoing rates. Thus $K_{SS}\le J_{SS}\le\sigma_H$, proving the conjectured (C10). Adding to (3) and dividing by two gives (1).

Identity (6) also distinguishes two reasons for a strict inequality before any time binning. The backward and forward hitting probabilities can differ. And an unmonitored current with unequal directional rates can have positive probability of lying outside the selected state-to-state segments. Computing this remainder generally needs hidden information.

## Sharpness

With every state visible and no jump separately recorded, all adjacent state pairs are known and $K_{SS}=\sigma$. With every jump recorded and no state monitored, the two jump labels determine the whole segment and $K_{TT}=2\sigma$. The first equality is the full-observation identity. The second is the all-transitions saturation of Ertel and Seifert [2, §IV, discussion of Eq. (28)], written here for fully resolved labels. Either example can use a biased three-state cycle.

For the mixed coefficient take a triangle $0\to1\to2\to0$ with forward and backward stationary fluxes $M+1,M$ on links $01,20$ and $2,1$ on $12$, with $M>0$. Each vertex is balanced. For example choose uniform stationary probability and multiply the given fluxes by three for the rates. Observe only state zero and both directions of $12$. The pair rates from the state to the positive and negative jumps are
$$
 u=\frac{2(M+1)}{M+2},\qquad v=\frac{M}{M+2}.
$$
The positive and negative jumps followed by the state have rates $u,v$ respectively. The two intermediate states have equal exit rates, so retaining times gives the same result as ignoring them. Hence
$$
 K_M=2(u-v)\log(u/v),\qquad
 \sigma=\log2+2\log((M+1)/M).
$$
Their ratio tends to two. The other pair divergences are nonnegative, so no universal mixed weight greater than $1/2$ is possible. This example avoids simultaneous state and jump observations.

## Independent checks

For a test with hidden jumps between visible jumps, use states $0,1$ and monitored link $23$ on the five-state network with flux matrix
$$
 \begin{pmatrix}
 0&4&5&2&1\\2&0&4&3&3\\4&3&0&4&2\\
 2&3&2&0&5\\4&2&2&3&0
 \end{pmatrix}.
$$
The route $2\to3\to4\to2\to3$ has two consecutive visible jumps separated by two hidden jumps. We obtain
$$
 \sigma_H=7.483119424,\quad J_{SS}=5.513126160,\quad
 w^\top M w=0.618326067.
$$
The convex remainder in (6) is $1.351667197$. Keeping only the endpoint state pair and discarding times gives $0.004608275$, illustrating the possible loss from coarse observations.

The replay also performs a path elimination independent of the hitting-probability computation. Maintain total path flux $U_{ij}$ and total path flux times path log ratio $Z_{ij}$ between surviving vertices, initially $H_{ij}$ and $H_{ij}\log(H_{ij}/H_{ji})$ with zero for absent edges. To remove an unobserved vertex $k$, put $c=d_k-U_{kk}$. Add $U_{ik}U_{kj}/c$ to each surviving entry $U_{ij}$ and add
$$
 (Z_{ik}U_{kj}+U_{ik}Z_{kj})/c+U_{ik}U_{kj} Z_{kk}/c^2
$$
to $Z_{ij}$. These are the geometric series for zero or more loops at $k$ and the additive log score of their reversed paths. Summing $Z$ over the final state vertices reproduces (5). On 500 generated balanced networks with three to nine states this agreed with the committor method. The replay checks the nonlogarithmic identity exactly over rationals, with 429 strict hidden bounds detected above numerical tolerance. Lean verifies the bilinear reduction for finite lists of rational matrix entries, the reverse-pair and quadratic expansions and the final factor. The stochastic interpretation and log-sum inequality are written arguments.

## References

1. A. M. Maier, E. Kunz and U. Seifert, [Thermodynamic inference with instruments subject to dead times](https://arxiv.org/abs/2612.12007v1), §III.F, Eqs. (46)–(47) and Appendix C, particularly (C8)–(C14) and the final paragraph.
2. B. Ertel and U. Seifert, [An estimator of entropy production for partially accessible Markov networks based on the observation of blurred transitions](https://arxiv.org/abs/2312.08246), Physical Review E 109, 054109 (2024).
3. J. Degünther, J. van der Meer and U. Seifert, [Fluctuating entropy production on the coarse-grained level](https://arxiv.org/abs/2309.07665), §II.
4. M. D. Louwerse and D. A. Sivak, [Information thermodynamics of the transition-path ensemble](https://arxiv.org/abs/2106.11511), for committors and path selection.
5. Wen Weixiang, [Hidden-state complexity from excursion moments: inertia bounds and a quantitative dissipation penalty](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/hidden-state-inertia-budget/paper.md), EDGE-Public manuscript 372, 26 November 2026, Theorem 3.1.
