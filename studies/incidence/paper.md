## Abstract

A contingency table is a nonnegative integer matrix with specified row sums and column sums. One approach to uniform sampling walks on partial tables with either zero or one mismatch. How fast can we certify relaxation of that walk, keeping its parameters and proposal law fixed? We prove an inverse-gap bound of $154.521484\,d^{11}$, where $d=10+(m+1)(n+1)$ for $m$ rows and $n$ columns. A second bound is $(5600/3)(m+n+1)d^{10}$. These follow from a comparison at every slope between zero and one. Keeping track of which rows remain available further lowers the first coefficient to $102.4$ in §8. The submitted Lean proof covers the original comparison at $154.521484$. We use an affine bound on the weight of each mismatch and count only eligible edges when averaging over row and column orders. A direct path inequality replaces a spectral minimization step. The full formalization targets the exact feasible ideal chain of the Big O Speedrun challenge. EcoDataLab's general-cutoff calculation already yields $6400d^{11}$ at this cutoff where both apply. The coefficient in §8 improves that estimate by a factor of 62.5. The new information is the quantitative comparison, the proof method and its implementation at the specified chain. This is an internal relaxation bound. A runtime for a complete sampler requires additional analysis.

## 1. Result and comparison

Let $r,c$ be nonnegative integer row and column margins with equal totals. The two index sets are finite and linearly ordered. Set
$$
 d=10+(m+1)(n+1),\quad h=m+n+1,\qquad U=5d^3,\qquad L=3d.
