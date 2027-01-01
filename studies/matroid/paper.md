## Abstract

A selector has one sample from the law of each arriving weight. The constraints form a matroid and the order can depend on the actual weights, the samples and the entire random seed. We prove a guarantee of $1/2445$ of the prophet's expected reward. This is a $20.19\%$ increase over the rational guarantee of skudo492 [2]. We use the rank comparison of [2] and the projected likelihood bound of [3]. Before counting possible histories we condition on the absence of a spanning subset from the density sample. We then estimate growth of expected rank using twelve choices of likelihood on successive ranges of the probe probability. The online policy uses no additional probes. A Lean proof covers the full distributional statement.

## 1. Guarantee and comparison

**Theorem 1.** Let $M$ be any known matroid on $n$ labels. For each label $e$ there is a nonnegative actual value $v_e$ and a nonnegative initial sample $s_e$ with the same law. All $2n$ coordinates are independent. Their laws may vary by label and are unknown. Suppose the maximum total value $\operatorname{OPT}_M(v)$ of an independent set is integrable. There is a measurable online rule using $53n+27$ independent fair bits, independent of the draws, with the following guarantee for **every** measurable arrival permutation, even one chosen with access to all the draws and bits. Decisions are irrevocable on seeing a labeled arrival, every accepted prefix is independent and the reward is integrable with
$$
 \mathbb E[\operatorname{reward}]\ \ge\ \frac{1}{2445}\mathbb E[\operatorname{OPT}_M(v)] . \tag{1}
$$
The rule depends on the matroid. We give no efficiency guarantee. Equation (1) compares expectations and makes no promise for a particular draw.

The direct comparison in the same model [1] is [2, pp. 1, 14]. Its exported rational is
$$
 c_{\rm old}=\frac{4885937721668393039213}{14358196187997520527360000},
 \qquad 1/c_{\rm old}=2938.677692\ldots .
$$
Comparing (1) to this fraction gives a relative increase of $20.1913\ldots\%$. Even using the slightly larger symbolic grid expression in [2, (14)], with reciprocal between $2938.6231506625$ and $2938.6231506626$, the increase exceeds $20\%$. These are improvements to guarantees. The worst inputs for the two rules are unknown.

OpenAI [4] gave a universal constant in this information model. The formal proofs in [5–8] strengthened the analysis of sampled weight classes. Two recent approaches answer different questions within the proof. In [2, §§3–6] the selector earns a fraction of a rank evaluated on a random set. For any realization one can pay for just a spanning subset. In [3] one can charge a collection of candidate explanations for a random mask by the patterns on a smaller random set of labels. Our first step is to apply this latter estimate **after removing the potential spanning subset from the experiment**. This saves both a probability factor and the count on the removed coordinates. Our second step uses the fact that the same expected rank obeys many distinct inequalities, allowing the best tradeoffs to change as the probe grows. We also tighten the conversion from a rank increment to a finite difference and the cost of selecting a common contraction. The revised probabilities and numerical certificate use the earlier policy structure.

Known laws [9], order fixed independently of the draws and bits [10], and large numbers of matroid copies [11] give other regimes. In particular the half guarantees of [9,10] cannot be substituted into this comparison.

## 2. Rule and rank comparison used from [2]

Write $r(A\mid P)=r(A\cup P)-r(P)$ for conditional rank and $\operatorname{cl}$ for closure. First consider a fixed vector $x\ge0$. A seed designates labels whose values the rule sees before the arrivals and gives up the right to accept. In the actual problem use $s_e$ at such labels and $v_e$ at the rest. Conditional on the seed the resulting vector has the original product law. We will bound the **seed expectation of the minimum over orders** for each fixed $x$. Thus even the extra coordinates discarded in forming $x$ cannot help the adversary violate the bound [4, Lemma 2.2, and 2, §1].

Set
$$
 k=18,\quad m_0=2^{25},\quad \theta=1+2153/2^{34},\quad B=\theta^{m_0},
 \quad \beta=1-1/B,\quad c_0=212245 .
$$
Take a uniform phase $q\in\{0,\ldots,m_0-1\}$. When $q<c_0$, use the maximum branch with probability $1/2$. All remaining cases use the main branch.

In the maximum branch round positive values down to powers of $\theta$, ignore loops and zeros, and break ties by smaller label. Observe a random half sample by independent bits. Take the first unobserved eligible arrival ahead of every observed eligible label. The best eligible label is forced whenever it is unobserved and the runner-up observed. The expected reward is at least $m_*/4$, where $m_*$ is the maximum fine-rounded nonloop value, zero by default. The same estimate holds with fewer than two eligible labels.

In the main branch round positives down to $w_i=\theta^q B^i$ for integers $i$. Higher levels have priority, then smaller label. Draw four independent masks, independently across labels, with rates
$$
 H:\lambda=25/256,\qquad D:\rho=122/256,\qquad
 \widehat C,\widehat T:\tau=35524/2^{18}.
$$
Use $C=\widehat C\setminus D$, $T=\widehat T\setminus D$. Observe $H\cup D\cup C$ and draw a fair parity. Counting one extra bit per label for the maximum branch gives $1+8+8+18+18=53$ bits per label. The phase, branch coin and parity account for the other 27.

### Selection by layers

