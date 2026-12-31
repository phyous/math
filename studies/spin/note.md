> **Scope of this earlier working note.** The example proves a restriction on the first term where a prime can appear in one probability series. Infinitely many prime hits require the stated p-curvature hypothesis. The calculation is unconditional for each tested prime. See the [revised paper](paper/paper.tex) and the [review](review.md).

# Prime factors in a single qubit probability

**Question.** Two magnetic pulses rotate a spin. Each pulse by itself has a simple exact solution. What can happen to the fractions in a formula for the chance of measuring spin up when we apply the pulses together?

We get a distinction between two concrete experiments. With the fields parallel, the Taylor coefficients of that probability use only the primes 2 and 7 in their denominators. Turn one field 90 degrees and we can prove that the probability is no longer algebraic as a function of time. Assuming a specific assertion in the release, infinitely many primes $p$ must occur, and a prime in this infinite set first appears **at order $p$ or order $p+2$**. We can decide which case applies to any given good prime with a short recurrence. Order refers to the exponent of time, starting at zero.

This is a statement about the exact arithmetic of one idealized quantum model. The observed probability is a smooth function of real time. The primes do not represent pulses, resonances or features a detector would resolve.

## The experiment

Take $X,Y,Z$ to be the usual Pauli matrices. Write $B=iX$, $C=iZ$, $D=BC=iY$. These square to $-I$ and satisfy the cyclic quaternion rules. In dimensionless units evolve from the common peak of two Lorentzian fields of half widths 1 and 4. Our convention is

$$U'=A U,\qquad U(0)=I,\qquad A(t)=\frac{16 B}{7(t^2+16)}+\frac{2 C}{7(t^2+1)}.$$

Thus the Hamiltonian with $\hbar=1$ is $iA$. The generator is traceless and anti-Hermitian at real times. Prepare the positive $Y$ eigenstate. The chance of measuring positive $Z$ at time $t$ is

$$T=U D U^{-1}=u B+v C+w D,\qquad F(t)=\frac{1+v(t)}{2}.$$

The formula follows by conjugating the initial density matrix $(I+Y)/2$. For instance, $F$ starts at $1/2$, with first derivative $-1/7$. The first few terms are

$$F(t)=\frac12-\frac{t}{7}+\frac{209t^3}{16464}-\frac{247363 t^5}{64538880}+\cdots.$$

For the control, point both fields along $X$ by replacing $C$ with $B$ in $A$. Then

$$F_{\parallel}(t)=\frac{1-\sin(2s(t))}{2},\qquad s(t)=\frac{2}{7}\arctan t+\frac{4}{7}\arctan(t/4).$$

Indeed $e^{2is}$ is the product of the ratios $(1+it/a)/(1-it/a)$ raised to powers $2/7,4/7$ respectively for $a=1,4$. The ratios and their inverses have power series over the Gaussian rationals with only powers of 2 in the denominators. Taking the indicated rational powers with constant term one introduces at most the prime 7, by solving the seventh-power identity coefficient by coefficient. Taking the imaginary part and dividing by two gives the assertion. Each single pulse is algebraic by the same argument.

## The two claims

The following argument applies with 4 replaced by **any positive rational width $r$ different from 1** and 16 in the numerator replaced by $4r$. The parallel control can then have finitely many extra denominator primes from the width. In this family a good prime means $p>7$ at which $r$ is a unit and $r^2-1$ is a unit. All primes above 7 are good for width 4.

1. For every such pair, $F$ is transcendental over $\mathbb C(t)$. For a good prime $p$, the first denominator hit before order $2p$, if any, is at $p$ or $p+2$. We give an exact test below. These statements use no conjecture.
2. Assuming **GrothendieckOnLine**, there are infinitely many hits of this kind for each fixed pair. There is no claim about the proportion of primes.

The [specified recurrence and hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L36044-L36058) occur directly in the [p-curvature clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37725-L37728). This is a separate assertion in the release that also discussed Langlands. Here we use its stated mathematical content as an assumption. We have no formal verification of this note.

## Why a finite collection of algebraic branches fails

