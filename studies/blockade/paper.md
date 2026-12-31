## Abstract

A forward-scattering approximation compresses the dynamics of a constrained quantum spin chain to a single path through configuration space. Pandey and Bar Lev recently mapped its forward hopping strengths to a classical gas of rods. They asked whether the mapping also determines leakage from the path. We give a finite recursion and an analytic leakage profile for both open and periodic PXP chains. At any fixed interior fraction of flipped spins, the squared norm lost from the path under one Hamiltonian action grows linearly with system size. Its ratio to the squared ideal backward step falls as the inverse size. We prove strict positivity using two local arrangements with equal path weights and different backward amplitudes. This calculation determines the instantaneous coupling to omitted states. Long-time return probabilities also depend on their subsequent dynamics.

**Reproduction.** Denis Titov already reported the same bulk leakage law for [both boundary conditions](https://github.com/DTitovAI/physics-commons-research/blob/563d525fde30008ce2590d627c0d23825837d576/pc-352-bulk-leakage/proof.md) and the [two endpoint constants](https://github.com/DTitovAI/physics-commons-research/blob/7ba8e5e2f10f3a188b8cf7e97a592d9479ac8ac5/proposal-4132-open-pxp/proof.md). We located those public proofs in a later search. We retain our calculation for comparison and exclude this result from the discovery count.

## Problem and main result

Let $L=2M$ sites carry binary spins, with adjacent ones forbidden. The Hamiltonian is

$$H=\sum_i P_{i-1}X_iP_{i+1},$$

where $P$ projects onto zero and $X$ flips a bit. Use either open ends, with missing projectors equal to one, or a ring. The starting state is $1010\cdots10$. Write $H=H^++H^-$ for steps increasing and decreasing the number of sites different from this initial configuration. Set

$$
v_n=\frac{(H^+)^n v_0}{\|(H^+)^n v_0\|},\qquad
H^+v_n=\beta_n v_{n+1},\qquad
\Pi=\sum_{n=0}^{L}|v_n\rangle\langle v_n|,
$$

with $\beta_{-1}=\beta_L=0$. The squared leakage is

$$
E_n=\|(1-\Pi)Hv_n\|^2
=\|H^-v_n-\beta_{n-1}v_{n-1}\|^2 .
$$

The term involving $v_{-1}$ is interpreted as zero. This is the single-step error of Turner et al., with $j=n+1$ in their equation (18). The vectors omitted from different steps have distinct Hamming distances, so for any coefficients $c_n$,

$$
\left\|(1-\Pi)H\sum_n c_n v_n\right\|^2=\sum_n |c_n|^2 E_n.
$$

Thus the $E_n$ are also the squared singular values of the coupling out of the retained subspace, with zeros included.

**Theorem.** Let $\rho=n/L$ stay in a compact subinterval of $(0,1)$. For either boundary condition,

$$
E_n=L e(\rho)+O(1),\qquad
\frac{E_n}{\beta_{n-1}^2}=\frac{e(\rho)}{L b(\rho)}+O(L^{-2}).
$$

The functions $e,b$ below are real analytic and strictly positive. In particular every normalized superposition supported in a fixed interior band has leakage norm of order $\sqrt L$. At half distance we obtain $e(1/2)\simeq0.00763486$ and $e(1/2)/b(1/2)\simeq0.0845495$.

### Evaluating the answer

Write $p_j$ for the coefficient of $t^j$ in $\sec t+\tan t$. Choose $x,y>0$ so that the following probabilities sum to one and give density $\rho$:

$$
a_0=x,\qquad a_r=p_{2r-1}^2 x^r y^{2r-1}\quad(r\ge1).
$$

Type 0 is a vacant cell with length $l_0=1$ and flip count $f_0=0$. Type $r\ge1$ has $l_r=r$ and $f_r=2r-1$. Put

$$
m=\sum_r l_r a_r,\quad
\rho=\frac{\sum_r f_r a_r}{2m},\quad
\kappa=\frac{\sum_r(f_r-2\rho l_r)^2a_r}{2m}.
$$

Then

$$
\begin{aligned}
b&=\rho^2/y,\\
d&=\frac{x-a_1-(m-1)+(1-x)^2}{2m},\\
e&=\frac{2\rho-\rho^2/\kappa}{y}-d.
\end{aligned}
$$

A direct lower bound, useful in the presence of numerical cancellation, is

$$e\ \ge\ \frac{y x^3 a_1^2}{180 m}>0.$$

## Counting the error in a finite chain

We recall the path-counting construction of Pandey and Bar Lev. For a set $S$ of $n$ flipped sites, let $\phi(S)$ be the fraction of the $n!$ orders which respect the blockade. A flipped even site must have both its odd neighbors flipped first, except for a missing neighbor at an open end. Within each maximal run of flipped sites the flip times must therefore alternate up and down. For a run of length $j$ the probability is $p_j$ by the alternating-permutation generating function. Relative orders in distinct runs are independent. Thus $\phi$ is the product of the run probabilities, except for the fully flipped ring, which we never need for the bulk limit. Write $Z_n=\sum_{|S|=n}\phi(S)^2$. The amplitude in $v_n$ is $\phi(S)/\sqrt{Z_n}$ and

$$\beta_n^2=(n+1)^2 Z_{n+1}/Z_n.$$

Pair each odd site with the next even one. A run of $2r-1$ sites, plus the unflipped even site following it, occupies $r$ cells and forms a bulk rod. At the right edge of an open chain a run that reaches the last site has $2r$ flipped sites and forms a terminal rod. The remaining cells are vacancies. The local weights are exactly the probabilities squared. Define

$$
W=\sum_{r\ge1}p_{2r-1}^2 x^r y^{2r-1},\qquad
A=x+W,\qquad
T=1+\sum_{r\ge1}p_{2r}^2 x^r y^{2r}.
$$

Here $x,y$ can first be treated as formal variables. Open-chain $Z_n$ is the coefficient $[x^M y^n]T/(1-A)$. On the labeled ring at $n<L$ the generating function is $xA_x/(1-A)$, since an ordered sequence of $k$ tiles must be weighted by $M/k$ to remove the marked tile boundary and allow every origin. This count includes words with rotational periods.

The commutator identity of Turner et al. gives

$$
E_n=\beta_n^2-\beta_{n-1}^2-\langle D\rangle_n,\qquad
D=[H^-,H^+] .
$$

Here $\langle\cdot\rangle_n$ denotes the expectation in $v_n$. Indeed $D$ is diagonal. Terms at distance two or more commute, while mixed forward and backward flips at neighboring sites attempt either two fillings or two emptyings, giving zero in both orders on the allowed states. The diagonal equals the number of forward moves minus the number of backward moves.

The rod statistics for this observable are simple.

- Each vacancy admits a forward flip of its odd site.
- A bulk rod admits a forward flip of its trailing even site exactly when the next tile is a rod or the chain ends there.
- Every already flipped even site can be undone. A flipped odd site can be undone precisely when it is a one-cell bulk rod.

In particular an interior pair of successive bulk rods contributes one additional move. Set

$$K=x-p_1^2xy-\sum_{r\ge1}(r-1)p_{2r-1}^2 x^r y^{2r-1}.$$

Marking a tile or an adjacent pair, and accounting for the terminal rod, gives the exact open generating function for $Z_n\langle D\rangle_n$,

$$
G_D=\frac{(K+W^2)T}{(1-A)^2}
+\frac{WT-xT_x}{1-A}.
$$

The term $WT$ includes the last bulk rod when followed by a terminal rod or the end. For a ring with at least two tiles the weighted numerator is

$$ M[x^M y^n]\frac{K+W^2}{1-A}.$$

Indeed marking a tile or pair cancels the factor $1/k$ for a cyclic word. The formula applies for $n\le L-3$ with $L\ge4$, which suffices here. Exceptional top shells can simply be enumerated separately. These coefficient formulas and the adjacent $Z$ ratios determine the error with polynomial arithmetic cost.

## Thermodynamic limit

For fixed $y>0$, take $x=x(y)$ to be the unique positive solution to $A=1$. The series converge for $xy^2<v_c=(\pi/2)^4$, because the nearest poles of the trigonometric functions give $p_{2r-1}^2v_c^r\to4$ and bounded $p_{2r}^2v_c^r$. At the boundary $W$ diverges, so the solution is interior. Differentiating $\sum a_r=1$ in $\log y$ gives

$$\frac{d\log x}{d\log y}=-2\rho,\qquad
\frac{d\rho}{d\log y}=\kappa>0.$$

The second identity follows by differentiating the mean flip count divided by twice the mean length. Vacancy and unit rod already ensure positive variance. At $y\to0$ the vacancy probability tends to one. At $y\to\infty$, $xy^2\to v_c$, otherwise $A$ could not equal one. The mean length diverges as the mass escapes every finite set of tile types. Since $2\rho=2-(1+x)/m$, the density runs from zero to one.

We detail the precision of the coefficient estimate because two terms of size $L^2$ are subtracted. At the saddle $(x,y)$ corresponding to $n/L$,

$$
Z_n=\frac{g(\rho)\exp(L s(\rho))}{\sqrt{2\pi L\kappa}}
\left(1+\frac{g_1(\rho)}L+O(L^{-2})\right),
\qquad s=-\tfrac12\log x-\rho\log y,
$$

where $g=T/m$ for the open chain and $g=1$ on the ring. The coefficients are analytic locally in $\rho$. To see this, first extract $x^M$ with the second argument $y e^{it}$. At $t=0$ the nearest pole is simple. On $|x'|\le x$, $|y'|=y$, equality $A(x',y')=1$ requires equality in the triangle bound and alignment of every term with the positive real axis. The vacancy and unit rod force both phases to be zero. Thus away from $t=0$ the extraction contour can be enlarged by a fixed amount, giving an exponentially smaller contribution. Near zero the pole continues analytically and its residue gives $g\, x(y e^{it})^{-M}$ with the corresponding analytic continuation of $g$. The remaining integral has stationary phase at zero and real quadratic part $-L\kappa t^2/2$. On $|t|\le L^{-2/5}$ rescale by $\sqrt L$ and Taylor expand the analytic factors. Odd terms integrate to zero and the Gaussian moments give the expansion above, with the remainder bounded by integrating a polynomial times a Gaussian. The rest is exponentially small in $L^{1/5}$. All contour margins and derivative estimates can be chosen uniformly on a compact interior density interval.

As $s'=-\log y$, the adjacent ratio expansion yields $\beta_n^2=L^2 b(\rho)+L b_1(\rho)+O(1)$ for a smooth $b_1$. Hence $\beta_n^2-\beta_{n-1}^2=L b'(\rho)+O(1)$ with $b'=(2\rho-\rho^2/\kappa)/y$. In the open numerator the double pole contributes a leading factor $M/m$ times $K+W^2$ relative to $Z_n$. The single-pole remainder contributes $O(1)$. On the ring the displayed single pole times $M$ gives the same leading answer. Using $\sum_{r\ge1}(r-1)a_r=m-1$ proves $\langle D\rangle_n=Ld+O(1)$ and the profile formula.

## A local proof that the leakage survives

A difference of smooth terms need not be positive everywhere. To settle this, sample $S$ in shell $n-1$ with probability $\phi(S)^2/Z_{n-1}$. Define

$$
R(S)=\sum_{i\,\mathrm{forward\ at}\, S}
\frac{\phi(S\cup\{i\})}{\phi(S)} .
$$

The components of $H^-v_n$ in this shell are $\phi(S) R(S)/\sqrt{Z_n}$. Projection onto $v_{n-1}$ subtracts the weighted mean of $R$, giving the exact variance identity

$$E_n=(Z_{n-1}/Z_n)\operatorname{Var}(R).$$

Let $V$ denote a vacancy and $B$ a one-cell bulk rod. The two five-cell patterns

$$VBBVV,\qquad VBVBV$$

have equal weights and the same flip count. The vacancies at both ends isolate the contributions to $R$. Each vacancy allows an odd-site flip of ratio one. Only the first pattern allows joining the adjacent unit rods, with ratio $p_3/p_1^2=1/3$. Thus changing the pattern changes $R$ by exactly $1/3$.

Group possible starts into five residue classes modulo five, omitting wrapping blocks. Within one class the intervals are disjoint. Condition on which intervals have either pattern and on all other tiles. Choices in the marked blocks are independent fair coins. Each contributes $1/36$ to the conditional variance. Summing the five lower bounds on the unconditional variance gives $5\operatorname{Var}(R)\ge\mathbb E[\#\text{marked starts}]/36$.

The expected count divided by $M$ tends to $2x^3 a_1^2/m$. For the open chain this follows by inserting the marked word, giving numerator $2x^5y^2T/(1-A)^2$. For the ring use $M$ choices of start and numerator $2M x^5 y^2/(1-A)$ before omitting the at most four wrapping starts. Apply the same pole calculation at shell $n-1$. Since $Z_{n-1}/Z_n\to y$ along any sequence tending to density $\rho$, and $L=2M$, this gives the stated bound.

## Two different edge laws

After taking the bulk limit, the relative coefficient $e/b$ has the asymptotics

$$
\frac e b\sim\frac89\rho^2\quad(\rho\downarrow0),\qquad
\frac e b\longrightarrow
8\!\sum_{\substack{k,j\ge3\\k,j\ \mathrm{odd}}}\frac1{k^2j^2-1}
\simeq0.43866808\quad(\rho\uparrow1).
$$

For details set $v=xy^2$, $P(v)=\sum_{r\ge1}p_{2r-1}^2v^r$. Then $y=(P+\sqrt{P^2+4v})/2$ and $m=x+vP'/y$. At the dilute end put $u=\sqrt v$. Substituting $P=v+v^2/9+4v^3/225+O(v^4)$ gives $\rho=u/2+O(u^2)$, $b=u/4+O(u^2)$ and

$$
b'(\rho)=\tfrac12-u+u^2-\tfrac{53}{72}u^3+O(u^4),\qquad
d=\tfrac12-u+u^2-\tfrac{57}{72}u^3+O(u^4).
$$

At the other end put $t=1-v/v_c$. The odd-pole expansion of $\tan$ gives $p_{2r-1}^2v_c^r=4(\sum_{k\text{ odd}\ge1} k^{-2r})^2$. Thus $P=4/t+B+O(t)$ with analytic regular part. Its constant is $B=-2+4U$ where $U$ is the double sum without the factor eight above. This follows by summing the geometric series for all pairs other than $(1,1)$ and using $\sum_{k\text{ odd}\ge3}(k^2-1)^{-1}=1/4$. Substitution gives $\rho=1-t/2-(1/2+B/8)t^2+O(t^3)$, $b=t/4-(1/4+B/16)t^2+O(t^3)$ and $d=-1/2+t+O(t^2)$. Hence $b'-d=(1+B/2)t+O(t^2)$, proving the result. These are successive limits. They do not control a fixed number of spins from the end as $L$ grows.

## Numerical checks and interpretation

| Fraction flipped | Predicted $e$ | Exact recursion $E_n/L$, $L=64$ | $L=192$ |
|---:|---:|---:|---:|
| 0.125 | 0.000799 | 0.000723 | 0.000773 |
| 0.250 | 0.004654 | 0.004568 | 0.004626 |
| 0.500 | 0.007635 | 0.008487 | 0.007924 |
| 0.750 | 0.006525 | 0.007572 | 0.006872 |
| 0.875 | 0.010096 | 0.011087 | 0.010429 |

The replay uses integer weights before normalizing. It compares the tilings with direct bit flips and backward-state projections through 18 sites, including periodic bulk shells. Endpoint checks separately remove the leading pole before numerical summation. Lean checks the fair-choice variance identity for arbitrary numbers of slots, a finite counting identity for bulk tiles and a dilute expansion subtraction. The asymptotic derivation is a written proof.

The profile quantifies an error of the unmodified model. For fixed length and normalized state $\psi$ in the retained space, the probability to leave it at short time $t$ is $t^2\|(1-\Pi)H\psi\|^2+O(t^3)$. This expansion alone is not uniform in length. Interference, returns from outside the subspace and the motion within it all matter at a full revival time.

## References and comparison

- C. J. Turner et al., [Quantum scarred eigenstates in a Rydberg atom chain](https://arxiv.org/abs/1806.10933), equation (18), Appendix B and Figure 11. They give the commutator identity and numerical relative-error scaling. The dilute law here supplies a coefficient in the stated order of limits.
- S. Choi et al., [Emergent SU(2) dynamics and perfect quantum many-body scars](https://arxiv.org/abs/1812.05561), supplement, discussion of the first forward-scattering error and Hamiltonian deformations.
- S. Pandey and Y. Bar Lev, [Exact solution of the forward-scattering approximation for the PXP model](https://arxiv.org/abs/2611.36263v2), equations (6)–(14), supplemental §S1 and closing discussion. Their path gas and hopping law are the input. We derive the backward leakage asked about there, including a positive bulk profile, cyclic extension and edge laws.