A candidate at level $i$ is a positive label outside $H$ and outside the closure of higher-priority members of $H$. Write $U_i$ for all such candidates. List the levels with $D\cap U_i\ne\varnothing$ in increasing order. In this paragraph subscripts $j=0,\ldots,m-1$ name positions in that list, and $D_j,C_j,T_j$ denote the restrictions to the corresponding candidates. The list and the first two restrictions are available initially. A live arrival can be tested for candidacy from $H$ and its own value.

For a flat $P$ and set $S$ let $Q_k(P,S)$ be the largest flat $Q\supseteq P$ maximizing $|S\cap Q|-kr(Q)$. The existence of a largest maximizer and monotonicity in $P,S$ follow by comparing meets and joins using supermodularity. Write $P_0(b)$ for the loop flat at integer $b<0$ and the full ground set at $b\ge0$. With $a_j=-3(j+1)$ put
$$
 X_j(b)=
 \begin{cases}
 P_j(b)&b<a_j,\\
 Q_k(P_j(b),D_j)&b\ge a_j,
 \end{cases}
 \qquad
 P_{j+1}(b)=\operatorname{cl}\!\big(X_j(b)\cup(C_j\cap X_j(b+1))\big).
$$
The paths are nested in $b$ and extensive from one group to the next. Before $a_j$ the path $X_j$ equals the loop flat. At $a_j$ and $a_j+1$ it equals $Q_k(\operatorname{cl}(\varnothing),D_j)$, called the baseline. At 0 it is the full ground set. These endpoint facts follow by induction using the three-unit spacing.

Set $L_j(b)=X_j(b)\setminus X_j(b-1)$. Only a listed group offers arrivals, and only the labels in $S_j(b)=(T_j\setminus C_j)\cap L_j(b)$ with $a_j+2\le b\le0$ of the chosen parity. Within each such layer accept greedily in arrival order over the base $P_m(b-2)$. Offers lie in $P_m(b)$, so the rank chain rule over the spaced layers proves prefix feasibility.

### Two comparison ranks

Fix $i$ at position $j$. Let $K_b=\bigcup_{l<j}(T_l\cap L_l(b))$. Sum over its eligible late layers of chosen parity to define
$$
 \Lambda_i=\sum_b r(S_j(b)\mid P_m(b-2)\cup K_b),\qquad
 \Pi_i(V)=\sum_b r(S_j(b)\mid P_{j+1}(b-2)\cup K_b\cup V).
$$
Both are zero if $i$ is unlisted. The final greedy choices span the offers over each base. Lower groups use only labels in $K_b$ there, so the number chosen from levels at least $i$ bounds $\Lambda_i$ from above. Each chosen label can appear in this count for many $i$, with geometric sum at most $1/\beta$ times its rounded value. Consequently
$$
 \operatorname{reward}\ge\beta\sum_i w_i\Lambda_i . \tag{2}
$$

For a fixed level with $U=U_i$, let $N=|U|$ and now write $D$ for its local density subset. For $Z\subseteq U$ define
$$
 R_D(Z)=\sum_{b=a_j+2}^{0}
 r\big((Z\setminus D)\cap X_j(b)\mid X_j(b-1)\cup V\big) \tag{3}
$$
when listed, and zero otherwise. The sum uses both parities. Fix $H$, the density choices and $V$, with $V$ independent of the lower and focal guard and test masks given those choices. For independent $Z$ at rate $\tau$ the reverse exposure and rank transfer of [2, (5) and §4, pp. 5–6] give
$$
 \mathbb E\Pi_i(V)\ \ge\ f\,\mathbb E R_D(Z),\qquad f=(1-\tau)/4. \tag{4}
$$
Here the lower masks are averaged on both sides. Specifically the reverse exposure gives a factor $1/2$ by resampling queried lower guard bits from tests, whose common rate is arbitrary. On layer $b$ simulate the probe by focal tests on that layer and guards elsewhere. Deleting guarded labels from a basis costs a factor $1-\tau$, and parity costs $1/2$. This is the inherited comparison, formalized in `Rank/Path` and `Rank/Transfer`. Its hypotheses use equal independent raw rates for guards and tests and hold for the new $\tau$.

For the next three sections fix $H$, density outside $U$, lower guard bits and $V$. Choose $V$ without using the focal density outcome, and independently of the lower masks as required in (4). For every nonempty $D\subseteq U$ the position $j$, activation time $a_j$ and incoming path $P_j$ are the same. The averaged consequence of our bound can therefore be used on the right of (4). The case $D=\varnothing$ will be charged separately.

## 3. Removing a chosen basis before counting

Write
$$
 \Delta_D=|(U\setminus D)\cap Q_k(\operatorname{cl}(\varnothing),D)|,\qquad
 A_D(Z)=\sum_{e\in U}\big(R_D(Z\cup\{e\})-R_D(Z)\big).
$$
The first quantity is the number missed at the baseline and the second is the total remaining one-element marginal. The set function in (3) is monotone and submodular, being a sum of restricted and contracted ranks.

We specify the combinatorial inputs from [2, §5] and [3, `StaticResource`, `Reveal`]. Fix $D\ne\varnothing$. For each summand in (3) choose a basis of the indicated set over its base. Let $A$ be their union, so
$$
 A\subseteq Z,\qquad A\cap D=\varnothing,\qquad |A|\le R_D(Z).
