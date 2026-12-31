## Abstract

We compute the noise threshold for joint measurement of independent Haar bases of $\mathbb C^d$. If their number $m$ satisfies $m\log d/d\to c\in(0,\infty)$, the largest compatible visibility multiplied by $m$ converges in probability to the root $z>1$ of $z-1-\log z=c$. A known spectral witness attains this limit. The converse constructs a positive parent measurement with exact marginals. A Gaussian change of measure favors an unusually long sum of columns. Cutting off rare events on every subset of columns and averaging over whole orthonormal bases makes all the marginal errors small enough for an exact correction. We deduce the sharp number of random settings, to leading order, for steering an isotropic state at any fixed factor above the projective threshold. The order $d/\log d$ is necessary even if arbitrary measurements may be chosen.

## 1. Question and results

Two laboratories share a noisy maximally entangled state. One can choose a measurement from a list. Can its influence on the other laboratory's conditional states be simulated using a preexisting random state and classical responses? We determine how the answer depends on the length of a random list of bases.

Write $u_{ja}$ for column $a$ of basis $j$, $1\le j\le m$, $1\le a\le d$. Let $P_u=uu^*$ for a unit vector $u$ and $P_{ja}=P_{u_{ja}}$. At visibility $v\in[0,1]$, the effects of measurement $j$ are
$$
 A_{ja}(v)=vP_{ja}+(1-v)I/d .
$$
Here $I$ is the $d$-dimensional identity. Compatibility means there are positive semidefinite matrices $G_x$, $x\in[d]^m$, with
$$
 \sum_xG_x=I,\qquad \sum_{x:x_j=a}G_x=A_{ja}(v).
$$
This is a parent measurement. Refining stochastic responses by conditionally independent draws gives this form for any joint simulation. Define $\tau$ as the largest compatible visibility, which exists by compactness. Smaller visibilities are compatible by mixing with uniform noise. Define also
$$
 L=\max_{x\in[d]^m}\left\|\sum_{j=1}^m P_{j,x_j}\right\|_{\rm op},
 \qquad J(z)=z-1-\log z .
$$
All logarithms are natural. For $c\ge0$ let $z(c)$ be the unique root of $J(z)=c$ on $[1,\infty)$.

**Theorem 1.** Let $d\to\infty$ and take $m=m(d)\ge1$ independent complex Haar bases in dimension $d$. If $m\log d/d\to c\in[0,\infty)$, then
$$
 m\tau \ \longrightarrow\ z(c),\qquad L\ \longrightarrow\ z(c)
 \quad\text{in probability}.                                      \tag{1}
$$
If $m\log d/d\to\infty$, then $\tau d/\log d\to1$ in probability.

The lower bound in (1) concerns actual simulation. Large $L$ alone imposes no such guarantee. In the critical regime $0<c<\infty$ the elementary lower bounds $1/m$ and approximately $(\log d)/d$ give only $\max(1,c)$ after multiplication by $m$, strictly below $z(c)$.

### How many settings?

The isotropic state is $v|\Phi\rangle\langle\Phi|+(1-v)I_{d^2}/d^2$ with $\Phi=d^{-1/2}\sum_{i=1}^d e_i\otimes e_i$. For a measurement effect $M$, the unnormalized remote conditional state is
$$
 \big(vM+(1-v)\operatorname{tr}(M)I/d\big)^{\mathsf T}/d .
$$
A simulation by hidden states would specify a probability distribution on states, with classical output probabilities for each setting. Multiplying these probabilities across settings, integrating against the states and taking $d$ times the transpose gives the parent. Conversely, use hidden states $G_x^{\mathsf T}/\operatorname{tr}G_x$ with weights $\operatorname{tr}G_x/d$, ignoring zero weights. Thus failure of compatibility is precisely steering in this experiment.

Write
$$
 b_d=\frac{H_d-1}{d-1},\qquad H_d=\sum_{i=1}^d\frac1i .
$$
This is the known all-projective steering threshold [1, Eqs. (13)–(15)]. For $r>1$ let $c_r$ be the unique positive solution of $z(c_r)/c_r=r$.

**Corollary 2.** For $v=r b_d$, $r>1$ fixed and $d$ sufficiently large, the first steering prefix of an infinite sequence of independent Haar bases has length $N$ satisfying
$$
 \frac{N\log d}{d}\longrightarrow c_r\quad\text{in probability}.