The proof also covers a second experiment with the narrow pulse centered at $-1$ and the wider pulse of width 2 centered at $2$. In both cases let $f,g$ denote the narrow and wide quadratic denominators. The generator tends to zero like $t^{-2}$, so infinity is an ordinary point in the coordinate $1/t$. The four finite poles are simple. Their residue matrices are opposite pairs equal up to sign to $Z/7$ and $2X/7$. The exponent differences are nonintegral.

Suppose the monodromy had a common invariant line. A nonzero solution on it has a scalar multiplier under continuation around each pole. Nonresonant local solutions show that it has exponent $e_j$ at $z_j$, one of the two residue eigenvalues. Divide by the product of $(t-z_j)^{e_j}$. The new vector is single valued and holomorphic on the finite plane. At infinity the solution itself has a finite nonzero vector limit. So the new vector has integral growth exponent $-\sum e_j$, of absolute value at most $6/7$. It must be constant. This would give a common eigenvector of $X$ and $Z$, an impossibility.

The four local projective monodromies have order 7. They cannot preserve an unordered pair of lines since odd order would force each generator to fix both. The finite subgroups of the projective linear group of degree two containing an order-7 element are cyclic or dihedral, both excluded. The remaining proper positive-dimensional algebraic subgroups preserve a line or an unordered pair. To see the last point, a proper connected subgroup of $\mathrm{SL}_2$ is solvable. Its unique invariant line, or the pair for a torus, is preserved by its normalizer. The monodromy therefore has Zariski closure $\mathrm{SL}_2$.

Returning around loops to the initial point evaluates $F$ on this dense group by taking the $C$ component of a conjugated $D$, then shifting and scaling. That function is regular and nonconstant on the connected group. Its values on the group of loops cannot form a finite set. An algebraic germ would admit only finitely many values. This proves the first assertion and in particular excludes an algebraic fundamental matrix.

## How the release enters

Write $q=7fg$ and $P=qA$. For $R_j$ defined by $U^{(j)}=R_j U$, let $N_j=q^jR_j$. Then

$$N_0=I,\qquad N_{j+1}=qN_j'-j q'N_j+N_j P.$$

Take the field $\mathbb Q(i)$, dimension two and a finitely generated integral coefficient ring $\mathbb Z[i,1/M]$ clearing any fixed denominators in the chosen widths or centers. This is exactly the order of multiplication in the source. If $N_p$ vanished as a matrix polynomial modulo every sufficiently large rational prime $p$, each coefficient would be $p$ times an element of this ring. The source assertion would make both normalized solution columns algebraic over $\mathbb C(t)$, contrary to the preceding argument. Thus conditionally there are infinitely many primes with nonzero polynomial $N_p$.

At odd primes we may use the four quaternion coordinates for the reduction. They are rational functions with rational coefficients. After adjoining a square root of $-1$ in an algebraic closure of the residue field, the four basis matrices remain linearly independent. This avoids losing one component at a split prime.

**The remaining difficulty** is that a nonzero polynomial matrix can vanish at the chosen start, or give zero in a single measured quantity. Both issues must be addressed to make a prediction for $F$.

## No ordinary point can hide the whole matrix

Fix a good prime. Work over an algebraic closure in characteristic $p$. For the offset experiment the four poles also stay distinct for all $p>7$. The identities below follow by differentiating in characteristic zero and reducing the resulting rational matrices. The product rule and the vanishing of $p$th derivatives of rational functions give

$$R_{p+j}=R_j R_p,\quad R_p'=[A,R_p],\quad N_p'=[A,N_p],\quad \operatorname{tr}N_p=0.$$

For example, differentiate $R_jU$ a further $p$ times. Only the term $R_j U^{(p)}$ remains. Comparing the two expressions for $R_{p+1}$ gives the commutator. The trace identity follows by differentiating $\det U=1$ a total of $p$ times, using the two columns. No characteristic-$p$ fundamental matrix is assumed.

First, the degree of every entry of $N_p$ is at most $2p$. In the variable $s=1/t$, the transformed system is regular at zero. The operator $(-s^2\partial_s)^p$ has leading coefficient $(-s^2)^p$ and all lower coefficients vanish modulo $p$. Apply to $1,s,\ldots,s^{p-1}$ in turn to see this, since each differentiated monomial acquires a product of $p$ consecutive integers. Thus $R_p$ has a zero of order at least $2p$ at infinity. Multiplication by $q^p$ gives the bound.

