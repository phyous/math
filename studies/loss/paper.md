## Abstract

A seller with $m$ items faces one additive buyer. Each item value is independent of the others. How much can the seller lose by posting one price per item? We show that the largest possible ratio of optimal revenue to revenue from separate sales is
$$
 \log m-\log\log\log m-\gamma+o(1),
$$
where $\gamma$ is Euler's constant. The same asymptotic formula holds if the item laws must be identical, if they must have bounded finite support, or if the seller competing with separate sales can post only one price for everything. For the single price we also identify the next term. The result identifies a diverging additive loss in a recent harmonic-number bound and corrects an additive estimate for the classical equal-revenue example.

A second result explains why a single bundle price succeeds. For identically distributed items, whenever bundling beats separate sales by a factor tending to infinity, the extra revenue from *any* menu is little-oh of separate revenue. This holds for changing laws, atoms and infinite means. We give a computable asymptotic price, extend the conclusion to heterogeneous items under a quantitative condition and characterize all sequences attaining the worst ratio to additive $o(1)$. The main argument constructs alternative buyer reports distributed much like reports conditioned on an unusually low total. Incentive compatibility then limits what a seller can collect on the large values omitted from those reports.

## 1. Ratios and prior bounds

Write $X=(X_1,\ldots,X_m)$ for the buyer's independent, nonnegative, almost surely finite values. Values add across items. Let
$$
 r_i=\sup_{t>0}t\,\Pr(X_i\ge t),\qquad
 \mathrm{SREV}=\sum_i r_i,\qquad
 S=\sum_i X_i,\qquad
 \mathrm{BREV}=\sup_{t>0}t\,\Pr(S\ge t).
$$
We assume $0<\mathrm{SREV}<\infty$. Let $\mathrm{REV}$ be the supremum of expected payment over truthful, individually rational mechanisms. Reports select expected allocations $x(v)\in[0,1]^m$ and payments $p(v)$. Utility $u(v)=v\cdot x(v)-p(v)$ is nonnegative and satisfies
$$
 u(v)\ge u(y)+(v-y)\cdot x(y)
\tag{1}
$$
for all reports. Thus randomized mechanisms are included. We take measurable choices and include the option of buying nothing for zero. The utility envelope extends to the nonnegative orthant as a finite convex function by taking the supremum over offers, even when prescribed reports live on a smaller set. Indeed the allocation vectors are bounded and utility is finite at one report. Ties in posted prices may be taken in the seller's favor or handled by limits. The ratios do not change upon common rescaling. Throughout the proofs we use units in which $\sum_i r_i=1$. A zero-revenue item has value zero almost surely.

All logarithms are natural. Put $L=\log m$, $z=\log L$ and
$$
 T_m=L-\log z-\gamma .
$$

**Theorem 1.** For $m\to\infty$,
$$
 C_m:=\sup \frac{\mathrm{REV}}{\mathrm{SREV}}
      =T_m+O\!\left(\frac{\log z}{z}\right).
\tag{2}
$$
The upper bound holds over all independent laws. The lower bound holds for a single price on the grand bundle with i.i.d. values. The values in the lower bound can be required to have finite support contained in $[0,1]$.

**Theorem 2.** In the normalized units, a sequence of products attains $\mathrm{REV}=T_m+o(1)$ if and only if
$$
 \int_0^\infty e^{-zt}
 \left(\min(m,1/t)-\sum_i\Pr(X_i>t)\right)\,dt=o(1).
\tag{3}
$$
The integrand is nonnegative. For every such sequence, $\mathrm{BREV}=T_m+o(1)$ too. In particular, $\sum_i r_i\log(mr_i)=o(1)$ is necessary, with $0\log0=0$.

### What the additive term changes

