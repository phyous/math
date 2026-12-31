## Abstract

A hyperbolic black hole can support a growing scalar field at low temperature. We locate the first such instability for a conformally coupled test field in four spacetime dimensions, excluding the angular constant on finite-area horizons. In units of the massless black hole temperature, the transition for the hyperbolic plane lies between $0.38120563373$ and $0.38120563376$ for Neumann reflection, and between $0.00773275219$ and $0.00773275222$ for Dirichlet reflection. We certify both with rational enclosures. For arithmetic horizons we prove an equivalence. Either transition equals its plane value at every principal congruence level if and only if the classical weight-zero Selberg eigenvalue conjecture holds. Established eigenvalue bounds give unconditional intervals for all levels.

## The physical question

When does cooling a black hole allow a tiny field perturbation to grow exponentially? We look at a family in anti-de Sitter space where the horizon has constant negative curvature. At infinity the field can obey two different reflecting laws. We show that the choice shifts the onset temperature by a factor between $49.29$ and $49.31$ for the hyperbolic plane. Identifying points of that plane to make a finite-area surface can raise the onset. The issue is whether that surface admits an unusually slowly varying wave.

### Setup

Set the anti-de Sitter radius to one. Take the exterior $r>r_h$ with
$$
 ds^2=-f(r)\,dt^2+dr^2/f(r)+r^2 d\Sigma^2,\qquad
 f(r)=r^2-1-2M/r,\qquad 2M=r_h(r_h^2-1).
$$
Here $h=r_h^2>1/3$ ensures a simple outer horizon. This includes the regular exterior with negative mass parameter $1/3<h<1$. The temperature relative to its value $T_0=1/(2\pi)$ at $M=0$ is the strictly increasing function
$$
 \tau(h)=T/T_0=(3h-1)/(2\sqrt h).
$$
Use the complete curvature $-1$ hyperbolic plane $\Sigma=\mathbb H^2$ or its finite-area quotient by $\Gamma(N)$, $N\ge3$, the subgroup of integral determinant-one matrices congruent to the identity modulo $N$. For quotients **project away the angular constant at every radius**. This is an invariant subspace. Without the projection the Neumann problem already has a growing sector whenever $h<1$, as seen below.

Study $(\Box+2)\Phi=0$. Write $\psi=r\Phi$ and $d r_*/dr=1/f$, with $r_*=0$ at infinity. Use $\psi(0)=0$ for Dirichlet or $\partial_{r_*}\psi(0)=0$ for Neumann, with no boundary condition at the infinite end $r_*=-\infty$. On resolving the nonnegative angular Laplacian with spectral parameter $\lambda$, direct substitution gives $\partial_t^2\psi+H_\lambda\psi=0$ where
$$
 H_\lambda=-\partial_{r_*}^2+f\left(\frac{\lambda}{r^2}+\frac{2M}{r^3}\right).
$$
The $2$ in $f'/r$ cancels the conformal term. Each radial operator is the self-adjoint half-line Schrödinger operator with bounded real potential and the indicated regular endpoint law. The combined spatial operator is the direct integral over angular spectrum. It is bounded below uniformly in $\lambda\ge0$ at fixed $h$.

We call the exterior spectrally stable when this operator has no negative spectrum. A nonempty negative spectral band bounded away from zero gives square-integrable data with exponential growth by the spectral theorem, taking zero initial velocity and using $\cosh(t\sqrt{-H})$ there. The angular wave packet need not be an individual eigenfunction. We make no assertion of decay, nonlinear stability, or a final state.

## Reduction to a sharp threshold

Use $x=r_h/r$, $z=1-x$ and set
$$
 D=h-x^2+(1-h)x^3=z(a+bz+cz^2),\quad
 (a,b,c)=(3h-1,2-3h,h-1),\quad V=\lambda+(h-1)x.
$$
Then $d r_*=r_h\,dz/D$, and the spatial quadratic form multiplied by $r_h$ is
$$
 Q_{h,\lambda}(u)=\int_0^1 D|u'|^2+V|u|^2\,dz .
