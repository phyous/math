## Abstract

A driven particle making random jumps around a ring can look indistinguishable from a particle in equilibrium when observed at fixed intervals. Taking a further reading at a time that is not a multiple of the interval is a known remedy, advised by Singer and Spilerman in 1976. We work out what the ambiguity and the remedy cost in samples. We give matching asymptotic sample costs for detecting a strong directional current. At fixed ring size $n\ge5$, $n\ne6$, a single lag costs $\exp(2c_2 T)T^{2+o(1)}$ observations, where $c_k=1-\cos(2\pi k/n)$ and $T$ bounds the expected number of jumps per interval. A second lag longer by the time for one jump at the maximal rate reduces the cost to order $\exp(2c_1 T)$. This is optimal even among adaptive schedules with the same minimum lag. On an eight-site example more than 60 trillion fixed-lag increments are necessary, whereas 360 million increments at the two lags suffice. Both numbers are loose bounds and the true gap is wider. We also characterize exact ambiguities and near-coincidences of Fourier phases for translation-invariant jump sets on finite abelian groups.

## Observation problem

Let a particle on $\mathbb Z/n\mathbb Z$, $n\ge3$, jump one site clockwise or counterclockwise at constant rates $r_+,r_-\ge0$. The number of jumps is Poisson. Let $\Delta$ be the shortest feasible delay between position measurements, and write
$$
 A=\Delta(r_++r_-),\qquad B=\Delta(r_+-r_-),\qquad |B|\le A\le T.
$$
The known budget $T$ is a rate bound times the minimum delay. The initial position has a common law under both hypotheses. We observe signed displacements modulo $n$ between successive measurements, with times of our choosing and no position errors. Nonoverlapping increments are independent for deterministic delays. With adaptive delays the next conditional law is still the increment law at the chosen delay. This follows directly from independent increments of the two underlying Poisson processes.

Test the two composite hypotheses
$$
 H_0:\ B=0,\qquad H_1:\ |B|\ge T/4 .
$$
The null describes equilibrium. Under the alternative the steady entropy produced in time $\Delta$, in units of Boltzmann's constant, is $B\log((A+B)/(A-B))$ when both directions are possible. It is at least $(T/4)\log(5/3)$. A large current can therefore be present even when the sampled process looks nearly reversible. For each hypothesis the maximal error probability must be at most $1/3$.

Bauer, Seifert and van der Meer [1, §§3–4] studied recovery of continuous-time generators and thermodynamic quantities from exact sampled transition matrices. Their analysis includes adding integer multiples of $2\pi i/\Delta$ to candidate eigenvalues. Baake and Sumner [2, §5] treat circulant matrix embedding. The present problem asks how many measured increments are needed, even when exact reconstruction is possible in principle, and how to choose delays under a minimum spacing constraint.

**What was known.** The remedy is old. Singer and Spilerman [4, p. 32, after Eq. (5.3)] discuss two different generators that fit the same evenly spaced data. They advise collecting additional data at a time that is not a multiple of the sampling interval, which can then tell the two apart. They give no sample counts. The exceptional rings are known as well. A public manuscript of 24 November 2026 [5, Theorem 4] shows that among homogeneous nearest-neighbor cycles of length five or more, only the six-cycle can have two different pairs of positive rates with the same fixed-lag transition matrix. It counts three- and four-cycles as familiar cases. The cost question has also been asked, for a different system. Tao Lin (20 December 2026) [6] gives the order of the number of trajectories needed when one extra measurement off the sampling grid is used to tell an equilibrium diffusion from a rotating one, with a converse that allows adaptive choices. We read only the abstract of that work.

**What we claim.** Two things. The first is Theorem 1, the sample rates on a homogeneous ring at one fixed delay and with two delays, including the lower bound for adaptive schedules. The second is the classification of jump sets on finite abelian groups in Propositions 2 and 3.

## The sample cost

