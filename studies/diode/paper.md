## Abstract

A thermal rectifier passes more heat in one direction than in the other. We ask how much rectification an ideal layered Fourier conductor can achieve with $N$ distinct temperature-dependent conductivity laws, allowing arbitrary lengths, ordering and reuse. If the laws are strictly positive polynomials of degree at most $p$, the largest possible flux ratio grows as $N^{2\lfloor p/2\rfloor}$ up to constants depending only on $p$. For quadratics the supremum lies between $N^2$ and $12N^2$. The bound of three for affine conductivities follows from earlier work by Lv and the EDGE manuscript [5,6]. Growth with $N$ requires unbounded material contrast. A four-material quadratic construction has a certified flux ratio between 21.402 and 21.403. Its conductivity minima are deliberately tuned to temperature intervals. No claim of available materials or measured performance is made.

## What is being optimized?

Consider steady, one-dimensional conduction in a unit-length rod of uniform section with ideal interfaces, no internal sources and endpoint temperatures normalized to $0,1$. A finite partition assigns each layer one of $N$ positive conductivity functions $k_j(T)$. Repetitions are allowed. In forward operation the left end is hot. In reverse it is cold. Write $F,R>0$ for the heat flux magnitudes and $q=F/R$. Ratios here are direct quotients, since other definitions of rectification also appear.

Shih et al. [1] obtain the limit three for two linear segments and an upper bound from the available conductivity range in the nonlinear case. Sadat and Le Dez [2] analyze a two-layer family including one constant material. Du et al. [3] simulate multi-segment structures with conductivity and geometric asymmetry. Yang et al. [4] discuss linear, quadratic and higher-order heterojunction laws. Our resource is the number of **distinct laws** under a polynomial degree restriction. We do not cap the available conductivity contrast independently of $N$.

In any layer of length $\ell$ carrying flux $J$, Fourier's law integrates to
$$
J\ell=\int_{T_{\rm low}}^{T_{\rm high}} k_j(t)\,dt.
$$
Positivity gives strictly monotone temperature profiles. For example, shooting from the hot side using this equation produces a unique flux by continuity and strict monotonicity, extending each law positively outside the temperature interval for trial shots if needed.

Let $U_j,V_j$ be the temperature ranges encountered in material $j$ in the forward and reverse directions. Each is a union of intervals. The two families separately partition $[0,1]$ up to endpoints. Put $p_j=k_j/\max_{[0,1]}k_j$. Summing the layer identities after division by the applicable maximum gives
$$
q=\frac{\sum_j\int_{U_j}p_j}{\sum_j\int_{V_j}p_j}.
$$
The common sum of scaled physical lengths cancels. In particular the numerator is at most one. This accounting step allows any number of repetitions of a material.

## A quadratic ceiling

**Lemma.** For every quadratic or lower-degree positive polynomial $p$ on $[0,1]$ normalized to maximum one, and every measurable set $E$ of length $b$,
$$
\int_E p \ge b^3/12.
$$

If $p$ is convex with vertex $c$ in the interval, write $p=a(t-c)^2+d$, where $d\ge0$ and $a\ge1-d$ because $|t-c|\le1$. The integral of $(t-c)^2$ on a set of measure $b$ is at least its integral on a centered interval of that length on the real line, namely $b^3/12$. This proves the claim. For a convex quadratic increasing from one endpoint, its constant, linear and quadratic coefficients in the distance from that endpoint are nonnegative and sum to one. It dominates the square of that distance, whose minimum integral is $b^3/3$. Reflect if required. For a concave or affine function the chords from a maximizer to the endpoints give a tent lower bound. The set where the tent is below $s$ has length $s$ for $0<s<1$, so integrating superlevel lengths gives at least $\int_0^b(b-s)\,ds=b^2/2$. This includes a maximizer at an endpoint.

Apply the lemma with $b_j=|V_j|$. Since $\sum b_j=1$, convexity gives $\sum b_j^3\ge 1/N^2$. The previous identity proves
$$
q\le12N^2.
$$

