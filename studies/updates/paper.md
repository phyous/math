## Abstract

A sensor with no acknowledgments can choose between two waiting times. With packet losses correlated over physical time, the best ordering and the best sending rate need to be optimized together. We reduce this Markov channel to the affine recursion in the earlier manuscript [Status updates without acknowledgements](https://doi.org/10.5281/zenodo.25136092), Theorem 1. Its ordering and slope formulas imply the two-gap result here. A change of variable turns the order dependence of mean age into a positive sum of products over windows. This gives balanced minimizers, an exceptional case where order completely ceases to matter, and a closed formula for the entire interval of per-attempt prices selecting each rational mix. Without any restriction on waiting times, a separate quadratic identity certifies bands where a constant integer period is globally optimal for nonnegative channel correlation. A counterexample limits the conclusions to the mean rather than arbitrary freshness targets.

## 1. Model and result

A packet sent at the end of a slot carries the current reading. It resets the receiver's age to zero on success. Otherwise age increases by one, including on idle slots. Transmission times are chosen in advance. The channel evolves once per physical slot, even if the sensor is asleep. It is a stationary two-state Markov chain, with erasures precisely in state B. Let $0<p<1$ be the stationary probability of B and $\lambda$ the second eigenvalue. The transitions into B from B and G are $p+(1-p)\lambda$ and $p(1-\lambda)$, respectively. We assume both lie strictly between zero and one. Hence

$$
h_g=\Pr(B_{t+g}\mid B_t)=p+(1-p)\lambda^g .
$$

A schedule consists of positive integer gaps $g_i$ repeated periodically, with $m$ attempts in $N=\sum_i g_i$ slots. Write $\rho=m/N$ and $J$ for expected age averaged over the stationary phases of the period. We minimize $J+\kappa\rho$, where $\kappa$ prices one attempt in units of accumulated age. We allow a signed price when describing the entire tradeoff. For an energy cost one takes $\kappa\geq0$.

**Two-gap theorem, applying the earlier affine result.** Suppose $g_i$ must be either $a$ or $b$, with $a<b$. Set $d=b-a$, $A=h_a$, $B=h_b$, and $\Delta=b(1-A)-a(1-B)$. Assume $A\ne B$, as for the correlated channels above with $\lambda\ne0$. Let $u$ be the fraction of long gaps.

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

This example has strongly **negative** correlation. At the same $p=1/2$ and with the same two orders, the percentage reductions at $\lambda=0.25,0.5,0.75,0.9$ are approximately 3.248%, 0.893%, 0.081% and 0.002% respectively. These are specific persistent channels. The numbers are not an upper bound for arbitrary channels or schedules.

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

Balanced words and price plateaus have a long history. See Altman, Gaujal and Hordijk on [balanced routing](https://doi.org/10.1145/347476.347482) and Shi and Xue's [Theorem 1.2 and historical references on the Hubbard–Wigner model](https://arxiv.org/abs/2611.02429). We credit the balanced order, price interval and common fixed-point case to the 12 December 2026 manuscript. The application to a correlated physical channel and the sufficient certificate over the unrestricted menu are the narrower results. The proof uses elementary renewal and convexity arguments. It is independent of the recent number-theory release.

## Checking the earlier formula directly

The [earlier proof](https://github.com/ipitchford/status-updates-without-acknowledgements/blob/e327d8d5cee129eb47cf4e7b9f9ef5a7edb8bf83/manuscript.tex#L292-L330) treats independent packet errors with variable durations. Its [left and right derivatives](https://github.com/ipitchford/status-updates-without-acknowledgements/blob/e327d8d5cee129eb47cf4e7b9f9ef5a7edb8bf83/manuscript.tex#L475-L495) give the same price endpoints after changing the rate variable.

Use $a<b$ for the allowed waits and $A,B$ for the probabilities of another loss conditioned on a loss one such wait earlier. Here we obtain $L'=g+h_g L$ at a wait $g$, with integrated cost $g^2/2+p gL+\kappa$ up to a schedule-independent rate shift of $-1/2$. Here $p$ is the loss probability in stationarity. Divide cost by $p$ to use the earlier affine problem with intercept $a_i=n_i=g$, multiplier $b_i=h_g$, and constant term $d_i=(g^2/2+\kappa)/p$. For prescribed fractions that constant term is independent of order. The earlier proof also computes the cost of each optimal mix. Multiplying back by $p$, put

$$
z=a/(1-A),\quad G=b-(1-B)z,\quad
J_0=a/2+pz+\kappa/a,\quad
R=b^2/2+\kappa+2pbz-p(1-B)z^2-bJ_0.
$$

Use $r$ **short waits per long wait**, so the long fraction is $1/(1+r)$. Write $\psi_A(x)$ for linear interpolation between integer values $A^i$. The earlier formula, after the substitutions, gives the optimal rate at that mix,
$$
J_0-\tfrac12+\frac{R+pG^2 S(r)}{b+ar},\qquad
S(r)=\sum_{k=1}^\infty B^{k-1}\psi_A(kr).
$$
Use both slopes in its supporting-line condition. The numerators
$$
D_\pm=(b+ar)pG^2 S'_\pm(r)-a[R+pG^2 S(r)]
$$
must satisfy $D_-\le 0\le D_+$. Each is affine in $\kappa$ with slope $b-a$, giving the two prices directly.

At $r=l/m$ in lowest terms, only multiples of $m$ contribute to the jump. With $Q=A^l B^m$, the slope gap is $m(1-A)^2Q/[AB(1-Q)^2]$. Thus the difference of the price endpoints is
$$
\frac{p[b(1-A)-a(1-B)]^2 (al+bm)}{(b-a) A B}\frac{Q}{(1-Q)^2}.
$$
This is exactly the width above. When $G=0$ the two maps have the same fixed point and all orders tie. The executable comparison in `updates_priority.py` reproduces the optimum mean and both endpoints for **2,130** parameter combinations in rational arithmetic. Those include 852 with negative correlation and 71 flat cases.

## Independent packet losses with variable duration

[Wegener and Jorswieck (2026)](https://arxiv.org/abs/2608.02231), §§II–IV, study a different sensor. It takes a reading **before** spending $g$ time sending it. It succeeds with probability $1-\epsilon_g$ independently of past blocks. Their Theorems 1–2 evaluate periodic schedules. Theorems 3–6 give sufficient conditions for constant choices and §VII has comparisons. The question includes two discrete blocklengths. The scalar dynamics are much closer to ours than the different channels might suggest.

For comparison we apply the existing method to their numerical examples on p. 2, with deterministic choices, no acknowledgments and two durations for which the recursions contract separately. These examples are a replication.

### Reduction

For either of their metrics let $y$ be the state just before choosing a length $g$. Write the next state and expected integrated cost as
$$
y'=d_g+h_g y,\qquad G_g+s d_g y.
$$
For mean age, $y$ is the expected age, $d_g=g$, $h_g=\epsilon_g$, $s=1$ and $G_g=g^2/2$. This is precisely the recurrence for $L$ in the Markov calculation. Our model has a different multiplier on $gL$ and a half-slot shift. For exponential age ($\theta>0$), set $y=(\mathbb E e^{\theta\,\mathrm{age}}-1)/\theta$. Conditioning on block success and integrating give
$$
d_g=G_g=(e^{\theta g}-1)/\theta,\qquad h_g=\epsilon_g e^{\theta g},\qquad s=\theta .
$$
Assume $0<A=h_a<1$ and $0<B=h_b<1$ for durations $a<b$. At the all-short policy the state is $c=d_a/(1-A)$ and cost per unit time is $J_0=(G_a+s c d_a)/a$. Set
$$
e=d_b-(1-B)c,\qquad E=G_b-bJ_0+s c(d_b+e).
$$
With $x=y-c$ the recursion becomes $x'=h_g x+e\,1_{\{g=b\}}$. For a periodic word started at its own fixed point, summing $x'-x$ gives
$$
\sum_g (1-h_g)x = e\,\#b
$$
where the sum is over blocks with their states. Substituting $d_g=c(1-h_g)+e\,1_{\{g=b\}}$ shows that the excess cost over $J_0$ times elapsed time is
$$
E\,\#b + s e\sum_{g=b}x .
$$
The last contribution has a definite sign even if $e$ is negative. Thus the all-short policy is optimal **if and only if** $E\ge0$. If $E<0$, use one long block surrounded by increasingly many short blocks so the interaction per long block tends to zero. Interchanging the labels tests the other endpoint. In the mean case $E=b(b-a)/2+c[b-c(1-B)]$. This direct proof also handles equality.

### Best ordering and best mix

Let $f$ be the fraction of long blocks. From each long block, look back $n$ long blocks. If their distance in block indices is $l$, the contribution to $x$ is $e B^{n-1}A^{l-n}$. These distances average $n/f$ at fixed $n$. The smallest average of $A^{l-n}$ occurs at the two neighboring integers by discrete convexity. Placing long blocks at $\lfloor j/f\rfloor$ for all integers $j$ attains every one of these bounds simultaneously. The best achievable cost is therefore
$$
J(f)=J_0+\frac{f(E+s e^2 H(f))}{a+(b-a)f},\qquad
H(f)=\sum_{n\ge1}B^{n-1}\Phi_n(n/f)
$$
where $\Phi_n$ interpolates the values $A^{l-n}$ linearly between integers $l\ge n$. The numerator of the correction is convex in $f$ since each $f\Phi_n(n/f)$ is a perspective of a convex function. The denominator is positive affine. For optimality it suffices that the left and right derivatives straddle zero, by subtracting the candidate value times the denominator. The result applies to **every** deterministic schedule in their setting. Close each finite prefix into a periodic word. All states are bounded by the larger of the initial state and the two fixed points. The cost change from switching the starting state is bounded by a geometric series independent of prefix length, since $\max(A,B)<1$. The same bound on states controls the last partial block. Divide by elapsed time and take limits.

At $f=1/k$ with $k>1$, write $R=A^{k-1}B$. Then $H=A^{k-1}/(1-R)$. Put $Y=(A-1)k A^{k-1}/(1-R)^2$ from summing the slopes at the integer distances $nk$. The one-sided derivatives of $J$ times $[a+(b-a)f]^2$ are
$$
a(E+s e^2 H)-[a+(b-a)f]s e^2 Z,\qquad
Z=Y\text{ on the left},\quad Z=Y/A\text{ on the right}.
$$
In a compact neighborhood of this point the differentiated terms are bounded by a constant times $n B^{n-1}$, which justifies the interchange.

### Two concrete tests

| Metric and durations | Error probabilities | Best constant | Best cycle | Cost | Scaled derivatives |
|---|---|---:|---|---:|---:|
| Mean, 59 and 280 | 0.85 and 0.01 | 422.828 | six short, one long | 410.90949 | −13499, +62829 |
| Exponential with $\theta=0.02$, 50 and 121 | 0.35 and 0.02 | 60.201 | seven short, one long | 47.77569 | −10141, +7016 |

The companion program `updates_blocks.py` certifies the signs using fractions and 180-bit real balls. A separate direct calculation of the fixed point for all 4,094 words of lengths 1 to 11 in each example finds no improvement. The derivative signs give the global certificates. Wegener and Jorswieck report example costs around 413 and 48. They do not claim these examples are global minima. These are mathematical comparisons, with no measurements on radio hardware.
