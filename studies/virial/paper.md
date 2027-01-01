## Abstract

In the eigenstate quantum bootstrap, even the mean kinetic energy can be unbounded at fixed trial energy. For every integer $m\ge2$ we construct a three-dimensional potential of degree $6m$ whose leading form dominates $|q|^{6m}$. At level $4m-1$ the bootstrap accepts every real trial energy. We find the entire open half-line of kinetic energies it admits at each trial value, with strictly positive tables throughout. This disproves the first part of Keren's Conjecture 1. The construction uses a polynomial pullback of the Robinson sextic and a description of all dependencies among the highest-degree terms of the constraints. In the other direction, for any fixed polynomial potential with positive definite leading form, a fixed number of additional levels suffices for uniform factorial moment bounds. A radial multiplier in the eigenstate equations extends the reconstruction and convergence result of Zhou and Keren to these potentials.

## What the energy is supposed to bound

Let $q_j,p_j$ be the usual position and momentum operators, with $[q_j,p_k]=i\delta_{jk}$ and all positions commuting among themselves, likewise all momenta. Write
$$
 R=|q|^2,\qquad T=|p|^2,\qquad H=T/2+V(q),\qquad \deg V=2r.
$$
The polynomial is real. If $V$ is bounded below then a state of mean energy $E$ has $\langle T\rangle\le2(E-\inf V)$. Can a finite table of moments certify anything comparable?

