## Abstract

A sensor with no acknowledgments can choose between two waiting times. With packet losses correlated over physical time, the best ordering and the best sending rate need to be optimized together. We give an exact solution for periodic schedules over a two-state erasure channel. A change of variable turns the order dependence of mean age into a positive sum of products over windows. This gives balanced minimizers, an exceptional case where order completely ceases to matter, and a closed formula for the entire interval of per-attempt prices selecting each rational mix. Without any restriction on waiting times, a separate quadratic identity certifies bands where a constant integer period is globally optimal for nonnegative channel correlation. A counterexample limits the conclusions to the mean rather than arbitrary freshness targets.

## 1. Model and result

A packet sent at the end of a slot carries the current reading. It resets the receiver's age to zero on success. Otherwise age increases by one, including on idle slots. Transmission times are chosen in advance. The channel evolves once per physical slot, even if the sensor is asleep. It is a stationary two-state Markov chain, with erasures precisely in state B. Let $0<p<1$ be the stationary probability of B and $\lambda$ the second eigenvalue. The transitions into B from B and G are $p+(1-p)\lambda$ and $p(1-\lambda)$, respectively. We assume both lie strictly between zero and one. Hence

$$
h_g=\Pr(B_{t+g}\mid B_t)=p+(1-p)\lambda^g .
$$

A schedule consists of positive integer gaps $g_i$ repeated periodically, with $m$ attempts in $N=\sum_i g_i$ slots. Write $\rho=m/N$ and $J$ for expected age averaged over the stationary phases of the period. We minimize $J+\kappa\rho$, where $\kappa$ prices one attempt in units of accumulated age. We allow a signed price when describing the entire tradeoff. For an energy cost one takes $\kappa\geq0$.

**Two-gap theorem.** Suppose $g_i$ must be either $a$ or $b$, with $a<b$. Set $d=b-a$, $A=h_a$, $B=h_b$, and $\Delta=b(1-A)-a(1-B)$. Assume $A\ne B$, as for the correlated channels above with $\lambda\ne0$. Let $u$ be the fraction of long gaps.

1. At any fixed rational $u$, an optimal order of the gaps is
   $$
   g_i=a+d\left(\lfloor(i+1)u\rfloor-\lfloor iu\rfloor\right).
   $$
   If $\Delta\ne0$, the minimizing schedules are exactly those in which every two blocks of equal length differ by at most one in their count of long gaps. If $\Delta=0$, all orders with the given mix tie.
2. For $0<u=s/r<1$ in lowest terms, the interval of prices selecting this mix among **all periodic two-gap schedules of any length** has width
   $$
   \frac{p\Delta^2\, [a(r-s)+bs]}{d A B}
          \frac{Q}{(1-Q)^2},\qquad Q=A^{r-s} B^s.
   $$
   When $\Delta\ne0$ the interval has positive length. Its location depends on the channel. It need not be entirely at positive prices.
3. The interiors of these intervals fill the range of slopes corresponding to interior mixes up to a set of measure zero. Thus a small price change often leaves the entire optimum schedule intact, even when arbitrarily long periods are allowed.

For example, take $p=1/2$, $\lambda=-4/5$ and the gaps 1 and 2. The channel switches state with probability $9/10$ per slot. Alternating short and long waits gives mean age $196/153$ slots. Grouping ten short waits and ten long waits gives 2.78464 slots at exactly the same energy use. The mean falls by 54.0% when the waits alternate. Even when the attempt rate is free, the alternating schedule is optimal in this class throughout $779/289\leq\kappa\leq2129/289$.

## 2. Why the ordering problem simplifies

Define $L_i$ as the conditional expected age immediately after attempt $i$, given that it fails. Looking backward from the next failure, the probability of failure at attempt $i$ is $h_{g_i}$ by stationarity. Given the state at $i$, the past is independent of the future. Hence

$$
L_{i+1}=g_i+h_{g_i}L_i,\qquad
N(J+1/2)=\sum_i(g_i^2/2+p g_i L_i).
$$

The area formula follows by summing ages over the $g_i$ slots starting with attempt $i$ and ending just before the next attempt. The product of the return probabilities over a cycle is less than one. Thus the periodic fixed point is unique and startup effects vanish.