$$
Write $\pi,P$ for the stationary law and transition matrix of the [specified ideal chain](https://github.com/bigospeedrun/verifier/blob/main/challenges/other-contingency-tables/Statement.lean), described in §2. For an observable $H$ on its states put
$$
 \mathcal E(H)=\tfrac12\sum_{x,y}\pi(x)P(x,y)(H(x)-H(y))^2.
$$
An inverse-gap allowance $A$ means $\operatorname{Var}_\pi H\le A\mathcal E(H)$ for every $H$. This convention covers even a singleton.

**Theorem 1.** Every $z\in[0,1]$ gives the allowance
$$
 \begin{split}
 F_z &= \frac{(1-z)^2}{6}d+
          \left(z+\frac16-\frac{(1-z)^2}{4}\right)h,\\
 A_z &= 1600d^8(mn+2)^2 F_z .
 \end{split}\tag{1}
$$
In particular we may take the lesser of
$$
 \frac{38630371}{250000}\,d^{11},\qquad
 \frac{5600}{3}h\,d^{10}.
 \tag{2}
$$
The minimizing slope in (1) is $0$ for $2d\le9h$ and $1-6h/(2d-3h)$ otherwise. Indeed $F_z=(2d-3h)(1-z)^2/12+(z+1/6)h$. Using the optimizing slope requires only the dimensions.

The [competition](https://bigospeedrun.com/other/contingency-tables) orders bounds by smaller integer power first, then smaller coefficient. On January 1, 2027 UTC the strongest listed result we found was [Priyam Awasthi's](https://github.com/bigospeedrun/verifier/issues/438) $1013.211837d^{17}$. The comparison with the wider literature is more important. [EcoDataLab's retained-moment paper](https://github.com/EcoDataLab/contingency-tables/blob/73c900bd702a2299ebc63c8c5db524fcbd61a863/docs/retained-root-spectrum.md) and [physical-chain derivation](https://github.com/EcoDataLab/contingency-tables/blob/73c900bd702a2299ebc63c8c5db524fcbd61a863/docs/physical-spectral-chain.md) already supply a $256d^5U^2$ estimate in their general-cutoff steps for $m,n\ge2$ and sufficient padding. At the present $U$ this gives $6400d^{11}$. Their [aggregate incidence argument](https://github.com/EcoDataLab/contingency-tables/blob/73c900bd702a2299ebc63c8c5db524fcbd61a863/docs/aggregate-incidence.md) already shows how row and column counts can replace a cell count in the moment bound. Their headline $3442d^9$ uses a different cutoff and padding, and $431d^8$ further changes the chain by eliminating balanced states. Ruiyang Chen [Appendix A](https://hexagonmath.org/2612.01746v1) develops the retained proof for a different sampling problem.

We describe exactly which numerical gains we use beyond those ingredients. The old individual donor cap is $(U+1)^2/4$. Using a sloping tangent for just the donors whose repairs land in the left child makes it possible to charge a shared budget to that single child. Separately, the exposure comparison in [Jerry Jiaheng Chen's submission](https://github.com/bigospeedrun/verifier/issues/394) compares an order with its reverse. We count an additional forced event in a family of permutations. In the leading count it changes a half to a third. These two refinements work together, despite one child and one row playing distinguished roles. Sections 3–6 give the local proof, including a direct way to sum the signed retained estimate. The two powers in (2) should not be interpreted as first mathematical discoveries of those orders.

We submitted the [full Lean proof](https://github.com/phyous/contingency-tables-154521484-lean/tree/341db6fae9bfd3023ed547b49b64240b287a6bcd) of the bound $154.521484d^{11}$ to [Big O Speedrun, issue 477](https://github.com/bigospeedrun/verifier/issues/477) on January 1, 2027 at 11:32 UTC. On January 1 the [official verifier returned Lean Verified](https://github.com/bigospeedrun/verifier/issues/477#issuecomment-8290323581) for that exact coefficient and pinned source. The additional estimate in §8 is outside the submitted Lean statement.

## 2. The walk and its comparison energy

A cell $(i,j)$ is small if $r_i<U$ or $c_j<U$. Denote the small set by $S$, $k=|S|$. The remaining large cells form a rectangular block. A profile consists of two arrays $x,q$ on $S$ with values in $[0,U]\cap\mathbb Z$. The stored coordinates at a cell are $(x_{ij},U-q_{ij})$. Either $x=q$ (balanced), or for distinct cells $s,t\in S$,
$$
 x-q=e_t-e_s.
 \tag{3}
$$
This is a defect with a negative cell $s$ and a positive cell $t$. Let $r'_i,c'_j$ be the original margins less the small row sums of $x$ and the small column sums of $q$. Require all residuals to be nonnegative. A completion fills only the large block, meeting row sums $r'_i+L\cdot\#\{\text{large cells in row }i\}$ and the analogous column sums. These equalities also apply to rows and columns with an empty large part. The profile weight $w$ is the number of completions. The state space is the positive support. Let $Z=\sum w$, so $\pi=w/Z$. An ordinary table exists by the equal totals. Adding $L$ to every large entry supplies a completion of its balanced profile.

Two stored profiles at $\ell^1$ distance two are neighbors. Indeed their total stored mass is always $kU$, so they differ by a single unit exchange. Also include a repair edge for each defect. Extend $x,q$ by its same completion in the large block and set
$$
 v=(\operatorname{row}(t),\operatorname{col}(s)),\qquad
 Y=x-e_t+e_v=q-e_s+e_v.
 \tag{4}
$$
The balanced endpoint is $Y|_S$. Duplicate edges count once. The matrix $Y$ has the intended padded margins, and its small entries respect the original partial constraints. On the row side the change within $S$ preserves a row sum or decreases it, and likewise on the column side. Every small entry is consequently at most $U-1$. For fixed labels, (4) is injective including the completion, since both views are recovered by reversing the displayed equalities. In particular the weight of the balanced endpoint is at least that of its defect. These are the repair facts from [OpenAI, result 115](https://github.com/openai/math/tree/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/OAI/Combinatorics/ContingencyTables).

The proposal per neighbor is
$$
 \beta=2^{-\lceil\log_2(32d^2)\rceil},\qquad \beta^{-1}\le64d^2.
$$
With a nonempty large block, select a reference row and column in it. For a proposed move translate a completion to the new residual margins by the adjustment supported on that row and column. Away from their intersection each changed line fixes its unique adjustment, and the totals fix the remaining entry. The accepted count is the number of starting completions that translate to a nonnegative matrix. It is symmetric by inverse translation. The move probability is $\beta$ times the accepted fraction. For an empty block all weights are one and each move has probability $\beta$. In both branches stay put with the remaining probability. The estimates below apply to any allowed reference choices.

Use unnormalized variances $V_w(H)=\min_a\sum w(H-a)^2$. For a set of unordered edges $D$ write
$$
 E_D=\sum_{\{u,v\}\in D}\min(w_u,w_v)(H_u-H_v)^2.
$$
We use $E_{\rm ex}$ on exchanges and $E_{\rm all}$ with repair edges included. Zero-weight profiles and edges may be inserted without cost.

We recall the acceptance input from [Luka Spinoti](https://github.com/bigospeedrun/verifier/issues/381), modules *Joint/Counting* and *Joint/Reference*. If the large block has size $R\times C$ with $R,C\ge1$, the fraction rejected on any edge is at most $(R-1)(C-1)/d$ for $L\ge2d$. The underlying count uses the unchanged $(R-1)(C-1)$ entries outside the reference row and column. The earlier proof already counted this rectangle jointly with $k$. Keeping the slack $m+n$ in $d$ gives
$$
 \mathcal E(H)\ \ge\ \frac{\beta}{Z}\frac{k+11+m+n}{d}\ E_{\rm all}.
 \tag{5}
$$
Indeed $k+(R-1)(C-1)\le mn$. With an empty block $k=mn$ and the factor after $\beta/Z$ equals one.

## 3. The donor inequality

Expose the small cells of a balanced profile in row-major order, using any prescribed orders of the rows and columns. Condition on a prefix of exposed values and let $s$ be the next cell. The child of index $j$ consists of all balanced extensions with $x_s=j$. Use its unnormalized mass $w_j$ and conditional mean $H_j$. The following definitions are local to that prefix.

For a cut $l$ between $l-1$ and $l$, form the displays with stored pair $(l,U+1-l)$ at $s$, ordinary balanced pairs on the suffix after $s$, and the given prefix. In each display remove one stored unit at $s$ or later, in all valid ways. Join every pair of distinct resulting profiles. Write $E_l$ for the exchange energy of the union of these cliques. The coordinatewise maximum of the two endpoints in stored coordinates recovers their display.

For the **opposite** sign pattern put the pair $(l-1,U-l)$ at $s$ and an excess pair $(a,U+1-a)$ at some later $t$. The remaining cells are balanced. Define $c_l$ as the sum of
$$
 a(U+1-a)w(x,q)
$$
over these profiles and later labels. In particular $a=x_t$. Each valid term has $1\le a\le U$. Use $c_0=c_{U+1}=0$.

We use the following **prior transport input**. The child weights are unimodal on interval support. For any two positive adjacent children, putting $a_0=w_{l-1}$ and $a_1=w_l$,
$$
 (H_{l-1}-H_l)^2\le R_l E_l,\qquad
 R_l=\frac1{a_0}+\frac1{a_1}+\frac{2c_l}{a_0a_1}
              -\frac{c_{l-1}}{a_0^2}-\frac{c_{l+1}}{a_1^2}\ge0.
 \tag{6}
$$
This is the retained transport of EcoDataLab, [transport proof](https://github.com/EcoDataLab/contingency-tables/blob/73c900bd702a2299ebc63c8c5db524fcbd61a863/docs/retained-root-transport.md) and [formal modules](https://github.com/EcoDataLab/contingency-tables/tree/73c900bd702a2299ebc63c8c5db524fcbd61a863/research/retained-root/formal/Research). See also Ruiyang Chen, Appendix A.2, (15). The Lean development uses the boxed hard-limit version for the physical completion weights here. The two negative terms come from the two diagonal removals in the same quadratic form as the positive term. Dropping them at this stage would cost two powers of $U$ in this method.

Write
$$
 Q_z=\frac{(1-z)^2(U+1)^2}{4},\qquad b_z=z(U+1),\qquad B=(m+n)U+mn.
$$
Let $p_s$ count all later small cells and $f_s$ those later in the same row as $s$.

**Lemma 2.** For every prefix and cut,
$$
 c_l\le K_s\max(w_{l-1},w_l),\qquad
 K_s=p_sQ_z+f_s(Q_0-Q_z)+b_zB.
 \tag{7}
$$

**Proof.** Charge each completion separately. The full repair (4) preserves the prefix, because $v$ lies either at $s$ or in a later row. Its value at $s$ is $l$ for donors in the same row as $s$ and $l-1$ for every other donor. Charge the same-row donors their flat bound $Q_0$ in child $l$.

For each other donor, a square gives
$$
 a(U+1-a)
   =Q_z+b_z a-\left(a-\tfrac12(1-z)(U+1)\right)^2
   \le Q_z+b_z(Y_t+1).
$$
For fixed $t$, the repair injection bounds the sum by the sum of the right side over all completed tables in child $l-1$. This step uses $a\le Y_t+1$ even when $v=t$. When $v$ is large, its repaired entry is one larger than in the original completion, so the inverse still recovers the completion.

For each such $Y$ the cells in small rows have total at most $mU$. The remaining small cells lie in small columns and contribute at most $nU$. Hence
$\sum_{t\in S}(Y_t+1)\le B$. The shared cost $b_zB$ is therefore paid just once per repaired table, all in child $l-1$. The total upper bound is
$$
 ((p_s-f_s)Q_z+b_zB)w_{l-1}+f_sQ_0 w_l.
$$
This implies (7). $\square$

Using the entire slope in both children would require two separate incidence estimates. Using slope zero everywhere ignores how many donor labels must share one table. Equation (7) retains the dependence on the suffix, which will be useful even though $B$ is independent of the exposure order.

## 4. A direct path proof

The inequality (8) comes from the earlier retained transport argument. Here is an alternative to the eigenfunction step for summing (6). It also handles $R_l=0$ directly. The one-dimensional summation and Cauchy–Schwarz steps belong to the classical discrete Hardy approach to path Poincaré inequalities, see [Miclo (1999), pp. 319–330](https://zbmath.org/1358323). The retained calculation must also pay for the correction terms in $R_l$.

**Lemma 3.** In the context above, the child means satisfy
$$
 V_w(H_\bullet)\le (U(U+1)+2K_s)\sum_{l=1}^U E_l.
 \tag{8}
$$

**Proof.** Empty and singleton supports give zero. Otherwise relabel the positive support $0,\ldots,N$ and shift all cuts and moments by the same offset. The exterior moments adjacent to this support may be positive. Put $g_0=0$ and $g_l-g_{l-1}=|H_l-H_{l-1}|$. Subtract its weighted mean from $g$ to obtain $f$. The variance $V=\sum w_i f_i^2$ dominates $V_w(H_\bullet)$ by the pairwise formula for variance, since every distance between two values has weakly increased.

Define $T_l=\sum_{i<l} w_i f_i$ for $0\le l\le N+1$. Thus $T_0=T_{N+1}=0$ and $T_l\le0$ by monotonicity and centering. Summation by parts gives
$$
 V=\sum_{l=1}^N T_l(f_{l-1}-f_l),\qquad T_l(f_{l-1}-f_l)\ge0.
$$
By (6) and Cauchy–Schwarz,
$$
 V^2\le\left(\sum_l R_lT_l^2\right)\left(\sum_l E_l\right).
 \tag{9}
$$
This replaces the sign information otherwise supplied by the first path eigenfunction.

For completeness we give the remaining retained calculation. Split at a mode $j$ of $w$. For $l\le j$, $T_l^2\le l\,w_{l-1}V$ by Cauchy–Schwarz and unimodality. For $l>j$ the suffix formula gives $T_l^2\le(N+1-l)w_lV$. Thus the first two terms of $R_l$ contribute at most
$[j(j+1)+(N-j)(N-j+1)]V\le N(N+1)V$.

In the other terms of $\sum_l R_lT_l^2$, discard only the nonpositive contributions of exterior moments. For an interior $c_l$, write $a=T_l/w_{l-1}$, $b=T_l/w_l$, $u=f_{l-1}$ and $v=f_l$. Its coefficient is
$$
 D=2ab-(a-u)^2-(b+v)^2.
$$
Indeed $T_{l-1}=T_l-w_{l-1}u$ and $T_{l+1}=T_l+w_lv$. Subtracting $2a(u-v)$ from $D$ gives $-u^2-(a-b-v)^2$, and subtracting $2b(u-v)$ gives $-v^2-(a-b-u)^2$. In particular
$$
 D\le\frac{2T_l(u-v)}{\max(w_{l-1},w_l)}.
$$
The numerator is nonnegative, so (7) gives $\sum c_l D\le 2K_s V$. This coefficient calculation is the one in the retained proof cited above. Substitution into (9), using $N\le U$, proves (8) for $V>0$. The zero case is immediate. $\square$

## 5. Which edges can be charged?

Let $V_{\rm bal}$ be the variance on balanced profiles alone, with unnormalized completion weights. For any fixed order of exposure the conditional variance identity telescopes. Each prefix contributes the variance of its child means with their actual masses. Applying (8) and collecting edges gives
$$
 V_{\rm bal}\le\sum_e {\bf1}_{\{e\ {\rm used}\}}
  [U(U+1)+2K_{s(e)}]\,E_{\{e\}} .
 \tag{10}
$$
The right side uses exchange edges. For a fixed order an edge can be used only once. In fact, in its recovered display precisely one pair has sum $U+1$. That cell $s$ is its owner, the first stored value there gives $l$, and earlier pairs give the prefix. Crucially, $s$ is independent of the choice of order. This is the display recovery argument from the earlier exposure proofs.

We need a second cell as well. If an exchange of positive weight changed only one cell, it would change both stored values there. But a small cell has either a small row or a small column. In a small row the $x$ entries sum to its fixed margin, forcing the $x$ value at that cell. In a small column the $q$ entries analogously have fixed sum. Either condition rules out such an exchange.

For each edge of positive weight that can ever be used, choose a touched cell $t\ne s$, fixed independently of the orders. It may happen that neither touched cell is $s$. In all cases an earlier placed $t$ would prevent use of the edge, since endpoints agree through the prefix. Write $s\prec t$ for the order event that $t$ follows $s$.

**Lemma 4.** For independent uniform permutations of the rows and of the columns, and fixed distinct $s,t$,
$$
 \Pr(s\prec t)=\tfrac12,\qquad
 \mathbb E[{\bf1}_{s\prec t}p_s]\le\frac{mn}3+\frac n6,\qquad
 \mathbb E[{\bf1}_{s\prec t}f_s]\le\frac n3+\frac16.
 \tag{11}
$$

**Proof.** The order of two distinct rows or of two distinct columns in one row is fair. Enlarge the suffix count to all cells, and sum $\Pr(s\prec t,\ s\prec w)$ over candidate cells $w$. With three distinct rows, the probability that the row of $s$ comes first is $1/3$. With precisely one of $t,w$ in the row of $s$, the two comparisons use independent permutations, giving $1/4$ or zero. With all three in one row and their columns distinct the probability is $1/3$. Cases with $w=s$ give zero. A bound of $1/2$ suffices for the remaining cases, all in the row of $t$, with at most $n$ choices. This proves the second estimate. Restricting to the row of $s$ leaves at most one exceptional column, namely the column of $t$, which proves the third. $\square$

The balanced variance in (10) does not depend on the order. Average its right side, applying (11) to each eligible edge with its own fixed $s,t$. Since $Q_0\ge Q_z$, (7) gives
$$
 \begin{split}
 V_{\rm bal}&\le C_z E_{\rm ex},\\
 C_z&=\tfrac12 U(U+1)+b_z B
    +\frac{2mn+n}{3}Q_z
    +\frac{2n+1}{3}(Q_0-Q_z).
 \end{split}\tag{12}
$$
Ignoring the forced event and averaging a suffix alone would lose the distinction between its expected size and the expected charge to an edge. No independence between eligibility and suffix length was used.

## 6. From exposure to the chain

For completeness, the square-root repair comparison of [Max Petersen](https://github.com/bigospeedrun/verifier/issues/370) gives
$$
 V_w(H)\le [C_z+(k\sqrt{C_z}+1)^2]E_{\rm all}.
 \tag{13}
$$
Indeed center at the balanced mean. On defects use the triangle inequality for the weighted Euclidean norm, splitting each deviation at its balanced repair. The first norm, of differences along the repair edges, is at most $\sqrt{E_{\rm all}}$ by weight domination. The other is at most $k\sqrt{V_{\rm bal}}$ by injectivity for each ordered pair of labels. Square their sum and add the balanced variance. Because (13) bounds those two contributions separately, any overlap of repair and exchange edges is harmless.

Write $K$ for the bracket in (13). The inequality $2k\sqrt{C_z}\le k^2+C_z$ gives
$$
 K\le(k+2)^2(C_z+1),\qquad
 \frac{d(k+2)^2}{k+11+m+n}\le(mn+2)^2.
 \tag{14}
$$
For the second estimate use $k\le mn$ and $(k+2)d\le(mn+2)(k+11+m+n)$. We next check
$$
 C_z+1\le U^2 F_z .
 \tag{15}
$$
With $\alpha=(1-z)^2$, the coefficient of $U^2$ in $C_z$ is
$$
 D=\tfrac12+z(m+n)+[\alpha(2mn-n-1)+2n+1]/12.
$$
Direct expansion yields
$$
 12(F_z-D)=(2-\alpha)m+20(z-7/10)^2+26/5 .
$$
The bracket in $D$ is nonnegative and at most $2d$. Dividing (12) by $U^2$, the total lower-order correction, including $1/U^2$, is at most
$$
 \frac1{2U}+\frac dU+\frac d{U^2}
      +\frac d6\left(\frac2U+\frac1{U^2}\right)+\frac1{U^2}
 \le\frac{4d}{U}\le\frac15.
$$
Here $U\ge20d$. This proves (15). The formal proof alternatively verifies three Bernstein coefficients in $z$.

Equations (5), (13)–(15) yield
$$
 \operatorname{Var}_\pi H
 \le 64d^2(mn+2)^2 U^2 F_z\,\mathcal E(H)=A_z\mathcal E(H).
$$
At $z=1$, $F_z=7h/6$, giving the shape bound in (2). To obtain the uniform one, put $z=1491/5000$ and $X=d-h=mn+10$. Then
$$
 300000000 F_z=a d-bX,\qquad a=127146919,\quad b=102520757.
$$
The nonnegative product $(2ad-3bX)^2(ad+3bX)$ gives
$$
 27 b^2 X^2(ad-bX)\le4a^3d^3.
$$
Enlarging $mn+2$ to $X$ in (1) proves (2), since
$$
 \frac{6400a^3}{27\cdot300000000\,b^2}
 <\frac{38630371}{250000}.
$$
This finishes the proof of Theorem 1.

## 7. Scope and checks

As a comparison inside this proof, take $z=0$. For shapes with $m,n\to\infty$, $A_0/d^{11}\to1600/6$. This uses permutation averaging but no occupancy information. Using only the reverse-order discount and the uniform individual donor maximum in (8) instead gives leading coefficient $400$ when $k=mn$, via $(U(U+1)+2(k-1)Q_0)/2$ and (13)–(14). With the combined estimate (1), $A_z/d^{11}$ tends to zero at the optimizing slope whenever both dimensions grow. For equal sides the power in (2) becomes $10.5$. This last order is also suggested by applying the earlier aggregate incidence calculation at the challenge cutoff. These comparisons concern certified upper bounds. The actual worst-case order of relaxation remains undetermined.

The full Lean development proves (1) as **Moment.feasible_moment**, (2) as **Race.bound** and **Race.byShape**, including both completion branches and degenerate dimensions. It uses Lean 4.34.1 with the challenge's pinned mathlib. The short standalone Lean file accompanying this article checks the affine square, the three-way and independent rank counts in integer form, the cubic identity and its rounded endpoint. It is a companion to the full formalization.

Run the accompanying Python file with Python 3.11 or later and assertions enabled. It builds all positive profiles for seven tests, five with small demonstration cutoffs and two at the actual $d=26$, $U=87880$, $L=78$. One actual-scale case has an empty large block, the other a two-by-two block. In the latter, the bottom-right entry ranges over an integer interval and the accepted count at the opposite reference corner is the overlap length of two such intervals, counted in integers. This permits exact testing of nonconstant completion weights without enumerating every completion.

For a separate check on (6) the script computes the *least* coefficient valid for all observables on each tested network. Use a net demand equal to the conditional probability of one child minus that of the other. Eliminate a vertex of demand $b$ and positive weighted degree $g$ by completing the square in its potential. Add $b^2/g$ to the dual energy, split $b$ among neighbors in proportion to their conductance, and join neighbors with new conductance $g_i g_j/g$. Each final isolated vertex must have zero demand. This is exact rational elimination, independent of the analytic transport construction.

The tests cover 1,519 states, 5,928 edges, 304 pairs of orders and 4,340 positive adjacent contrasts. All satisfy (6). Doubling its two subtractions would violate 884 contrasts. The script also checks 10,785 numerical budgets including empty sets, extreme aspect ratios and sides of a billion. Neither the experiments nor the bound measure the runtime of generating a table.

## 8. A sharper bound from the positions of the rows

**Theorem 4.** The allowance for the same chain can be reduced to
$$
                      \frac{512}{5}\,d^{11}.
$$
More precisely, order the dimensions so $m\ge n\ge1$. For any $1/3\le z\le1$ an allowance is
$$
 \begin{split}
 D_z'&=\tfrac12+\frac{(2m-1)n}{12}(1-z)^2
              +\frac{n-1}{8}+\frac{2m+3n-1}{3}z,\\
 A_z'&=1600d^8\big((mn)^2+2\big)\left(D_z'+\tfrac1{120}\right).
 \end{split}                                                      \tag{16}
$$
The minimum in this range occurs at
$$
 z=\max\left(\tfrac13,1-\frac{2(2m+3n-1)}{(2m-1)n}\right).
$$
This additional comparison was developed in the course of review. We give the proof and a separate integer check. The full Lean submission establishes Theorem 1. It does not cover this section.

**Orientation.** With an empty dimension the positive state space is a singleton. Otherwise the balanced variance bound can be proved in either orientation of the table. Transposition sends
$(x,q)$ to $(q^\top,x^\top)$ and transposes the completion. A defect with labels $s,t$ now has labels $t^\top,s^\top$ and its repair uses $v^\top$. At a cell the two stored values $(a,b)$ become $(U-b,U-a)$, preserving exchange distances. Hence all masses, the unnormalized balanced variance and the exchange energy in (10) correspond exactly by pulling the observable back. This argument is needed only up to the analogue of (12). Apply the repair and acceptance comparisons to the original chain, so the chosen reference positions need no symmetry assumption.

**Suffix cost.** Fix an eligible edge and its two cells $s,t$ as in §5. Let $M$ count the rows strictly after the row of $s$, including rows with no small cells. Every off-row donor in Lemma 2 lies in one of these rows. There are at most $Mn$ such labels. In the repaired table, small rows among them supply at most $MU$ units in total. The other donors belong to small columns and use at most another $nU$. Thus we may replace (7) by
$$
 K_s'= M\big[nQ_z+b_z(U+n)\big]+f_sQ_0+n b_zU .                  \tag{17}
$$
In particular the number of rows that pay the slope term now varies with the same permutation that determines eligibility.

Let $I$ denote the indicator that $s$ precedes $t$. The following upper bounds are simultaneous within each row of this table.
$$
 \begin{array}{c|cc}
       &\mathbb E[IM]&\mathbb E[If_s]\\ \hline
  \text{different rows}&(2m-1)/6&(n-1)/4\\
  \text{same row}&(m-1)/4&(2n-1)/6
 \end{array}                                                     \tag{18}
$$
In fact the numbers of later rows and later columns are independent uniforms on $0,\ldots,m-1$ and $0,\ldots,n-1$. The second bounds $f_s$. Given these counts $i,j$, the conditional chance of the comparison is $i/(m-1)$ in the first case or $j/(n-1)$ in the second. A case requiring division by zero cannot occur. Taking the two moments gives (18).

Write $W=nQ_z+b_z(U+n)$. Since $z\ge1/3$ and $n\ge1$, we have $W\ge4Q_0/3$. The first row of (18) dominates the second for the combination in (17), since the difference of the weighted upper estimates is
$$
                 ((m+1)W-(n+1)Q_0)/12\ge0.
$$
Thus we need never pay both of the larger individual costs. Use $\mathbb E I=1/2$ in (10) to replace $C_z$ by
$$
 C'_z=\tfrac12 U(U+1)+\frac{2m-1}{3}W+\frac{n-1}{2}Q_0+n b_z U .
$$
The coefficient of $U^2$ is exactly $D'_z$. For clarity, the other terms of $(C'_z+1)/U^2$ sum to at most
$$
 \frac{1}{2U}+\frac{d}{6}\left(\frac2U+\frac1{U^2}\right)
 +\frac dU+\frac dU\left(1+\frac1U\right)+\frac1{U^2}
 \le \frac{4d}U < \frac1{120}
$$
by expansion, since $d\ge14$.

In (13) the same square inequality now gives
$$
 C'_z+(k\sqrt{C'_z}+1)^2\le(k^2+2)(C'_z+1).
$$
Also $d(k^2+2)\le ((mn)^2+2)(k+11+m+n)$. The right side minus the left is concave in $k$, vanishes at $mn$ and is nonnegative at zero because $mn(11+m+n)\ge2$. Substitute these estimates into (5) to obtain (16).

**Uniform estimate.** Take $z=1/3$ when $n=3$ and $z=1/2$ otherwise. Put $m=n+y$ and define
$$
 G(n,y)=\frac8{125}d^3-\big((mn)^2+2\big)(D'_z+1/120).
$$
Here is a finite proof of its nonnegativity. Write $\Delta$ for the forward difference with unit step. For each $n=1,\ldots,12$ the minimum over $0\le j\le3$ of $1000\Delta_y^j G(n,0)$ is, in order,
$$
 822,\ 368,\ 576,\ 0,\ 1694,\ 5712,\ 12858,\ 23936,\
 39750,\ 61104,\ 88802,\ 123648 .
$$
For $n=13+x$ the remaining formula is a polynomial of degree at most six in $x$ and three in $y$. Its mixed differences at the origin multiplied by $6000$, with row $j$ for the order in $y$ and column $i$ for the order in $x$ starting from zero, are
$$
\begin{pmatrix}
24269319&1391781&15011008&13136130&5275800&1096920&96480\\
25675131&14739669&7901204&2773098&553488&48240&0\\
8451830&3724570&1175648&224412&19296&0&0\\
998676&309324&57360&4824&0&0&0
\end{pmatrix}.
$$
These are the coefficients in the basis $\binom{x}{i}\binom{y}{j}$ for the scaled polynomial. The corresponding one-variable identity applies for the first twelve rows of dimensions. Every basis value is nonnegative for nonnegative integers. Hence $G\ge0$, proving the uniform estimate. $\square$

There is a limit to improving (16) by tuning its slope. Fix $n=4$ and let $m$ tend to infinity. The minimum coefficient of $m$ in $D'_z$ is $1/2$, attained at $z=1/2$. Consequently the optimized $A'_z/d^{11}$ tends to $1600\cdot16/(2\cdot125)=102.4$. This certifies sharpness for that formula, with no implication of sharpness for the chain itself.