$$
For the minimum number $N_{\min}$ over arbitrary measurement choices, including general positive operator-valued measurements (POVMs),
$$
 1/r\ \le\ \liminf_{d\to\infty}\frac{N_{\min}\log d}{d}
 \ \le\ \limsup_{d\to\infty}\frac{N_{\min}\log d}{d}\ \le\ c_r .
$$

Indeed $z/J(z)$ decreases continuously from infinity to one on $z>1$, since the numerator of its derivative is $-\log z$. Apply (1) just below and just above $c_r$ and use monotonicity in the prefix length, taking $N=\infty$ if no prefix steers. This also supplies a deterministic choice by existence. For any $m$ settings, choose one uniformly, measure it and independently generate each other setting's answer according to its outcome distribution on $I/d$. This simulates all noisy effects at $v=1/m$, proving the necessity bound. It works also for measures on outcome spaces. The two constants can differ. As $r\downarrow1$ the random constant satisfies
$$
 c_r=\frac{\log(1/(r-1))+\log\log(1/(r-1))+1+o(1)}{r-1}.
$$
This follows by writing $x=(r-1)c_r=1+\log(r/(r-1))+\log x$ and using $x\to\infty$. This is an iterated limit after the large-dimension result. We give no uniformity for $r$ varying with $d$.

### Relation to earlier work

Xiapeng Huang [2, §8] asks how the minimum setting count depends on dimension and distance above threshold. Corollary 2 answers the dimension dependence up to constants for fixed relative distance, and determines the leading constant for independent random bases. It leaves open the optimal design constant and the regime of vanishing relative distance. The proof uses the projective threshold and does not require the extension to all measurements in large dimension in [2, Theorem 1].

Bluhm, Lancien and Nechita [3, Eq. (19), Theorem 5.5 and Remark 5.6] bound the same spectral witness. They obtain a visibility upper bound $(135\log d-1)/(d-1)$ for $m\ge2d$ with high probability and a bound of order $\log(d)/m$ for $m\le d$. They recall the cloning lower bound $(m+d)/(m(d+1))$ in (24). Their separate result for $m=2$ agrees with (1). We sharpen the bounds at growing $m$ and show by a matching positive construction that the witness captures the transition. This concerns bases with $d$ outcomes. Their Conjecture 7.1 about binary measurements is a different problem, addressed by He [6, Theorem 1]. Earlier finite-setting studies include [4, Tables I–II] and [5, Tables 1–2 and Figs. 1–2]. For arbitrary finite POVMs Titov [7, Theorem] gives an explicit positive gap of at least $c_d/m^2$ above the unrestricted threshold in each fixed dimension. The explicit lower bound for the gap is much smaller than $(\log d)/d$ on the scale studied here.

## 2. The witness and the upper bound

For any parent, sum the traces of its marginals against $P_{ja}$. The result is at most $L\sum_x\operatorname{tr}G_x=d L$. Dividing by $d$ gives the witness inequality of [3],
$$
 m\big(v+(1-v)/d\big)\le L.                                       \tag{2}
$$
For example (2) need not be tight in finite dimension. Take two qubit measurements with Bloch directions $a,b$ satisfying $a\cdot b=3/5$. Their effects are $(I\pm v a\cdot\sigma)/2$ and $(I\pm v b\cdot\sigma)/2$, where $\sigma$ denotes the Pauli matrices. Then (2) gives $v\le2/\sqrt5$. But for parent outcomes indexed by signs,
$$
 G_{++}-G_{--}=v(a+b)\cdot\sigma/2,\qquad
 G_{+-}-G_{-+}=v(a-b)\cdot\sigma/2 .
$$
Taking trace norms and using positivity gives $v(\|a+b\|+\|a-b\|)\le2$, or $v\le\sqrt5/3$. Thus the lower bound in (1) requires more than the witness computation.

Fix $x$ and write $U$ for the $d\times m$ matrix of selected columns. For any unit vector $w\in\mathbb C^m$,
$$
 \mathbb E\exp(\theta d\|Uw\|^2)\le(1-\theta)^{-d},\qquad 0\le\theta<1.