On a two-element gap alphabet there are constants $C,D$ such that

$$
g_i=C+D(1-h_{g_i}),\quad
D=d/(A-B),\qquad C=-\Delta/(A-B).
$$

Write $Z_{i+1}=1+h_{g_i}Z_i$ with periodic initial value. Substitution gives $L_i=D+C Z_i$. The crucial cancellation is

$$
g_i L_i=D(g_i+C)+C^2 Z_i+D(L_i-L_{i+1}).
$$

The last difference sums to zero. All arrangement dependence is therefore carried by $p C^2\sum_i Z_i$. Expanding the fixed point,

$$
Z_i=\sum_{j\geq0}\ \prod_{\ell=1}^j h_{g_{i-\ell}} .
$$

At length $j$, writing $k$ for the count of long gaps, the summand is $A^{j-k}B^k$. This is a strictly convex function of $k$ for $A\ne B$. Over the cyclic positions the mean count is $ju$. If two counts differ by at least two, moving them one unit closer strictly decreases their combined contribution. Thus the smallest possible sum over unrestricted integer counts is obtained at $\lfloor ju\rfloor$ and $\lceil ju\rceil$. The floor formula in the theorem realizes those counts simultaneously for every $j$ by telescoping. This proves the first assertion, including the equality test. The exceptional case really occurs. At $p=1/2$, $\lambda=-1/2$, $a=2$ and $b=3$, we get $A=5/8$, $B=7/16$, and $3(1-A)=2(1-B)$.

## 3. Selecting the rate

Let $\mu=a+du=1/\rho$, $v=B/A$ and $\{x\}=x-\lfloor x\rfloor$. Interpolation between the two permissible counts gives the minimum age as

$$
J_*(\rho)=\rho f(u)-1/2,\qquad
f(u)=\frac{(1-u)a^2+ub^2}{2}
      +p\big[D(\mu+C)+C^2 H(u)\big],
$$

$$
H(u)=\sum_{j\geq0} A^j v^{\lfloor ju\rfloor}
                 [1+\{ju\}(v-1)] .
$$

This formula extends continuously to real $u\in[0,1]$. Rational arguments correspond to actual finite schedules. At other arguments the extension describes an infimum approached by periodic designs.

Each summand is piecewise linear and convex in $u$. It is bounded by $\max(A,B)^j$ and its one-sided derivatives are bounded by $2j\max(A,B)^j$. Hence the sums of values and slopes converge uniformly. The function $J_*$ is convex as a perspective of $f$ applied to the affine pair $((1-a\rho)/d,\rho)$. In elementary terms, a mixture in $\rho$ averages the corresponding $u$ values with weights proportional to the component rates. When $C\ne0$, slope jumps at a dense set imply strict convexity. At a target $u$ the price endpoints are

$$
\kappa_{\rm lo}=\frac{\mu}{d} f'_-(u)-f(u),
\qquad
\kappa_{\rm hi}=\frac{\mu}{d} f'_+(u)-f(u).
$$

These follow by taking the two one-sided derivatives of $J_*$ and reversing signs. Outside this interval one can improve by moving to a sufficiently close rational rate. At $s/r$ only $j=nr$, $n\geq1$, contributes to the jump. Its contribution to $H'_+-H'_-$ is $nr Q^n(v+1/v-2)$. Summing the differentiated geometric series yields the claimed width. To evaluate an endpoint exactly, group the terms for $j$ by residue modulo $r$. Each value series has successive ratio $Q$, while its slope series also has a factor linear in $j$.

For completeness, each interpolation term under the perspective is again piecewise linear, since $\rho u=(1-a\rho)/d$. Its entire slope variation comes from finitely many interior jumps. Uniform convergence of the one-sided derivatives and nonnegativity of every jump permit summing variations term by term. The total variation thus equals the sum of jump sizes at rational mixes. These jumps are exactly the widths of nonoverlapping price intervals, proving the third assertion. No statement here requires that an irrational rate be attained by a periodic schedule.

## 4. A certificate when every gap is allowed

Suppose $0\leq\lambda<1$. Now permit every positive integer gap. For an integer $a\geq2$ set

$$
t_g=1-h_g,\quad c=\frac{a}{t_a},\quad
\epsilon=\frac{1-p}{2(1+p)},\quad F_a=a^2/2+p c a .
$$

