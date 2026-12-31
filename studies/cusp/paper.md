## Abstract

On a finite-area surface with several narrowing ends, the continuous spectrum can set the onset of order in a real Ginzburg–Landau energy. We determine the leading energy, including its prefactor, on squarefree modular surfaces in a sector odd under one Atkin–Lehner involution. If this sector has no eigenvalue at or below $1/4$, tuning the quadratic coefficient to $1/4+\epsilon$ gives an energy gain asymptotic to
$2^{\omega(N)}\exp(B-h_*-\pi/\sqrt\epsilon)$.
Here $B$ comes from a critical cubic traveling front and $h_*$ from the scattering matrix. The leading profiles choose the character odd at **every** prime dividing $N$, even when only one odd symmetry is imposed. We establish the spectral premise at eight small levels, by a direct argument at level two and by a theorem of Huxley and Otal at levels 3, 5, 6, 7, 11, 14 and 15. The law is unconditional there. Level six has four ends and is the first of these where the choice of signs can be tested. Over the full squarefree family the law is conditional. It is equivalent to strict exclusion of small cusp eigenvalues, a consequence of two stated arithmetic hypotheses. The distance scale $\pi/\sqrt\epsilon$ is not new. Berestycki, Berestycki and Schweinsberg proved it for a related half-line problem, which confirmed a prediction of Derrida and Simon.

## The question and result

How does a pattern first appear when the lowest allowed frequency is the edge of a continuum? An ordinary isolated mode gives a power law. Here the ordered region can move far out along a cusp, where an entire circle occupies very little area. The position of that region determines an exponentially small energy. The geometry of the central part still affects the leading coefficient.

Take a squarefree integer $N>1$, a prime $q\mid N$, and
$X=X_0(N)=\Gamma_0(N)\backslash\mathbb H$ in curvature $-1$, allowing orbifold points. The group consists of integral determinant-one matrices whose lower left entry is divisible by $N$. We use real functions, unnormalized hyperbolic area, and positive Laplacian $\Delta$. In the closed sector $u\circ W_q=-u$ put
$$
 \begin{aligned}
 b&=1/4+\epsilon,\qquad R=\pi/\sqrt{\epsilon}\quad(\epsilon>0),\\
 F_b(u)&=\int_X (|\nabla u|^2-bu^2+u^4/2)\,dV,\\
 G(\epsilon)&=-\min_{u\in H^1\cap L^4} F_b(u).
 \end{aligned}
$$
The isometries $W_p$, $p\mid N$, act on the cusps by independently flipping one of $\omega(N)$ bits. Write $m=2^{\omega(N)}$, index the cusps by subsets $j$ of those primes starting from infinity, and write $\chi(j)=\prod_{p\in j}\chi_p$ for a sign character. Define
$$
 h_\chi=\log(4\pi)-\gamma-
 \sum_{p\mid N}\frac{\chi_p\sqrt p\log p}{1+\chi_p\sqrt p}.
$$
Here $\gamma$ is Euler's constant. The unique minimum $h_*$ belongs to $\chi_*$ with all signs negative, since $\sqrt p/(\sqrt p-1)>\sqrt p/(\sqrt p+1)$.

Let $U$ be the increasing solution, unique in the following normalization, of
$$
 \begin{gathered}
 U''-U'+U/4-U^3=0,\quad U(-\infty)=0,\quad U(+\infty)=1/2,\\
 e^{-s/2}U(s)=-s+B+o(1)\qquad(s\to-\infty).
 \end{gathered}
$$
We derive its existence below, without assuming a bifurcation theorem.

**Theorem 1.** Fix $(N,q)$. If the odd sector has no $L^2$ eigenvalue $\le1/4$, every family of minimizers $u_\epsilon$ satisfies, as $\epsilon\downarrow0$,
$$
 G(\epsilon)\sim m\,e^{B-h_*-R},\qquad
 \|u_\epsilon\|_2^2\sim \frac{R^3}{2\pi^2} G(\epsilon).