At each pole $z$, the recursion gives

$$N_p(z)=q'(z)^p\prod_{j=0}^{p-1}(\operatorname{Res}_z A-j I)=0$$

because the residue is diagonalizable with eigenvalues in the prime field. The determinant has zero derivative by horizontality. Its degree is at most $4p$, and each of the four zeros has multiplicity at least $p$ if it is nonzero as a polynomial. In that case it is a nonzero constant times $(fg)^p$, proving the pointwise assertion.

**The nilpotent case is essential.** Suppose $N_p$ is nonzero with identically zero determinant. Write it as $w h(-h_2,h_1)$ with $h$ a primitive polynomial column spanning its kernel. The scalar $w$ is polynomial because $h_1,h_2$ are coprime. Let $d$ be the larger component degree. Horizontality implies $h'-Ah=b h$ for a rational function $b$. The vector never vanishes simultaneously in both components, so $b$ has at most simple poles at the four punctures with residues $-e_j$ for choices of residue eigenvalues $e_j$. At infinity $b=d/t+O(t^{-2})$. Summing residues gives the congruence

$$7d\equiv-\sum_j 7e_j\pmod p,\qquad \left|\sum_j 7e_j\right|\le 6$$

using the indicated integer lifts. A constant $h$ would be a common eigenvector. Thus $d\ge (p-6)/7$.

Let $k$ be the order of a common zero of the entries at a pole and $M_0$ the leading nonzero matrix. Then $kM_0=[\operatorname{Res} A,M_0]$. The diagonal centralizer has no nonzero nilpotent element. Consequently $k$ reduces to one of $\pm2/7$ at the first pair, or $\pm4/7$ at the second pair. Let $h_j^*$ be the smaller positive residue of $\pm j/7$ for $j=2,4$. The two integers $7h_j^*=m_jp\pm j$ use distinct positive $m_j$ because $\pm2$ and $\pm4$ are disjoint modulo 7. Hence $h_2^*+h_4^*\ge (3p-6)/7$.

A common zero at an ordinary point would have order at least $p$ by the same horizontal equation with no pole. These orders count toward the degree of $w$. Consequently

$$2p\ge\deg N_p=2d+\deg w\ge 2d+2(h_2^*+h_4^*)+p>2p$$

for $p>24$. For $p=11,13,17,19,23$, the lower bounds on $2d+2(h_2^*+h_4^*)$ are respectively $14,20,24,22,24$, again larger than $p$. This contradiction proves the assertion for all good primes.

## Passing to one measurable probability

For centered pulses $A(t)$ is even and lies in the span of $B,C$. Successive derivatives of $U$ at zero alternate between the spans of $I,D$ at even orders and $B,C$ at odd orders. Write $R_p(0)=bB+cC$. Differentiating $T=UDU^{-1}$ a total of $p$ times gives

$$T^{(p)}(0)=[R_p(0),D]=2(cB-bC).$$

Thus $F^{(p)}(0)=-b$. At order $p+1$ the measured component vanishes by parity. Since $T'=[A,T]$ and $A'(0)=0$, two more derivatives give $\operatorname{ad}_{A(0)}^2 T^{(p)}(0)$ modulo $p$. Write $A(0)=xB+zC$, with $x=4/(7r)$ and $z=2/7$. We obtain

$$F^{(p+2)}(0)=4x(zc+xb)\pmod p.$$

If $b=0$ and $c$ is nonzero, this expression cannot vanish. If the whole matrix polynomial is zero, the $p$th derivatives of the conjugation representation vanish modulo $p$ as rational matrices, and so do all subsequent derivative matrices by recursion. All derivatives at the start are integral at a good prime by the ordinary differential equation. Dividing the $n$th derivative by $n!$ introduces no $p$ before order $p$ and exactly one possible factor of $p$ for $p\le n<2p$. This proves both the finite test and the conditional infinite assertion.

## A different test with displaced pulses

The same no-zero lemma applies to the asymmetric pair

$$A(t)=\frac{8B}{7((t-2)^2+4)}+\frac{2C}{7((t+1)^2+1)}.$$