$$
In fact a uniform complex unit vector $u$ satisfies
$\mathbb E e^{2\operatorname{Re}h^*u}\le e^{\|h\|^2/d}$.
Phase averaging in the exponential series leaves the terms
$\mathbb E|h^*u|^{2k}/(k!)^2$, and the numerator is
$\|h\|^{2k} k!/[d(d+1)\cdots(d+k-1)]$, by the uniform simplex law for squared coordinates. This law follows by normalizing independent exponential variables. Use the bound independently on each column with the linear functional from $\sqrt{\theta d}\,h^*Uw$, where $h$ is an independent standard complex Gaussian with covariance $I$. Integrating out $h$ first gives the left side and integrating it last gives the bound.

Consequently $\Pr(\|Uw\|^2\ge s)\le e^{-dJ(s)}$ for $s>1$ by choosing $\theta=1-1/s$. A Euclidean $\eta$-net of the unit sphere in $\mathbb C^m$ of size at most $(1+2/\eta)^{2m}$ exists by packing disjoint balls of radius $\eta/2$. At least one net vector has image of norm at least $(1-\eta)\|U\|_{\rm op}$. For fixed $y>z(c)$ choose $\eta$ so that $s=(1-\eta)^2y>z(c)$. Taking the union over the net and all $d^m$ tuples gives
$$
 \Pr(L\ge y)\le\exp\{m\log d+2m\log(1+2/\eta)-dJ(s)\}=o(1)
$$
for finite $c$. This proves both upper bounds in (1). When $c=0$, choosing one setting as in Corollary 2 supplies the matching lower bound.

For the case $c=\infty$ restrict to a prefix of length $\lfloor C d/\log d\rfloor$ for any fixed $C>0$. The upper bound just proved and $z(C)/C\to1$ give the required upper limit. For the lower bound recall the construction of [1]. Use the continuous parent $dP_u\,du$ with normalized Haar measure $du$ on unit vectors. For each basis report the index maximizing $|\langle u_{ja},u\rangle|^2$. Under $du$ the expected maximum coordinate square is $H_d/d$, since simplex inclusion-exclusion gives the integral
$$
 \int_0^1\sum_{k=1}^d(-1)^{k+1}{d\choose k}(1-kt)_+^{d-1}\,dt
 =\frac1d\int_0^1\frac{1-(1-t)^d}{t}\,dt.
$$
By phase and permutation symmetries each marginal has trace one, eigenvalue $H_d/d$ in the reported direction and equal eigenvalues in the complement. Hence it has visibility $b_d$. This proves the last assertion of Theorem 1.

## 3. A continuous model for a parent

Suppose henceforth $0<c<\infty$. Fix $1<z<z(c)$ and a constant $\delta>0$ so small that
$$
 J(z)+\delta(z-1)<c .
$$
We seek a joint measurement with visibility close to
$$
 t=\frac{z}{m+z-1}.
$$
Represent its effects as $d^{-m}$ times a positive matrix density on the uniform product of outcome labels. The required conditional mean given $x_j=a$ is then
$$
 T(u_{ja})=(1-t)I+d t P_{ja}.
$$
We first build a density whose analogous conditional means would be correct if the columns in unconditioned positions were sampled uniformly from the whole sphere. Then we bound the error when each such integral is replaced by an average over a random orthonormal basis.

Use independent uniform unit vectors $V_1,\dots,V_m$. Independently draw phases $\phi_i$ uniform on $[0,2\pi)$ and positive radii $R_i$ with $d R_i^2$ of gamma law of shape $d$ and rate one. Thus
$$
 g_i=R_i e^{\mathrm i\phi_i}V_i,\qquad q=\frac1{\sqrt m}\sum_i g_i
$$
give independent complex Gaussian columns of covariance $I/d$ and a sum of that same law. We retain the auxiliary phases to give a function invariant under phase changes of each $V_i$.

Change probability measure by the likelihood
$$
 \rho=z^{-d}\exp\!\big(d(1-1/z)\|q\|^2\big).
$$
The new measure, with expectation denoted by $\mathbb E_z$, multiplies the covariance of $q$ by $z$ and leaves the orthogonal column combinations unchanged. In particular
$$
 \mathbb E_z[g_i g_j^*]=(\mathbf1_{i=j}+(z-1)/m)I/d.
$$
Use the positive matrix $F=(d/z)q q^*$, which has mean $I$ under the new measure.

For the first $k$ columns write
$$
 a_k=1+\frac{k}{m}(z-1),\qquad W=\sum_{i=1}^k g_i,\qquad
 \kappa_k=\frac{d(z-1)}{m a_k}.