$$
In cusp coordinates of width one let $t=\log y$. Choosing one overall sign for each minimizer, on each bounded interval of $s$ we have
$$
 u_\epsilon(j,x,R+s)\longrightarrow \chi_*(j)U(s+B-h_*),
$$
uniformly in $s$ and the circle coordinate $x$. Only the leading profiles are asserted to have this symmetry. The constants in the proof may depend on $N$.

There are two other possibilities. If an eigenvalue lies below $1/4$, $G(0)>0$. If the bottom is an eigenvalue exactly at $1/4$, then
$$
 G(\epsilon)/\epsilon^2\ \longrightarrow\
 \max_{0\ne f\in\ker(\Delta-1/4)}
 \frac{\|f\|_2^4}{2\|f\|_4^4}
$$
in the same odd sector. Thus observing the mathematical limit would separate all three cases.

**Theorem 2.** The exponential law holds unconditionally for $N\in\{2,3,5,6,7,11,14,15\}$ and every prime $q\mid N$. It holds for all $(N,q)$ above if and only if every weight-zero trivial-character cuspidal eigenvalue on every squarefree level, including level one, is strictly greater than $1/4$.

## The linear ingredients

We recall the normalization to make the scattering shift reproducible. For $p\mid N$ set $M=N/p$, choose integers with $pad-Mbc=1$, and use
$$
 W_p=\frac{1}{\sqrt p}\begin{pmatrix}pa&b\\Nc&pd\end{pmatrix}.
$$
Here the matrix entries are local notation. These are the usual commuting involutions on the quotient. Indeed matrices of this shape for a fixed exact divisor of $N$ differ by left multiplication by $\Gamma_0(N)$, as seen by multiplying by the inverse. Right multiplication by the group preserves the shape. Products for coprime divisors have the product shape, and squaring gives an element of the group. For squarefree $N$ the cusps correspond to the divisors of $N$ by the gcd of a reduced denominator with $N$. One can see this by reducing the primitive first column modulo each $p\mid N$ and taking the two orbits of the upper triangular subgroup on nonzero columns there. The Chinese remainder theorem and lifting from $\mathrm{SL}_2(\mathbb Z/N)$ give the assertion, since matrices with the same first column differ on the right by a translation. The images of infinity under the products $W_j$ exhaust these cusps, with denominator gcd $N/\prod_{p\in j}p$. Transporting the coordinate at infinity gives width one in each cusp. There $dV=e^{-t}dx\,dt$ and the metric is $dt^2+e^{-2t}dx^2$.

