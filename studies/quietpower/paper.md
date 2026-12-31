## Abstract

A coherent fermionic heat engine can deliver a particle current quieter than a Poisson process only when its hot reservoir is more than twice as hot as its cold one. How much power survives just beyond this threshold? Write $R=T_H/T_C=2+\delta$ and measure power per transmitting mode in units of $k_B^2(T_H-T_C)^2/h$. The supremum of the power with Fano factor below one is asymptotic to $2e^{-1/2}\delta\,2^{-1/\delta}$. At $R=2.1$ it is less than $0.03211\%$ of the unrestricted maximum. We also give the sharp Fano bound at fixed entropy production per particle, temperature ratio and bias. A constant continuation through the minimum of the single-energy curve resolves the range where that curve loses convexity. The infimum over all biases and powers falls continuously from one, reaching one half only in the infinite-ratio limit.

## The threshold and the engineering question

For a steady current of independently arriving particles the long-time count variance divided by the mean is one. Below this value the counts are called sub-Poissonian. The distinction concerns a count statistic. It does not by itself imply violation of a classical thermodynamic uncertainty relation.

Sobrino, Fazio and Acciai [1, Eqs. (3)–(4), pp. 2–3] derive a temperature-independent lower bound above $1/2$ and a stronger bound above one when $T_H\le 2T_C$. They describe a jump of the minimum from one to one half. Their supplement [1, Eqs. (S30)–(S32)] correctly identifies the loss of global convexity for $T_H>2T_C$, at which point their argument returns to the temperature-independent bound. The distinction between a bound uniform over that entire hotter regime and the infimum at a *fixed* temperature ratio matters. The former floor is sharp. At $T_H=3T_C$, for example, the latter is about $0.919$. We find both the fixed-ratio limit and the power cost of getting below one.

We work with the two-terminal, noninteracting elastic Landauer model used in [1]. Brandner and Saito [2, Eq. (2)] give a coherent-transport uncertainty bound valid beyond heat engines. Acciai and Sobrino [3, Table I] study heat-current noise. We study the particle current. Timpanaro, Guarnieri and Landi [4, Theorems 1–2] already establish optimality of collections of fully transmitting intervals under linear constraints and give the level-set prescription. We use its one-constraint form below and prove it directly. The additional results are the shape of the fixed-bias curve, its exact lower bound at fixed entropy per particle, and the new power asymptotics under a noise constraint.

## Model and normalization

Use $k_B=1$ in the equations, so temperatures have energy units. Put $\Delta=T_H-T_C>0$. Choose the sign of the particle current $I$ positive, with $b=(\mu_C-\mu_H)/\Delta>0$ for positive output power $P=(\mu_C-\mu_H)I$. If both signs are negative, reversing both energy affinities amounts to the particle-hole transformation of this model. Define
$$
 a=\frac{2T_C}{\Delta}=\frac{2}{R-1},\qquad
 x=\tfrac12\left(\frac{E-\mu_C}{T_C}-\frac{E-\mu_H}{T_H}\right).
$$
Thus $dE/dx=2T_HT_C/\Delta$ and the hot and cold occupations are
$$
 p=f(b+ax),\qquad q=f(b+(a+2)x),\qquad f(v)=\frac{1}{1+e^v}.
$$
Take one mode with arbitrary measurable transmission $0\le T(x)\le1$ on the full energy line. Define $j=p-q$, $c=p(1-p)+q(1-q)$ and $J=\int Tj\,dx>0$. In the conventions of [1, Eqs. (S2)–(S9)],
$$
 \begin{aligned}
 X&=\frac{\sigma}{2I}=\frac{\int xTj\,dx}{J},\\
 F&=\frac{S_I}{I}=\frac{\int [Tc+T(1-T)j^2]\,dx}{J},\\
 W&=\frac{hP}{\Delta^2}=\frac{a(a+2)}{2}\,bJ .
 \end{aligned} \tag{1}
$$
Here $\sigma$ is entropy production per time and $h$ is Planck's constant. The sign of $j$ equals the sign of $x$, so $X>0$. Positive power implies heat-engine operation by the two-reservoir energy and entropy balances. The full energy line permits arbitrary ideal filters, including high-energy tails. A bandwidth constraint would change the optimization.

## Sharp bound at fixed entropy per particle

For $x>0$ the cost per transmitted particle without partition noise is
$$
 y(x)=\frac{c}{j}=\coth x-f(b+ax)+f(b+(a+2)x).
 \tag{2}