Write $s_k=\sin(2\pi k/n)$, $c_k=1-\cos(2\pi k/n)$. At delay $u\Delta$ the displacement $X$ satisfies
$$
 z_k(u)=\mathbb E e^{2\pi i k X/n}=\exp(-u A c_k+i u B s_k).
$$
Let $M_1(T)$ be the smallest number of increments needed with all $u=1$, and $M_\star(T)$ the smallest allowing any $u\ge1$. These are worst-case sample budgets.

**Theorem 1.** For fixed $n$ as $T\to\infty$,
$$
 \begin{aligned}
 M_1(T)&=\exp(2c_2 T)T^{2+o(1)}
                         &&(n\ge5,\ n\ne6),\\
 M_\star(T)&=\Theta_n(\exp(2c_1 T)) &&(n\ge3).
 \end{aligned}
$$
For $n=3,4,6$ the single-lag test is impossible for all sufficiently large $T$, even with exact transition probabilities. For a quadratic irrational $2\cos(2\pi/n)$ the first estimate sharpens to $\Theta_n(\exp(2c_2 T)T^2)$. In particular this holds for $n=5,8,10,12$. Constants can depend strongly on ring size. The statement does not take $n$ to infinity.

### Two delays

Use $u=1$ and $u=1+1/T$. The first Fourier phase changes by $\psi=B s_1/T$, with $s_1/4\le|\psi|\le s_1\le1$ under the alternative. For any $\theta$,
$$
 \sin^2\theta+\sin^2(\theta+\psi)
 =1-\cos(2\theta+\psi)\cos\psi\ge2\sin^2(\psi/2).
$$
Thus at least one of the two means of $\sin(2\pi X/n)$ has absolute value at least
$$
 m=\exp(-(T+1)c_1)\sin(s_1/8).
$$
Under the null both are zero. Reject if either absolute sample mean exceeds $m/2$. With $L$ independent increments at each delay, Hoeffding's inequality and a union bound give error at most $4\exp(-Lm^2/8)$. This proves the upper bound using just two scheduled delays.

For the lower bound compare the two simple laws with $A=T$, $B=0$ and $B=T/2$. At every $u\ge1$, each nonconstant Fourier coefficient has magnitude at most $\exp(-c_1T)$. For large $T$ every null probability is at least $1/(2n)$. By Parseval the one-step chi-squared divergence of alternative from null is $O_n(\exp(-2c_1 T))$. The relative entropy is no greater. The chain rule adds these conditional bounds even if the next delay is chosen from the previous history and external randomization. Since error at most $1/3$ on each side requires total variation at least $1/3$, Pinsker's inequality gives the matching lower bound.

### A fixed delay

For $n\ge5$, $n\ne6$, the ratio $\alpha=s_2/s_1=2\cos(2\pi/n)$ is algebraic and irrational. Indeed it is an algebraic integer, and the integer possibilities in $[-2,2]$ occur only at orders $1,2,3,4,6$. Write $\|x\|$ for distance to an integer. By Roth's theorem, for every $\eta>0$ there is $a_\eta>0$ such that
$$
 \|q\alpha\|\ge a_\eta |q|^{-1-\eta}
$$
for every nonzero integer $q$. For quadratic irrationals one can take $\eta=0$ by applying the quadratic polynomial at the nearest rational with denominator $|q|$.

Compare any alternative and null. Let $x=B s_1/(2\pi)$, $q$ its nearest integer. Under the alternative $|q|$ has order $T$. Hence
$$
 (1+|\alpha|)\max(\|x\|,\|\alpha x\|)\ge\|q\alpha\|
 \ \ge b_\eta T^{-1-\eta}.