$$
Their marginal likelihood and the conditional matrix mean are
$$
 \begin{aligned}
 \rho_k&=a_k^{-d}\exp(\kappa_k\|W\|^2),\\
 \mathbb E_z[F\mid g_1,\dots,g_k]
   &=\frac{1-k/m}{a_k}I+\frac{d z}{m a_k^2}WW^* .
 \end{aligned}                                                     \tag{3}
$$
Indeed only the normalized sum of the first $k$ changes variance, by factor $a_k$. Under the tilt, $q-zW/(\sqrt m\,a_k)$ has zero covariance with these columns and covariance $z(1-k/m)I/(d a_k)$ with itself. Joint circular Gaussianity gives independence. The formulas include $k=m$.

For $k=1$, averaging (3) against the first radius and phase with weight $\rho_1$ gives
$$
 \mathbb E[\rho F\mid V_1]=T(V_1),
$$
since the tilted mean of $R_1^2$ is $a_1$. The same holds in every position. The phases and radii in this argument, conditional on $V_1$, are averaged under the original measure with the indicated likelihood. Equivalently, once the first $g_i$ are specified, the added direction labels contain no information about the remaining columns under either law.

### Truncate all subset sums

Let $\mathcal E$ be the event that for every nonempty $S\subseteq[m]$,
$$
 \left\|\frac1{\sqrt{|S|}}\sum_{i\in S}g_i\right\|^2
 \le(1+\delta)a_{|S|}.
$$
Under the tilt, each individual left side divided by $a_{|S|}$ is distributed as the mean of $d$ independent exponential variables of mean one. The union bound gives
$$
 \Pr_z(\mathcal E^c)\le2^m e^{-d J(1+\delta)}\le e^{-\Omega(d)}.    \tag{4}
$$
Here $m=o(d)$. Define the matrix-valued function
$$
 f(V_1,\ldots,V_m)=\mathbb E[\rho F\,\mathbf1_{\mathcal E}\mid V_1,\ldots,V_m],
 \qquad H_k=\mathbb E[f\mid V_1,\dots,V_k].
$$
Except for explicitly tilted expectations all norms and averages use the original law. Use $\|\cdot\|_F$ for the Frobenius norm and $\|\cdot\|_2$ on random matrices for its root mean square. The event includes the full sum, so $\|F\|_F\le d(1+\delta)$ there. For every fixed $d,m$ the clipped integrand is bounded. The additional subset conditions are needed to bound the cost of conditioning on any fraction of the columns.

## 4. Replacing angular integrals by basis averages

For a function $\psi$ of one phase-invariant direction define
$$
 A\psi(U)=d^{-1}\sum_{a=1}^d\psi(Ue_a)
$$
on Haar unitaries. Let $\Pi$ denote projection onto constants and $Q$ orthogonal projection onto the complement of functions linear in the entries of $P_u$, including constants in the excluded space. These are projections in $L^2$ of the uniform unit vector. We need both exact cancellation and a norm bound.

**Lemma 3.** With constants identified on the two probability spaces,
$$
 A=\Pi+AQ,\qquad \|AQ\|^2\le2/d .
$$

**Proof.** The average of $P_u$ over every basis is $I/d$. Also
$$
 A^*A=(\mathrm{Id}+(d-1)B)/d ,
$$
where $B\psi(u)$ is the average on the unit sphere in $u^\perp$. This follows from the two cases of equal and unequal column indices. The operator $B$ is self-adjoint by symmetry.

For $\ell\ge0$ the span of $|h^*u|^{2\ell}$ over $h\in\mathbb C^d$ is the space of restrictions of polynomials homogeneous of degree $\ell$ in both $u$ and $\bar u$. Indeed expansion in $h,\bar h$ gives every such monomial as a coefficient, and the coefficients belong to the span of evaluations by finite-dimensional polynomial independence. The spaces are nested by multiplication by $\|u\|^2$. Their union is dense among phase-invariant functions, by polynomial approximation and averaging the global phase. The uniform coordinate moment in dimension $d-1$ gives
$$
 B|h^*u|^{2\ell}
 =\frac{(\|h\|^2-|h^*u|^2)^\ell}{{d+\ell-2\choose \ell}} .
