## Abstract

In a recent numerical study of gravity-capillary standing waves, one of four expected small-amplitude resonant sign choices was missing. We recover its expansion to arbitrary formal order, identify a sign obstruction to finding it by positive-height continuation, and compute the solution in truncated Fourier systems. For a positive fundamental coefficient $\epsilon$ the surface height at the specified origin is $-0.35078422\epsilon+O(\epsilon^2)$. After translation and passage through zero this is the local continuation of a branch already computed by Guan. We claim no additional family of physically distinct waves. The key to the formal result is a proof that only three absolute Fourier modes on the entire rectangular lattice have frequencies rationally related to the fundamental. We prove this both for the published $1:2:3$ geometry and for a second, $1:3:4$ geometry. Existence of smooth small-amplitude solutions of the infinite system remains open here.

## The missing orientation

In [1, (4.8), (4.11) and Fig. 26], Guan located an exact resonance involving three deep-water standing modes. For the amplitudes of the second and third modes relative to the first, the reported limits were approximately $(-0.75,0.6)$, $(0.75,0.6)$ and $(0.75,-0.6)$. The study reports no small solution with both ratios negative. A fourth computed branch had vanishing ratios. Our question concerns the fully mixed waves only.

At a fixed origin, the three modes can all have crests, or the last two can both have troughs. The second arrangement pulls the surface below the waterline at that point, even as the first component reaches its crest. This matters if one uses $H=\eta(0,0,0)$ as a continuation coordinate, as in [1, (3.32)]. We will show why a search requiring both $\epsilon>0$ and $H>0$ misses exactly this orientation near zero. We have no information on the signs or starting points actually tried by the author.

## Geometry and an exact test

Use the dimensionless units of [1]. For a horizontal wavevector of length $K$, the linear frequency is $\omega(K)=\sqrt{K+K^3}$. Seek positive $k,l$ such that
$$
 (k,l),\quad (ak,bl),\quad ((a+1)k,(b+1)l)
$$
have frequencies in ratio $1:g:(g+1)$ respectively. The spatial periods are $2\pi/k,2\pi/l$ when $a,b$ are integer. In the geometric test allow real $0<a<b$ and $g>1$. Define
$$
 R=\sqrt{k^2+l^2},\quad p=\frac{R^2}{1+R^2},\quad u=\frac{l^2}{R^2},\quad
 f_p(r)=\frac{\omega(rR)^2}{\omega(R)^2}=r+p(r^3-r).
$$
Let $\rho=f_p^{-1}(g^2)$ and $\sigma=f_p^{-1}((g+1)^2)$ on the positive axis. Then
$$
 p=\frac{g^2-\rho}{\rho^3-\rho},\qquad
 u=\frac{\rho^2-a^2}{b^2-a^2},\qquad
 \sigma^2=A_0+B_0\rho^2,\quad
 A_0=1+\frac{2ab}{a+b},\quad B_0=1+\frac{2}{a+b}.
$$
The last equality follows by eliminating $u$ from the lengths.

**Proposition 1.** There is at most one such pair $(k,l)$. There is one precisely when
$$
 I=(\max(a,g^{2/3}),\min(b,g^2))
$$
is nonempty and the continuous endpoint values of
$F(\rho)=\sigma^2/\rho^2-B_0-A_0/\rho^2$
are strictly negative at the left and strictly positive at the right. Here $p$ and then $\sigma$ are functions of $\rho$ as above.

Indeed $0<p,u<1$ gives $I$. At fixed target frequency ratio, implicit differentiation gives
$$
 -\frac{d\log r^2}{dp}=\frac{2(r^2-1)}{1+p(3r^2-1)} .
$$
For $r>1$ this is positive and strictly increasing in $r$. Since $\sigma>\rho$, their squared ratio decreases with $p$ and increases with $\rho$. The last term of $F$ also increases with $\rho$. The endpoint test follows, with equality excluded since an axis vanishes or the scale degenerates. At an endpoint $x=a$ or $b$ lying in the allowed closed scale range, the prescribed third length ratio becomes $x+1$ and the sign reduces to the sign of
$$
 (g+1)^2-f_p(x+1)=\frac{(2g+3)x-g(3g+2)}{x-1}.
$$

Both $(a,b,g)=(2,4,2)$ and $(3,5,3)$ pass this strict test. We henceforth consider just these two cases.

## Excluding every further rational frequency

**Proposition 2.** Among the nonzero lattice vectors $(mk,nl)$, only the three stated absolute index pairs have frequency a rational multiple of $\omega(R)$. Sign reflections are allowed.

For any integers $m,n$ write the squared relative length as
$$
 Y=A+B\rho^2,\qquad
 A=\frac{b^2m^2-a^2n^2}{b^2-a^2},\qquad
 B=\frac{n^2-m^2}{b^2-a^2}.