For **each fixed rational start** $t_0$ and **each fixed nonzero rational linear functional** on the four quaternion amplitudes of $U(t_0+h,t_0)$, every prime with nonzero $N_p$ outside a finite exceptional set hits at one of orders $p$ through $p+3$. These are amplitudes. The statement about one probability used the centered symmetry above.

Indeed $A,A'$ are independent at $t_0$ over the rationals since the relevant Wronskian has numerator proportional to $t_0^2-2t_0-4$. The four matrices

$$I,\quad A,\quad A'+A^2,\quad A''+2A'A+AA'+A^3$$

span the quaternion algebra. The last contributes the missing commutator direction. For a functional $\ell$ the pairing $(V,W)\mapsto\ell(VW)$ is nondegenerate in characteristic zero because every nonzero rational quaternion is invertible. Its determinant and that of the displayed basis remain nonzero outside finitely many primes. Also exclude the primes of bad reduction of the start, coefficients and denominator. By $R_{p+j}=R_jR_p$, at least one of the four tested derivatives must survive. The length four is needed in general at a good prime. For $p=11$, $t_0=0$ and functional $3a-2b+c$ on $a I+b B+c C+d D$, the four derivative residues are $0,0,0,6$. This is a local sharpness example, without any assertion of infinitely many four-term delays.

## Arithmetic experiments

All 9,588 primes from 11 through 100,000 were tested. The centered width 4 was chosen after looking at widths 2, 3 and 4 through 5,000 to find a useful delayed example. The large scan includes a second delayed prime above that range. These counts have no statistical sampling interpretation.

| Test | Number of primes | Exceptions or detail |
|---|---:|---|
| Centered, first hit at $p$ | 9,585 | Includes nonzero nilpotent cases 17 and 53 |
| Centered, first hit at $p+2$ | 2 | 1,009 and 36,269 |
| Centered, absent through $2p-1$ | 1 | 5,351 |
| Centered, both fields along $X$ | 0 hits | All 9,588 controls |
| Offset, zero polynomial | 5 | 17, 23, 29, 139, 91,331 |
| Offset, nonzero nilpotent | 2 | 109 and 829 |

Three calculations check the mechanism. We evolved the real three-component expectation directly, computed the normalized complex column series through the first obstructed coefficient, and formed the complete polynomial $N_p$ on both models for every prime through 1,009 and for 5,351 in the centered case. We also used unreduced integer derivatives through 10,000 and checked the first hit for 5,351 all the way to order 10,701. The offset scan used three starts. An adaptive Schrödinger solver and a product of exact short rotations agreed on a real-time grid to within $3\times10^{-9}$ in probability. That last check tests the model and sign convention only.

## Prior work and limits

- [Shiroyan, Vasilev and Vitanov](https://arxiv.org/abs/2607.27466) and [Ishkhanyan and Grigoryan](https://arxiv.org/abs/1402.1326) study Lorentzian and Heun-solvable two-state drives. The distinction here concerns the exact series of a specific measurement. Transcendence allows closed forms in transcendental special functions.
- [Bostan, Caruso and Roques](https://arxiv.org/abs/2304.05061) survey algebraicity and $p$-curvature. [Bouw](https://arxiv.org/abs/0705.0458) studies zero divisors, polynomial solutions and nilpotent curvature in the Fuchsian accessory parameter problem. The order argument here uses the particular four exponents and the absence of a common line.
- [Patel, Shankar and Whang](https://arxiv.org/abs/1811.04538) cover generic punctured curves in rank two. Our four points have algebraic cross ratio. The usual physical rigidity condition on the four-punctured sphere also fails here. The local classes are noncentral, giving character variety dimension $4\cdot2-2\cdot3=2$ at an irreducible point. See [Esnault and Groechenig](https://arxiv.org/abs/2606.16873) on variants of rigidity. We have not excluded every possible reduction to a known case.
- [Lam and Litt, Conjecture 1.1.1](https://arxiv.org/abs/2501.13175) propose much broader algebraicity and integrality principles for individual expansions. The proposed contribution here is a small explicit window in one physical probability, obtained from the ordinary matrix assertion by checking both possible losses of information.

Priority and correctness still need outside review. The examples do not establish a new experimental effect, a limitation on numerical control, or the truth of the source conjecture.