$$
Thus on the orthogonal difference of consecutive spaces $B$ acts by $(-1)^\ell/{d+\ell-2\choose\ell}$. This follows from the leading term and self-adjointness. For $\ell\ge2$ the largest positive eigenvalue is at most $2/[d(d-1)]$. Hence the squared norm on those layers is at most $(1+2/d)/d\le2/d$. The proof applies entrywise to matrices.

For a realized list of bases, set
$$
 f_x=f(u_{1,x_1},\ldots,u_{m,x_m}),\qquad
 M_{ja}=\mathbb E_x[f_x\mid x_j=a],
$$
where $\mathbb E_x$ averages independent uniform labels, keeping all bases fixed.

**Proposition 4.** For each fixed setting and outcome,
$$
 \mathbb E\|M_{ja}-T(u_{ja})\|_F^2\le d^{-2+o(1)} .                \tag{5}
$$

By symmetry consider $j=1$. Only one direction from the first basis is used, independently of the others. Expand $A=\Pi+AQ$ in each of the remaining $m-1$ positions. Terms for different subsets are orthogonal, because $AQ$ has mean zero and each coordinate uses an independent basis. For a term with $r$ nonconstant positions the other coordinates first integrate to yield a copy of $H_{r+1}$. The squared norm is at most $(2/d)^r$ times the squared norm after projecting each of those $r$ positions by $Q$, by applying Lemma 3 one position at a time. Thus the left side of (5) is bounded by
$$
 \|H_1-T\|_2^2+
 \sum_{k=2}^{m}{m-1\choose k-1}
       (2/d)^{k-1}\|Q_2\cdots Q_k H_k\|_2^2.                      \tag{6}
$$
The subscripts indicate the direction on which a projection acts. We bound three ranges of this sum.

### Large subsets, $k\ge d/(\log d)^3$

The integrand is zero unless $\|W\|^2\le k(1+\delta)a_k$. On this set
$$
 \rho_k\le \exp\{d[J(a_k)+\delta(a_k-1)]\}
 \le \exp\{(dk/m)[J(z)+\delta(z-1)]\}\le d^{(1-\alpha)k}          \tag{7}
$$
for some fixed $\alpha>0$ and all sufficiently large $d$. We used convexity of $J$ and $J(1)=0$. First condition on the $k$ Gaussian columns. The Frobenius norm of the conditional clipped matrix under the tilt is at most $d(1+\delta)$ times the indicated subset indicator. Multiply by $\rho_k$ to return to the original law, then condition on the directions. Jensen's inequality, (7) and $\mathbb E\rho_k=1$ give
$$
 \|H_k\|_2^2\le d^2(1+\delta)^2 d^{(1-\alpha)k}.
$$
The binomial coefficient times $(2/d)^{k-1}$ is at most
$(2em/[d(k-1)])^{k-1}\le(C(\log d)^2/d)^{k-1}$.
The sum in this range is smaller than any inverse power of $d$. Here and below $C$ denotes constants independent of $k,d$ in the indicated ranges.

### Intermediate subsets, $\log d<k<d/(\log d)^3$

The likelihood has second moment
$$
 \mathbb E\rho_k^2=(1-(a_k-1)^2)^{-d}\le\exp(Ck/\log d),
$$
since $a_k-1=O(k\log d/d)$. In general the moment of order $p$ is $a_k^{-dp}(1-p(1-1/a_k))^{-d}$ whenever finite, by the Gaussian exponential integral. Therefore $\|H_k\|_2^2\le C d^2\exp(Ck/\log d)$. Even bounding the combinatorial factor by $(2m/d)^{k-1}$ makes this range smaller than every inverse power of $d$.

### Small subsets, $1\le k\le\log d$

Write $\widetilde H_k$ for $H_k$ without the indicator. In this range every fixed positive moment of $\rho_k$ is bounded for all large $d$, since $d(a_k-1)^2=o(1)$ uniformly. The cutoff changes $H_k$ by an exponentially small amount in $L^2$. Indeed conditioning first on the Gaussian columns, Jensen's inequality gives
$$
 \|H_k-\widetilde H_k\|_2^2
 \le \mathbb E_z[\rho_k\|F\|_F^2\mathbf1_{\mathcal E^c}] .
$$
Use Hölder's inequality, (4), $\mathbb E_z\rho_k^4=\mathbb E\rho_k^5=O(1)$ and $\mathbb E_z\|F\|_F^8=O(d^8)$. In particular the first term in (6) is exponentially small.