$$
If $q$ is its frequency ratio, then substituting for $p$ in $Y(1-p+pY)^2=q^4$ gives a zero at $x=\rho$ of
$$
 P_{A,B,q}(x)=(A+Bx^2)
 [x^3-g^2+(g^2-x)(A+Bx^2)]^2-q^4(x^3-x)^2 .
$$
For the third mode $P_{A_0,B_0,g+1}$ has degree eight. Its monic normalizations for $g=2,3$ respectively are
$$
 \begin{aligned}
 &x^8-32x^7-266x^6-504x^5+3003x^4\\
 &\qquad-1848x^3+3626x^2-1936x+2816,\\
 &x^8-90x^7-1210x^6-2322x^5+26904x^4\\
 &\qquad-12654x^3+62490x^2-19494x+69255.
 \end{aligned}
$$
Both are irreducible over the rationals. A short finite certificate is to reduce the two monic polynomials respectively modulo 19 and 11. For each degree $d=1,\ldots,4$, loop over the $p_0^d$ vectors of coefficients modulo the chosen prime $p_0$. Append a leading 1, divide the displayed polynomial by this candidate and test the low $d$ entries of the remainder. None of 137,560 and 16,104 trials respectively gives zero, as reproduced by the included integer checker. Any proper factorization would have a monic factor of degree at most four.

For rational $q$, the polynomial $P_{A,B,q}$ consequently vanishes identically or is proportional to the third-mode polynomial. In the latter case, consider the ratios of coefficients of powers $7:8$ and $1:0$. These are
$$
 \frac{2Bg^2}{1-B},\qquad \frac{-2A}{g^2(A-1)} .
$$
Their denominators are nonzero since the third-mode constant and leading coefficients are nonzero. These ratios determine $B$ and $A$, giving the third mode. If the polynomial is zero, the leading and constant coefficients force $A,B$ to lie in $\{0,1\}$. The choice $(1,1)$ fails at $x=1$. The others give $Y=0,1,\rho^2$, accounting for the mean and the first two modes. Since $m^2=A+a^2B$ and $n^2=A+b^2B$, this proves the assertion on the entire lattice.

There is also a crude detuning bound. For $M=1+|m|+|n|+|h|$ and integer $h$, the number
$Y(1-p+pY)^2-h^4$ belongs to the fixed degree-eight field generated by $\rho$. Multiplying by one fixed positive integer clears denominators to make an algebraic integer, since the expression is a polynomial in $m,n,h$ with fixed algebraic coefficients. Each other conjugate is $O(M^6)$. For a nonzero value the absolute norm of the cleared number is at least one, hence the physical value is bounded below in magnitude by $cM^{-42}$ with $c>0$. Factoring out $f_p(\sqrt{Y})+h^2=O(M^3)$ gives
$$
 |f_p(\sqrt{Y})-h^2|\ge c'M^{-45}
$$
away from the listed resonances and the static mean. This estimate concerns the linear frequencies at zero amplitude only.

## Nonlinear projection

Let $\tau=\Omega t$. The bulk potential $\Phi$ is harmonic below the free surface $z=\eta$, with decaying velocity at depth. The surface conditions, with horizontal derivatives taken before evaluation at $z=\eta$, are
$$
 \begin{aligned}
 0&=\Omega\eta_\tau+\nabla\Phi\cdot\nabla\eta-\Phi_z,\\
 P(\tau)&=\Omega\Phi_\tau+\tfrac12(|\nabla\Phi|^2+\Phi_z^2)
       +\eta-\nabla\cdot\left(\frac{\nabla\eta}{\sqrt{1+|\nabla\eta|^2}}\right).
 \end{aligned}
$$
Here $P$ is a spatially uniform gauge term. Remove the horizontal mean of the elevation and work modulo spatial constants in the potential. Impose separate evenness in both horizontal coordinates and evenness of $\eta$, oddness of $\Phi$ in $\tau$ of period $2\pi$. One may also require that both spatial indices and the time index have the same parity, a symmetry preserved by these equations.

Write $D=|\nabla|$ for the Fourier multiplier by horizontal length, $\psi=\Phi|_{z=\eta}$ and $\langle\cdot\rangle$ for space-time average. In the Hamiltonian formulation used by [1], the action through degree three in the two fields is
$$
 \left\langle \Omega\psi\eta_\tau-
 \tfrac12(\eta^2+|\nabla\eta|^2+\psi D\psi)
 -\tfrac12\eta\big(|\nabla\psi|^2-(D\psi)^2\big)\right\rangle .
$$
For instance, expanding harmonic extension about $z=0$ gives the first correction to the flat normal velocity as $-D(\eta D\psi)-\nabla\cdot(\eta\nabla\psi)$. Pairing this with $\psi/2$ gives the cubic kinetic energy. The area term contributes no cubic.