## A rod with matching growth

Choose any even integer $m\ge2$. Use $N$ equal lengths, numbered left to right, with
$$
c_j=(j-1/2)/N,\qquad
k_j(t)=(t-c_j)^m+\varepsilon,\qquad \varepsilon>0.
$$
In reverse, each layer covers the temperature interval $[(j-1)/N,j/N]$. The layer integrals are identical, verifying this profile exactly and yielding
$$
R=A_m N^{-m}+\varepsilon,\qquad
A_m=\frac{1}{(m+1)2^m}.
$$
In the forward temperature coordinate $t$ the assigned center $c(t)$ is nonincreasing. Summing the forward integrals gives
$$
F=\varepsilon+\int_0^1(t-c(t))^m\,dt\ \ge\ \varepsilon+A_m.
$$
To prove the inequality, use the tangent lower bound for the convex power at $t-1/2$. The extra linear term is
$m(t-1/2)^{m-1}(1/2-c(t))$. The two factors are nondecreasing and the first has zero mean. Their integral is nonnegative, as follows by integrating the product of their increments over two independent uniform points.

As $\varepsilon$ tends to zero this gives a lower bound $N^m$ for the supremum. The strictly positive example $\varepsilon=A_m N^{-m}$ already guarantees $(N^m+1)/2$. In the reverse direction each material operates near its own minimum throughout its temperature interval. Reversing the rod puts those same materials in the opposite temperature order. This is how the construction uses its additional laws.

## The degree law

Let $m=2\lfloor p/2\rfloor$. We prove an upper bound $C_p N^m$ for all positive polynomials of degree at most $p$. This matches the construction for $m\ge2$. For $m=0$ even one constant material gives ratio one.

Consider a normalized $p_j$ and restrict attention to the interior temperature band $I=[1/4,3/4]$. There is a positive polynomial $h$ of degree at most $m$, with maximum at least one on $[0,1]$, such that $p_j\ge h/4$ on $I$. Use $h=p_j$ if its degree allows. Otherwise its actual degree is odd and it has a real root outside $[0,1]$. Factor out the positive linear factor vanishing there, normalized to have maximum one on $[0,1]$. This factor is at least $1/4$ on $I$.

For $E\subset I$ of length $b>0$, let $\eta=\int_E h$. On a subset of length at least $b/2$, $h\le2\eta/b$. Choose $m+1$ points in this subset separated by at least $d=b/[4(m+1)]$. Greedily removing a radius-$d$ neighborhood of each selected point leaves positive length until all points have been chosen. On $[0,1]$ the absolute values of the Lagrange basis polynomials are at most $d^{-m}$. Interpolation gives
$$
1\le \max h\le (m+1)d^{-m}\,2\eta/b .
$$
Thus $\int_E p_j$ is bounded below by a positive constant depending only on $m$ times $b^{m+1}$. Set $E=V_j\cap I$ and sum. These lengths total $1/2$, so convexity proves the claimed upper bound. An extra odd degree cannot improve the growth exponent.

## Why the affine ceiling is three

This ceiling follows from existing constitutive bounds. In Lv [5, Theorem 3.1, Eq. 10] divide each affine law by its midpoint value. The resulting envelopes are bounded above by $2\max(t,1-t)$ and below by $2\min(t,1-t)$. Their integrals are $3/2$ and $1/2$. The upper bound is therefore three.

The slope-envelope argument in [6, §4 and Appendix A] also yields three. In a fixed finite library, all strictly positive affine laws have log derivatives bracketed by those of $1-t+\epsilon$ and $t+\epsilon$ for sufficiently small $\epsilon>0$. Indeed each nonconstant law is proportional to a positive offset of one of these two slopes, and we can choose $\epsilon$ below every offset. The symmetric envelope crossing is at $1/2$ and the ratio of the two half integrals of $t+\epsilon$ tends to three as $\epsilon$ tends to zero. Theorem 2.2 there characterizes the optimal architecture for a specified library. Our growth question varies the library itself.