For $2\le k\le\log d$ we prove
$$
 \|Q_2\cdots Q_k\widetilde H_k\|_2\le d^{-1+o(1)}.                 \tag{8}
$$
This estimate uses orthonormality. Counting the outcomes as independent samples would miss the exact cancellations below.

Set
$$
 \chi=\|W\|^2-\sum_{i=1}^k R_i^2,\quad
 b=a_k^{-d}e^{\kappa_k\sum R_i^2},\quad
 A_0=(1-k/m)/a_k,\quad B_0=dz/(m a_k^2).
$$
By (3), $\widetilde H_k$ is the conditional expectation given the directions of
$$
 b e^{\kappa_k\chi}(A_0 I+B_0 WW^*).
$$
On the event $|R_i^2-1|\le(\log d)/\sqrt d$ for every $i\le k$, replace this expression by
$$
 b\left[A_0(1+\kappa_k\chi+\kappa_k^2\chi^2/2)I+
           B_0(1+\kappa_k\chi) WW^*\right].                        \tag{9}
$$
Set the replacement to zero off the radius event. Do not impose any angular restriction on (9).

The replacement has root mean square error at most $d^{-1+o(1)}$ before taking conditional expectations. To see this, first also restrict the estimate to $|V_i^*V_j|\le(\log d)/\sqrt d$ for every $i\ne j$. Here
$$
 b=O(1),\quad |\kappa_k\chi|=O((\log d)^4/\sqrt d),\quad
 \|WW^*\|_F=O(k^2),\quad B_0=O(\log d).
$$
Indeed the log of $b$ at unit radii is $d[-\log a_k+(a_k-1)/a_k]=o(1)$, and $\kappa_k=O(\log d)$. The scalar remainder is bounded by $C\sqrt d|\kappa_k\chi|^3$ in Frobenius norm and the matrix remainder by $C k^2(\log d)|\kappa_k\chi|^2$. Both have the asserted order. The exceptional probabilities for radii and overlaps are at most $\exp(-\Omega((\log d)^2))$ by exponential tails for the gamma averages and $\Pr(|V_i^*V_j|>s)=(1-s^2)^{d-1}$ for $0\le s\le1$. The original expression has fourth moment of Frobenius norm at most polynomial in $d$, by the likelihood moments and Gaussian moments of $W$. The replacement is bounded by a polynomial even at exceptional angles, by the radius cutoff. Cauchy–Schwarz therefore absorbs both tails.

At fixed radii and directions put $P_i=P_{V_i}$. Averaging over the independent phases gives
$$
 \begin{aligned}
 \mathbb E_\phi\chi&=0,&
 \mathbb E_\phi\chi^2&=\sum_{i\ne j}R_i^2R_j^2\operatorname{tr}(P_iP_j),\\
 \mathbb E_\phi WW^*&=\sum_i R_i^2P_i,&
 \mathbb E_\phi\chi WW^*&=\sum_{i\ne j}R_i^2R_j^2 P_iP_j.
 \end{aligned}
$$
Only terms with balanced phase powers survive. In particular the conditional expectation of (9) is affine in each individual projector. The radius cutoff preserves this property. Any one of the projections $Q_2,\dots,Q_k$ kills that expectation. Applying the contractions to the error proves (8). Since $\sum_{k\ge2}{m-1\choose k-1}(2/d)^{k-1}\le e^{2m/d}$, the small terms in (6) contribute at most $d^{-2+o(1)}$. This proves Proposition 4.

## 5. Repairing the marginals exactly

Approximate equality of marginals alone need not give a parent. Here the total squared error allows a repair in which positivity holds for every one of the $d^m$ outcomes.

For fixed bases write
$$
 E_{ja}=M_{ja}-T(u_{ja}),\quad
 \bar E=d^{-1}\sum_a E_{ja}=\mathbb E_x f_x-I .
$$
The last quantity is the same for all $j$. By (5) and Markov's inequality, with probability tending to one,
$$
 \sum_{j,a}\|E_{ja}\|_F^2\le d^{1/4} .                            \tag{10}