$$
Primes now indicate $z$ differentiation. The physical squared norm is $r_h\int |u|^2 dz/D$. Test on smooth functions vanishing near $z=0$ with $u(1)=0$ for Dirichlet, free at $1$ for the Neumann **form**. This is a form core by the half-line change of variables. Bounded smooth trials extending to $0$ can certify negativity too. Cut them off linearly in $\log z$ between $\delta^2$ and $\delta$, with zero below. The cutoff derivative cost is $O(1/|\log\delta|)$ since $D=O(z)$. The potentials converge and the derivative cross term tends to zero. Smooth the corners if needed.

For example, the Neumann trial $u=1$ gives $\lambda+(h-1)/2$. Even at $\lambda=1/4$ it gives $-1/200$ when $h=0.49$. Conversely $h\ge1-\lambda$ makes $V\ge0$.

**Threshold lemma.** For either boundary law and $\lambda\in[0,1/4]$ there is a critical $h_c(\lambda)$ with negative spectrum for $1/3<h<h_c(\lambda)$ and spectral stability at and above $h_c(\lambda)$. The same description for the full problem uses $\lambda_*=\inf\operatorname{spec}(-\Delta_\Sigma)$ on the chosen angular subspace. Moreover $h_c(\lambda)>h_c(1/4)$ whenever $\lambda<1/4$.

*Proof.* For fixed nonzero $u$, the derivative of $Q$ in $h$ is strictly positive,
$$
 A(u)=\int_0^1 (1-x^3)|u'|^2+x|u|^2\,dz.
$$
Thus existence of a negative test defines an open initial interval. Negativity near $1/3$ follows from the certificates below at $1/4$ and monotonicity in $\lambda$. Nonnegativity at the angular infimum suffices by integration. A negative test at the infimum stays negative on a neighborhood, which has nonzero spectral projection even if the infimum lies in continuous spectrum.

For strictness write $h_0=h_c(1/4)$, approach it from below by $h_j$, and choose negative tests $u_j$ normalized by $\int |u_j|^2 dz=1$. The identity
$$
 D=(h-1/3)(1-x^3)+(1-x)^2(1+2x)/3
$$
gives $A(u_j)\le1+(1-h_j-1/4)/(h_j-1/3)$, uniformly bounded for large $j$. Then
$$
 Q_{h_0,\lambda}(u_j)
 < (h_0-h_j)A(u_j)-(1/4-\lambda)<0
$$
eventually for any $\lambda<1/4$. This persists in some interval above $h_0$. This argument does not require a normalizable mode at threshold. $\square$

## Certified transitions