We use standard finite-area spectral theory, as in [Iwaniec, *Spectral Methods of Automorphic Forms*](https://bookstore.ams.org/gsm-53/). The cuspidal spectrum is discrete with finite multiplicities, continuous spectrum starts at $1/4$ and remaining discrete states below that edge arise from residues. For the level-one Eisenstein series $E(z,s)$ use constant term
$y^s+\varphi(s)y^{1-s}$ with
$$
 \varphi(s)=\frac{\Lambda(2s-1)}{\Lambda(2s)},\qquad
 \Lambda(w)=\pi^{-w/2}\Gamma(w/2)\zeta(w).
$$
The functions $E(dz,s)$ for divisors $d$ of $N$ are permuted by $W_p$ toggling $p$ in $d$. For $d\mid M$, the point $d W_p z$ is equivalent to $dpz$ via the determinant-one matrix with rows $(a,db)$ and $(Mc/d,pd_0)$, where $d_0$ denotes the original lower-right parameter. The reverse toggle follows by squaring. Thus summing with signs and dividing by $\prod(1+\chi_p p^s)$ gives a generalized eigenfunction $E_\chi$ whose constant term in cusp $j$ is
$$
 \chi(j)\{y^s+\varphi_\chi(s)y^{1-s}\},\qquad
 \varphi_\chi(s)=\varphi(s)\prod_{p\mid N}
 \frac{1+\chi_p p^{1-s}}{1+\chi_p p^s}.
$$
These span the incoming channels. The denominators have no zeros for $\Re s>0$. In $\Re s>1/2$ the only pole is the constant residue at $s=1$ in the trivial character, absent here. On the line $s=1/2+ir$, the scattering factors have modulus one. Near zero write
$$
 \varphi_\chi(1/2+ir)=-\exp(i\delta_\chi(r)),\qquad
 \delta_\chi(r)=2h_\chi r+O(r^3).
$$
Indeed $\Lambda(1+z)=1/z+(\gamma-\log(4\pi))/2+O(z)$, and $\Lambda(z)=\Lambda(1-z)$. The level-one functional equation gives $E(z,1/2)=0$. Consequently $E_\chi$ is $O(r)$ on compact sets, also in $L^4$ after removing its constant terms in the ends. The latter follows from exponential decay of nonzero Fourier terms with their parameter derivatives.

## A height cutoff and the size of the effect

First suppose there are no odd eigenvalues at or below the edge. For large $L$ every odd $H^1$ function whose horizontal averages vanish in all cusps for $t\ge L$ has Rayleigh quotient at least
$$
 1/4+\pi^2/(L+C)^2. \tag{1}
$$
Here and below $C$ can be enlarged independently of $L$. This is the cutoff Laplacian argument of Lax–Phillips and Colin de Verdière. See [Müller, Theorem 0.2](https://arxiv.org/abs/math/0703340) and [Balkenhol, §2](https://arxiv.org/abs/2303.10424) for the classical one-cusp construction. We give the argument for our sector.

The minimum is attained. In the tail, circle Poincaré bounds the mass beyond height $T>L$ by $e^{-2T}$ times the energy, up to a fixed factor. Rellich compactness applies on truncated pieces. A minimizing eigenvalue is strictly above the edge by the spectral assumption and equality in the spectral lower bound. For an eigenvalue $1/4+r^2$ with small $r>0$, choose an eigenfunction in a sign character. Its nonconstant Fourier modes solve the eigenvalue equation across the cut, as variations of those modes are unrestricted. Its constant term vanishes at the cut by the trace condition. Continue that term beyond the cut by the homogeneous equation with matching first derivative from below. This constructs a global generalized eigenfunction. Testing in a fixed symmetry sector suffices by averaging variations.

Subtract the Eisenstein wave with the same incoming coefficients. Green's identity on truncated surfaces shows that the remaining outgoing coefficients vanish. Indeed the imaginary normal flux of a pure outgoing term has a single sign and magnitude $r$ times the squared coefficient, while the other Fourier modes decay. We are left with a cusp eigenfunction, impossible for sufficiently small $r$ by discreteness. Hence the incoming coefficient was nonzero and
$$
 rL-\delta_\chi(r)/2\in\pi\mathbb Z.
$$
For large $L$ this is positive and so at least $\pi$. Boundedness of $\delta_\chi(r)/r$ proves (1). Eigenvalues farther from $1/4$ satisfy (1) automatically for large $L$. The vanishing of the whole Eisenstein series at $r=0$ produces no eigenfunction.

Existence of minimizers follows from the direct method. The quartic term controls the negative quadratic term on finite area, giving bounded $H^1$ and $L^4$ norms on minimizing sequences. The area of the tails then gives uniform $L^2$ tightness by Hölder, so compact pieces give global strong $L^2$ convergence along a subsequence. Odd truncation bounds every minimizer by $\sqrt b$. By averaging variations, the Euler equation on the whole surface is
$$
 \Delta u=bu-u^3,\qquad 2G=\int u^4\,dV.
$$
The same holds if we minimize in the smaller sector transforming by $\chi_*$. The equation gives local smoothness, with uniform interior estimates on fixed-radius balls lifted to $\mathbb H$.

For any test $v$ write $D=b\int v^2-\int|\nabla v|^2$ and $Q=\int v^4$ with area understood. A positive deficit $D$ gives best gain $D^2/(2Q)$ by varying the amplitude. We show in both sectors
$$
 c e^{-R}\le G(\epsilon)\le C e^{-R}. \tag{2}
$$
For the lower bound choose a fixed cusp start $a$, length $\ell=R+1$ and $k=\pi/\ell$. Take $\chi_*(j)e^{t/2}\sin(k(t-a))$ on $a\le t\le a+\ell$ in each cusp and zero elsewhere. Integration gives
$$
 \begin{aligned}
 D&=m(\epsilon-k^2)\ell/2,\\
 Q&=m e^a (e^\ell-1)\frac{24 k^4}{(1+4k^2)(1+16k^2)}.
 \end{aligned}
$$
Thus $D$ has order $R^{-2}$ and $Q$ has order $e^R R^{-4}$. The fourth-power cancellation at the endpoint matters here.

For the upper bound take $L=R-C-1$ with $C$ as in (1). Partition by $\psi^2+\eta^2=1$ using a fixed smooth transition in $L-1<t<L$ in every end, with $\psi=1$ inside and zero beyond $L$. The inner part has nonpositive deficit by (1). The outer part has Rayleigh quotient at least $1/4$, by conjugating with $e^{t/2}$ and dropping the nonnegative horizontal term. Expanding both gradients gives the localization error $\int v^2(|\nabla\psi|^2+|\nabla\eta|^2)$. It follows that
$$
 0<D\le C'\int_{t>L-1}v^2\,dV,\qquad
 D^2\le C'' e^{-L} Q.
$$
This proves (2), with no polynomial loss. For a minimizer, testing the gain at the parameter corresponding to $R-1$ gives
$\|u\|_2^2=O(R^3e^{-R})$, since the increase in $\epsilon$ has order $R^{-3}$.

If there is an eigenvalue below the edge, an odd compactly supported Rayleigh approximation gives $G(0)>0$. In the remaining case of an edge eigenvalue with no lower one, all such eigenfunctions are cuspidal and in $L^4$. Testing them gives the stated lower limit. For the upper bound let $v=u/\sqrt\epsilon$. The bound
$$
 0\le G/\epsilon^2
 =\|v\|_2^2-\tfrac12\|v\|_4^4-
 \epsilon^{-1}\big(\|\nabla v\|_2^2-\tfrac14\|v\|_2^2\big)
$$
gives bounded $L^4$ and $H^1$ norms, and the last quadratic form tends to zero. The same compactness argument puts each limit in the edge eigenspace. Dropping the last term and using lower semicontinuity of $\|v\|_4$ gives the reverse inequality after optimization. This proves both alternative cases.

## Extracting the fronts without losing energy

Work again under the strict spectral assumption. In each cusp use the translated coordinate $s=t-R$. Uniform local bounds on the lifted solutions imply
$$
 |u-\bar u|\le C e^{-t},
$$
where the bar denotes the horizontal average. This follows by integrating the gradient around a circle. On bounded $s$ intervals, the averages have subsequences converging in $C^1$ by local interior estimates. Averaging the equation eliminates the horizontal derivative. Every resulting profile $v_j$ solves
$$
 v''-v'+v/4-v^3=0,\qquad |v|\le1/2.
$$

Here it is essential to show the profiles account for **all** the scaled quartic energy. On the core and $t\le R/2$, a local $L^2$ to supremum estimate for $\Delta u=(b-u^2)u$ on lifted unit disks gives
$$
 |u|^2\le C e^{R/2}\|u\|_2^2.
$$
A disk projects with multiplicity at most a constant times $e^t$ high in a cusp because its horizontal span is $O(e^t)$ in the period-one coordinate. Multiplicity is bounded on compact parts. Thus $e^R\int_{t\le R/2}|u|^4=O(R^6 e^{-R/2})$, including the core. Beyond $R/2$, replacing $u$ by $\bar u$ costs a vanishing amount in scaled $L^4$ norm, since $e^R\int_{R/2}^\infty e^{-5t}\,dt=o(1)$.

Write $w_\epsilon(s)=e^{-s/2}\bar u(R+s)$. Then
$$
 w_\epsilon''+\epsilon w_\epsilon
 =e^{-s/2}\overline{u^3}(R+s).
$$
On the negative half of the translated cusp the right hand side has uniformly bounded integral in absolute value even with the weight $1+|s|$. Indeed, (2) controls $\int e^{-s}|u|^4 dx\,ds$ and the remaining Hölder factor uses the integrable $(1+|s|)^4 e^s$. Initial data at $s=0$ are bounded. The sine kernel of the forced equation is bounded by the absolute time difference, so $|w_\epsilon(s)|\le C(1+|s|)$ for $s\le0$. This gives an integrable bound $C e^s(1+|s|)^4$ for $e^{-s}\bar u^4$ on the left. Bounded $u$ suffices on the right. We conclude along any convergent subsequence that
$$
 2 e^R G\longrightarrow
 \sum_j\int_{\mathbb R} e^{-s}v_j(s)^4\,ds. \tag{3}
$$
At least one profile is nonzero by (2).

For clarity we classify the limiting solutions. Each starts at zero at the left end by the bound just proved. The quantity
$(v')^2/2+v^2/8-v^4/4$ has derivative $(v')^2$. It is bounded by interior estimates, so $v'\to0$ at both ends by uniform continuity. Translated subsequences at the right end are constant equilibria by the same estimates. A nonzero solution must go to one of $\pm1/2$ since the energy increases strictly between the limiting values and the set of limits is connected. For $w=e^{-s/2}v$ one has $w''=v^2w$ and $w\to0$ at the right. A zero with nonzero slope would force growth in absolute value from there. A double zero gives the zero solution. A positive solution is increasing, since any stationary point in $(0,1/2)$ is a strict maximum and it must approach $1/2$. The branch entering $1/2$ from below is unique up to translation by the one-dimensional stable manifold theorem. The two linear exponents at $1/2$ are $(1\pm\sqrt3)/2$.

For a positive profile the identity $w''=e^{-s/2}v^3$ has finite zeroth and first moments by the preceding bounds. Both $w$ and $w'$ vanish at the right end. Thus at the left
$w=-As+D+o(1)$ with $A=\int w''>0$ and $D=\int s w''$. Translate to make $A=1$. This gives $U$ and its intercept $B$. The proof at level two below supplies an unconditional example. For arbitrary sign each nonzero profile is therefore
$$
 v_j(s)=\operatorname{sgn}(A_j) U(s+2\log|A_j|),\qquad
 D_j=A_j(B-2\log|A_j|).
$$
For a zero profile take $A_j=D_j=0$. Finally $w''=e^s w^3$ gives $(w'^2/2)'=e^s(w^4)'/4$. Integration, with vanishing boundary terms from $e^s w^4$, gives
$\int e^{-s}v_j^4\,ds=2A_j^2$. Equation (3) now identifies every subsequential limit of $e^R G$ as $\sum A_j^2$.

## How the core selects the signs

Put $r=\sqrt\epsilon$. Pair the Euler equation with $E_\chi(\cdot,1/2+ir)$ for each character odd at $q$. Integration by parts gives
$$
 \int_X E_\chi u^3\,dV=0.
$$
Indeed the linear eigenvalues coincide and boundary fluxes vanish as the truncation height tends to infinity. The wave and its normal derivative grow at most like $e^{t/2}$ for fixed $r$, the boundary length is $e^{-t}$, and $u$ and its first derivatives are bounded. The nonconstant terms and core give $O(r e^{-3R/4})$ by the $L^4$ bounds above.

In a cusp the constant term at $t=R+s$ equals
$$
 -2i\,\chi(j)e^{(R+s)/2+i\delta_\chi/2}
      \sin(rs-\delta_\chi/2)
$$
because $rR=\pi$. Divide the pairing by $-2ir e^{-R/2+i\delta_\chi/2}$. The sine divided by $r$ is bounded by $C+|s|$. The weighted Hölder argument on the left, with tail bound tending to zero uniformly, and exponential decay of $e^{-s/2}$ on the right justify passing to the limit. This yields
$$
 0=\sum_j\chi(j)\int_{\mathbb R}(s-h_\chi)e^{-s/2}v_j^3\,ds
   =\sum_j\chi(j)(D_j-h_\chi A_j). \tag{4}
$$
Both vectors are odd at $q$. Thus $D=HA$ where $H$ is diagonal on the character basis with eigenvalues $h_\chi$.

Set $S=\sum A_j^2>0$. The Rayleigh inequality and convexity of $x\log x$ with value zero at zero imply
$$
 h_* S\le A\cdot D=B S-\sum A_j^2\log A_j^2
          \le B S-S\log(S/m).
$$
Hence $S\le m e^{B-h_*}$. To see that this is sharp, repeat the entire argument with minimization restricted to the character $\chi_*$. The same test function gives (2) and the same Euler equation holds. Its nonzero vector $A$ is proportional to $\chi_*$, so **both inequalities are equalities**. The larger space can only have greater gain. This proves the claimed limit and forces equality for every limiting vector of unrestricted odd minimizers. The unique minimizing character gives $A=\pm e^{(B-h_*)/2}\chi_*$. Compactness gives the profile assertion, up to a common sign.

For the mass, $G$ is a supremum of affine functions of $\epsilon$ with slope $\|u\|_2^2$ for each active minimizer. Compare its two secants at the parameters $\pi^2/(R\pm d)^2$ for fixed $d>0$. After dividing the slopes by $R^3 G/(2\pi^2)$ the limiting bounds are $(1-e^{-d})/d$ and $(e^d-1)/d$. Let $d$ decrease to zero. This completes Theorem 1.

## Unconditional levels and the arithmetic converse

At $N=2$ lift to $\Gamma(2)\backslash\mathbb H$, the thrice-punctured sphere. For instance the principal level-two group has index six projectively, no elliptic elements, and three cusp classes represented by the nonzero columns modulo two. Gauss–Bonnet gives genus zero. A putative odd eigenfunction with eigenvalue at most $1/4$ lifts to a real sign-changing eigenfunction.

Here is the nodal obstruction. Take a positive and a negative nodal domain. Each supports a nonzero $H^1_0$ restriction with its original Rayleigh quotient, by testing the eigenfunction on that component. One may first cut off at infinity and truncate the signed function above a small positive number inside the component, then let the truncation vanish and the cutoffs exhaust the surface. A domain with cyclic or trivial image of its fundamental group in the sphere lifts isometrically into the corresponding cyclic cover or the hyperbolic plane. Zero extension there gives a contradiction. For a parabolic generator the periodic upper half-plane coordinates give the lower bound $1/4$ by the same conjugation $u=e^{t/2}w$, with equality impossible in $L^2$. This argument also works on the plane without periodization. For a hyperbolic generator use distance $z$ from the axis with area proportional to $\cosh z\,dz\,dx$. Conjugating by $(\cosh z)^{-1/2}$ gives radial potential $1/4+1/(4\cosh^2 z)$ and a nonnegative tangential form.

Two disjoint domains cannot both have noncyclic images. If one does, choose a compact connected smooth subsurface in it containing two loops with noncommuting images. This is possible since the ambient fundamental group is free and abelian subgroups are cyclic. In the compactified sphere the complementary components are disks. No complementary disk can contain two punctures, since the subsurface would then lie in a disk with at most one puncture. So the other domain lies in a disk with at most one puncture. This contradiction excludes even an edge eigenvalue. In particular the exponential case is realized.

More levels follow from a classical theorem. This paragraph was added in the revision of 31 December 2026. Huxley and Otal proved that a finite-area hyperbolic surface of genus zero or one has no cuspidal eigenvalue in $(0,1/4]$, with the endpoint included. See [Mondal, Proposition 1.2](https://arxiv.org/abs/1406.1076) for this statement. It concerns surfaces without cone points. For $N=6,11,14,15$ the group $\Gamma_0(N)$ has no elliptic elements, because $x^2+1$ has no root modulo 3, 11, 7 and 3 respectively, and $x^2+x+1$ has no root modulo 2, 11, 2 and 5. The projective indices are $12,12,24,24$ and the numbers of cusps are $4,2,4,4$, so the genera are $0,1,1,1$. A cusp eigenfunction at level 2 or 3 is also one at level 6, and the same holds for levels 5 and 15 and for levels 7 and 14. The other discrete states are constants, which are even. This proves the first statement of Theorem 2. For comparison, [Booker, Lee and Strömbergsson, Theorem 1.1](https://arxiv.org/abs/1803.06016) prove Selberg's bound $\lambda\ge1/4$ for $\Gamma_1(N)$ up to $N=880$. That statement does not exclude equality, which the law requires.

Now assume the exponential law for every pair. A cusp eigenfunction $f$ of squarefree level $M$ with eigenvalue $\le1/4$ yields $f(z)-f(qz)$ at level $Mq$ for any new prime $q$. The matrices above exchange the two functions by the determinant-one matrices with rows $(a,b),(Mc,qd)$ and $(qa,b),(Mc,d)$ in $\Gamma_0(M)$. The difference is nonzero, since iteration of $f(z)=f(qz)$ and cusp decay would imply $f=0$. It is an odd eigenfunction contradicting Theorem 1. The reverse implication follows from absence of nonconstant residual states. This proves Theorem 2.

## What the new release would supply

Two separate assertions would give the strict bound over the entire family.

1. The classical weight-zero reading of [Ramanujan–Selberg](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632) excludes cusp eigenvalues below $1/4$. See the [real-place clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006).
2. We assume in addition that a weight-zero cusp newform of trivial character with eigenvalue $1/4$ comes from an irreducible finite-image two-dimensional complex Galois representation with matching determinant and conductor. This is the classical interpretation we require of the [one-quarter clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648), [newform condition](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L24977-L25007) and [conductor](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L20533-L20547).

A newform at a divisor of a squarefree level also has squarefree conductor. See [Booker, Lee and Strömbergsson, §2](https://arxiv.org/abs/1803.06016) for the newform framework. Nontrivial inertia in a finite determinant-one representation of dimension two has no common fixed line pointwise. Indeed a finite-order determinant-one matrix fixing a nonzero vector is the identity by diagonalizability. Thus ramification costs at least two in the conductor exponent, impossible here. A number field unramified at all finite primes of $\mathbb Q$ is trivial by Minkowski's discriminant bound. This contradicts irreducibility.

This is a conditional implication. We have not verified the dictionary from the exported formal statements. The nonlinear law is equivalent to strict exclusion for this family alone. It need not imply either general arithmetic assertion.

## A test of the signs at level six

This section was added in the revision of 31 December 2026. At level two, oddness already forces opposite signs in the two cusps, so that example cannot test the sign rule. At level six there are four cusps. If only oddness under $W_2$ is imposed, two characters remain. They have signs $(\chi_2,\chi_3)=(-,-)$ and $(-,+)$. In the cusp order $\infty,W_2\infty,W_3\infty,W_6\infty$ the first gives the pattern $+,-,-,+$ and the second gives $+,-,+,-$, up to an overall sign.

Theorem 1 holds here without any new hypothesis, and it selects the first pattern. If the minimization is restricted to a single character $\chi$, the amplitude vector is a multiple of $\chi$, and (4) gives $A_j^2=e^{B-h_\chi}$ in every cusp. The restricted gain is then asymptotic to $4e^{B-h_\chi-R}$. The ratio of the two gains tends to
$$
 \exp(h_{-+}-h_{--})=3^{\sqrt3}=6.70499\ldots,
$$
which does not involve the front constant $B$.

We compared this with direct solutions of the nonlinear equation. Let $0<x<1/2$ and take the region above the arcs $x^2+y^2=1/6$ and $(x-1/2)^2+y^2=1/12$. It has three right angles, one cusp and area $\pi/2$, one eighth of the surface. Reflection in the first arc followed by $z\mapsto-\bar z$ is $W_6$, and the second arc gives $W_3$ in the same way. We imposed evenness under $z\mapsto-\bar z$. The straight sides are then free, and an arc carries a zero or a free condition according to the sign $\chi_2\chi_3$ or $\chi_3$. We solved the Euler equation in each character with two separate finite-element programs, one with high polynomial degree and one with mesh refinement. Neither uses the scattering shift or $B$. They agree to within 2 parts in $10^5$.

| $R$ | $e^RG_{--}$ | $e^RG_{-+}$ | Ratio |
|---:|---:|---:|---:|
| 20 | 4.7048 | 0.74692 | 6.2989 |
| 40 | 3.8428 | 0.58254 | 6.5967 |
| 80 | 3.6235 | 0.54265 | 6.6774 |
| 160 | 3.5684 | 0.53275 | 6.6981 |
| 320 | 3.5546 | 0.53028 | 6.7033 |
| Predicted limit | 3.5500 | 0.52945 | 6.7050 |

The first pattern has the larger gain at every size, and both gains approach the predicted limits. These are floating-point solutions within each character. They do not certify a global minimum over mixtures of the two. That comparison rests on the proof above. The programs are not part of `check.py`.

## Numerical checks, comparisons and limits

The accompanying computation compares the sign decomposition to direct inversion of the incoming matrices at five levels and three spectral parameters. It solves the cut equation near $rL=\pi$ at three heights for each of four characters. At level two the observed shift $L-\pi/r$ is within $4.4\times10^{-8}$ of $h_*\simeq-0.412744$ at $L=320$. Direct hyperbolic integration of the two-cusp sine trial gives scaled gain $0.0153467$ at $R=2560$ with $a=0$ in the model integral, approaching $1/(24e)$. A half-length interval fails the sign test.

We also integrate the cubic equation backwards from the stable direction at $1/2$, varying the starting displacement and mesh. If the unnormalized left tail is $-As+D$ after conjugation, the normalized intercept is $D/A+2\log A$. We obtain $B\simeq-3.13144334$ and normalized fourth integral $2$ to within $10^{-6}$. This predicts $e^R G\to0.131921$ at level two. These rounded values are numerical checks of ingredients. We have no simulated full-surface error bar at finite $\epsilon$. Lean checks the rational tail inequality, the amplitude and fourth-power identities and the sign-swap step. The analysis is a paper proof.

[Ercolani, Sigal and Zhang](https://arxiv.org/abs/2203.14179), Theorems 1.1–1.2, Corollary 1.6 and Remark 10, study magnetic line bundles, branches from eigensections and the location of the spectral edge on noncompact surfaces. [Berestycki, Berestycki and Schweinsberg](https://arxiv.org/abs/1009.0406), Theorems 1–2, already obtain the scale $\pi/\sqrt\epsilon$ and a translated traveling front for survival of a branching process on a half-line. We do not claim that scale or the cutoff Laplacian as new. The result proposed here is the full scalar surface minimum with an explicit scattering-dependent coefficient, the sign selection across cusps and the arithmetic converse. We assert neither uniformity in the level nor a prediction for a measured superconductor.