$$
Indeed the expectation is at most $md\,d^{-2+o(1)}=d^{o(1)}$. Fix bases satisfying (10). Then $\|\bar E\|_F\le d^{-3/8}$ by Jensen's inequality for any single setting. Set aside a list $\mathcal B$ of settings having at least one $\|E_{ja}\|_F>d^{-1/8}$. Its length is at most $d^{1/2}=o(m)$. Write $\mathcal A$ for the remaining settings and $f'_x$ for the average of $f_x$ over the independent labels in $\mathcal B$. In what follows $x$ ranges only over the labels in $\mathcal A$.

Fix $0<\epsilon<1$. First consider the signed density
$$
 (1-\epsilon)f'_x+\epsilon I-(1-\epsilon)\bar E+S_x,\qquad
 S_x=-(1-\epsilon)\sum_{j\in\mathcal A}(E_{j,x_j}-\bar E).           \tag{11}
$$
Its mean is $I$ and its conditional means are $d A_{ja}((1-\epsilon)t)$. It is positive except possibly where $\|S_x\|_F>\epsilon/4$, for large enough $d$.

The summands $Z_j$ of $S_x$ are independent centered Hermitian matrices under the uniform label law, with
$$
 \|Z_j\|_F\le L_0=2d^{-1/8},\qquad
 \sum_j\mathbb E_x\|Z_j\|_F^2\le V_0=d^{-3/4}.
$$
The second inequality uses centering and (10). Regard Hermitian matrices as a real Hilbert space and expand $\langle S_x,S_x\rangle^{20}$. A term with a singleton index has zero expectation. For a pattern with $h$ distinct indices each appearing at least twice, bound inner products by products of norms. Bound powers beyond two by $L_0$ and sum the remaining expected squares using $V_0$. There are only a fixed number of patterns. Hence
$$
 \mathbb E_x\|S_x\|_F^{40}\le C\sum_{h=1}^{20} L_0^{40-2h} V_0^h
       =O(d^{-5}).                                                \tag{12}
$$

Let $D_x=S_x\mathbf1_{\{\|S_x\|_F>\epsilon/4\}}$, $D_0=\mathbb E_xD_x$ and $D_{ja}=\mathbb E_x[D_x\mid x_j=a]$. In (11) replace $S_x$ by
$$
 S_x-D_x+D_0+\sum_{j\in\mathcal A}(D_{j,x_j}-D_0).                \tag{13}
$$
The removed term and its replacement have identical conditional means in every position by independence. Also $\mathbb E_x\|D_x\|_F=O_\epsilon(d^{-5})$ by (12), and conditioning on one outcome raises this bound by at most a factor $d$. Thus the part added back in (13) has uniform norm $O_\epsilon(md\, d^{-5})=o(1)$. The retained part has norm at most $\epsilon/4$. Along with $\|\bar E\|_F=o(1)$ and positivity of $f'_x$, this proves positivity for every label tuple, since operator norm is bounded by Frobenius norm. Dividing the new density by $d^{|\mathcal A|}$ gives a parent at visibility $s=(1-\epsilon)t$ on $\mathcal A$.

Finally mix this parent with the individual ideal measurements on $\mathcal B$. Give the parent probability $1/(1+s|\mathcal B|)$ and each individual measurement probability $s/(1+s|\mathcal B|)$. Fill in unspecified settings with independent uniform outcomes. This is a joint simulation at common visibility
$$
 v=\frac{s}{1+s|\mathcal B|}.
$$
As $m t\to z$ and $|\mathcal B|=o(m)$, we obtain $m\tau\ge(1-\epsilon)z-o(1)$ with probability tending to one. Taking fixed $\epsilon$ arbitrarily small and $z$ arbitrarily close to $z(c)$ proves the lower bound in (1). Equation (2) transfers it to $L$, completing the proof.

### A second repair using matrix square roots

The same conclusion follows from a compatibility criterion that does not count the labels. It can be useful when a few labels have very low probability. This alternative avoids the moment bound (12).

**Lemma 5.** Give each of finitely many settings an arbitrary finite probability distribution on its labels. Let $Z_j$ be a Hermitian matrix function of label $x_j$, with $\mathbb E Z_j=0$ and $Z_j\succeq-I/2$. Write $V_j=\mathbb E Z_j^2$. If
$$
                     \sum_j V_j\preceq I/16 ,
$$
then on the product of the label distributions there is a positive matrix density of mean $I$ whose conditional means are $I+Z_j$.

**Proof.** For each $j$ independently consider the continuous map on the order interval $0\preceq D\preceq8V_j$,
$$
 \Psi_j(D)=\mathbb E[(\sqrt{I+2Z_j+D}-I)^2].