$$
Indeed $q(1-p)=e^{-2x}p(1-q)$ and $c+j^2=p(1-q)+q(1-p)$. We write $y_{a,b}$ when we need to show its parameters.

**Theorem 1.** Fix $a,b>0$ and $X>0$. If $a\ge2$, the exact infimum of $F$ is $y(X)$. If $0<a<2$, the function $y$ has a unique minimum $x_*$, and the exact infimum is
$$
                 y(\min\{X,x_*\}).
 \tag{3}
$$
If the bias may vary with $a,X$ fixed, the same formulas hold with $b=0$ as a limit. The infima allow arbitrarily small positive power.

**Shape of the curve.** Put $g(v)=f(v)(1-f(v))=1/(4\cosh^2(v/2))$. The derivative is
$$
 y'(x)=-\operatorname{csch}^2x+a g(b+ax)-(a+2)g(b+(a+2)x).
$$
For $a<2$ divide by $g(b+ax)$. The quotient equals $a$ minus two positive strictly decreasing terms. The first term $\operatorname{csch}^2 x/g(b+ax)$ has logarithmic derivative $-2\coth x+a\tanh((b+ax)/2)<0$. In the second, the logarithmic derivative of $g(b+(a+2)x)/g(b+ax)$ is negative because $s\tanh((b+sx)/2)$ increases with $s>0$. Both terms vanish at infinity, and the first diverges at zero. Hence $y'$ changes sign once, from negative to positive. On its negative branch it increases strictly since it is a negative increasing quotient times a positive decreasing function. Thus $y$ is strictly convex there. On the subsequent increasing branch $y$ approaches one from below.

For $a\ge2$, convexity of $\sinh$ on the positive half-line gives
$$
 a\sinh x\,e^{-ax/2}\le2\sinh(ax/2)e^{-ax/2}<1 .
$$
It follows that $a^2 g(b+ax)\le a^2e^{-ax}<\operatorname{csch}^2x$. Thus $y'<0$. Since $-g(v)\le g'(v)\le0$ at $v\ge0$,
$$
 y''(x)\ge2\coth x\,\operatorname{csch}^2x-a^2g(b+ax)>0.
$$
Here $y$ decreases to one from above.

**Integration with reverse currents.** The proposed bound $H(X)$ is positive, convex and nonincreasing in both regimes. A supporting line $\ell$ at $X$ lies below $y(x)$ for $x>0$. For $x<0$, $\ell(x)>0$ and $j(x)<0$, so $c(x)\ge\ell(x)j(x)$ holds there as well. Integrate against $T$, retain the nonnegative partition term as an inequality, and divide by $J$. This gives $F\ge\ell(X)=H(X)$. Direct Jensen averaging with signed current weights would be invalid.

**Sharpness.** On the decreasing branch, shrink a fully transmitting interval around $X$, adjusting its center so its $j$-weighted mean is exactly $X$. This is possible by continuity, using intervals with $X$ as left and right endpoints as brackets. For $X>x_*$ choose a second energy $v>X$. Two small disjoint intervals about $x_*$ and $v$ with current fractions $(v-X)/(v-x_*)$ and $(X-x_*)/(v-x_*)$ in the limit give the required mean. More explicitly, fix the first width small and grow the second from zero until the integral of $(x-X)Tj$ is zero. Both widths then tend to zero together for fixed $v$. The limit is the chord value, which tends to $y(x_*)$ as $v\to\infty$ because $y(v)\to1$. All approximating devices deliver positive power. Finally $\partial_b y=g(b+ax)-g(b+(a+2)x)>0$ for $x>0$. Since $H(X)=\min_{0<x\le X}y(x)$, letting $b\downarrow0$ gives the bias-free statement. $\square$

## The fixed-ratio noise floor

Write $F_*(R)$ for the infimum over bias and filters, without fixing $X$. It equals one for $R\le2$ and $\min_{x>0}y_{a,0}(x)$ otherwise. For every finite $R>2$ it exceeds $1/2$ since $\coth x>1$ and $p\le1/2$. It decreases strictly with $R$ above two, by the same derivative argument applied to $a$. The limit is $1/2$ as $a\downarrow0$ by choosing $x\to\infty$ with $ax\to0$.