A useful check is a more restrictive family. Suppose the laws are positive combinations, allowing zero coefficients, of $t^i(1-t)^{p-i}$ for $0\le i\le p$. Let $u$ denote reverse temperature and let $f(u)$ be the forward temperature at the same physical point. This is a decreasing map from 1 to 0 with a single fixed point $c$. Within layers
$$
-f'(u)=q\,k_j(u)/k_j(f(u)).
$$
For $u<c$ every basis term at $f(u)$ divided by its value at $u$ is at most $(f(u)/u)^p$. It follows that $-f'(u) f(u)^p\ge q u^p$. Integrate to $c$, then use reflection for the other side, to get
$$
(q+1)c^{p+1}\le1,\qquad
(q+1)(1-c)^{p+1}\le1.
$$
Consequently $q\le2^{p+1}-1$. Equal half-lengths with laws $t^p+\varepsilon$ on the left and $(1-t)^p+\varepsilon$ on the right approach this bound by symmetry at temperature $1/2$. Every positive affine law belongs to the family with $p=1$, extending the two-segment ceiling three to arbitrary layering. General positive quadratics can have negative coefficients in this basis. That distinction is essential to the growing ratios.

## Exact checks and practical limits

For the quadratic examples use $\varepsilon=1/(12N^2)$. The replay integrates a cubic primitive and brackets each interface temperature outward on an integer grid. For a trial flux the final temperature decreases strictly. A trial whose upper enclosure ends below zero is too high. A positive lower endpoint means the flux is too low. This gives the following certified open intervals.

| Distinct laws | Reverse flux | Forward / reverse |
|---:|---:|---:|
| 3 | $1/54$ | $(8.879,8.880)$ |
| 4 | $1/96$ | $(21.402,21.403)$ |
| 8 | $1/384$ | $(75.916,75.917)$ |
| 16 | $1/1536$ | $(289.826,289.827)$ |

Among all 24 permutations of the four equal layers, the specified order is best. All others give ratios below 8.339 in the designated direction. The Lean replay proves the quadratic forward lower bound over arbitrary ordered rational partitions and the centered reverse integral, plus the cubic tangent inequality. The all-degree and measurable-set arguments are analytical.

Increasing the catalog also lowers the designed conductivity floors. For four layers the smallest conductivity is $1/192$ and the largest is $148/192$. A fixed positive global conductivity floor and finite ceiling would cap every ratio by the ceiling divided by the floor. This model assumes no interface resistance, parasitic heat paths or manufacturing deviations. The examples give targets for materials screening. Actual performance would require measurement.

## References

1. T.-M. Shih et al., [Maximal rectification ratios for idealized bi-segment thermal rectifiers](https://doi.org/10.1038/srep12677), Scientific Reports 5, 12677 (2015).
2. H. Sadat and V. Le Dez, [On the thermal rectification factor in steady heat conduction](https://arxiv.org/abs/1808.06593), Mechanics Research Communications (2016).
3. F.-Y. Du et al., [Enhancement of thermal rectification by asymmetry engineering of thermal conductivity and geometric structure for multi-segment thermal rectifier](https://doi.org/10.1088/1674-1056/acc78c), Chinese Physics B 32, 064402 (2023).
4. Y. Yang et al., [Optimal thermal rectification of heterojunctions under Fourier law](https://doi.org/10.1103/PhysRevE.98.042131), Physical Review E 98, 042131 (2018).
5. C. Lv, [Research Square preprint](https://doi.org/10.21203/rs.3.rs-11058050/v1), 17 September 2026, Theorem 3.1, Eq. 10.
6. EDGE, [Sharp constitutive limits and exact architecture design for passive thermal rectifiers](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/thermal-library-global-design/paper.md), 29 November 2026, Theorem 2.2 and §4.