Use the bootstrap of [Keren, Eqs. (4)–(5)](https://arxiv.org/pdf/2608.07047v3#page=2). At level $K\ge r$ a complex linear functional $L$ on the Weyl algebra through total degree $2K$ must be normalized and Hermitian. We require
$$
\begin{aligned}
 L(A^\dagger A)&\ge0 &&(\deg A\le K),\\
 L([H,O])&=0 &&(\deg O\le 2K-2r+2),\\
 L(P(H-E))&=0 &&(\deg P\le2K-2r).
\end{aligned} \tag{1}
$$
All products use the canonical relations. We call the last two families the stationarity and eigenstate rows. Strict positivity means the first inequality is strict for every nonzero $A$. It can be checked in any basis of the filtered algebra.

[Keren's Conjecture 1, pp. 6–7](https://arxiv.org/pdf/2608.07047v3#page=6) proposes bounds on $L(p_j^{2k})$ throughout $k\le K-r+1$ for systems bounded below with discrete spectrum. Its motivation is that $P=p_j^{2k-2}$ is an allowed eigenstate multiplier. The following examples have discrete spectrum and strong confinement.

**Theorem 1.** For every integer $m\ge2$ there is a polynomial in three positions of the form
$$
 V=U-aR,\qquad n=6m,\quad a=\frac{n+2}{2(n-2)},\qquad
 U\text{ homogeneous of degree }n,\quad U\ge R^{3m}.
$$
At $K=4m-1$ and each fixed real $E$, the attainable kinetic energies under (1) are exactly
$$
 \frac{L(T)}2\ \in\ \left(\frac{\beta+\sqrt{\beta^2+9}}4,\ \infty\right),
 \qquad \beta=\frac{2nE}{n+2}.
$$
Each value admits a strictly positive table with equal second moments in the three momentum coordinates. Along these tables, as the kinetic energy grows without bound so does every positive even moment through degree $2K$ of each individual momentum. For even $m$ the potential can be invariant under each coordinate reflection. An explicit integer leading form works for $m=2$.

Thus the failure persists through $m-1$ levels above the first available level for each of these examples. At the last such level the eigenstate equations use all polynomials through degree $2m-2$. Since $a\le7/10$ and $R^{3m}\ge R-1$, the physical Hamiltonian satisfies
$$
 H\ \ge\ T/2+3R/10-1\ \ge\ \tfrac32\sqrt{3/5}-1>0 .
$$
The last bound is the ground energy comparison with the harmonic oscillator. Even the trial energy zero is impossible for the physical Hamiltonian, while the test there permits every kinetic energy above $3/4$. One could instead fix any genuine eigenvalue in the theorem.

There is a complementary guarantee for a fixed trap.

**Theorem 2.** Suppose the leading form of $V$ is strictly positive off zero in any dimension. There are an integer $b\ge0$ and constants $C,D\ge1$ so that, for $K\ge r+b$,
$$
\begin{aligned}
 L((1+R)^j)&\le C^{j+1}(j!)^{2/(r+1)} &&(0\le j\le K),\\
 L(p^{2\alpha})&\le D^{|\alpha|+1}(|\alpha|!)^2 &&(|\alpha|\le K-r-b+1).
\end{aligned} \tag{2}
$$
The constants work uniformly on any fixed compact interval of trial energies. These estimates need only the positivity and eigenstate conditions in (1), with normalization and Hermiticity. For any sequence of feasible tables with levels tending to infinity and trial energies in this interval, a subsequence converges in every fixed moment to a physical density operator supported at a single eigenvalue, the limit of the corresponding energies. In particular compact gaps in the spectrum are eventually excluded.

The two theorems concern different orders of quantification. For a fixed trap, a fixed moment eventually comes under control. Across traps, even in three dimensions, there is no universal additive allowance $b$.

### What earlier results imply

The energy-only level $K=r$ already permits high momentum moments to diverge by mixing excited states [Keren, p. 6](https://arxiv.org/pdf/2608.07047v3#page=6). That observation covers $k\ge2$ there, outside the proposed range. [Keren and Zhou, Proposition 9](https://arxiv.org/pdf/2610.03362v4#page=13) exploit freedom in the top pure momentum block. [Zhou and Keren, §IV.C](https://arxiv.org/pdf/2610.07775v1#page=24) use the Robinson sextic to construct nonrepresentable position moments in the highest retained degree, addressing the second, positional question. Changing just the highest moments cannot change the kinetic energy at issue here.

[Keren, Proposition 1](https://arxiv.org/abs/2608.07047v3) gives bounds through fourth momentum order at level three in the two-variable quartic setting. The same paper credits Ye Zhou with the objection that led to the revised degree range. We address that revised range. Failure of a sum-of-squares lower certificate at the energy-only level motivates the example below. The obstruction we need is persistence for the mean kinetic energy through the additional eigenstate constraints.

[Zhou and Keren, Lemma III.1 and Theorem III.2](https://arxiv.org/pdf/2610.07775v1#page=10) establish bounds and convergence under sum-of-squares hypotheses on the potential, its derivatives and its growth. They ask on p. 32 about weakening these hypotheses. Theorem 2 removes the unweighted certificates when the leading form is positive definite. Their hypotheses can also handle some anisotropic cases outside ours. The stationarity convention in their Eq. (II.2) allows additional generators of arbitrarily high degree whose reduced commutators fit the truncation. The negative result here uses precisely (1). The positive result allows such strengthening.

## A small example where the potential masks the kinetic energy

For a direct calculation take $d=5$, indices modulo five, and
$$
 U=\frac{32}{31}R^2-4\sum_i q_i^2 q_{i+1}^2,\qquad V=U-3R.
$$
The five-cycle form is related to the Horn obstruction discussed by [Keren, §V](https://arxiv.org/pdf/2608.07047v3#page=6). Here $U\ge R^2/31$. Indeed the edge sum on nonnegative weights of total one is at most $1/4$. At a maximizing vector of smallest support, two positive nonadjacent coordinates are impossible since moving their combined mass to one of them can only help in one direction. The support is a clique of size at most two. Thus $V\ge-279/4$.

Use symmetric ordering, identifying commuting polynomials with the averages of all orderings of the corresponding operators. The values assigned to these symbols determine a Hermitian functional when real. Products of symbols below mean commuting products unless explicitly identified as operator products. Set $x=q/\sqrt t$, $y=p/\sqrt t$, so the commutators in these variables scale as $1/t$. At $K=r=2$ take product moments of $x$ and $y$ in these symbols. Give $y$ independent Gaussian coordinates of variance $2+4E/(15t)$, and give $x$ sign symmetry in each coordinate and
$$
 \langle x_i^2\rangle=1,\quad
 \langle x_i^4\rangle=13+\frac{31}{16t}+\frac{31E}{480t^2},\quad
 \langle x_i^2 x_{i+1}^2\rangle=8,\quad
 \langle x_i^2 x_{i+2}^2\rangle=1.
$$
All sufficiently large $t$ work. The symbols give $\langle U\rangle=10t+E/3$, $\langle T\rangle=10t+4E/3$, and $\langle R\rangle=5t$. The only potentially nonzero stationarity tests are the diagonal $q_i p_i$ by parity. Their sum vanishes by $\langle T\rangle=4\langle U\rangle-6\langle R\rangle$ and they coincide by rotation of the cycle. The energy is $E$.

At $t=\infty$ in scaled variables the commutative degree-two Gram matrix is strictly positive. The covariance of the $x_i^2$ has diagonal 12, cyclic neighbors 7, and zero other entries, with minimum eigenvalue $12-7(1+\sqrt5)/2>0$. Other position blocks and the Gaussian factor are strictly positive. The finite Weyl Gram converges to this Gram because each exchange of two scaled variables costs at most a factor $1/t$ in the correction. Therefore strict positivity holds eventually.

For $E=0$ the physical kinetic energy is at most $69.75$. Exact rational factorizations at $t=1,3,10,30,100,300$ certify feasible kinetic energies $5,15,50,150,500,1500$. In this example only one eigenstate row is imposed. We next construct examples with arbitrarily many such rows.

## Choosing the leading form

In the rest of the negative construction set $d=3$, $r=3m$, $K=4m-1$. We need two properties.

1. There is no nonzero relation $\sum_i g_i(q)\partial_i U(q)=0$ with homogeneous coefficients of any common degree at most $2m-1$.
2. For each even $B$ from $n$ to $2K$ there is a real functional $\lambda_B$ on position forms of degree $B$ strictly positive on nonzero squares and annihilating all $q^\alpha\partial_i U$ of that degree.

The second is possible even though $U$ is everywhere positive off zero. These functional values are finite moment data. They need not come from a measure.

### A sextic and its real preimages

Use R. M. Robinson's sextic (1973), in the normalization of [Zhou and Keren, Eqs. (IV.13)–(IV.14)](https://arxiv.org/pdf/2610.07775v1#page=24),
$$
 F(X)=\sum_i X_i^6-\sum_{i\ne j} X_i^4X_j^2+3X_1^2X_2^2X_3^2.
$$
Ordering the squares as $A\ge B\ge C$ gives $F=(A-B)^2(A+B-C)+C(A-C)(B-C)\ge0$. Take its ten real projective zeros represented by triples in $\{-1,0,1\}^3$ with two or three nonzero entries and first nonzero entry positive. We use two elementary ranks.

* The ten cubic evaluations are independent. In lexicographic order of points and of exponent triples the determinant is 128.
* The 30 polynomials $X^\alpha\partial_iF$ with $|\alpha|=3$ are independent. Order the rows by increasing lexicographic $\alpha$, then by $i$, and the degree-eight columns by increasing lexicographic exponents starting at index zero. Keeping columns 0 through 31 except 7 and 8 gives determinant $2^{38}3^9\cdot11\cdot31^2$.

These finite integer calculations have separate modular certificates. Multiplication by a monomial gives the same independence conclusion for lower coefficient degrees.

Use coordinates $(x,y,z)$ temporarily for the three positions. Let
$$
 A=2z^m T_m(x/z),\quad B=2z^m T_m(y/z),\quad C=z^m,\qquad
 U_0=F(A,B,C-2A-4B),
$$
where $T_m(\cos\theta)=\cos(m\theta)$, with expressions extended polynomially. For each zero $(X,Y,Z)$ above, $h=Z+2X+4Y$ is a nonzero integer. In the chart $z=1$ take all preimages of $(A,B)=(X/h,Y/h)$. There are $m$ distinct real choices per coordinate because the arguments for $T_m$ lie in $[-1/2,1/2]$.

No nonzero form of degree at most $4m-1$ vanishes at these points. Indeed after setting $z=1$, division by the leading powers in $A,B$ expresses such a polynomial as
$$
 \sum_{i,j<m} x^i y^j G_{ij}(A,B),\qquad \deg G_{ij}\le3.
$$
At each fixed target the $m$ by $m$ grid forces all coefficients to vanish. Homogenizing each $G_{ij}$ to a cubic in $A,B,C$ and applying the first rank proves the claim.

The gradient of $U_0$ has the required independence as well. The ring in $x,y,z$ is free over the polynomial ring in $A,B,C$ with basis $x^iy^jz^k$ for $0\le i,j,k<m$. In lexicographic order the leading monomials of $A,B,C$ are proportional to $x^m,y^m,z^m$ respectively. Their products times the listed basis have distinct leading monomials exhausting the monomials, so division proves the assertion degree by degree. A directional derivative with coefficient degree $\le2m-1$ acting on $(A,B,C-2A-4B)$ gives three forms of degree at most $3m-2$. In the free basis their coefficients have degree at most two in $A,B,C$. If the derivative annihilates $U_0$, each basis coefficient gives a relation on the three derivatives of $F$ after an invertible linear substitution. The second rank makes them all zero. The Jacobian of the substitution from $x,y,z$ is generically invertible, so the original direction vanishes.

At $U_0$ the sum of evaluations on the real preimages is strictly positive on squares at all required degrees. It kills the gradient terms since the gradient of a nonnegative polynomial is zero at its zeros. Put $U_\eta=U_0+\eta R^{3m}$. Each matrix whose rows are the coefficients of $q^\alpha\partial_i U_\eta$ has full row rank at $\eta=0$ by the previous paragraph. Orthogonally project the evaluation vector to the null space of that matrix. The projection varies continuously, hence preserves strict positivity for small $\eta>0$ simultaneously at all these finitely many degrees. Now take $U=U_\eta/\eta$ to obtain both properties and the required lower bound. One may take $\eta$ rational. Even $m$ gives separate sign symmetries.

### Explicit coefficients for level seven

At $m=2$ one can dispense with choosing a small parameter. For the column $w=(q_1^2,q_2^2,q_3^2)^\top$ take
$$
 U=F(Mw)+R^6,\qquad
 M=\begin{pmatrix}11&-10&-15\\0&16&-20\\0&-4&16\end{pmatrix},\qquad
 N=\begin{pmatrix}4&5&10\\0&4&5\\0&1&4\end{pmatrix}.
$$
Here $MN=44I$. For each of the ten zeros $v$, normalize $Nv$ to sum one, obtaining a positive vector $w_v$. Form the degree $B$ moment vector $b_B$ by summing over $v$ the evaluations at $\sqrt{w_v}$ averaged over independent signs. All entries are rational. Write $A_B$ for the coefficient matrix of the gradient rows above. For $B=12,14$ define
$$
 \lambda_B=b_B-A_B^\top(A_B A_B^\top)^{-1} A_B b_B.
$$
The following strict rational certificates are reproduced in the accompanying calculation. Both row Gram matrices admit positive $LDL^\top$ factors, of orders 9 and 30 respectively. The two matrices
$$
  (\lambda_B(q^{\alpha+\beta}))_{|\alpha|=|\beta|=B/2}-10^{-9}I
$$
also admit positive factors, of orders 28 and 36. This establishes the two properties for this explicit form.

## The rows that cannot be set independently

We now prove Theorem 1 for any leading form with the two properties. Let $u=q\cdot p$, $c=(n+2)/2$, so $(n-2)a=c$. We use real Weyl symbols with the expectation invariant under reversing all $q$ and under reversing all $p$ separately. Let $S(O)$ denote the Weyl symbol of $[H,O]/i$ and $D(P)$ that of $\{H-E,P\}/2$, using the anticommutator. Testing both is equivalent to (1), since stationarity supplies the antisymmetric part of each eigenstate row.

Here are the symbol rules used below. In left multiplication by a function of $q$ the symbol product inserts
$$
 \sum_{\alpha}\frac{(i/2)^{|\alpha|}}{\alpha!}
 (\partial_q^\alpha V)(\partial_p^\alpha O)
$$
in place of $VO$. For a function of $p$ interchange $q$ and $p$ and change $i$ to $-i$. Right multiplication reverses the sign of $i$. These formulas follow by multiplying the formal exponentials of linear forms, whose commutator is scalar, and equating Taylor coefficients. Thus $S$ keeps odd derivatives and $D$ even derivatives. In particular
$$
\begin{aligned}
 S(O)&=\nabla U\cdot\partial_p O-p\cdot\partial_q O-2a q\cdot\partial_p O
       +\text{odd contractions of orders at least three},\\
 D(P)&=UP+(T/2-aR-E)P-\tfrac18\Delta_q P+\tfrac a4\Delta_pP
       +\text{even contractions with }U\text{ of orders at least two}.
\end{aligned} \tag{3}
$$
Only $O$ odd in both groups and $P$ even in both groups need to be tested.

For each even $s=2,4,\ldots,2m$, group the rows $S(O)+D(P)$ with $O$ homogeneous of total degree $s$ and $P$ homogeneous of degree $s-2$. Their highest possible degree is $n+s-2$, with symbol
$$
 \mathcal L_s(O,P)=\sum_i \partial_i U\big(\partial_{p_i}O+q_i P/n\big). \tag{4}
$$
Terms with a given monomial in $p$ have coefficients in the gradient relation of position degree at most $s-1$. By property 1 the kernel of (4) is exactly $\partial_p O=-qP/n$. Over the field of rational functions of $q$, this derivative condition says $O$ is a polynomial in $u$ alone in its momentum variables, as can be seen by taking $u,p_2,p_3$ as coordinates. The coefficient of each $u^j$ is polynomial in $q$ since its product with each $q_i^j$ is polynomial and these powers have no common factor. Consequently the kernel is spanned by pairs
$$
 O=f(q)u^j,\qquad P=-nj f(q)u^{j-1},\qquad
 j\ \text{odd},\qquad \deg f=s-2j
$$
with $f$ homogeneous.

We describe the residual equations for such pairs exactly up to lower-degree terms. Their expectations must vanish. After subtracting eigenstate rows of smaller degree they have the form
$$
 -G(f,j)+J(f,j),\qquad
 G(f,j)=(p\cdot\nabla f)u^j+cj f u^{j-1}(T-R),\quad \deg J\le s-2. \tag{5}
$$
The linear map $J$ in $f$ commutes with simultaneous orthogonal changes of coordinates, even when $U$ itself has no rotational symmetry.

To see these assertions, the first derivatives in $S$ and ordinary product in $D$ cancel the top $U$ by Euler's relation. Their remaining degree-$s$ term is $-G$, and the energy contributes degree $s-2$. Any contraction of order $b$ involving $U$ against $f u^k$ reduces to a scalar times $U f u^{k-b}$. Indeed all momentum derivatives supply factors of $q$, and the $b$-fold directional derivative of a form of degree $n$ along its argument is $n(n-1)\cdots(n-b+1)U$. The surviving multiples of $U$ in the paired rows are therefore of the form $U f u^{j-1-2l}$ with $l\ge1$. Eliminate each by subtracting the corresponding multiple of $D(f u^{j-1-2l})$, whose multiplier has degree $s-2-4l$. This creates only lower such powers and ordinary terms of degree at most $s-4l$. Iteration terminates. All remaining operations use scalar coefficients, invariant quadratic forms, gradients contracted with vectors or Laplacians. This proves (5) including the equivariance claim.

## The lower endpoint

For a feasible table write $P_0=L(T),Q_0=L(R)$. Without assuming any symmetries, the kernel pair $O=u$, $P=-n$ gives $c(P_0-Q_0)=nE$. The usual three-dimensional uncertainty bound follows immediately. Positivity and the canonical commutators imply $P_0 Q_0\ge9/4$ by Cauchy–Schwarz on the vectors of three generators, since $\operatorname{Im}\sum_i L(q_i p_i)=3/2$. This gives the proposed endpoint.

Equality cannot occur. Suppose it did and put $\lambda=3/(2Q_0)>0$. Then $\sum_i L((p_i-i\lambda q_i)^\dagger(p_i-i\lambda q_i))=0$. Each summand vanishes, so $L(B(p_i-i\lambda q_i))=0$ for all operators $B$ of degree at most $K$. For a real symmetric-order symbol $B$, taking the two parts of this operator identity gives the commuting-symbol recursions
$$
 \langle q_i B\rangle=\tfrac1{2\lambda}\langle\partial_{q_i} B\rangle,\qquad
 \langle p_i B\rangle=\tfrac\lambda2\langle\partial_{p_i} B\rangle .
$$
In particular through degree four the symbols have the moments of independent centered Gaussians with position and momentum variances $v=1/(2\lambda)$ and $w=\lambda/2$. Yet the kernel pair with $f=R,j=1$ requires
$$
 \langle-2u^2-cR(T-R)+nER+\tfrac n8\Delta_q R\rangle=0.
$$
The proposed moments give $3((n-2)/4+2c v^2)>0$ on using $nE=3c(w-v)$. This excludes equality.

For any $P_0$ strictly above the endpoint for $L(T)$, take $Q_0=P_0-\beta$ and set the position and momentum covariance matrices to $(Q_0/3)I$ and $(P_0/3)I$ with zero symmetrized mixed moments and zero first moments. The degree-one operator Gram is strictly positive since $P_0 Q_0>9/4$. These moments satisfy the residual equation at $s=2$.

## Satisfying the higher residual equations

We need room to adjust the higher moments without spoiling positivity. For this purpose we construct a classical law of vectors $q,p$ with support containing an open set which annihilates every $G$ in (5).

Choose $R,T$ independently with the same gamma law of shape $A>0$ and unit scale. Set $z=u^2/(RT)$ independently of both, with moments
$$
 w_h=\mathbb E z^h=c^h\frac{(1/2)_h}{(A)_h},\quad 0\le h\le m,
$$
where $(a)_h=a(a+1)\cdots(a+h-1)$. We need $0<z<1$ with a density positive on an interval. Such a choice exists for sufficiently large $A$. The desired moments of $Az/c$ tend to those of the gamma law of shape $1/2$ and unit scale. Restrict that density to $(0,A/c)$, initially without renormalizing. The first $m+1$ moments including mass have discrepancies tending to zero. Add constants on $m+1$ fixed disjoint small intervals in $(1,2)$ to correct those discrepancies. The matrix of integrals of $1,s,\ldots,s^m$ over these intervals is invertible by the Vandermonde determinant after dividing by interval lengths and choosing the widths small enough. The corrections tend to zero, preserving positivity. This constructs $z$ with the specified finite moments.

Choose the cosine of the angle between $q,p$ as $\pm\sqrt z$ equiprobably and choose the overall orthonormal frame uniformly. This law has support containing an open subset of phase space, so it evaluates all nonzero polynomial squares strictly positively. Its symmetries allow $f$ in (5) to be replaced by its rotational average, a multiple of $R^v$ for $s-2j=2v$. With $j=2h+1$ and $r_k=(A)_k$, the expected value of $G(R^v,j)$ equals
$$
 2v w_{h+1} r_{v+h}r_{h+1}
  +c(2h+1)w_h (r_{v+h}r_{h+1}-r_{v+h+1}r_h)=0.
$$
For $v=0$ the first term is zero.

We will apply the following extension step repeatedly. Given strictly positive moments through degree $2j-2$, choose the degree $2j-1$ moments to be zero. Assign degree $2j$ a particular solution of the required linear equations plus a large positive multiple of a homogeneous functional annihilating their degree-$2j$ parts and strictly positive on nonzero squares of degree-$j$ forms. This preserves the equations and gives strict positivity through the new degree. Indeed only the newest diagonal block of the Gram changes with the multiple. Its increment is positive definite, so the Schur complement becomes positive. The argument works for the exact Weyl Gram in symmetric order, since all corrections to a commuting product lower degree. For a commutative version see [Zhou and Keren, Eqs. (IV.18)–(IV.19)](https://arxiv.org/pdf/2610.07775v1#page=25).

Starting with the prescribed second moments, proceed in even degrees $s=4,\ldots,2m$, keeping the low symbols invariant under simultaneous rotations and both total sign reversals. For each $s$ the leading equations in (5) after averaging are independent. Each $G(R^v,2h+1)$ contains the term
$$
 c(2h+1) R^v T u^{2h}
$$
and no other term containing $T$ as a formal factor in $R,T,u$. The displayed monomials are all distinct. The invariants are algebraically independent since their image contains the open region $R,T>0,\ u^2<RT$. Thus one may prescribe values on these polynomials to match the already fixed lower moments of $J$. Extend to a functional on forms of degree $s$ and average over simultaneous rotations and the two sign reversals. This preserves the selected invariant values and satisfies (5) for every $f$ by equivariance. The homogeneous part of our classical law can now be added in any positive amount, giving the required strict extension. We use the sign reversals on commuting symbols only.

## Completing the table

First construct an auxiliary commutative position table by the extension step through degree $2K$, using Gaussian homogeneous moments below degree $n$ and the functionals of property 2 at and above $n$. Tensor it with an independent standard Gaussian momentum table. The resulting commutative table is strictly positive because its Gram matrix is a restriction of a tensor product. Its homogeneous part in degree $n+s-2$ annihilates (4). Indeed any gradient term with momentum factor has either odd momentum degree, or a position part of even degree at least $n$ killed by property 2.

Continue the actual Weyl table above degree $2m$ through degree $n-2$ by the extension step, using ordinary Gaussian homogeneous moments. Then process $s=2,4,\ldots,2m$ in order. The row equations specify values on the image of (4) at degree $n+s-2$. The prescriptions are consistent because on the kernel they reduce to (5) and rows already satisfied. Extend from this image to all forms of the new degree. The image has even parity in both groups, so opposite-parity values may be zero. The auxiliary homogeneous table just constructed supplies the strictly positive increments annihilating (4). This finishes the extension through $2K$.

We have obtained (1) with strict positivity and the desired second moments. Cauchy–Schwarz on successive powers of one momentum gives log convexity of its even moments, hence $L(p_j^{2k})\ge L(p_j^2)^k$ for $k\le K$. This proves Theorem 1. If the Hamiltonian has extra finite symmetries its feasible solutions can also be averaged under them.

## Recovery after a fixed number of extra levels

We prove Theorem 2. All sum-of-squares comparisons below use real polynomials of no more than the stated total degree after squaring. Put $X=1+R$. A key point is to insert a fixed multiplier into the eigenstate rows themselves.

### A weighted lower bound

Let $E_+$ bound the trial energies from above. Homogenize $V$ to degree $2r$ with extra variable $z$, obtaining $V_h$. By strict positivity of its leading form there are $\delta>0$ and $C_0>0$ such that
$$
 V_h+(C_0-E_+)z^{2r}-2\delta(R+z^2)^r
$$
is positive definite. On the unit sphere first choose $\delta$ to get strict positivity near $z=0$, then increase $C_0$ on the compact remainder. By [Reznick's uniform denominator theorem](https://doi.org/10.1007/BF02572604), multiplication by $(R+z^2)^b$ for some integer $b\ge0$ makes this form a sum of squares. Dehomogenize at $z=1$. With $W=X^b$, $l=b+r$, this yields the sum-of-squares inequality
$$
 W(V-E)\ \ge_{\rm sos}\ 2\delta X^l-C_0 X^b .
$$
Here and below $\ge_{\rm sos}$ means that the difference is a sum of squares. Increasing a constant gives
$$
 W(V-E)-\tfrac14\Delta W\ \ge_{\rm sos}\ \delta X^l-C_1. \tag{6}
$$
Indeed $\delta X^l-C_0 X^b-\tfrac14\Delta W+C_1$ is a polynomial in $R$ with positive leading coefficient, nonnegative on $R\ge0$ for large $C_1$. Every such univariate inequality gives a sum of squares after substitution $R=|q|^2$. Substitute $s^2$ for $R$, express the nonnegative univariate polynomial as a sum of squares by factorization, then average in $s$ and $-s$. The even and odd parts give squares in $R$ plus $R$ times squares in $R$ with the required degree bound.

### The momentum induction

For $P=p^\alpha$ with $j=|\alpha|\le K-l$ the multiplier $PWP$ has degree $2j+2b\le2K-2r$. Write $\|A\|_L^2=L(A^\dagger A)$. By (1),
$$
\begin{aligned}
 \operatorname{Re} L(PW[H,P])
 &= \operatorname{Re} L(PW(H-E)P)\\
 &= \tfrac12\sum_i L(Pp_i W p_i P)
       +L\big(P[W(V-E)-\tfrac14\Delta W]P\big) \\
 &\ge \tfrac12\sum_i \|p_iP\|_L^2+\delta L(PX^lP)-C_1\|P\|_L^2 .
\end{aligned} \tag{7}
$$
The middle identity uses $\{W,p_i^2\}/2=p_iWp_i-\partial_i^2W/2$. The comparison uses $W\ge_{\rm sos}1$. Every tested square has degree before squaring at most $j+l\le K$.

Set $A_j=\max_{|\alpha|=j}L(p^\alpha X^l p^\alpha)^{1/2}$ and $B_j=\max_{|\alpha|=j}\|p^\alpha\|_L$. Expand $[H,P]=[V,P]$ by normal ordering. Each term is a unit phase times
$$
 \binom{\alpha}{\gamma}(\partial^\gamma V)p^{\alpha-\gamma},\qquad
 0<|\gamma|\le 2r,\quad\gamma\le\alpha.
$$
Each monomial in $W\partial^\gamma V$ has degree at most $2l$ and splits into two of degrees at most $l$. The norm of $q^\nu p^\alpha$ for $|\nu|\le l$ is at most $A_j$, directly from the positive multinomial coefficients of $X^l$. Thus by Cauchy–Schwarz the absolute value on the left of (7) is at most
$$
 C_2 A_j \sum_{k=1}^{\min(j,2r)}\binom{j}{k} A_{j-k}.
$$
The coefficient bound follows by summing $\binom{\alpha}{\gamma}$ over $|\gamma|=k$. Taking $P$ attaining $A_j$ in (7) and absorbing the linear term bounds $A_j$. Taking $P$ such that one $p_i P$ attains $B_{j+1}$ then bounds that norm. With a constant $C_3$ independent of $K,j$ this gives
$$
 A_j+B_{j+1}\le C_3\left(B_j+\sum_{k=1}^{\min(j,2r)}\binom{j}{k} A_{j-k}\right). \tag{8}
$$
Since $B_0=1$, induction gives $A_j+B_{j+1}\le D_0^{j+1}j!$. It suffices to take $D_0\ge\max(1,C_3)$ large enough that $C_3(D_0^{-1}+\sum_{k=1}^{2r}D_0^{-k}/k!)\le1$. This proves the momentum estimate in (2).

### The position induction

Write $J_j=L(X^j)$. The case $j=0$ in (7) bounds $J_l$ and all earlier $J_j$ by monotonicity in the sum-of-squares order. For $h\ge b$ with $h+r\le K$ take multiplier $X^h$ in the eigenstate equation. Keeping the nonnegative kinetic term as in (7) and multiplying the first weighted lower bound by $X^{h-b}$ gives
$$
 2\delta J_{h+r}\le C_0 J_h+C_4 h^2 J_{h-1}\quad(h\ge1)
$$
since $\Delta X^h=2dhX^{h-1}+4h(h-1)R X^{h-2}$ in dimension $d$, omitting the zero second term for $h=1$. For $h=b=0$ the initial estimate already applies. The bound in (2) follows by induction with $C$ sufficiently large, using $h^2((h-1)!)^{2/(r+1)}\le ((h+r)!)^{2/(r+1)}$.

### From moments to states

For clarity we specify how these estimates suffice for the reconstruction step of [Zhou and Keren, Theorem III.2, pp. 14–19](https://arxiv.org/pdf/2610.07775v1#page=14). Their sum-of-squares hypotheses enter there through compact confinement, moment bounds and regularity of the physical eigenstates. Positive definite leading form gives $V\ge c_0 |q|^{2r}-C_5$ for some $c_0>0$, hence essential self-adjointness on compactly supported smooth functions and compact resolvent by the usual Schrödinger criteria. Exponential localization and interior elliptic estimates give finite polynomial moments of every eigenfunction, as on their p. 14.

Pass to a subsequence on which $E$ converges, then use (2) and Cauchy–Schwarz on $q^\mu p^\nu$ to extract a diagonal subsequence converging in every ordered moment. The limit is a normalized positive functional on the whole Weyl algebra with the full eigenstate relations at the limiting $E$. It satisfies
$$
 |L(q^\mu p^\nu)|\le M^{|\mu|+|\nu|+1}\mu!\nu!
$$
for a constant $M$, since $|\mu|!/\mu!\le d^{|\mu|}$ and likewise for $\nu$. This supplies directly the bound used in their Eq. (III.18).

Here are the remaining steps to clarify the domain issue for unbounded operators. In the cyclic representation with vector $\Omega$, normal order $p^\nu q^{2\mu}p^\nu$ to bound $\|q^\mu p^\nu\Omega\|^2$. Relative to $M^{2|\mu|+2|\nu|+1}(2\mu)!(2\nu)!$ each absolute term with contraction $\gamma$ costs at most $M^{-2|\gamma|}/\gamma!$, using $\binom{\nu}{\gamma}(2\nu-\gamma)!/(2\nu)!\le1/\gamma!$. The sum is bounded uniformly. Taking square roots gives a bound of the same factorial type with enlarged constants. Applying a single generator $j$ times to any fixed polynomial vector costs at most an exponential times $j!$ times a fixed polynomial in $j$, by commuting past the fixed powers. Thus these vectors are common analytic vectors on an invariant dense domain. The Lie algebra integrability theorem for analytic vectors (Nelson, 1959) and Stone–von Neumann theorem with multiplicity used at Eqs. (III.20)–(III.22) of the same source identify this representation with Schrödinger operators tensored with an identity. Since the full relations give $L((H-E)^2)=0$, each multiplicity component of $\Omega$ solves the energy equation distributionally. Essential self-adjointness puts it in the eigenspace. Tracing out the multiplicity gives the stated density operator.

This also gives uniform convergence of any fixed finite moment projection to the physical set at a fixed eigenvalue, since all physical tables are feasible and a sequence staying a positive distance away would contradict subsequence convergence. A sequence in a compact spectral gap would give an eigenvalue in that gap. This completes Theorem 2.

## Checks and scope

The accompanying Python calculation uses only integer and rational arithmetic for the assertions. It computes the two sextic determinants and the projected strict certificates for the integer trap. For $m=2,\ldots,6$ it checks the dimension of the kernel in (4) by modular elimination at the largest degree and independently reduces symbol products in (5) using two different top monomials. These reduction checks test the cancellation rules, without assuming those two monomials themselves satisfy the hypotheses on $U$.

At level seven the script also solves the rows by a different decomposition. For a transparent description put the second moments of the positions at $t$ and those of momenta at $s=t+2nE/[3(n+2)]$, with isotropy and independent symmetric-order moments through degree four. Use Gaussian fourth moments in momentum and choose
$$
 \langle R q_i^2\rangle
 =\frac{[3(n+2)/(2n)+2/n]st-Et-1/4}{a(1-2/n)}
$$
as required by the position energy equations. First solve for $\langle q_i\partial_j U\rangle$ and $\langle q_i q_j q_k\partial_l U\rangle$ by stationarity. In the remaining tensor $C_{ij,l,k}=\langle p_i p_j q_l\partial_k U\rangle$ the sum over the three choices of derivative among $i,j,k$ is prescribed by stationarity. Start with one third of that symmetric right side. Adjust the trace required by the momentum energy equations by adding
$$
 \delta_{lk}D_{ij}-(\delta_{li}D_{jk}+\delta_{lj}D_{ik})/2.
$$
The cyclic sum is unchanged and the trace changes by $2D_{ij}$ in dimension three. The script recomputes all 210 stationarity rows and 28 energy rows in ordinary position-before-momentum order. This is a finite check of row consistency only. Strict positivity at level seven follows from the projected certificates and the exact Schur extension. A separate test starts from the forbidden endpoint, where the second-order Gram becomes singular, and builds exact positive low tables at several allowed values, including one within $10^{-6}$ of the kinetic endpoint at $E=0$. In the five-dimensional quartic calculation the script directly verifies the full $66$ by $66$ Gram matrix and all rows at the displayed finite parameters.

The Lean file verifies modular inverse certificates for cubic interpolation and the parity blocks of the derivative rank, the sextic identity, the excluded endpoint calculation and algebra used in the trace adjustment and energy balance. The general construction, estimates and reconstruction are mathematical proofs on paper.

These are exact statements about a relaxation. The large kinetic energies are spurious. No stability under numerical tolerances, useful size of the multiplier degree $b$, or convergence rate for a given observable is asserted. Additional localizing inequalities or more stationarity equations can exclude the constructed points.

## References

- D. Keren, [Stationarity is not enough](https://arxiv.org/abs/2608.07047v3), Eqs. (4)–(5), Conjecture 1 and Proposition 1.
- D. Keren and Y. Zhou, [Strict non-tightness of the level-3 quantum bootstrap for a coupled three-dimensional double well, at an excited eigenstate](https://arxiv.org/abs/2610.03362v4), Proposition 9.
- Y. Zhou and D. Keren, [Convergence Without Finite Exactness in the Eigenstate Quantum Bootstrap](https://arxiv.org/abs/2610.07775v1), Lemma III.1, Theorem III.2 and §IV.C.
- R. M. Robinson, *Some definite polynomials which are not sums of squares of real polynomials*, Selected Questions of Algebra and Logic, Nauka, Novosibirsk (1973), 264–282. Cited via Zhou and Keren, ref. 37.
- E. Nelson, *Analytic vectors*, Annals of Mathematics **70** (1959), 572–615. See also Zhou and Keren, ref. 34.
- B. Reznick, [Uniform denominators in Hilbert's seventeenth problem](https://doi.org/10.1007/BF02572604), Math. Z. 220, 75–97 (1995).