Label the three modes by $i=1,g,g+1$ with spatial cosine products $X_i=\cos(m_i kx)\cos(n_i ly)$, lengths $K_i=R,\rho R,\sigma R$ and $\omega=\omega(R)$. Their leading fields and frequency shift are
$$
 \begin{aligned}
 \eta&=\epsilon\sum_i A_i X_i\cos(i\tau)+O(\epsilon^2),\\
 \psi&=-\epsilon\sum_i\frac{i\omega A_i}{K_i}X_i\sin(i\tau)+O(\epsilon^2),\\
 \Omega&=\omega+\epsilon s+O(\epsilon^2).
 \end{aligned}
$$
Here $i$ is a real integer index. The first-order fields lie in the kernel of the quadratic variation at $\omega$, so corrections at second order drop out of the cubic action. Its coefficient of $\epsilon^3$ is
$$
 s\sum_i d_i A_i^2 + \Gamma A_1 A_g A_{g+1},
 \qquad d_i=\frac{i^2\omega}{8K_i},
$$
where, taking $j,h$ to be the other two indices and $(e_1,e_g,e_{g+1})=(1,1,-1)$,
$$
 \Gamma=\frac{\omega^2}{64}
 \sum_i e_i jh\left(1-\frac{K_j^2+K_h^2-K_i^2}{2K_jK_h}\right).
$$
Indeed the spatial triple-product average is $1/16$, the temporal average of $\cos(i\tau)\sin(j\tau)\sin(h\tau)$ is $e_i/4$, and integration by parts replaces $\nabla X_j\cdot\nabla X_h$ paired with $X_i$ by $(K_j^2+K_h^2-K_i^2)X_j X_h/2$ under the same pairing. In the $1:2:3$ case the possible temporal product $1+1=2$ has zero spatial average since the second mode has transverse index 4. There are no other cubic terms on this kernel.

Vary the three $A_i$ before normalizing $A_1=1$. Reuse $B,C$ for the signed ratios $A_g,A_{g+1}$. The three equations are
$$
 2sd_1+\Gamma BC=0,\quad
 2sd_gB+\Gamma C=0,\quad
 2sd_{g+1}C+\Gamma B=0 .
$$
In each example $\Gamma<0$ by interval evaluation below. A fully mixed solution has $BC\ne0$, hence $s\ne0$. Multiplying the last two equations by $B,C$ and subtracting the first gives all four solutions
$$
 B=\pm\frac{\sqrt{\rho}}{g},\qquad
 C=\pm\frac{\sqrt{\sigma}}{g+1},\qquad
 s=-\frac{\Gamma BC}{2d_1}.
$$

**Proposition 3.** Each sign choice gives a unique formal series with that leading triad, fixing the fundamental elevation coefficient to be exactly $\epsilon$. For each fixed finite Fourier projection containing the three paired modes and preserving the above symmetries, with both fields retained at each nonstatic mode, these expansions correspond locally to actual analytic branches of the projected equations.

To see this, the linear block at a nonzero spatial length $K$ and time index $h>0$ has determinant proportional to $K(1+K^2)-h^2\omega^2$. For $h=0$ only elevation remains, with multiplier $1+K^2$. Proposition 2 leaves exactly three kernel directions after the symmetries and mean conditions. Split off those directions, using their elevation components as coordinates, and invert the linear operator on a complement into its range. The complement correction starts at $\epsilon^2$. Formal expansion of the harmonic extension is legitimate order by order: at each order use the Taylor expansion of the boundary value in $z$, subtract all terms involving already computed lower orders, and extend the remaining finite Fourier polynomial by factors $\exp(Kz)$. Thus every order involves finitely many divisions.

After division by $\epsilon^2$, the remaining projected equations at $\epsilon=0$ are exactly the three stationarity equations just derived. In relative increments $(u,v,w)=(\delta s/s,\delta B/B,\delta C/C)$ their linearization, after row scaling, is
$$
 (u-v-w,\ u+v-w,\ u-v+w).
$$
It is invertible. This solves successively for every higher coefficient in the three unknowns. In a fixed truncation one can use the analytic implicit function theorem twice, first on the complement and then on the divided system. For instance, use a finite bulk expansion in $\exp(Kz)$ and project the displayed surface equations. At leading order the change from bulk to surface potential is the identity plus quadratic terms, which change the quadratic forcing by a term in the linear range and leave the solvability conditions unchanged. All operations in the finite system are analytic near zero. The neighborhoods need not be uniform in the truncation.

## Predictions and sign convention

Values from rational bisection of the monic polynomials followed by outward interval arithmetic are rounded here.