[Hart and Nisan, Proposition 25 and Corollary 26](https://arxiv.org/abs/1204.1846v3) use i.i.d. equal-revenue values $Y_i$ with tail $\min(1,1/t)$ to exhibit the logarithmic loss of separate sales. [Giannakopoulos and Hahn, Proposition 4.3](https://arxiv.org/abs/2609.35711v3) prove $C_m\le H_m=\sum_{j=1}^m 1/j$. Their §6 asks how much slack is inherent in their cap inequality, and whether the equal-revenue family can still be extremal with more items. We answer the first question for separate selling in §8. Its strongest consequence by optimizing caps has worst-case factor exactly $H_m$. Its excess over the true factor is therefore $\log\log\log m+2\gamma+o(1)$. The equal-revenue family is asymptotically extremal down to additive $o(1)$.

For the unscaled $Y_i$, (2)–(3) imply that the best single bundle price earns
$$
 m\log m-m\log\log\log m-\gamma m+o(m).
\tag{4}
$$
This corrects the additive assertion $m\ln m+\Theta(m)$ in the remark immediately after Proposition 25 on page 40 of the cited Hart–Nisan version. The proposition itself and the leading equivalence in the remark hold. Distributional convergence after centering at scale $m$ would give information near fixed quantiles. To collect nearly $m\log m$ in revenue, the seller must instead control a moving lower quantile.

The exact two-item problem has separate results. See [Giannakopoulos and Hahn, Theorem 1.3](https://arxiv.org/abs/2609.35711v3) for identically distributed values and the recent [*Selling independent goods separately*](https://doi.org/10.5281/zenodo.25479627) for two independent goods and a pairwise bound. The ratio using the better of two simple formats, $\max(\mathrm{SREV},\mathrm{BREV})$, is a different problem studied by [Cai and coauthors](https://arxiv.org/abs/2609.28873), [Huang](https://arxiv.org/abs/2610.24973), [Giannakopoulos and Hahn](https://arxiv.org/abs/2609.35711v3) and [a recent verified-bounds preprint](https://doi.org/10.5281/zenodo.24482557). We do not determine that constant. We will identify a large class of instances on which the two formats have a very large separation and the better one is nearly optimal in absolute revenue.

## 2. A price for many goods

Continue in units of one separate-sale revenue. Use the capped welfare and its logarithm
$$
 W=\sum_i \mathbb E[\min(X_i,1)],\qquad h=\log W .
$$
The following theorem concerns $W\to\infty$. Its constants are absolute. Set
$$
 d=h^{-6},\qquad b=d^2,\qquad
 \mu_i=\mathbb E[X_i\mathbf 1_{\{X_i\le b\}}].
$$
Call an item good if $\mu_i\ge r_i W/h$. Omit zero-revenue items in this classification and from the construction. Let $I$ be the set of good items and $B$ the remaining items. Our condition is
$$
                         \sum_{i\in B}r_i\le h^{-12}.
\tag{5}
$$
It says that almost all separate revenue comes from items that also contribute substantially, relative to their own separate revenue, at very low values.

**Theorem 3.** For independent products with $W\to\infty$ satisfying (5), define
$$
 K(s)=-\log\mathbb E e^{-s S},\qquad
 A=\sup_{s>0}\frac{K(s)-h}{s}.
$$
Then
$$
 \mathrm{BREV}=A+O\!\left(\frac{\log h}{h}\right),\qquad
 \mathrm{REV}=A+O\!\left(\frac{\log h}{h}\right).
\tag{6}
$$
For large $h$, a maximizer $s_*$ exists. A price for all items together attaining this accuracy is
$$
 \frac{K(s_*)-h-2\log h}{s_*}.
\tag{7}
$$
Independence lets the seller compute $K$ by summing negative log Laplace transforms of the marginal distributions.

The condition holds for every i.i.d. sequence with $W\to\infty$. Indeed
$$
 0\le \mathbb E[\min(X_i,1)]-\mu_i
 \le r_i(1+\log(1/b)),
\tag{8}
$$
by integrating the tail above $b$ and including $b\Pr(X_i>b)$. For identical laws the left expectation is $r_i W$. As we show next, $W\to\infty$ is equivalent to $\mathrm{BREV}/\mathrm{SREV}\to\infty$. Thus in the i.i.d. case
$$
 \frac{\mathrm{BREV}}{\mathrm{SREV}}\to\infty
 \quad\Longrightarrow\quad
 \frac{\mathrm{REV}-\mathrm{BREV}}{\mathrm{SREV}}\to0 .
\tag{9}
$$
In particular the denominator on the right is the smaller of the two simple revenues. The laws can change with the number of items. Other work on many goods considers a fixed law and measures gains from menus in finer units, as in [*The gain from menus over pure bundling for general value distributions*](https://doi.org/10.5281/zenodo.25640452), or assumes partial distributional information, as in [van Eck, Kleer and van Leeuwaarden](https://arxiv.org/abs/2510.04343). The example after the proof shows why (9) cannot extend to all heterogeneous goods.

Our argument for (6) has two parts. In §§3–5 we use truthfulness to bound revenue by a low quantile of $S$. This is the mechanism design step. Section 6 evaluates that quantile up to a vanishing error. The resulting formula will also allow comparison across distributions in §7.

## 3. What near-optimal menus have to allocate

First consider a convex, nonnegative Lipschitz function $U$ of one nonnegative variable. Let $e\ge0$ bound its right derivatives from above. Choose a subgradient $y(t)$ at each type under consideration. We allow negative slopes. For a scalar value $T$ with monopoly revenue $r$,
$$
                  \mathbb E[(T y(T)-U(T))_+]\le e r .
\tag{10}
$$
To prove this, let $g$ be the positive part of its right derivative. Then $g$ is nondecreasing with $0\le g\le e$, and $U(t)\ge\int_0^t g$. This follows by integrating from where slopes become positive, using nonnegativity there. Thus the positive part is bounded by $tg(t)-\int_0^t g$. For each height $a\in(0,e)$ the set where $g>a$ is an upper interval. If its threshold is $v_a$, its layer contributes at most $v_a\mathbf1_{\{t\ge v_a\}}$, with an empty layer contributing zero. Integration proves (10), including distributions with atoms.

For a report $X$ choose a favorite item of largest value, breaking ties by index. Split the payment $\sum X_i x_i(X)-u(X)$ into the favorite term minus utility and the other terms. For each item that could be favorite apply (10) conditional on the other values, dropping the favorite restriction after taking the positive part. This costs at most $\sum r_i=1$. The expected total of the other values is at most $W+1/2$. Indeed the excess above 1 in those values is bounded by integrating the number above a threshold $t>1$ less one when that count is positive. Its expectation is bounded by the expected number of unordered pairs above $t$, at most $1/(2t^2)$ by independence. Consequently
$$
 \mathrm{REV}\le W+3/2,\qquad
 W\le\sum_i r_i(1+\log(1/r_i))\le1+\log m.
\tag{11}
$$
The last two inequalities integrate the tail $\min(1,r_i/t)$ then use concavity. This favorite decomposition is classical in form. We keep track of a loss usually discarded.

Writing $Z_i=\min(X_i,1)$, one has $\sum\mathbb E Z_i^2\le2$ by the same tail integration. Since $e^{-v}\le1-v+v^2/2$ for $v\ge0$, a negative exponential moment gives $\Pr(S<W-t)\le\exp(-t^2/4)$ for $t>0$. Posting $W-3\sqrt h$ thus proves $\mathrm{BREV}\ge W-O(\sqrt h)$ for large $h$. This and (11) prove the asserted equivalence of divergence.

For any menu earning at least $\mathrm{BREV}-1$, keep the unallocated value of all nonfavorite items of value at most $b$ in the proof of (11). The favorite contributes at most $b$ to the omitted part of this loss. We obtain
$$
 \mathbb E\sum_i X_i\mathbf1_{\{X_i\le b\}}\,(1-x_i(X))=O(\sqrt h).
\tag{12}
$$
The argument only bounds a truncated expectation. It never subtracts two infinite means.

## 4. Constructing low reports

Assume (5) and a menu as in (12). Write $P$ for the product law of $X$. Fix $p\ge0$ with
$$
 \mathcal D=\left\{\sum_{i\in I} X_i\mathbf1_{\{X_i>d\}}\le p\right\},
 \qquad P(\mathcal D)\ge h^8/W .
\tag{13}
$$
We will construct a report $Y$ by omitting certain large coordinates of $X$ and replacing them by small values. Call those coordinates marked and their set $J$. The report satisfies $\mathcal D$. We need the recipient of a replacement to get nearly the whole corresponding item on average. The replacement law will therefore put extra weight on values where failure to allocate would have been expensive in (12).

Let $F_i$ be the law of $X_i$. Process the items of $I$ in a fixed order. For an already realized prefix $y_{<i}$ of these items let $a_i(t)$ be the probability that $\mathcal D$ holds with this prefix, $i$th value $t$, and the remaining good coordinates drawn independently from their original laws. With this definition,
$$
 0\le a_i(t)\le a_i(0),\qquad a_i(t)=a_i(0)\quad(0\le t\le d).
$$
Given the prefix, retain $X_i$ with probability $a_i(X_i)/a_i(0)$. Otherwise mark $i$ and draw an independent replacement, with density relative to $F_i$
$$
                       w_i(t)=\frac{t\mathbf1_{\{t\le b\}}}{\mu_i}.
$$
Use the retained or replacement value as $Y_i$. Since a retained value must leave positive continuation probability and a replacement has $a_i(t)=a_i(0)$, induction from (13) justifies all denominators almost surely and gives the event for $Y$.

Write $q_i$ for the probability of marking conditional on the prefix, so that
$$
 q_i=1-\frac{\int a_i\,dF_i}{a_i(0)}
 \le\Pr(X_i>d)\le r_i/d.
\tag{14}
$$
For $i\in B$ independently mark exactly when $X_i>d$ and replace then by a draw from $F_i$ conditioned on $[0,d]$. Its probability of marking is $q_i=\Pr(X_i>d)$, and $\sum_{i\in B}q_i\le h^{-6}$, so these draws are well-defined. Such a $Y_i$ is independent of its mark. In all cases unmarked values are unchanged.

### Comparing the laws

Let $R$ be the law of $Y$. For comparison let $Q$ be $P$ conditioned on $\mathcal D$ and on $X_i\le d$ for every $i\in B$. The conditioning event has probability at least $h^8/(2W)$. Relative to $F_i$ the conditional densities at a good step are
$$
 R_i(t)=a_i(t)/a_i(0)+q_i w_i(t),\qquad
 Q_i(t)=\frac{a_i(t)/a_i(0)}{1-q_i}.
$$
Here $q_i<1$ since the continuation probability entering this step was positive. Since $w_i$ vanishes where $a_i(t)\ne a_i(0)$, multiplication of the conditional ratios gives
$$
              \frac{dR}{dQ}(Y)=
              \prod_{i\in I}(1-q_i)(1+q_i w_i(Y_i)).
\tag{15}
$$
This holds $R$-almost surely. The bad items have identical laws under the two measures.

We give the bounds that prevent (15) from worsening the probability cost in (13). At a good step, (5) and the definition of $I$ give
$$
 q_i w_i\le \frac{b h}{dW}\le h/W,\qquad
 r_i w_i\le b h/W\le h/W,\qquad
 \mathbb E_R[w_i(Y_i)\mid Y_{<i}]=1+q_i\int w_i^2\,dF_i\le 1+h/W.
\tag{16}
$$
The sum of the $q_i$ is at most $1/d$ pathwise. The logarithm in (15) is bounded above by $\sum_{i\in I} q_i(w_i(Y_i)-1)$. The sum of the conditional means of these terms is at most $h^7/W$. The centered terms are orthogonal martingale differences with sum of expected squares at most $2h^7/W$, since $(q_i w_i)^2\le(h/W)q_i w_i$. Thus
$$
              R\{\log(dR/dQ)>1\}=O(h^7/W).
\tag{17}
$$
Replacing $q_i$ by $r_i$ in this second-moment argument gives
$$
              \mathbb E_R\left(\sum_{i\in I} r_i w_i(Y_i)\right)^2=O(1).
\tag{18}
$$
Indeed the sum of conditional means is bounded by 2 and the sum of the variances in expectation by $2h/W$.

Write $e_i=1-x_i(Y)$ and
$$
                    D_Y=\sum_{i\in I} r_i w_i(Y_i)e_i+\sum_{i\in B}r_i .
$$
By (18), $\mathbb E_R D_Y^2=O(1)$. We claim
$$
                          \mathbb E_R D_Y=O(h^{-6}).
\tag{19}
$$
The exceptional set in (17) contributes $O(\sqrt{h^7/W})$ by Cauchy–Schwarz. Elsewhere the good sum has expected contribution at most
$$
 \exp(1)\,\frac{h}{W}
 \mathbb E_Q\sum_i Y_i\mathbf1_{\{Y_i\le b\}}(1-x_i(Y))
 \ \le\ C\,\frac{h}{W}\,\frac{2W}{h^8}\sqrt h
$$
by (12) and the stated probability of the conditioning event. The remaining sum is at most $h^{-12}$. This proves (19).

## 5. Revenue on omitted values

What can the mechanism still earn on coordinates in $J$? Two conditional independence statements matter here.

* Given $Y$, the marks are independent. For good items their probabilities are $\pi_i=q_i w_i(Y_i)/(1+q_i w_i(Y_i))$. For bad items $\pi_i=q_i$.
* Given $Y$ and $J$, the true marked coordinates are independent. Each has distribution bounded as a measure by $F_i/q_i$, and is above $d$. Given $Y$, the pair consisting of mark status and true value at any coordinate is independent of the corresponding pairs at the others.

Indeed the step for a good item has unmarked joint law $[a_i(t)/a_i(0)]\,dF_i(t)$ on $X_i=Y_i=t$. Its marked joint law on $X_i=t,Y_i=y$ is
$$
          [1-a_i(t)/a_i(0)]\,dF_i(t)\, w_i(y)\,dF_i(y).
$$
Conditioning the output on $Y_i=y$ gives the displayed probabilities because $w_i$ is supported on $a_i=a_i(0)$. The later transitions depend on this step only through $y$, hence those conditional laws multiply when all of $Y$ is specified. A bad item has independent mark and output, and its original marked law is the upper conditional tail. This proves the assertions. Terms with $q_i=0$ are interpreted as zero whenever multiplied by a mark.

For fixed $Y,J$ keep the unmarked coordinates equal to $Y$. Define the residual utility on the marked ones by
$$
              U(v_J)=u(v_J,Y_{-J})
                    -\sum_{i\in J}(v_i-Y_i)x_i(Y).
$$
By (1) it is everywhere at least $u(Y)\ge0$. It is convex with chosen subgradient components $x_i(v_J,Y_{-J})-x_i(Y)$, and every coordinate slope is at most $e_i$. The payment at $X$ is at most
$$
 \sum_{i\notin J}X_i + \sum_{i\in J}Y_i
       +\sum_{i\in J} X_i(x_i(X)-x_i(Y))-U(X_J).
\tag{20}
$$
No coordinate of $Y$ that replaced a large value exceeds $d$.

Let $M_{-i}$ be the largest marked value other than $X_i$, with the empty maximum zero. Use the largest marked value as favorite in the last two terms of (20). Conditional on $Y,J$ and the other marked coordinates, an item's positive contribution as favorite after deducting $U$ costs at most $e_i r_i/q_i$ by (10). Its contribution as a nonfavorite is at most $e_i X_i$ restricted to $d<X_i\le M_{-i}$. The conditional expectation of this last bound is at most
$$
             e_i\frac{r_i}{q_i}\big(1+\log_+(M_{-i}/d)\big)
$$
by tail integration above $d$, where $\log_+ v=\max(0,\log v)$ and $\log_+0=0$. If there are no marked items the residual is nonpositive.

In the resulting unconditional bound, replace the indicator of the $i$th mark by $\pi_i$ in expectation. This is valid even with $M_{-i}$ present by the conditional independence given $Y$. Since $\pi_i/q_i\le w_i(Y_i)$ for good items and is at most one otherwise, the residual costs at most
$$
              \mathbb E\big[D_Y(2+\log(1/d)+\log_+ M)\big]=O(h^{-3}),
              \qquad M=\max_i X_i .
\tag{21}
$$
To see the order, the union bound gives $\Pr(M>t)\le1/t$, so the fourth moment of $\log_+M$ is bounded. The last summand in (21) is at most
$$
     (\mathbb E D_Y)^{1/2}(\mathbb E[D_Y(\log_+M)^2])^{1/2}=O(h^{-3})
$$
by (18)–(19) and another Cauchy–Schwarz. This argument avoids charging the whole expectation of even one unbounded item.

The replacement sum in (20) costs at most $b/d+d h^{-6}$ in expectation by (14) and (5). The unmarked sum costs at most
$$
                     p+\mathbb E Z,\qquad Z=\sum_i X_i\mathbf1_{\{X_i\le d\}},
$$
since $Y$ satisfies $\mathcal D$ and all its bad items are small. We have proved
$$
                    \mathrm{REV}\le p+\mathbb E Z+O(h^{-3})
\tag{22}
$$
for every $p$ as in (13). It suffices to take a sequence of menus approaching the supremum, all earning at least $\mathrm{BREV}-1$.

Let $Q_S(a)=\inf\{t:\Pr(S\le t)\ge a\}$. Independence, the bound $d$ on each summand of $Z$, and $\sum_i\mathbb E[\min(X_i,d)^2]\le2d$ give
$$
                 \Pr(|Z-\mathbb E Z|>1/h)\le2e^{-c h^4}
$$
by Bernstein's inequality with an absolute $c>0$. Take $p=Q_S(2h^8/W)-\mathbb E Z+1/h$. The event $S\le Q_S(2h^8/W)$ with $Z\ge\mathbb E Z-1/h$ has probability at least $h^8/W$, and implies $\mathcal D$ for that choice of $p$. This also proves $p\ge0$. From (22),
$$
                \mathrm{REV}\le Q_S(2h^8/W)+O(1/h).
\tag{23}
$$

## 6. Evaluating the low quantile

Here we prove (6). The tilt parameter need only be controlled on $1\le s\le h^2$. Set
$$
 \ell_i(s)=\mathbb E[1-e^{-sX_i}],\qquad D(s)=K(s)-sK'(s).
$$
On this range we have uniform estimates
$$
 \sum_i \ell_i^2=o(1),\qquad
 K(s)=\sum_i\ell_i(s)+o(1),\qquad D(s)\le s+o(1).
\tag{24}
$$
Indeed $\ell_i\le s r_i(1+\log(1/r_i))$ by (11) applied itemwise. For every good item $\mu_i\ge r_i W/h$ forces $r_i\le\exp(1-W/h)$. Hence
$$
 \sum_i\ell_i^2
 \le C h^4\sum_i r_i^{3/2}
 \le C h^4\big(\exp((1-W/h)/2)+h^{-18}\big).
$$
Expanding $-\log(1-\ell_i)$ proves the middle estimate. Also $K'\ge\sum_i\ell_i'$, giving
$$
 D(s)\le \sum_i \mathbb E[1-(1+sX_i)e^{-sX_i}]+o(1)
 \le\int_0^\infty s^2 t e^{-st}\,\frac{dt}{t}+o(1)=s+o(1).
$$

The function $K$ is smooth and concave for $s>0$ with $K(0)=0$. Thus $D$ is nondecreasing, and the derivative of $(K(s)-h)/s$ is $(h-D(s))/s^2$. Its supremum is attained for large $h$ at some $s_*\ge h/2$. To verify existence, the exponential moment estimate in §3 implies $K(1)\ge W-1$. At infinity $K(s)/s$ converges to the essential infimum of $S$, by restricting the expectation to a neighborhood of that infimum for one inequality and using the pointwise lower bound for the other. Independence makes this infimum the sum of the marginal essential infima, hence at most one. Near zero the ratio with $h$ subtracted tends to $-\infty$. This proves existence, and (24) at $h/2$ bounds maximizers from below. Moreover $K(s_*)/s_*\le K(1)\le W+o(1)$ by concavity and (24). Markov's inequality on $e^{-s_* S}$ at the price (7) bounds failure probability by $1/(W h^2)$. We obtain
$$
                       \mathrm{BREV}\ge A-O(\log h/h).
\tag{25}
$$
We next show that a slightly larger price would have substantial failure probability in the sense needed by (23).

### A lower bound under exponential tilting

For $h/2\le s\le h^2$ let $P_s$ have density $\exp(-sS+K(s))$ with respect to $P$. The items remain independent. The mean of $S$ under this law is $K'(s)$. There are absolute constants $C_1,c_1>0$ such that
$$
             P_s\{|s(S-K'(s))|\le C_1\log h\}\ge c_1/h.
\tag{26}
$$
We give details to handle atoms and possible small variance. Write $U_i=sX_i$, $m_i=\mathbb E_s U_i$, $v=\sum_i\mathrm{Var}_s U_i$. The normalizing factors $1-\ell_i$ exceed $1/2$ for large $h$. By $u^2 e^{-u}\le C[1-(1+u)e^{-u}]$ and the last integral in (24),
$$
 v\le\sum_i \mathbb E_s U_i^2\le C s,\qquad m_i\le C
$$
where the latter uses boundedness of $u e^{-u}$. Put $R=10\log h$. For $U_i\le R$, the centered third absolute moment integrand is at most $(R+C)(U_i-m_i)^2$. Above $R$, monotonicity of $u^3 e^{-u}$ there gives a total contribution at most
$$
         C R^3 e^{-R}\sum_i\Pr(X_i>R/s)\le C s R^2 e^{-R}=o(1).
$$
Thus the sum of centered third absolute moments is at most $C v\log h+o(1)$.

For $v\le B_0^2\log^2 h$, Chebyshev gives (26) with $C_1=2B_0$. Otherwise the Berry–Esseen bound for independent centered summands gives a distribution function error at most $C_2\log h/\sqrt v$ after standardization. The standard normal mass of $[-2B_0\log h/\sqrt v,2B_0\log h/\sqrt v]$ is at least $c_2 B_0\log h/\sqrt v$ since the half-width is at most 2. Fix $B_0$ so large that $c_2 B_0>2C_2+1$. The resulting probability is at least $\log h/\sqrt v$, sufficient by $v\le C h^2$. This proves (26).

### Return to the original law

Choose $C_0>C_1+12$. If possible take $s\in[h/2,h^2]$ with
$$
                           D(s)=h-C_0\log h .
$$
Otherwise take $s=h^2$. In either case $D(s)\le h-C_0\log h$ by continuity, monotonicity and (24) at $h/2$. On the event in (26), $dP/dP_s\ge \exp(-D(s)-C_1\log h)$. Its original probability therefore exceeds $2h^8/W$ for large $h$. It follows that
$$
 \begin{aligned}
 Q_S(2h^8/W)
 &\le K'(s)+C_1\log h/s\\
 &=\frac{K(s)-h}{s}+\frac{h-D(s)+C_1\log h}{s}\\
 &\le\frac{K(s)-h}{s}+O(\log h/h).
 \end{aligned}
\tag{27}
$$
In the endpoint case use $D(s)\ge0$ and $s=h^2$. Equations (23), (25) and (27) prove (6), since $\mathrm{BREV}\le\mathrm{REV}$ and $(K(s)-h)/s\le A$. In particular (27) supplies a parameter in the controlled range even when a maximizer of $A$ lies farther out.

### Why the hypothesis matters

Take a bounded i.i.d. market whose bundle revenue diverges when separate revenue is normalized to $1/2$. For example take half the scale of the finite example constructed below. Write $D_0$ for its bundle revenue and $M_0$ for an upper bound on its total value. Add one item worth $M$ with probability $1/(2M)$ and zero otherwise, independently, where $M> M_0$ grows so fast that $M_0/M\to0$. The separate revenue is now one. A bundle price at most $M_0$ earns at most $D_0+M_0/(2M)$. A higher one earns at most $(M+M_0)/(2M)$. But the original bundle and the extra item priced independently earn $D_0+1/2$ in the supremum. The gap in (9) stays bounded away from zero. This extra item violates (5) by itself, and (28) below shows that such a market cannot be near the extremum in (2). One exceptional item can matter even when bundle revenue diverges.

## 7. The worst case and the characterization

We now lift the condition (5) for the worst-case question. A product with $\mathrm{REV}<T_m-1$ already satisfies our desired upper bound. Otherwise (11) gives
$$
 W=L+O(\log z),\qquad h=z+O(\log z/L).
\tag{28}
$$
Write $\rho=\sum_{i\in B}r_i$. By summing (11)'s itemwise bounds over the good items, using concavity with total weight $1-\rho$, and using (8) on the remaining items,
$$
 W\le(1-\rho)\big(1+L-\log(1-\rho)\big)
           +\rho(W/h+1+12\log h).
$$
Interpret the first term continuously at $\rho=1$. Since $-(1-\rho)\log(1-\rho)\le\rho$, we get
$$
 \rho(L-W/h-12\log h-1)\le 1+L-W .
$$
Thus $\rho=O(\log z/L)$, which implies (5) for all large $m$.

Define the aggregate tail shortfall
$$
 R(s)=\int_0^\infty e^{-st}
       \left(\min(m,1/t)-\sum_i\Pr(X_i>t)\right)\,dt .
$$
It is nonnegative by both the count of items and their total monopoly revenue. At the parameter $s$ selected in (27), equations (23) and (24) give
$$
 \mathrm{REV}
 \le \int_0^\infty e^{-st}\min(m,1/t)\,dt
                 -h/s-R(s)+O(\log h/h).
\tag{29}
$$
Indeed $\ell_i(s)/s=\int_0^\infty e^{-st}\Pr(X_i>t)\,dt$. Write $E_1(x)=\int_x^\infty e^{-u}\,du/u$. The integral with the extremal tail is
$$
 \frac{1-e^{-s/m}}{s/m}+E_1(s/m)
     = L-\log s+1-\gamma+O(s/m).
\tag{30}
$$
Here $E_1(x)=-\gamma-\log x+O(x)$ follows from the usual integral for Euler's constant, or integration by parts in $\int_0^\infty e^{-u}\log u\,du=-\gamma$. The error is uniform over $h/2\le s\le h^2$. Put $g(t)=\log t+1/t-1$, nonnegative with a unique minimum at one. From (28)–(30),
$$
             \mathrm{REV}\le T_m-g(s/h)-R(s)+O(\log z/z).
\tag{31}
$$
This proves the upper bound in Theorem 1.

If $\mathrm{REV}=T_m+o(1)$, then $s/h\to1$ by (31) and the behavior of $g$ at the ends of its domain. We have $R(s)=o(1)$ and
$$
 |R(z)-R(s)|\le\int_0^\infty |e^{-zt}-e^{-st}|\,\frac{dt}{t}
             =|\log(s/z)|=o(1).
$$
The identity follows by integrating in the rate between $z$ and $s$. This proves necessity of (3).

For the reverse implication, for every product,
$$
 \frac{K(z)}z\ge\sum_i \frac{\ell_i(z)}z
                 =T_m+1-R(z)+O(z/m).
$$
Use as price the right side with the exact integral from (30) in place of its expansion, less $1+2\log z/z$. This is positive for large $m$ under (3). Its failure probability is at most $\exp(-z-2\log z)=1/(L z^2)$ by Markov's inequality. Hence
$$
                   \mathrm{BREV}\ge T_m-R(z)-O(\log z/z)
\tag{32}
$$
under (3). This proves sufficiency and the claim on bundling.

For the entropy assertion, (11) and (28) first imply $\sum_i r_i\log(m r_i)=O(\log z)$. Convexity on the remaining $m-1$ items shows that any one share $r$ contributes to this lower bound on the sum,
$$
                         r L+r\log r+(1-r)\log(1-r)\ge r L-\log 2.
$$
Thus $\max r_i=O(\log z/L)$ and $z\max r_i=o(1)$. Compare $R(z)$ to the integral obtained by replacing each tail by its individual upper envelope $\min(1,r_i/t)$. The integral of this envelope times $e^{-zt}$ is
$$
 r_i\left(\frac{1-e^{-zr_i}}{zr_i}+E_1(zr_i)\right)
  =r_i(1-\gamma-\log(zr_i))+O(zr_i^2).
$$
Summing and subtracting from (30) at $s=z$ gives
$R(z)\ge\sum_i r_i\log(m r_i)-o(1)$. This proves the last part of Theorem 2.

For the lower bound in (2), take independent $X_i=Y_i/m$ with $Y_i$ as above. Their aggregate tail is the envelope in (3) exactly. Capping each $X_i$ at one increases $R(z)$ by at most $e^{-z}/z$. Rounding these capped values down to multiples of $1/m^2$ then increases $R(z)$ by at most $1/m$ by summing the mean rounding errors. The value $1/m$ remains a sure sale, so the separate revenue is still exactly one. Apply (32). This proves the finite-support statement and completes Theorem 1.

## 8. The limit of optimizing item caps

To isolate the source of slack, consider exactly the expression on the right of [Giannakopoulos and Hahn, Proposition 3.1, equation (8)](https://arxiv.org/abs/2609.35711v3). For caps $c_i\ge0$ and $U_i=(X_i-c_i)_+$, it is
$$
 B(c)=\sum_i\max\{r_i,\mathbb E\min(X_i,c_i)\}
        +\mathbb E\left[\sum_i U_i-\max_i U_i\right].
\tag{33}
$$
We analyze the expression itself, so the argument applies in particular to the finite grids of that proposition.

**Proposition 4.** The supremum of $\inf_c B(c)$ over normalized product laws on $m$ items equals $H_m$, even restricting to finite grids up to scaling.

First, whenever $\mathbb E\min(X_i,c_i)=r_i$ for all $i$, these caps minimize (33). For each coordinate below such a cap the first term for that item is constant, and raising the cap can only decrease the residual. Above it the increase in the first term equals the expected decrease of $U_i$, and the maximum can also only decrease. These are pointwise comparisons of differences bounded by changes in the cap. This avoids any subtraction of infinite expectations.

For the upper bound one can use $c_i=r_i$, as in [their Proposition 4.3](https://arxiv.org/abs/2609.35711v3). Here is the short calculation including the equality condition. The first sum is one. With $q_i(t)=\Pr(U_i>t)$ the residual equals the integral over $t>0$ of
$$
                 \sum_i q_i-1+\prod_i(1-q_i).
$$
The arithmetic-geometric mean inequality bounds this by $m q-1+(1-q)^m$ with $q$ the average of the $q_i$. This bound increases with $q$, and $q\le 1/(1+mt)$ by $q_i\le r_i/(r_i+t)$ and concavity. When $X_i=Y_i/m$, all these inequalities are equalities and $\mathbb E\min(X_i,r_i)=r_i$. The resulting integral, with $y=mt/(1+mt)$, is
$$
 \frac1m\int_0^1\frac{m(1-y)-1+y^m}{(1-y)^2}\,dy
             =\frac1m\sum_{k=1}^{m-1}H_k=H_m-1 .
$$
The quotient in the integrand is the sum of the first $k$ powers starting with one, summed over $1\le k<m$. For fixed $m$, truncate at growing integer heights and round down on nested grids of mesh $1/(m2^j)$ while preserving the sure sale at $1/m$. These remain minimizing caps and the residual increases to the same integral by monotone convergence. Rescale if a unit grid is required. This proves the proposition. A better worst-case guarantee for separate selling therefore requires further information about truthfulness beyond optimizing the caps in (33).

## 9. A finer answer for a single bundle price

We can go further for **bundling**, giving a separate check on the constant in (2). Write $U_m$ for the largest possible $\mathrm{BREV}/\mathrm{SREV}$ under independence. Then
$$
 U_m=T_m-\frac{\tfrac12\log z+1-\tfrac12\log(2\pi)+o(1)}{z}.
\tag{34}
$$
We do not assert this precision for optimal arbitrary menus. By stochastic domination and [Hart and Nisan, Corollary 23](https://arxiv.org/abs/1204.1846v3), $\sum_i X_i$ is stochastically dominated by $S=m^{-1}\sum_i Y_i$ for the equal-revenue example. The first comparison replaces each $X_i$ by $r_iY_i$. The second equalizes the weights. Thus $U_m$ is exactly the revenue of this sum.

[Zaliapin, Kagan and Schoenberg](https://doi.org/10.1007/s00024-004-2666-3) study approximations of Pareto sums, including their lower quantiles. Here the price calculation needs relative errors for both the density and the lower tail at a level that moves with $m$. We give a direct saddlepoint calculation, using ordinary exponential tilting and Fourier inversion. The advance claimed in this section concerns the revenue expansion.

For $z/2\le s\le2z$ put $x_s=L-\log s-\gamma$. We claim, uniformly in this interval, with $f$ the density of $S$,
$$
 f(x_s)=(1+o(1))\sqrt{s/(2\pi)}\,e^{-s},\qquad
 \Pr(S<x_s)=(1+o(1))e^{-s}/\sqrt{2\pi s}.
\tag{35}
$$
We give details of the moving-scale estimate. Use the tilt $P_s$ of §6. Under this tilt let $g_s$ be the density of $\sqrt s(S-x_s)$. It converges uniformly on the whole line to the standard normal density.

To prove this, the one-item transform at complex parameter $w$ with $\Re w>0$ is $e^{-w/m}-(w/m)E_1(w/m)$, by integration by parts. Here $E_1(a)=\int_1^\infty e^{-ay}\,dy/y$. Its expansion $-\gamma-\log a+O(|a|)$ near zero follows from (30) and differentiation, since the derivative of $E_1(a)+\log a$ is bounded. For $|w-s|\le s/2$, taking the logarithm near one gives
$$
 K(w)=w(L+1-\gamma-\log w)+O(s^2 L^2/m).
$$
At fixed real $t$ the characteristic function is $\exp(K(s)-K(s-it\sqrt s)-it\sqrt s\,x_s)$, which tends to $e^{-t^2/2}$ by expansion.

Here is an integrable tail argument to justify the density conclusion. Write $v=|t|\sqrt s$ and let $\varphi(v)$ be the characteristic function of $Y_1/m$ under the tilt. For $0<v\le m/16$ take $D=\max(s,v)$. In the identity for $1-|\varphi(v)|^2$ using two independent copies of $Y_1$, restrict the first to $[1,2]$ and the second to $[m/(2D),m/D]$. Their tilted probabilities are bounded below by a positive constant and a constant times $D/m$ respectively. The phase separation lies between $v/(4D)$ and $v/D$. Consequently
$$
 |\varphi(v)|^m\le\exp(-c v^2/D).
$$
This is bounded by $e^{-ct^2}$ when $v\le s$ and $e^{-c|t|}$ otherwise. For $1/16\le v/m\le8$ the modulus is bounded away from one by uniform convergence of the tilted characteristic function of $Y_1$, evaluated at $v/m$, to the untilted function on that compact frequency interval, since the tilt tends to one in total variation and the law has a density. The length in $t$ is $O(m)$, so the integral of the power there vanishes. For $v/m\ge8$ the decreasing tilted density on $[1,\infty)$ has initial height at most two. Integration by parts bounds the modulus by $4m/v$ and the integral of its $m$th power again vanishes. Fourier inversion now gives the asserted uniform convergence, along every sequence in the stated range.

Returning to the original law gives the density $\sqrt s\,g_s(0)e^{s x_s-K(s)}$ at $x_s$. For the distribution function the corresponding factor multiplying $e^{s x_s-K(s)}$ is
$$
 \frac1{\sqrt s}\int_0^\infty e^{-u}g_s(-u/\sqrt s)\,du .
$$
Since $s x_s-K(s)=-s+o(1)$ this proves (35).

The optimum is interior to $[x_{2z},x_{z/2}]$. The price $x_z$ already yields $T_m-o(1)$ by (35), ruling out smaller prices up to $x_{2z}$. Between $x_{z/2}$ and $L+100$ the loss in expected revenue from failed sales is at least $x_{z/2}\Pr(S<x_{z/2})$, of order $\sqrt{L/z}$, more than the possible price gain. At price $L+t$, $t\ge100$, the probability some summand exceeds $t/2$ is at most $2/t$. The sum capped itemwise at $t/2$ has mean $L+1+\log(t/2)$ and variance at most $t$. Chebyshev bounds the remaining probability by $4/t$, so that their revenue is at most $6(L+t)/t$, excluding those prices too.

At an optimum $x_s$, differentiation gives $x_s f(x_s)=\Pr(S\ge x_s)$. The sum has a continuous density for $m\ge2$. By (35) and $x_s\sim L$, this requires
$$
 s=z+\tfrac12\log s-\tfrac12\log(2\pi)+o(1)
  =z+\tfrac12\log z-\tfrac12\log(2\pi)+o(1).
$$
The failed-sale cost is $(1+o(1))/s$ by the ratio in (35). Substitution into $x_s$ proves (34).

## 10. Reproduction and scope

Run `python3 check.py` for the exact finite calculations. The first test enumerates a five-item market with two candidate menus that include fractional allocations. It constructs the joint law of the true and alternative reports by following the marking decisions, checks (15) against the separately conditioned law and factors the entire posterior independently. It then checks the residual payment bound within each report and mark group, using harmonic sums in the integer tail bound. The cutoffs and budget here test the finite identities. This small market need not satisfy the asymptotic hypothesis. There are 6,504 positive-probability pairs and 3,184 groups. Negative residual allocation slopes occur, so a bound that required every residual slope to be nonnegative would have a problem even in this example.

The second test counts every total value in six bounded i.i.d. examples through 64 goods by integer convolution. The marginal values are $j/m$, $1\le j\le m$, with $\Pr(X_i\ge j/m)=1/j$. The best single price at $m=64$ is $224/64$, with bundle revenue about 2.9432 against separate revenue one. The optimized expression (33) is about 3.9080 on the same instance. These are exact finite computations before rounding. Their grid differs from the finer one used for the asymptotic lower bound.

Run `uv run challenge.py` for an independent numerical test of §9. It inverts the finite-$m$ transform along a vertical contour, computes the lower tail and density and searches locally for a stationary price. A nine-term series evaluates the log transform near one. In eight examples, $m=10^k$ with $k$ ranging from 6 to 300, the refined expansion (34) is closer to the computed revenue than $T_m$ is. The program compares two integration cutoffs and quadrature orders. These are numerical tests at a stationary price. They do not certify a global finite-market optimum or a uniform error bound.

The accompanying Lean code proves a finite version of (10) for any list of integer observations, signed integer allocations and nonnegative utilities in common grid units. It uses only the two adjacent incentive inequalities and a bound on the top allocation. It also proves the coordinatewise minimization step for (33) when the cap matches the item revenue, on arbitrary finite samples. The conditional coupling, asymptotic analysis, and all measure-theoretic statements are established in the written argument.

The triple logarithm changes slowly. The results do not give exact factors for moderate $m$, a nonasymptotic constant for (6), or a reason to replace prices by their leading expansion in a particular market. They concern a single additive buyer with independent item values. Correlation, different preferences and competition among buyers are outside these claims.