$$
Set $V'=V\cup A$, $U'=U\setminus A$. On $U'$ call a label a survivor if the first time $b\ge a_j$ with $e\in X_j(b)$ is unchanged when $X_j(b)$ is enlarged to $\operatorname{cl}(X_j(b)\cup V')$. Write $Y$ for these survivors. Then
$$
 |Y\setminus D|\le\Delta_D+A_D(Z),\qquad
 |D|\le |Y\cap D|+k|V'|. \tag{5}
$$
Indeed any late survivor outside $D$ at $b$ is outside the closure of $X_j(b-1)\cup V\cup A$, so it contributes an increment in (3). For the other inequality let $X=X_j(b)$, $X'=X_j(b+1)$ and $W=X'\cap\operatorname{cl}(X\cup V')$. A displaced density label born at $b+1$ belongs to $W\setminus X$. By comparing $X$ with $W$ in its maximization the number at that step is at most
$$
 k r(W\mid X)\ \le\ k\big(r(V'\mid X)-r(V'\mid X')\big).
$$
Sum from $a_j$ to $-1$. Baseline labels cannot move earlier, and no member of $D$ was removed from $U'$.

For **fixed** $A$ and $V'$ the same survivor set $Y$ is witnessed by at least $k^l$ distinct generating subsets $J\subseteq D$ of a common size $l\le |D|/k$. For each fixed $J$ there is a family $\mathcal Y_J$ of possibilities, independent of the remaining density choices. For every $H'\subseteq U'\setminus J$ and $0<v,\delta\le1$ it satisfies
$$
 \delta^{|V'|} v^{|J|}
 \left|\{Y\cap H':Y\in\mathcal Y_J\}\right|
 \le (1+\delta)^{|J|}(1+v)^{|H'|}. \tag{6}
$$
Here and below $v$ used as a scalar is a counting parameter.

For clarity, the multiplicity in [2, p. 8] comes from completing the previous flat together with the incoming flat to the current density maximizer. When $d'$ rank units remain, comparison with the current partial flat gives at least $kd'$ choices in the maximizer outside that partial flat. Permutations within a batch cost at most $d'!$ and the path determines the batch of each chosen element. Summing the initial deficits counts at least $kl$ distinct newly entered density labels. To count survivals one compares greedy streams before and after inserting $V'$ first, as in [7] and [2, p. 8]. At most $|V'|$ of the $l$ generating labels can be skipped after the insertion. For fixed skips the birth comparisons are strict affine signs in $l$ movable times encoded by sufficiently separated powers. Restricting to $H'$ uses only $|H'|$ tests and gives at most $\sum_{i\le l}\binom{|H'|}{i}$ patterns. Multiplication by $v^l$ bounds this by $(1+v)^{|H'|}$. Weighting each skip choice by $\delta^{|V'|}$ and summing gives (6). This is the projected form used in [3] and in the proof of `Probe.fixed_budget`.

## 4. A local tradeoff valid at any probe rate

Let $D$ have independent inclusion probability $\rho$. Independently let $Z$ have inclusion probability $t$. All expectations here keep fixed the data specified at the end of §2. Define
$$
 F(t)=\mathbb E R_D(Z),\qquad H(t)=\mathbb E A_D(Z),\qquad
 \bar\Delta=\mathbb E\Delta_D .
$$
In particular these functions are independent of the auxiliary parameters that follow.

**Lemma 2.** Suppose $N\ge2$. Take positive $p,s,m,x,y,d,L,\delta,z,v,a,b,\ell,r_0,\zeta,\eta,\omega$ with $s<p<1$, $\delta,v\le1$. Put $t_0=(p-s)/(1-s)$, $\nu=s/p-s$. Require
$$
 e^d\le1/p,\quad e^{-Ld}\le t_0/p,\quad
 e^{-md}\le kz,\quad e^{-xd}\le\delta,\quad e^{-yd}\le\zeta ,
$$
$$
 1+v\nu+\frac{(1+\delta)zs}{vp}\le e^{a+b},\quad
 (1-s)e^{-(a+b)}\le r_0,\quad
 1+\zeta r_0\le e^\eta,\quad 1+r_0^2\le e^\omega,
$$
$$
 \rho\log(\rho/s)+(1-\rho)\log((1-\rho)/(1-s))\le\ell .
$$
Then for $0\le t\le t_1\le1$,
$$
 K F(t)+L H(t)\ge
 gN-K_0|V|-L\bar\Delta-\omega/d,\qquad
 \begin{aligned}
 K_0&=k+x,\quad K=K_0+y,\\
 g&=\rho(1-m/k)-(a+b+\ell+\eta t_1)/d .
 \end{aligned} \tag{7}
$$

**Proof.** Fix $Z$ and change the law of $D$ to independent inclusion probability $s$. Consider the score
$$
 S_D=(1-m/k)|D|-K_0|V|-KR_D(Z)-L(\Delta_D+A_D(Z)).
$$
For nonempty $D$ choose $A$ as above. By (5) and $l\le |D|/k$,
$$
 S_D\le |Y\cap D|-L|Y\setminus D|-ml-x|V'|-y|A|.
$$
For each of the $k^l$ or more generators, the first two terms after exponentiation cost at most the product of $1/p$ for labels in $Y\cap D$ and $t_0/p$ for labels in $Y\setminus D$. The multiplicity pays the $k^l$ in the bound $e^{-dml}\le(kz)^l$. Thus we may upper bound $e^{dS_D}$ by summing over **all** $A\subseteq Z$ disjoint from $D$, then all $J\subseteq D$, with weight $\zeta^{|A|}\delta^{|V'|} z^{|J|}$ times the largest of these products over $Y\in\mathcal Y_J$. An empty family contributes zero.

First charge absence of $D$ on $A$. This costs $(1-s)^{|A|}$ and leaves the original tilted product law on $U'$. Each generator coordinate must be in $D$ and costs at most $s/p$. For each remaining coordinate the product times the probability of its density bit is one of two Bernoulli laws. Outside $Y$ the probability of 1 is $s$. Inside $Y$ the masses are $s/p$ and $(1-s)t_0/p=1-s/p$.

Use the common-noise decomposition of [3, `Reveal`]. The two laws share masses $s$ at 1 and $1-s/p$ at 0. The remaining mass $\nu$ reveals membership in $Y$ exactly. Expand the product by the set $H'$ of revealing coordinates. The maximum of a sum of nonnegative terms is bounded by the sum of their maxima. Conditional on the revealing set the common noise sums to one and the number of distinct possible revealed words is the trace count in (6). Each remaining coordinate is revealed independently with probability $\nu$. After including $\delta^{|V'|}$ and the generator weights, the expected contribution at a fixed $J\subseteq U'$ is therefore at most
$$
 \left(\frac{(1+\delta)zs}{vp}\right)^{|J|}
 (1+v\nu)^{|U'|-|J|}.
$$
The sum over $J$ is at most $e^{(a+b)|U'|}$. This argument bounds an adaptive choice of $A$ by a sum over possible choices. It never conditions the density law on the event that a particular $A$ was actually chosen.

Let $r=(1-s)e^{-(a+b)}$. Empty $D$ has nonpositive score and probability $(1-s)^N$. Summing over $A$ now gives
$$
 \mathbb E_s e^{dS_D}
 \le e^{(a+b)N}\big[r^N+(1+\zeta r)^{|Z|}\big]
 \le \exp\big((a+b)N+\omega+\eta |Z|\big). \tag{8}
$$
The second step uses $0<r<1$ and $N\ge2$. In [2, §6] the corresponding sum pays the full coordinate count even on the possible basis and charges 1 for the empty case before normalization. Here both discounts use the same omitted mass.

Apply Jensen to the exponential times the ratio of the $s$ and $\rho$ laws, under the $\rho$ law. The logarithm of this ratio has expectation at least $-N\ell$. It follows that $d\mathbb E_\rho S_D\le(a+b+\ell)N+\omega+\eta |Z|$. Average over $Z$ using $\mathbb E|Z|=tN\le t_1 N$ and rearrange. $\square$

## 5. Growing rank across twelve intervals

**Lemma 3.** For $0\le t<t'<1$ one has
$$
 F(t')-F(t)\ \ge\ \frac{t'-t}{1-t'}H(t'). \tag{9}
$$

**Proof.** Take a probe $Z$ at rate $t$ and add an independent mask $W$ at rate $p'=(t'-t)/(1-t)$. For each $e$ let $m_e(S)=R_D(S\cup\{e\})-R_D(S)$. By diminishing returns the rank increase is at least
$$
 \sum_{e\in W} m_e\big(Z\cup(W\setminus\{e\})\big).
$$
In expectation this is $p'$ times the sum over all $e$ of the expectations of the displayed marginals. On the other hand $m_e(Z\cup W)$ vanishes when $e\in W$, and otherwise equals the same marginal. Hence $H(t')$ equals $1-p'$ times that sum. The ratio is exactly the factor in (9). $\square$

The factor improves the conservative growth step of [2, §6]. It cannot be raised uniformly for ranks, since a free matroid gives equality for every pair of rates. Our use of (9) is coupled to a change of score at prescribed endpoints.

### A grid with a fixed guaranteed increment

On $[t_0',t_1]$ of width $D'=t_1-t_0'>0$, take $n_0=64$, $c=n_0(2-t_0'-t_1)$ and
$$
 T_i=t_0'+\frac{2D'(1-t_0')i}{c+D'i},\quad 0\le i\le n_0,\qquad
 u=\frac{2D'}{c-D'}.
$$
For $t_1<1$ these endpoints are exact and $c>D'$. Direct division gives
$$
 \frac{T_{i+1}-T_i}{1-T_{i+1}}
 =\frac{2D'c}{(c+D'i)(c-D'(i+1))}\ge u .
$$
The slack after clearing the common positive factor is
$c(c-D')-(c+D'i)(c-D'(i+1))=(D')^2i(i+1)$.

Call the right side of (7) $C_*$. Use (7) at $T_{i+1}$, together with (9) and $H\ge0$. Then
$$
 (L+uK)F(T_{i+1})\ge L F(T_i)+uC_* .
$$
In particular, without any sign assumption on $C_*$,
$$
 F(t_1)\ge w F(t_0')+\alpha C_*,
 \qquad w=\left(\frac L{L+uK}\right)^{n_0},\qquad
 \alpha=\frac{1-w}{K}. \tag{10}
$$

### Change the inequality while retaining the rank

Use twelve consecutive intervals $[(i-1)\tau/12,i\tau/12]$. The actual $D$ law, $V$, candidate set, incoming path and rank function never change. In each interval choose its own parameters in (7). Start at $F(0)=0$. Maintain
$$
 F(i\tau/12)\ge G_i N-X_i^*|V|-Y_i^*\bar\Delta-O_i .
$$
All four coefficients start at zero. At each step apply
$$
 (G,X^*,Y^*,O)\longmapsto
 w(G,X^*,Y^*,O)+\alpha(g,K_0,L,\omega/d), \tag{11}
$$
rounding the first entry down and the other three up to the recorded decimal bounds. The full inputs are given in §8. Some intermediate values show how the tradeoff changes.

| Interval $i$ | Tilt $s$ | Marginal price $L$ | $G_i$ |
| --- | --- | --- | --- |
| 1 | 0.1614 | 0.63533872 | 0.0027292594 |
| 3 | 0.2284 | 0.9330458 | 0.0060157545 |
| 6 | 0.26715 | 1.26963337 | 0.0086590813 |
| 9 | 0.28585 | 1.5622048 | 0.0101163083 |
| 12 | 0.29658 | 1.82549918 | 0.0110029998 |

| Interval $i$ | $X_i^*$ | $Y_i^*$ | $O_i$ |
| --- | --- | --- | --- |
| 1 | 0.289840836 | 0.0094613792 | 0.0051906186 |
| 3 | 0.5617440759 | 0.0234216552 | 0.010470824 |
| 6 | 0.7300378061 | 0.0393597964 | 0.013684757 |
| 9 | 0.8031834176 | 0.0527203513 | 0.0149074724 |
| 12 | 0.8395854389 | 0.0647239724 | 0.015384084 |

Write $G,X^*,Y^*,O$ for the final row. If $N\le1$, then $G N-O\le0$ and the final estimate holds by nonnegativity, without using the estimate $r^N\le r^2$. At every size, averaging over the lower masks and using (4) gives
$$
 \mathbb E\Pi_i(V)\ge f\big(G N-X^*|V|-Y^*\bar\Delta-O\big). \tag{12}
$$
Here $i$ again denotes the focal level. Choices of parameters in the proof require no random bits from the rule.

## 6. Costs across levels

### Common contraction for the higher levels

Conditional on $H$ and the density and guard choices above level $i$, let $I$ collect all higher density candidates, $n_I=|I|$, and $W$ all higher guard candidates. By the price comparison of [2, §7] and [8, `StaticSelect`], for $V\supseteq W$ there is a nonnegative cost $c(V)$ averaged over all remaining masks such that
$$
 \mathbb E\Lambda_i\ge\mathbb E\Pi_i(V)-c(V),\qquad
 kc(V)\le n_I,\qquad
 \sum_{e\in I\setminus V}(c(V)-c(V\cup\{e\}))\ge kc(V).
$$
For reference, in a higher group at step $b$ with output flat $Q$, previous output $Q^-$ and incoming flat $P$, the cost before averaging is the rank missing from $Q\cap\operatorname{cl}(P\cup Q^-\cup V)$ to $Q$. Each missing rank unit has at least $k$ density labels in the difference in aggregate, by optimality of $Q$. Each such insertion drops the cost by at least one and the differences are disjoint across steps. Extensions spanning the missing units account for the total possible loss from later flats, since all later guards are already in $V$ and the losses telescope across layers of the selected parity [2, p. 11]. The inequalities also hold at an unlisted level with zero cost. Averaging **before** selecting $V$ is essential.

Starting at $W$, make up to $m_I=\lfloor n_I/10\rfloor$ best insertions from $I$. At insertion number $s'+1$ the remaining price contracts by a factor at most $1-k/(n_I-s')$ if $n_I-s'\ge k$. With fewer than $k$ available labels the price must be zero. For $n_I-m_I\ge k$ the product bound equals
$$
 \frac{\binom{n_I-m_I}{18}}{\binom{n_I}{18}}
 \le \left(1-\frac{2m_I}{2n_I-17}\right)^{18}. \tag{13}
$$
Indeed $\log(1-m_I/x)$ is concave on $x>m_I$. Apply Jensen at $x=n_I-j$, $0\le j<18$. For $n_I\ge180$ we have $343\le2n_I-17\le20m_I+1$, so the fraction subtracted in (13) is at least $0.0997$, and $0.9003^{18}<0.151$. For $18\le n_I<180$ direct integer comparison of the binomials gives maximum $1998392060/13255789423$ at $119$, below $0.151$. This proves
$$
 |V|\le |W|+\frac{9n_I}{5k},\qquad c(V)\le0.151\,n_I/k.
$$
The larger insertion budget $14n_I/(5k)$ of [2] yields a smaller residual cost. The smaller budget here is favorable at our new coefficient of $|V|$.

### Initial spill

Let $G_i'$ be the labels at level $i$ in a fixed priority greedy optimum for the phase-rounded vector that lie outside $H$. They are candidates since each passed the span test against all higher-priority labels. Put $N_i=|U_i|$. The raised-density argument [3, `Rise`] yields, after averaging also over $H$,
$$
 \mathbb E\Delta_i\le b_{\rm sp}\mathbb E(N_i-|G_i'|),\qquad
 b_{\rm sp}=\frac{\rho'(1-\rho)}{\rho'-\rho}
 \left(\frac{(1-\lambda)\rho'}{\lambda+(1-\lambda)\rho'}\right)^{17},
 \qquad \rho'=0.681. \tag{14}
$$
Here $\Delta_i$ means the baseline spill at level $i$. To recall why the density can change, for $j'\ge1$ let $L_{j'}(D)$ be the maximum of $|D\cap Q|-j'r(Q)$ over flats. Raise the density from $\rho$ to $\rho'$ by adding each absent label with probability $(\rho'-\rho)/(1-\rho)$. The old maximizing flat is still feasible and gains that fraction of the old spill in expectation. At the raised density the joint decay lemma [7, `Joint`] bounds the expected load at $18$ by that at 1 times the seventeenth power in (14). Its conditioning is on the union of $H$ and a fresh raw $\rho'$ mask. Within this union each member is independently outside $H$ with the probability inside the power. A label passing the span test and falling into the current maximizing flat either increments the load if outside $H$, or enters an independent subset of the final flat if in $H$, with the candidacy span test made before revealing the type. Comparing adjacent load coefficients gives the decay at each step. Finally the expected load at 1 is at most $\rho'\mathbb E(N_i-|G_i'|)$ since $G_i'$ is independent in the matroid and fixed given $H$. This gives (14).

## 7. The final fraction

Take the exact constants
$$
 b_*=0.725810441,\quad K_*=18.5,\quad \gamma=0.060611906,
 \quad L_*=1.426172291,\quad d_*=\frac{0.6931472}{4\cdot2.044781938}.
$$
These let us use the existing aggregation formulas with the four separately accumulated coefficients in (12). Define
$$
 h_*=\frac{b_*\gamma}{K_*},\qquad
 j_*=\frac{b_*L_*}{4K_*},\qquad D_*=\frac{b_*d_*}{K_*},\qquad
 P_*=\frac{b_*}{4}\left((1-\rho)\tau+\frac{9\rho}{5k}\right)
               +0.151\,\frac{\rho}{k}.
$$
The rational comparisons are
$$
 fG\ge h_*,\qquad fX^*\le b_*/4,\qquad fY^*\le j_*,\qquad fO\le D_* .
$$
Conditional on $H$, the expected sizes of $I,W$ are $\rho N_{>i}$ and $(1-\rho)\tau N_{>i}$, where $N_{>i}=\sum_{l>i}N_l$. The preceding results give
$$
 \mathbb E[\Lambda_i\mid H]
 \ge h_*N_i-j_*\mathbb E[\Delta_i\mid H]-D_*-P_*N_{>i}
$$
for each nonempty candidate group. Empty groups cost nothing. In summing (2), use
$$
 \sum_{i:N_i>0} w_i N_{>i}\le \frac{1}{B-1}\sum_i w_i N_i,
 \qquad \beta\sum_{i:N_i>0}w_i\le m_q ,
$$
where $m_q$ is the largest rounded nonloop value or zero. Define $A_B=h_*-P_* /(B-1)$. The degree-45 binomial lower sum for $B=\theta^{m_0}$ exceeds $67$, and
$$
 j_* b_{\rm sp}\le 0.835779\, h_* \le A_{67}\le A_B.
$$
Thus (14) consumes no more than the coefficient on the candidate surplus. Since $\mathbb E\sum_i w_i |G_i'|=(1-\lambda)\operatorname{OPT}_M(x^{(q)})$ for the rounded vector $x^{(q)}$, the main branch earns at least
$$
 \beta(1-\lambda) A_B\operatorname{OPT}_M(x^{(q)})-D_*m_q .
$$

For any positive value its phase roundings are its fine rounding times $\theta^{-l}$, $0\le l<m_0$, in some order. Summing them gives at least $\beta/(\theta-1)$ times the value. Apply this to a fixed optimum. Also $\sum_q m_q\le \theta m_*/(\theta-1)$ by the same series and monotonicity. There are $P_0=c_0/2$ maximum branches in expectation summed over phases. The bound
$$
 \frac{c_0-1}{8}<D_*\frac{\theta}{\theta-1}\le\frac{c_0}{8}
$$
makes $c_0$ the smallest integer cutoff paying the full charge under this estimate. Forgoing the main branch costs at most $\beta(1-\lambda) A_B P_0\operatorname{OPT}_M(x)$ in the positive terms of the phase sum. We obtain the fraction
$$
 C(B)=\frac{(1-\lambda)\beta A_B}{2^{25}}
          \left(\frac{\beta}{\theta-1}-P_0\right),
 \qquad \beta=1-1/B. \tag{15}
$$
All factors are positive and nondecreasing for $B\ge67$. Rational calculation gives
$$
 2444.63024 < \frac{1}{C(67)} < 2444.63025.
$$
This proves (1) after the reduction in §2. The countably many rounding bins are measurable and all comparisons within each bin pattern involve finite operations. The offline optimum dominates every nonnegative realized reward, giving integrability. At the actual grid the reciprocal in (15) lies between $2444.41596$ and $2444.41597$. The proposed stronger $1/2444$ therefore fails **as a consequence of this numerical certificate**. No impossibility result for the online problem follows.

## 8. Numerical certificate and evidence

The next four tables give the exact inputs in interval order. Each cell is an integer to be divided by $10^h$ with the exponent $h$ shown below its column. Starting from four zero coefficients, carry out (10)–(11) on each interval using rational arithmetic. After each interval round $G$ down and the other three entries up to multiples of $10^{-10}$. The resulting four bounds at interval twelve are those used in §7.


| $i$ | $p$ | $s$ | $m$ | $x$ |
| --- | --- | --- | --- | --- |
| $h$ | 5 | 5 | 5 | 5 |
| 1 | 24607 | 16140 | 231326 | 146303 |
| 2 | 28885 | 20362 | 274111 | 121995 |
| 3 | 30721 | 22840 | 300298 | 102558 |
| 4 | 31635 | 24526 | 318341 | 87347 |
| 5 | 32122 | 25763 | 331580 | 75314 |
| 6 | 32387 | 26715 | 341694 | 65653 |
| 7 | 32531 | 27470 | 349643 | 57798 |
| 8 | 32605 | 28081 | 356016 | 51333 |
| 9 | 32639 | 28585 | 361218 | 45967 |
| 10 | 32648 | 29006 | 365517 | 41463 |
| 11 | 32643 | 29359 | 369101 | 37667 |
| 12 | 32629 | 29658 | 372113 | 34444 |

| $i$ | $y$ | $d$ | $L$ | $\delta$ |
| --- | --- | --- | --- | --- |
| $h$ | 5 | 8 | 8 | 8 |
| 1 | 135316 | 140213910 | 63533872 | 12855846 |
| 2 | 129706 | 124184762 | 79951454 | 21980995 |
| 3 | 137572 | 118022359 | 93304580 | 29807394 |
| 4 | 146512 | 115090595 | 105266687 | 36594150 |
| 5 | 155072 | 113562890 | 116390356 | 42516092 |
| 6 | 163018 | 112741294 | 126963337 | 47702785 |
| 7 | 170384 | 112297657 | 137087408 | 52253778 |
| 8 | 177226 | 112070440 | 146821891 | 56254104 |
| 9 | 183630 | 111966216 | 156220480 | 59769476 |
| 10 | 189647 | 111938645 | 165329481 | 62868107 |
| 11 | 195332 | 111953961 | 174090203 | 65593277 |
| 12 | 200722 | 111996859 | 182549918 | 67993235 |

| $i$ | $z$ | $v$ | $a$ | $b$ |
| --- | --- | --- | --- | --- |
| $h$ | 9 | 5 | 7 | 7 |
| 1 | 2168144 | 5697 | 202619 | 345519 |
| 2 | 1846594 | 5628 | 188939 | 359990 |
| 3 | 1605116 | 5484 | 179443 | 370107 |
| 4 | 1424155 | 5334 | 172310 | 377740 |
| 5 | 1286423 | 5197 | 166721 | 383713 |
| 6 | 1179489 | 5076 | 162239 | 388514 |
| 7 | 1095242 | 4971 | 158601 | 392413 |
| 8 | 1027879 | 4882 | 155566 | 395666 |
| 9 | 973325 | 4805 | 153056 | 398364 |
| 10 | 928520 | 4738 | 150963 | 400629 |
| 11 | 891502 | 4682 | 149146 | 402576 |
| 12 | 860566 | 4632 | 147645 | 404185 |

| $i$ | $\ell$ | $r_0$ | $\zeta$ | $\eta$ | $\omega$ |
| --- | --- | --- | --- | --- | --- |
| $h$ | 7 | 8 | 8 | 7 | 7 |
| 1 | 2692760 | 79387025 | 14997022 | 1124863 | 4887211 |
| 2 | 1855767 | 75384258 | 19973758 | 1402581 | 4499787 |
| 3 | 1473928 | 73034081 | 19717627 | 1345361 | 4274860 |
| 4 | 1250161 | 71434663 | 18521920 | 1242605 | 4123025 |
| 5 | 1102166 | 70261169 | 17186561 | 1140024 | 4012317 |
| 6 | 996800 | 69357942 | 15915352 | 1047074 | 3927530 |
| 7 | 918191 | 68641608 | 14758185 | 964937 | 3860560 |
| 8 | 857635 | 68061880 | 13721866 | 892863 | 3806545 |
| 9 | 809671 | 67583640 | 12796025 | 829433 | 3762113 |
| 10 | 770943 | 67184071 | 11968610 | 773406 | 3725079 |
| 11 | 739388 | 66849145 | 11227332 | 723707 | 3694101 |
| 12 | 713301 | 66565476 | 10560777 | 679375 | 3667910 |

For $\log t$ at $t\ge1$ put $w=(t-1)/(t+1)$. Sum $2w^{2i+1}/(2i+1)$ over $0\le i<48$ and bound the remaining positive tail by $2w^{97}/(97(1-w^2))$. Use reciprocals for arguments below one. The exponential comparisons in §4 other than $e^d\le 1/p$ reduce to lower bounds on exponentials of nonnegative arguments. Taylor sums through degree 35 suffice. The latter comparison uses $d\le\log(1/p)$. These instructions certify all interval inputs and the directed roundings. The constants were found by numerical optimization of feasible lower bounds. Neither optimality of the parameters nor accuracy of a floating-point optimizer is needed.

### What the formal and finite checks cover

The full Lean 4.34.1 proof uses the statement in [1]. The declarations `Race.bound` and `Race.grid_bound` in `Submission.lean` give (1) and the symbolic grid bound. The [fixed-seed theorem](https://github.com/phyous/matroid-prophet-2445-lean/blob/805820e96d5fd250515c0ac42a87cf95721fcac0/Submission/Sampled/ChenFixedVector.lean#L264) gives the bit count before it is forgotten by the competition interface. In particular, the proof includes feasibility and the passage to arbitrary product laws and measurable orders.

The new argument runs through `Rank/Coding` and `Rank/Focal` for the forced absences and moment, `Rank/Growth` and `Rank/Flow` for accumulation, and `Sampled/Stage01` through `Stage12` for the certificates joined by `StaticNumbers`. The tighter insertion count is in `StaticSelect`. The derivative works retain the notices and licenses of [2,3]. The exposition uses their inherited inputs at the points stated. The full formal proof includes those inputs.

The short companion `formal/Matroid.lean` checks only an integer form of the mesh identity and recurrence, the final comparison at 67 and the gain over $c_{\rm old}$. The rational script `check.py` verifies the scalar certificate and recomputes both comparisons to [2]. On all 406 labeled matroids of size five, (9) holds at 6,090 pairs of rates tested, with 480 equalities. Multiplying its right side by $1.001$ fails in 479 of these comparisons. These tests check the marginal argument on ordinary rank functions. They give no general policy guarantee by themselves.

A separate calculation in `challenge.py` replays all 768 increments individually with directed log and exponential bounds, encloses $B$ by repeated squaring and tests six false variants. It can match 360 parameters directly to the formal sources. All checks described here are local.

### Competition and revision history

We submitted the [complete Lean proof](https://github.com/phyous/matroid-prophet-2445-lean/tree/805820e96d5fd250515c0ac42a87cf95721fcac0) to [Big O Speedrun, issue 482](https://github.com/bigospeedrun/verifier/issues/482) at 17:28 UTC on January 1, 2027. The [official verifier returned Lean Verified](https://github.com/bigospeedrun/verifier/issues/482#issuecomment-8291127027) for that source commit and $1/2445$ on January 1. This revision supersedes the [earlier paper](https://github.com/phyous/math/blob/0178b52ccb599ed4af334ec0a57b29b8b4912d9f/docs/papers/matroid.pdf) on $1/17970$. Its [checks and review](https://github.com/phyous/math/tree/0178b52ccb599ed4af334ec0a57b29b8b4912d9f/studies/matroid) remain available. The [official verification of the earlier proof](https://github.com/bigospeedrun/verifier/issues/476#issuecomment-8289318805) covers $1/17970$ only. The two versions count as one result.

## References

1. Big O Speedrun. [One-sample matroid prophet inequality](https://bigospeedrun.com/other/matroid-prophet/). [Formal model](https://github.com/bigospeedrun/verifier/blob/main/challenges/other-matroid-prophet/Statement.lean), including the definitions of `Feasible` and `OneSampleAtAnySeed`.
2. skudo492. [A rank bound for one-sample matroid prophets against an almighty adversary](https://github.com/skudo492/matroid-prophet-rank/blob/8419ec81c938336eda4dc56df235e347ebc54617/paper.pdf), 1 January 2027. [Proof sources](https://github.com/skudo492/matroid-prophet-rank/tree/8419ec81c938336eda4dc56df235e347ebc54617/Submission). [Issue 479](https://github.com/bigospeedrun/verifier/issues/479).
3. phyous. [Projected likelihoods and the $1/17970$ proof](https://github.com/phyous/matroid-prophet-17970-lean/tree/64ff6a85f0ed36276385c3dbd8c3c6211888e4b3), 1 January 2027, especially `Reveal`, `StaticMoment` and `Rise`. [Issue 476](https://github.com/bigospeedrun/verifier/issues/476).
4. OpenAI. [One sample suffices for matroid prophet inequalities against an almighty adversary](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026/final.pdf), Theorem 1.1 and Lemma 2.2.
5. Max Petersen. [One-sample certificate for $1/50000$](https://github.com/bigospeedrun/verifier/issues/341).
6. Jerry Jiaheng Chen. [One-sample certificate for $1/34537$](https://github.com/bigospeedrun/verifier/issues/395).
7. Alex Lipkinz. [Common contraction and surplus analysis](https://github.com/bigospeedrun/verifier/issues/427), especially the affine counts, `Joint` and `FloodDecay`.
8. Priyam Awasthi. [One-sample certificate for $1/20669$](https://github.com/priyam-awasthi/matroid-prophet-20669/tree/024ab44d5bf6503bb16478b0b13a23ef60d17880/Submission/Sampled), especially `StaticSelect`.
9. H. Abdi, K. Banihashem, M. Hajiaghayi and D. Mittal. [Optimal matroid prophets against almighty adversaries and delegation](https://arxiv.org/abs/2611.30933), §1.1 and Theorem 1.1.
10. H. Abdi, K. Banihashem, M. Hajiaghayi, Z. Huang, D. Mittal and S. Singla. [As easy as rank one](https://arxiv.org/abs/2611.08869), Theorem 1.2 and §3.1.
11. Y. Zhang and Y. Yang. [Sharp rates for one-sample matroid prophets and secretaries](https://hexagonmath.org/2612.07479v1), §1 and the main theorem on the $k$-fold union.