| $R$ | $F_*(R)$ | $1-F_*(R)$ |
|---:|---:|---:|
| 2.05 | 0.9999999829 | $1.71\,10^{-8}$ |
| 2.10 | 0.9999660329 | $3.40\,10^{-5}$ |
| 2.20 | 0.9981312429 | $0.001869$ |
| 2.50 | 0.9736130496 | $0.02639$ |
| 3 | 0.9186897640 | $0.08131$ |
| 4 | 0.8321587177 | $0.16784$ |
| 10 | 0.6513458755 | $0.34865$ |

More precisely, set $n=1/(R-2)$, a real parameter. As $n\to\infty$,
$$
                  1-F_*(R)\sim \frac{2^{-n}}{e\,n}.
 \tag{4}
$$
To see this, use $b=0$, $a=2n/(n+1)$, $\epsilon=2-a=2/(n+1)$. The derivative equation at $x_*$ implies $a e^{-ax_*}\ge4e^{-2x_*}$, so $x_*\ge\log(4/a)/\epsilon$. In particular both exponentials are exponentially small in $n$. Substitution in the same equation now gives
$$
 a e^{-ax_*}=4 e^{-2x_*}(1+O(e^{-cn}))
$$
for some $c>0$, since the term with exponent $(a+2)x_*$ is negligible even relative to $e^{-2x_*}$. Consequently $x_*=\log(4/a)/\epsilon+O(ne^{-cn})$. Expanding (2) gives
$$
 1-y(x_*)= e^{-2x_*}\big(4/a-2+O(e^{-cn})\big)
 \sim [2(1+1/n)]^{-(n+1)}\,2/n.
$$
This proves (4) and continuity at the threshold.

## What power can a sub-Poissonian engine deliver?

Define $W_{<}(R)$ to be the supremum of $W$ over all biases and filters with $F<1$, with value zero if there are none.

**Theorem 2.** For $R=2+1/n$ with $n\ge1$, put
$$
 t=\frac1e\left(\frac{2n+1}{4n}\right)^n,\qquad
 U=\frac{2n+1}{(n+1)^2}t .
$$
Then
$$
 U (1+t)^{-2n}\left(\frac{1}{1+t}-\frac{t}{4}\right)
 \ \le\ W_{<}(R)\ \le\ U.
 \tag{5}
$$
In particular, as $\delta=R-2\downarrow0$,
$$
 W_{<}(R)\sim 2e^{-1/2}\delta\,2^{-1/\delta},
 \qquad\frac{W_{<}(R)}{1-F_*(R)}\longrightarrow 2\sqrt e .
$$
The numerator and denominator in this ratio optimize different performance criteria, generally with different filters.

**Exact optimization at prescribed bias.** For $a<2$ write $x_0$ for the unique crossing $y(x_0)=1$. At fixed forward current $J$, the minimum noise is given by fully opening the cheapest energies, those with $x>0$ and $y(x)<\lambda$ for a suitable $\lambda$. Indeed this filter minimizes $\int T(c-\lambda j)\,dx$ pointwise, also at negative currents, and has zero partition noise. At equal $J$ this minimizes $F$. Its current runs continuously from zero to the full forward current as the threshold increases, since level sets have measure zero. The full forward current itself requires all forward energies and no reverse ones. This is the one-constraint filtering result of [4] in the present notation.

To maximize current with $F<1$, all energies above $x_0$ can be used, together with as much of the more expensive branch as the budget permits. The optimal limiting filter is a tail $[l,\infty)$. Its integrated current and noise are, writing $p_l=e^{-b-al}$ and $q_l=e^{-b-(a+2)l}$ for the **occupation odds**,
$$
 J(l)=\frac{\log(1+p_l)}{a}-\frac{\log(1+q_l)}{a+2},
 \qquad
 S(l)=\frac{p_l}{a(1+p_l)}+\frac{q_l}{(a+2)(1+q_l)} .
 \tag{6}
$$
If $S(0)\le J(0)$ take $l=0$. Otherwise take the unique $l\in(0,x_0)$ such that $S(l)=J(l)$. Indeed $S-J$ is strictly decreasing on $[0,x_0]$ and negative at $x_0$. Moving $l$ slightly up makes the strict inequality hold. Any larger current requires a more expensive level set and fails the test. These formulas reduce the exact supremum for every $R>2$ to optimization over $b>0$ alone.