| Quantity | $1:2:3$ | $1:3:4$ |
|:--|--:|--:|
| $k$ | 0.459181340363 | 0.326046767464 |
| $l$ | 0.145663738751 | 0.188853905855 |
| $\omega$ | 0.770405717658 | 0.655962001048 |
| $\Gamma$ | −0.035861599 | −0.039151252 |
| $\lvert B\rvert$ | 0.751280769 | 0.633179778 |
| $\lvert C\rvert$ | 0.599503451 | 0.535328741 |
| $s$ when both ratios are negative | 0.040398880 | 0.030491329 |
| $1-\lvert B\rvert-\lvert C\rvert$ | −0.350784220 | −0.168508519 |

The signs of $s$ reproduce the upshift for $(+,+)$ and downshifts for $(+,-),(-,+)$ at positive $\epsilon$ in [1]. Since $H/\epsilon=1+B+C+O(\epsilon)$, only $(-,-)$ has a negative limiting ratio of point height to fundamental. A computation can instead fix the fundamental Fourier coefficient and let the point height be an output.

The count is oriented. Translating $x$ by $\pi/k$ multiplies each leading mode by $(-1)^i$. The same wave has parameters
$$
 (-\epsilon,(-1)^{g+1}B,(-1)^{g+2}C,-s)
$$
at leading order about the shifted origin. In particular the $1:2:3$ negative-negative orientation at $\epsilon>0$ translates to the positive-negative orientation at $\epsilon<0$. The latter ratios are on a branch reported in [1]. Proposition 3 identifies its unique local formal and fixed-projection continuation through zero in this symmetry class.

## Numerical attempts to falsify the calculation

The first check recomputes the order-two forcing directly from the two bulk boundary conditions by sparse convolution. At all eight oriented solutions across the two geometries, the largest absolute kernel defect was below $1.5\times10^{-17}$ in floating point. After solving for the complementary second-order terms, substituting into the unexpanded equations at 64 points gave residual ratios between 7.98 and 8.02 when halving $\epsilon$ from 0.004 to 0.002 and again to 0.001, as expected for a cubic remainder. Using $k,l$ rounded to six decimals instead detunes the second frequency by about $5.2\times10^{-7}$ and $5.7\times10^{-7}$ respectively. Exact isolation applies to the ideal geometry.

A second check solves finite systems by iteration, retaining Fourier indices through $L(a+1,b+1,g+1)$ componentwise. At each step we invert the nonresonant blocks and use the three-variable leading Jacobian to update the kernel coordinates. The computation uses an oversampled Fourier grid, a sixth-order Taylor evaluation of vertical exponentials at the surface and the full curvature. Changing the oversampling factor from 4 to 6 and Taylor order from 6 to 9 at $L=2$ changes all four reported coordinates by less than $10^{-9}$. Independently, we test the unexpanded surface equations at 32 fresh pairs of points, differencing the dynamic equation at equal time to remove pressure. Here $\epsilon=0.001$ with both ratios negative and $S=(\Omega-\omega)/\epsilon$.

| $g$ | $L$ | $B$ | $C$ | $S$ | $H/\epsilon$ | Off-grid RMS |
|--:|--:|--:|--:|--:|--:|--:|
| 2 | 2 | −0.75118382 | −0.59898796 | 0.04033713 | −0.34918414 | $2.32\,10^{-9}$ |
| 2 | 4 | −0.751183805 | −0.59898795 | 0.04033713 | −0.34918319 | $9.25\,10^{-15}$ |
| 3 | 2 | −0.63287495 | −0.53469128 | 0.03035761 | −0.16632741 | $1.63\,10^{-9}$ |
| 3 | 4 | −0.63287495 | −0.53469128 | 0.03035761 | −0.16632716 | $1.70\,10^{-15}$ |

At $\epsilon=0.0005$ and $L=2$ the point-height ratios are −0.34998503 and −0.16741666. The code also checks the translated solutions at negative amplitude. The small residuals support continuation of these modes in finite systems. A proof of convergence or stability for the full water-wave problem would require further estimates, especially on small divisors at perturbed frequency.

## Reference

[1] X. Guan, [Three-dimensional gravity-capillary standing waves: computation, resonance and instability](https://doi.org/10.1017/jfm.2026.11815), *Journal of Fluid Mechanics* (2026). The [preprint](https://arxiv.org/abs/2512.11191v2) gives the underlying Hamiltonian and normal-velocity expansion in §2, the mixed-mode comparison at (54) and Fig. 27, and references to the Zakharov and Craig–Sulem formulations. The model, numerical $1:2:3$ geometry, three measured limiting ratios and prediction of four sign choices are prior work. Our contributions are the analytic isolation and sign tests, the formal and fixed-projection continuation arguments, and the quantitative checks including the $1:3:4$ example.