We use the regular horizon solution $u(0)=1$ of $(Du')'=Vu$. If $u>0$ throughout $[0,1]$, completing a square gives, for every form-core test $\phi$,
$$
 Q(\phi)=\int_0^1 D u^2|(\phi/u)'|^2 dz+
 \frac{D(1)u'(1)}{u(1)}|\phi(1)|^2.
$$
This proves stability for Dirichlet and for Neumann when $u'(1)\ge0$. If $u'(1)<0$ and $u>0$, the Neumann trial $u$ has $Q(u)=D(1)u(1)u'(1)<0$ after passing to the cutoff limit. If $u(1)<0$, the first zero $\xi$ is interior with $u'(\xi)<0$ by uniqueness at a regular point. Continue $u$ by zero to the right of $\xi$. Its form value is zero and its bilinear pairing with a nonnegative compactly supported bump $\phi$ about $\xi$ equals $D(\xi)u'(\xi)\phi(\xi)<0$ for $\phi(\xi)>0$. Adding a small positive multiple gives a negative Dirichlet trial, again valid by cutoff and smoothing.

These sign tests bracket $h_c$ without equating higher nodal solutions to onset. The following are strict enclosures. In each row the right endpoint is stable, with a strict sign margin preserved locally by continuous dependence of the regular solution. The left endpoint is unstable.

| Angular edge | Law | Lower $h$ | Upper $h$ |
|:---|:---|---:|---:|
| $1/4$ | Neumann | 0.51586390908 | 0.51586390909 |
| $1/4$ | Dirichlet | 0.33632298858 | 0.33632298859 |
| $975/4096$ | Neumann | 0.53743314332 | 0.53743314333 |
| $975/4096$ | Dirichlet | 0.33716487579 | 0.33716487580 |

| Angular edge | Law | Lower $\tau$ | Upper $\tau$ |
|:---|:---|---:|---:|
| $1/4$ | Neumann | 0.38120563373 | 0.38120563376 |
| $1/4$ | Dirichlet | 0.00773275219 | 0.00773275222 |
| $975/4096$ | Neumann | 0.41761071825 | 0.41761071828 |
| $975/4096$ | Dirichlet | 0.00989791542 | 0.00989791545 |

### How to reproduce the certificate

At a step starting at $z$ write $D(z+s)=\sum_{i=0}^3 d_i s^i$, $V(z+s)=v_0+v_1s$, and $u(z+\ell t)=\sum_{j\ge0} C_j t^j$, $0\le t\le1$, $C_{-1}=0$. At the horizon use $C_0=1$ and, for $j\ge0$,
$$
 a(j+1)^2 C_{j+1}
 =\ell[v_0-bj(j+1)] C_j
 +\ell^2[v_1-c(j-1)(j+1)] C_{j-1}.
$$
At regular points take $C_0=u(z)$, $C_1=\ell u'(z)$ and
$$
 \begin{aligned}
 d_0(j+2)(j+1) C_{j+2}
 ={}&-\ell d_1(j+1)^2 C_{j+1}\\
 &+\ell^2[v_0-d_2 j(j+1)] C_j\\
 &+\ell^3[v_1-d_3(j-1)(j+1)] C_{j-1}.
 \end{aligned}
$$
Both follow by coefficient matching. Halve $\ell$ from one until it fits and at the horizon
$$
 2\ell(|v_0|+|b|)+4\ell^2(|v_1|+|c|)\le a ,
$$
or at regular points
$$
 2\ell|d_1|+4\ell^2(|v_0|+|d_2|)+8\ell^3(|v_1|+|d_3|)\le d_0 .
$$
Put $B=\max(|C_0|,2|C_1|)$. Divide each recurrence by its leading factor and use induction to get $|C_j|\le B2^{-j}$. This also justifies local analytic existence including at the horizon. Taking slightly smaller steps gives uniform convergence in a neighborhood of each parameter, hence continuous dependence.

The replay carries every interval outward in integer units of $10^{-64}$ through degree $n=156$. Omitted tails for value and $t$ derivative are bounded by $B2^{-n}$ and $(n+2)B2^{-n}$ respectively. Each positivity claim on an entire step uses the lower bound from the constant plus all negative coefficient contributions minus the tail, or a negative derivative upper bound together with a positive final value. All eight endpoint sign intervals have width under $10^{-22}$. Temperature checks compare rational squares. The Lean companion verifies the denominator identity, horizon expansion, monotonicity integrand, square completion and two rational controls. The interval iteration and spectral argument are separate.

## The link to arithmetic

The positive Laplacian on $\mathbb H^2$ has continuous spectrum $[1/4,\infty)$. On the finite-area quotients the continuous spectrum has the same edge. Below it one must check both cuspidal and residual eigenvalues, the latter coming from poles of Eisenstein series.

For clarity, the residual issue for principal levels can be disposed of directly. The Eisenstein series at infinity, apart from harmless width normalization, sums $(y/|c w+d|^2)^s$ for $w=p+iy$ over primitive $(c,d)\equiv(0,1)\pmod N$. Indeed any such row completes to a matrix in $\Gamma(N)$ by shifting the top row by a multiple of it, and the ambiguity is the cusp stabilizer. Every other cusp is related by an integral determinant-one matrix normalizing $\Gamma(N)$. For $\Re s>1$, remove primitivity by Möbius inversion. Sum over integers $m\ge1$ coprime to $N$ with coefficients $\mu(m)m^{-2s}$, using all rows in the shifted class $(0,m^{-1})$ modulo $N$. For each of these finitely many classes the count up to $|cw+d|/\sqrt y\le R$ is $\pi R^2/N^2+O_{w,N}(R+1)$ by tiling with a fundamental parallelogram. Partial summation gives continuation to $\Re s>1/2$ with only a possible pole at $1$, with constant residue in $w$. The Möbius series there converges absolutely locally off the pole. Thus by the standard finite-area spectral decomposition [1], after removal of constants only cuspidal eigenvalues can lower the edge.

**Equivalence.** For either fixed reflecting law, equality of the critical temperature to the hyperbolic-plane value at every principal level $N\ge3$ is equivalent to the classical weight-zero Selberg conjecture that every congruence cusp eigenvalue is at least $1/4$.

Indeed a single lower eigenvalue raises the critical temperature strictly by the threshold lemma. In the reverse direction, congruence groups contain principal groups, so their scalar cusp forms lift to some principal level. For the usual character formulation a form on $\Gamma_0(N)$ with character is invariant on $\Gamma_1(N)$. Conversely, from a principal form $F$ at level $N$, $F(Nw)$ is invariant on $\Gamma_1(N^2)$ by conjugation, since the new matrix has entries $(a,Nb,c/N,d)$ in row order. It splits under the finite abelian group $\Gamma_0(N^2)/\Gamma_1(N^2)$ into characters. Dilation preserves the Laplace eigenvalue and maps rational cusps to rational cusps, preserving cuspidality. These arguments compare exact thresholds. Agreement to a fixed decimal accuracy would not imply the conjecture.

The mathematical release [2] proposes a real-place lower bound $1/4$ whose discrete-series alternative is impossible in weight zero. We use the classical Selberg statement as an explicit hypothesis for level independence. We have not verified a proof of that hypothesis in the release. Independently, the established $7/64$ exponent [3] gives
$$
 1/4-(7/64)^2=975/4096\ \le\lambda_*\le1/4 .
$$
Here a complementary-series parameter $\theta$ has eigenvalue $1/4-\theta^2$. Thus **every** such quotient transition is unconditionally between the plane lower bound and the corresponding $975/4096$ upper bound in the table.

## Context and limits

Negative-mass-parameter instability near extremality and its connection to scalar condensation were already studied [4,5]. In particular Belin, Maloney and Matsuura consider the angular spectral edge and numerically study normalizable modes, with emphasis on five spacetime dimensions. Morley, Winstanley and Taylor [6] give the same four-dimensional conformal radial operator and a Robin stability test. Their positive-potential argument after Eq. (3.15) must be restricted when extending to negative $M$. The horizon-side factor tends in sign to $\lambda+h-1$, which can be negative. The simple trial above verifies that this caveat can change the stability conclusion itself. Positive-mass decay results such as [7] concern a different range. The contributions here are the two validated four-dimensional thresholds and the arithmetic equivalence with the angular constant removed. The calculation concerns an ideal anti-de Sitter test-field model. It gives no onset temperature for observed astrophysical black holes.

## References

1. H. Iwaniec, [Spectral Methods of Automorphic Forms](https://bookstore.ams.org/gsm-53/), 2nd ed., AMS, 2002. Spectral decomposition on finite-area surfaces.
2. Anonymous, [Challenge.lean, ramanujan_selberg](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632), [classical forms clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31131) and [real-place condition](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006). Statement used conditionally.
3. V. Blomer and F. Brumley, [On the Ramanujan conjecture over number fields](https://arxiv.org/abs/1003.0559), Theorem 1.
4. Ó. J. C. Dias, R. Monteiro, H. S. Reall and J. E. Santos, [A scalar field condensation instability of rotating anti-de Sitter black holes](https://arxiv.org/abs/1007.3745), §3.
5. A. Belin, A. Maloney and S. Matsuura, [Holographic Phases of Rényi Entropies](https://arxiv.org/abs/1306.2640), §§3,5.
6. T. Morley, E. Winstanley and P. Taylor, [Vacuum polarization on topological black holes with Robin boundary conditions](https://arxiv.org/abs/2010.01562), §§II–III.
7. O. Salter Fitz-Gibbon, [The Klein–Gordon equation on the hyperboloidal anti-de Sitter Schwarzschild black hole](https://arxiv.org/abs/1903.11628), abstract and §1.