**Uniform control of the tail.** For (5), $a\ge1$ so $S(0)>J(0)$. Equivalently $(a+1)f(b)>\log(1+e^{-b})$, which follows from $2f(b)\ge e^{-b}$. Use $p=p_l,q=q_l$ for the odds only in this argument. At the limiting cutoff,
$$
 (a+2)A(p)=aB(q),\qquad
 A(p)=\log(1+p)-\frac p{1+p},\quad
 B(q)=\log(1+q)+\frac q{1+q}.
$$
The following estimates follow by differentiating from zero, or integrating $A'(p)=p/(1+p)^2$,
$$
 \frac{p^2}{2(1+p)^2}\le A(p)\le\frac{p^2}{2(1+p)},
 \qquad
 \frac{2q}{1+q}\le B(q)\le2q .
$$
Since $q\le p$, with $C=4a/(a+2)=4n/(2n+1)$ this yields
$$
 C\le p^2/q=\exp(-b+(2-a)l)\le C(1+p)^2 .
$$
Solving on both sides and using $a/(2-a)=n$ gives
$$
 M_b(1+M_b)^{-2n}\le p\le M_b,\qquad
 M_b=C^{-n}e^{-(n+1)b}.
 \tag{7}
$$
In particular $J(l)\le M_b/a$. Maximizing the resulting upper bound on (1) uses $\max_{b>0} b e^{-(n+1)b}=1/[e(n+1)]$ and gives $U$. For the lower bound take $b=1/(n+1)$ so $M_b=t$. Equation (6) and $q\le p^2/C$ imply
$$
 J(l)\ge\frac pa\left(\frac1{1+p}-\frac p4\right).
$$
Apply (7), using positivity of the bracket, to obtain (5). Finally $nt\to0$ and $(1+1/(2n))^n\to e^{1/2}$. These limits give the stated asymptotic and (4) gives the ratio. $\square$

### Numerical meaning

The unrestricted maximum is $\max_{b>0} b\log(1+e^{-b})$ by opening the entire forward branch, as in [1, Eqs. (S34)–(S38)]. The stationary equation is $bf(b)=\log(1+e^{-b})$, with a unique solution since $\log(1+e^{-b})/f(b)$ decreases from $2\log2$ to one. The maximum lies between $0.3163466$ and $0.3163468$. Thus (5) brackets the available fraction of that power for $F<1$.

| $R$ | Lower bound on fraction | Upper bound on fraction |
|---:|---:|---:|
| 2.20 | $0.01454$ | $0.01789$ |
| 2.10 | $0.0003170$ | $0.0003211$ |
| 2.05 | $1.6894\,10^{-7}$ | $1.6896\,10^{-7}$ |

For example, a numerical integration at $R=2.1$, $b=1/11$, transmitting above $x\approx4.04922$ gives $W\approx0.00010055$ and $F\approx0.999999947$. The available power is small even for this very slight improvement over Poisson noise. These are ideal-filter limits. They assume access to arbitrary transmissions and make no claim about a particular material, circuit or measurement precision.

## Replication and proof scope

Run the Python replay. For rational $n=h_1/h_2$ it substitutes $z=e^{-2x/(h_1+h_2)}$ in the derivative, turning all slope tests into rational comparisons. It encloses the floor by bisection, bounds the unrestricted maximum with series remainders and evaluates the power brackets with fractions. Separate checks sum direct Landauer currents on a finite grid, including partly transmitting and reverse-current levels, compare a two-filter mixture against a single filter, and integrate the example tail numerically. Those latter calculations serve as diagnostics. The Lean file checks the occupation identity, a finite signed tangent sum, the fixed-current dual comparison and the scalar algebra leading to the cutoff bracket. The shape proof, sharpness limits and asymptotics are on paper.

## References

1. N. Sobrino, R. Fazio and M. Acciai, [Thermodynamic bound on the Fano factor of a coherent thermoelectric heat engine](https://arxiv.org/pdf/2607.11704v2), especially pp. 2–3, End Matter p. 9, Supplement §S1 and Eqs. (S30)–(S40).
2. K. Brandner and K. Saito, [Thermodynamic uncertainty relations for coherent transport](https://arxiv.org/pdf/2502.07917v2), Eq. (2).
3. M. Acciai and N. Sobrino, [Thermodynamic uncertainty relations for heat currents in coherent conductors](https://arxiv.org/pdf/2612.07836v1), §III and Table I.
4. A. M. Timpanaro, G. Guarnieri and G. T. Landi, [Quantum thermoelectric transmission functions with minimal current fluctuations](https://arxiv.org/pdf/2106.10205), Theorems 1–2, Eq. (10) and §VI.