$$
For any phase $2\pi t$ and positive radii $r,r'$ the distance between $re^{2\pi i t}$ and $r'$ is at least $2\min(r,r')|\sin(\pi t)|$. Since $c_1<c_2$, some Fourier coordinate therefore differs by at least $b'_\eta \exp(-c_2 T)T^{-1-\eta}$. This handles an unknown null rate. Estimating the first two complex coordinates by their sample means and choosing the nearer of the two compact hypothesis sets achieves the desired error with $O_{n,\eta}(\exp(2c_2T)T^{2+2\eta})$ increments by the same bounded-variable inequality.

For a hard pair take $A=T$ on both sides. Put $Q=\lfloor s_1 T/(6\pi)\rfloor$. Dirichlet's pigeonhole argument gives $1\le q\le Q$ with $\|q\alpha\|\le1/Q$. Roth's bound implies $q\ge (a_\eta Q)^{1/(1+\eta)}$. Let $h=\lceil Q/q\rceil$ and take
$$
 B=2\pi hq/s_1 .
$$
Then $Q\le hq\le 2Q$, so $T/4\le B\le 2T/3$ for large $T$. The first Fourier coefficient agrees exactly with the null, the second differs by at most $2\pi\exp(-c_2T)h/Q$, and $h/Q=O_\eta(T^{-1/(1+\eta)})$. The other modes, apart from conjugates, either coincide or decay faster since their $c_k$ exceed $c_2$. As above, Parseval and the bound on null probabilities give a sample lower bound of order at least $\exp(2c_2 T)T^{2/(1+\eta)}$. Sending $\eta$ to zero proves the result. When $\eta=0$ is available the bounds already match up to constants.

For $n=3,4,6$ every nonzero sine is $\pm s_1$. Taking $B$ a multiple of $2\pi/s_1$ in $[T/4,2T/3]$ then matches all null coefficients exactly. The number of such multiples grows linearly with $T$.

## An eight-site protocol with explicit bounds

Let $n=8$ and $T=4\pi\sqrt2$, about 17.77 expected jumps at the maximal rate. Compare equal forward and backward rates with a three-to-one bias, both at $A=T$. For the driven law $B=T/2$. At the base lag the odd modes advance by exactly $\pm2\pi$ and the half-turn mode is unchanged. Only the pair $k=2,6$ distinguishes the laws. If $p_0,p_1$ are the null and alternative rows,
$$
 \begin{aligned}
 8\min_x p_0(x)&\ge 1-7e^{-c_1T}>0.96,\\
 \chi^2(p_1\mid p_0)&\le
 \frac{8e^{-2T}\sin^2(\pi\sqrt{2})}{0.96}
 < \frac{8}{0.96\cdot 2.5\times10^{15}}.
 \end{aligned}
$$
The second line uses Parseval for the unnormalized forward Fourier transform. Since $M\chi^2/2<1/9$ at $M=60\times10^{12}$, Pinsker excludes any single-delay test with the required errors at that budget.

For the two-delay rule $m>1/3000$. Then $180$ million observations at each lag suffice since $4e^{-2.5}<1/3$. The second delay is just $5.63\%$ longer. The bound applies to the entire alternative class. The comparison uses a particular hard pair for necessity and a uniform test for sufficiency, so it gives a conservative factor greater than 166,000 in the number of increments.

Both figures are loose. The 60 trillion comes from Pinsker's inequality. A normal approximation to the best test between the two laws, with the chi-squared divergence given below, puts the requirement for that pair near 270 trillion. The 360 million comes from Hoeffding's inequality. A normal approximation to the same two-mean rule, with the best threshold and scanned over a grid of alternatives, needs only about five million increments in total. These two estimates were added in revision. They are approximations and not bounds.

The supplied rational checks use $c_1T>5.2$, $2T>35.54$, $c_1(T+1)<5.5$ and $\sin(s_1/8)>1/12$. They enclose $\pi$ by the alternating series in Machin's identity, square-root endpoints by squaring, and exponentials by partial sums with geometric tail bounds. Separately folding two independent Poisson counts modulo eight gives total variation $2.2694\times10^{-8}$, chi-squared divergence $2.7229\times10^{-15}$ and a second-delay sine mean $0.001418$ for the driven example.

## Which other jump sets can hide a current?

There is a broader arithmetic reason why some fixed-delay tests fail even for exact observations. Consider a finite abelian group $G$, $N=|G|$, with allowed jumps $S=-S\subset G\setminus\{0\}$. A jump by $a$ occurs at rate $r_a$, independent of position. A character $\chi$ of $G$ has generator eigenvalue $\lambda_\chi=\sum_a r_a(\chi(a)-1)$. For a cyclic subgroup $H$ of order $d\ge3$, let $U_H$ denote its set of generators, $b_H=|U_H\cap S|$ and $m_H=|U_H|-b_H$. Only subgroups with $b_H>0$ enter the following statements. We assume at least one such subgroup.

**Proposition 2.** In this class a fixed-delay matrix determines the rates for all rate vectors if and only if every $m_H>0$. The lattice of ambiguous rate differences has rank
$$
 \sum_{H:m_H=0}|U_H|/2 .
$$
This is a structural statement over all rates. Nonnegative constraints can exclude aliases for a particular observed matrix.

To prove it, equality of eigenvalue magnitudes after exponentiation fixes the sums of opposite rates by Fourier inversion, including the rates at self-inverse jumps. A rate difference $v$ must therefore be odd. Its phase in turns
$$
 u_\chi=\frac{\Delta}{2\pi i}\sum_{a\in S}v_a\chi(a)
$$
must be an odd integer vector on the dual group. Conversely any such vector corresponds by inversion to a real odd rate difference, realizable by adding a sufficiently large symmetric baseline.

For integer $u$, the coefficients $D_a=\sum_\chi u_\chi\overline{\chi(a)}$ for all $a$ generating $H$ are conjugates. For fixed $a$ of order $d$, raising the roots of unity to any power prime to $d$ carries $D_a$ to the corresponding $D_{ja}$. Hence either every generator occurs or none occurs. Conversely the orthogonal projection on the Fourier indices $U_H$ is rational: its entries are sums of the conjugate roots $\chi(a)\overline{\chi'(a)}$ over those generators divided by $N$. The projection preserves oddness. Its image on the real odd subspace has dimension $|U_H|/2$ and a rational basis, hence integer vectors of full rank after clearing denominators. The images for distinct $H$ are orthogonal. This proves the rank formula.

A nonzero alias allows a sampled equilibrium and a driven law to agree. For example take baseline rates $|v_a|+t$ and add $v_a$, with $t>0$. Both models have positive allowed rates. The second model's entropy production diverges as $t$ decreases to zero, while the two sampled matrices agree for each $t$. The common matrix may depend on $t$.

On a ring with every jump through distance $R<n/2$, a subgroup of order $d\mid n$ contributes exactly when $R\ge(n/d)j(d)$, where
$$
 j(d)=\begin{cases}
 (d-1)/2 & d\text{ odd},\\
 d/2-1 & 4\mid d,\\
 d/2-2 & d\equiv 2\pmod4.
 \end{cases}
$$
This is the last integer below $d/2$ coprime to $d$, by checking parity and the common divisors with $d$. Thus $n>6R$ suffices for uniqueness, with equality attained by an order-six subgroup. The corresponding scalar periodic-signal threshold already occurs in Zhang et al. [3, Lemma 2 and Theorem 4]. We use it as a comparison. For $R=1$ the only exact exceptions are $n=3,4,6$, in agreement with [5].

### Near-coincidences after removing attenuation

Suppose every $m_H>0$. Let $V_S$ consist of the real odd phases $u$ defined above without any integrality constraint. Set
$$
 D(L)=\min_{u\in V_S,\ 1\le\|u\|_\infty\le L}
      \operatorname{dist}_\infty(u,\mathbb Z^N),\qquad
 \beta=\max_H b_H/m_H .
$$
**Proposition 3.** $D(L)=\Theta_{G,S}(L^{-\beta})$. This concerns phases alone. Attenuated transition probabilities have a different noise scale, as in Theorem 1.

Take a nearest odd integer vector $w$ to $u$, breaking ties in opposite pairs, and let the error be $\delta$. Since $\|u\|_\infty\ge1$, $w\ne0$. At some $a$ its coefficient $D_a$ is nonzero, hence so are all conjugates in the corresponding generator set. Their product is a nonzero rational integer. At forbidden indices $|D_a|\le N\delta$ since the coefficient of $u$ vanishes. At allowed indices $|D_a|\le N(L+1/2)$. Hence
$$
 1\le (N\delta)^{m_H}\{N(L+1/2)\}^{b_H}.
$$
If this chosen set has $b_H=0$, the bound is stronger. This proves the lower estimate.

For an attaining $H$, the rational real odd space supported on $U_H$ splits orthogonally into the allowed and forbidden parts of dimensions $b_H/2,m_H/2$. Its integer lattice has full rank by the projection argument. Use a product of Euclidean balls of radii $L$ and $C L^{-\beta}$ in those two parts. Its volume is a positive constant times $C^{m_H/2}$ independent of $L$. Choose $C$ large enough for Minkowski's convex body theorem. A nonzero lattice point then has allowed projection $u$ of sup norm at most $L$ and distance at most $C L^{-\beta}$ from the lattice point. For large $L$ this projection has sup norm at least one. Otherwise a bounded subsequence of nonzero integer vectors would yield a fixed exact alias, contradicting Proposition 2. This proves the upper estimate. For instance, allowing jumps of length two as well as one on seven sites changes the phase exponent from $1/2$ to $2$.

## Verification and limits

The integer checker builds a rational power basis for the roots of unity, writes the forbidden Fourier coefficients as rational linear equations in the unknown phase integers and eliminates directly. It matches the subgroup rank on 2,108 ring supports and 4,868 product-group supports. Separate searches over integer turns test attainable near-coincidences on five and seven sites. The power laws are established by the proofs above, independently of the scans.

The physical conclusions assume a homogeneous, memoryless ring, observed position labels, precise timing and a known upper bound on jump activity. Spatial disorder, missed readings and timing jitter change the experiment. A second delay works here because the drift has one unknown scalar and the alternative excludes weak currents. The finite-group phase result does not extend the two-delay sample formula to arbitrary networks.

## References

1. M. T. Bauer, U. Seifert and J. van der Meer, [Stroboscopic measurements in Markov networks: exact generator reconstruction vs. thermodynamic inference](https://doi.org/10.1088/1751-8121/adbc52), *J. Phys. A* (2025). See [preprint](https://arxiv.org/abs/2412.15642), §§3–4.
2. M. Baake and J. Sumner, [Notes on Markov embedding](https://arxiv.org/abs/1903.08736), §5, especially Theorem 5.7 and Remark 5.8 on group models.
3. Q. Zhang, J. Zhu, F. Qu, Z. Zhu and D. W. Soh, [On the Identifiability from Modulo Measurements under DFT Sensing Matrix](https://arxiv.org/abs/2401.00194v2), especially Lemma 2, (39)–(40) and Theorem 4.
4. B. Singer and S. Spilerman, [Some Methodological Issues in the Analysis of Longitudinal Surveys](https://www.irp.wisc.edu/publications/dps/pdfs/dp33176.pdf), Institute for Research on Poverty Discussion Paper 331-76 (1976), p. 32.
5. [Topology rigidity in stroboscopic Markov reconstruction](https://github.com/LUOLINGc325/EDGE-Public/blob/a71e09b0000700df8ced636911abe8813f96dfa8/papers/topology-constrained-markov-reconstruction/paper.en.md), EDGE-Public manuscript 216, 24 November 2026, Theorem 4.
6. T. Lin, [The Cost of One Off-Grid Measurement in Stroboscopically Aliased Diffusion](https://doi.org/10.5281/zenodo.25451069), Zenodo, 20 December 2026. Abstract only.