$$
The square root exists by the lower bound on $Z_j$. Applying $(\sqrt{1+u}-1)^2\le u^2$ on $u\ge-1$ by spectral calculus gives
$$
 0\preceq\Psi_j(D)\preceq\mathbb E[(2Z_j+D)^2]=4V_j+D^2
 \preceq4V_j+D/2\preceq8V_j.
$$
Here $D\preceq I/2$. By the Brouwer fixed point theorem on the compact convex interval there is a fixed point $D_j$. Put $B_j=\sqrt{I+2Z_j+D_j}-I$. Then $\mathbb E B_j^2=D_j$ and taking expectations in $2B_j+B_j^2=2Z_j+D_j$ gives $\mathbb E B_j=0$. Use the density
$$
 H_x=\frac12\left[(I+\sum_j B_j)^2+I-\sum_j D_j\right].
$$
It is positive since $\sum_j D_j\preceq I/2$. Conditional averaging leaves $I+B_j+(B_j^2-D_j)/2=I+Z_j$ in position $j$, since all mixed products average to zero. This proves the lemma.

For the good settings in (10), apply the lemma to $Z_j=-2(1-\epsilon)(E_{j,x_j}-\bar E)/\epsilon$. Both the maximum individual operator norm and the sum of expected squares of Frobenius norms tend to zero, by the cutoff on individual errors and (10). The hypotheses hold for all large $d$. A repaired density is
$$
 (1-\epsilon) f'_x+\frac{\epsilon}{2}H_x+\frac{\epsilon}{2}I-(1-\epsilon)\bar E .
$$
The last two terms together are positive for large $d$. The conditional means are the same as in (11), giving the alternative proof.

## 6. Scope and replication

The threshold concerns a single shared isotropic state, independently sampled complex Haar bases and white noise. The proof establishes existence. It neither gives an efficient joint-measurement implementation nor specifies how many repetitions of a laboratory experiment are needed to estimate correlations. Its asymptotic constants are not finite-dimensional certificates. Corollary 2 distinguishes the first successful random prefix from the best possible choice of settings.

The accompanying Python program uses exact rational arithmetic to invert the changed Gaussian precision matrices and their principal covariance blocks, reconstruct the angular eigenvalues by Gram–Schmidt, and check a finite example of Lemma 5 with noncommuting Hermitian matrices and rare labels. In the last check the square-root equations are constructed in reverse, allowing every marginal and every positivity test to be exact. It also prints approximate constants $c_r$ by bisection. The Lean proofs verify the rational regression identity, the conditional linear and quadratic averages across finite independent rows and the scalar spectral inequality in Lemma 5. The analytic estimates and convergence statements are proved above.

## References

[1] H. M. Wiseman, S. J. Jones and A. C. Doherty, [Steering, Entanglement, Nonlocality, and the EPR Paradox](https://arxiv.org/abs/quant-ph/0612147), isotropic states, Eqs. (13)–(15).

[2] Xiapeng Huang, [The exact steering threshold of isotropic states in sufficiently large dimension](https://doi.org/10.5281/zenodo.25162834), Theorem 1 and §8. The [second version](https://doi.org/10.5281/zenodo.25527029) repeats the question in §8.

[3] Andreas Bluhm, Cécilia Lancien and Ion Nechita, [Random measurements are almost maximally incompatible](https://arxiv.org/abs/2507.20600v1), §5 and Conjecture 7.1.

[4] Jessica Bavaresco and coauthors, [Most incompatible measurements for robust steering tests](https://arxiv.org/abs/1704.02994v3), Tables I–II.

[5] Ma-Cheng Yang and Cong-Feng Qiao, [Witness High-Dimensional Quantum Steering via Majorization Lattice](https://arxiv.org/abs/2507.20950v2), Tables 1–2 and Figs. 1–2.

[6] Zixuan He, [A strict asymptotic compatibility gap for balanced Haar-random binary projective measurements](https://worldresearchstate.com/research/papers/WRS-P002901/v/1/), Theorem 1.

[7] Denis Titov, [A strict finite-setting gain in every finite dimension](https://github.com/DTitovAI/physics-commons-research/blob/af9415c0e8f88af5278ecbdca22102f6d13c46b2/pc-12419-visibility-gaps/dimensions.md), Physics Commons contribution 4405, Theorem.