Define

$$
d_-=a+2pc-pc^2(t_a-t_{a-1})-\epsilon,
\qquad
d_+=a+2pc-pc^2(t_{a+1}-t_a)+\epsilon .
$$

**Unrestricted certificate.** If $a d_- - F_a\leq\kappa\leq a d_+ - F_a$, then the constant gap $a$ is globally optimal among periodic schedules. The interval is sufficient and need not be maximal. For $a=2$ and $p=\lambda=1/2$ it contains the entire range $[31/9,53/9]$.

To prove this write $x_i=L_i-c$ and $u_i=g_i-c t_{g_i}$, so $x_{i+1}=u_i+h_{g_i}x_i$. The same telescoping mechanism gives

$$
\sum_i g_iL_i = \sum_i(2cg_i-c^2 t_{g_i}+u_i x_i).
$$

For $x'=u+h x$ we have the exact identity

$$
u x + \frac{u^2}{1+h} + \frac{x^2-(x')^2}{2}
=\frac{1-h}{2(1+h)}(x+x')^2 .
$$

The right side is nonnegative. The sequence $t_g=(1-p)(1-\lambda^g)$ is increasing in the weak sense and concave on positive integers, with $t_g/g$ nonincreasing. Thus $u_i$ has the sign of $g_i-a$ or vanishes and $|u_i|\leq |g_i-a|$. Also $h_{g_i}\geq p$. On summing the square identity, the terms in $x^2$ cancel. The $g_i^2/2$ contribution retains at least $\epsilon(g_i-a)^2$ of quadratic growth after absorbing the negative $-p u_i^2/(1+h_{g_i})$. Concavity controls the remaining $-pc^2 t_{g_i}$ term by its adjacent secants at $a$. As $(g_i-a)^2\geq |g_i-a|$ on integers, this proves

$$
N(J+1/2)\geq m F_a+
\sum_i\max\{d_-(g_i-a),d_+(g_i-a)\}.
$$

Take the supporting slope $(F_a+\kappa)/a$ between $d_-$ and $d_+$. Adding $m\kappa$ and dividing by $N$ yields the objective of the constant period as a lower bound. That period attains it. This proof does not extend the full two-gap result to arbitrary gaps.

## 5. Checks and limits

The accompanying code evaluates the channel one physical slot at a time and solves the fixed point of the two state-weighted age moments. This differs from jumping between scheduled attempts. Exact rational checks cover 4,016 binary words over four channel and gap settings, 124 price intervals, and 49,128 price comparisons for unrestricted patterns through eleven slots. The Lean file verifies the finite-list telescoping identity, the residual square and bound, and representative rational identities. The series and optimization arguments are given above.

Optimizing the mean need not optimize a deadline. With $p=\lambda=1/2$, gaps $(1,2)$ give mean $139/51$, below $2179/799$ for $(1,1,2,2)$. Yet the probability of age at least four slots is $9/32$ for the balanced pattern and just $53/192$ for the grouped one. The model assumes known transition probabilities, no feedback, one state in which every transmission fails and a fresh reading at the instant of each attempt. Hardware, imperfect state-dependent success, and queueing can change the answer.

## 6. Related work

Liyanaarachchi, Ulukus and Akar [derive cyclic schedules with per-source drop probabilities](https://arxiv.org/abs/2406.15541), especially Sections 3–5. The present return probability depends on elapsed physical time between attempts. Guan and Xu [analyze channel memory with several arrival and service rules](https://arxiv.org/abs/2206.12797). Yao, Bedewy and Shroff [study energy-constrained scheduling with feedback or delayed sensing](https://arxiv.org/abs/2012.02958). Our open-loop optimization has no channel observations.

Balanced words and price plateaus have a long history. See Altman, Gaujal and Hordijk on [balanced routing](https://doi.org/10.1145/347476.347482) and Shi and Xue's [Theorem 1.2 and historical references on the Hubbard–Wigner model](https://arxiv.org/abs/2611.02429). The contribution proposed here is the age-specific transformation of a correlated channel, the formula including its degeneracy and the separate unrestricted certificate. The proof uses elementary renewal and convexity arguments. It is independent of the recent number-theory release.
