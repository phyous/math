## Abstract

We give a certified exclusion with a parity argument propagating it to unbounded scales. On a sphere draw all directions whose unscaled endpoints have integer coordinates and squared length $n$. We give a reduction of the fourth-moment obstruction to the squarefree part of $n$ and a short list of primes. In particular, write $n=t m^2$ with $t$ squarefree. For every $t\le 10^6$ and **every** positive integer $m$, a nonempty shell fails to be a spherical 4-design. The computer only checks $506\,597$ starting values and $78\,497$ local coefficients. The propagation to unbounded $m$ is analytic. It uses rotations, a count of neighboring lattices and an elementary parity argument that also treats the primes dividing $t$. This gives an obstruction to exact fourth-order relaxation by any transition preserving the uniform sample.

## What is at stake

Let $X_n=\{x\in\mathbb Z^3:\|x\|^2=n\}$ and $N_n=|X_n|$. A spherical 4-design would integrate every polynomial of degree at most four against uniform probability on the unit sphere by taking its ordinary average on $X_n/\sqrt n$. Sign changes and permutations already get all degrees up to three right. Write

$$
P(x)=5(x_1^4+x_2^4+x_3^4)-3\|x\|^4,\qquad
S(n)=\sum_{x\in X_n}P(x).
$$

This is a harmonic polynomial, since the Laplacians of the two terms are both $60\|x\|^2$. On a nonempty shell the design condition is exactly $S(n)=0$. Indeed this sets the fourth moment of a coordinate on the unit sphere to $1/5$. Squaring the sum of the three squared coordinates then sets every mixed moment $x_i^2x_j^2/n^2$ for $i\ne j$ to $1/15$. All remaining cases follow by symmetry. Odd moments vanish, so the same obstruction excludes 5-designs.

Pache [1, Lemma 24 and Proposition 26] gives a weighted theta series and tests the cubic example through $n=1200$. Bannai and Miezaki [2, §7(3)] ask whether any lattice shell in three dimensions can have strength four. A preliminary collision-grid calculation by this project tested $n\le 10^6$. The result below replaces that absolute cutoff by a cutoff on the squarefree part. We do not settle the general three-dimensional question or the case of all squarefree indices.

## The local law

For an odd prime $p$ let

$$
 b_p=S(p^2)/12+\left(\frac{-1}{p}\right)p^4.
$$

Here $S(1)=12$, parentheses denote the Legendre symbol with value zero on multiples of $p$, and $S$ of a noninteger is zero. The identity below is Shimura's half-integral weight $T(p^2)$ coefficient relation [5], specialized to weight $11/2$ for the cubic harmonic theta series of Pache [1, Lemma 24 and Proposition 26]. The middle exponent is $5-1$ and the last is $2\cdot5-1$. We rederive the formula directly to fix all constants. The relation is

$$
S(p^2n)+\left(\frac{-n}{p}\right)p^4S(n)+p^9 S(n/p^2)=b_p S(n). \tag{1}
$$

Every $b_p$ is an **even integer**. Indeed the axial orbit in $S(p^2)$ contributes $12p^4$. All other signed permutation orbits have size $24$ or $48$. Two equal absolute values and a zero would require $2a^2=p^2$. Three equal nonzero absolute values would require $3a^2=p^2$. Both are impossible. Thus after dividing by 12 the nonaxial contributions are even and the two remaining odd numbers cancel modulo two. At the remaining prime we have $S(4n)=16 S(n)$, because a sum of three squares divisible by four has three even coordinates.

### Counting rotations

We use the line construction of neighbors as in Chenevier [3, §1]. For each isotropic line $\ell$ in $\mathbb F_p^3$ for the dot product, take an integer lift $a$ generating $\ell$ with $p^2\mid a\cdot a$. Add $p$ times a suitable vector to any first lift to obtain this divisibility. The neighbor of $L=\mathbb Z^3$ is

$$
 M_\ell=\{x\in L:x\cdot a=0\bmod p\}+\mathbb Z\,a/p.
$$

This is the classical line description [3, Eqs. 1.2–1.3]. Different lifts give the same lattice. Indeed writing another lift as $c a+p v$ with $c$ a unit modulo $p$, its squared length condition gives $a\cdot v=0\bmod p$. The sublattice in braces has index $p$ in both $L$ and $M_\ell$. The lines number $p+1$. A ternary nondegenerate conic has a point here since the sets of squares and of $-1$ minus squares have sizes summing to $p+1$. Lines through the point parametrize the conic, including the tangent.

Each neighbor is a rotation of $L$. We spell out a parametrization that will also compute $b_p$. For an integer quaternion $q$ of norm $p$ use the rotation $R_q v=qv\bar q/p$ of the imaginary subspace. Its matrix has denominator $p$. The numerator is nonzero modulo $p$, since its diagonal together with the norm recovers four times each squared quaternion coordinate. Its columns are pairwise orthogonal isotropic vectors modulo $p$, so they span a line. In dimension three a totally isotropic subspace has dimension at most one. Therefore $R_q L\cap L$ has index $p$ in $R_q L$, hence in $L$ by equal volume. For a nonintegral generator $a/p$ its integrality of squared norm and of inner products with the intersection identifies $R_q L=M_\ell$.

Two rotations give the same lattice precisely when the rational unit quaternion $\bar q q'/p$ acts by a signed permutation. In that case four times each of its squared coordinates is integral by the same diagonal calculation. Its coordinates have odd denominator dividing $p$, so they are integral. There are exactly eight such units, all acting by signed permutations. Jacobi's four-square formula gives $8(p+1)$ integer quaternions of norm $p$. This accounts for every line once after dividing by eight.

Average $P(R x)$ over the signed permutations of $x$ for each chosen neighbor rotation $R$. A signed-permutation invariant quartic is a linear combination of $\sum x_i^4$ and $\|x\|^4$; imposing harmonicity leaves just $P$ up to scale. Therefore the sum of the $P$-moments over all neighbor shells of norm $n$ equals $c_p S(n)$ for a constant independent of $n$.

Count those same vectors directly. A nonintegral neighbor vector of squared length $n$ is $y/p$ with $y\in X_{p^2n}$ nonzero modulo $p$ and lies on precisely one neighbor, by the lift description. Their total contribution is $p^{-4}S(p^2 n)-S(n)$. An integer vector $x\in X_n$ nonzero modulo $p$ lies in as many neighbors as there are isotropic lines in $x^\perp$. For $p\nmid n$ this plane has determinant class $n^{-1}$, so the number is $1+(\frac{-n}{p})$. For $p\mid n$ it has a one-dimensional radical, hence just one isotropic line. Vectors zero modulo $p$ belong to all $p+1$ neighbors and contribute the extra $p^5 S(n/p^2)$. Summing and multiplying by $p^4$ gives (1) with coefficient $p^4 c_p$. Taking $n=1$ identifies it as $b_p$.

## Why a scale cannot hide the discrepancy

Fix $p$. Let $D=p^9$, $b=b_p$, and define integers $U_0=0$, $U_1=1$, $U_{j+2}=bU_{j+1}-D U_j$. For a base $a$ with $p^2\nmid a$, iteration of (1) gives

$$
 S(ap^{2j})=S(a)\left[U_{j+1}-\left(\frac{-a}{p}\right)p^4 U_j\right].
$$

Modulo two the $U$'s alternate $0,1$. If $p\nmid a$, the bracket is odd for all $j$, **even if $b_p=0$**. When $p\mid a$ the bracket is $U_{j+1}$. We need to rule out zeros of this sequence beyond its first step.

If $b\ne0$, every positive index gives a nonzero term. The proof is by descent. An odd index is immediate. The recurrence gives, by simultaneous induction,

$$
 U_{2k+1}=U_{k+1}^2-DU_k^2,\quad
 U_{2k+2}=U_{k+1}(bU_{k+1}-2DU_k).
$$

In a first positive zero at index $2k+2$, the first factor cannot vanish. If $k$ is odd, $bU_{k+1}$ is divisible by four while $2DU_k$ is twice an odd integer. If $k$ is even, write $U_k=bv$ by induction in the recurrence. Cancelling $b$ would give $U_{k+1}=2Dv$, again impossible. Conversely when $b=0$ exactly the even-index terms vanish.

Consequently, for positive squarefree $t$,

$$
 S(tm^2)=0\quad\Longleftrightarrow\quad
 S(t)=0\ \text{or some odd }p\mid t\ \text{has } b_p=0
 \text{ and }v_p(m)\text{ odd}. \tag{2}
$$

Apply the local formula one prime at a time, taking out factors of two separately. The shared-prime exception is important. Simply invoking the parity argument for primes outside $t$ would leave all multiples with a repeated prime factor of $t$ unproved. The accompanying Lean file proves the two doubling identities and both nonvanishing arguments for arbitrary even $b$ and odd $D$, without a bound on the exponent.

## A finite certificate for infinitely many shells

For $t\le 10^6$ squarefree, $t=7\bmod8$ gives empty shells, since three squares cannot have this residue and even scales reduce by four. For each remaining $t$, we certify $S(t)\ne0$ modulo $1\,000\,000\,007$. To evaluate every required $b_p$ without expanding to $p^2$, use $e=(1,0,0)$ in the rotation proof. Coordinate symmetry and the eight choices of representative give

$$
16 b_p=\sum_{a^2+b^2+c^2+d^2=p}
P(a^2+b^2-c^2-d^2,\,2(bc+ad),\,2(bd-ac)).
$$

For example, summing $P(q e_i\bar q)$ over the six unit vectors $e_i$ and over $q$ gives $8b_p S(1)=96b_p$. Sign reversal leaves the even polynomial unchanged. Cyclic permutation of the imaginary components of every quaternion equates the other sums. Division by six gives the stated 16.

Here is an explicit fast computation. Let $F_j(z)=\sum_{x\in\mathbb Z}x^{2j}z^{x^2}$ with $0^0=1$, $A_j=(z\,d/dz)^j F_0^2$ and $[n]$ denote coefficient extraction. Use

$$
 S(n)=15[n] F_2 F_0^2-3n^2[n]F_0^3.
$$

Expanding the three fourth powers in the quaternion formula gives the first-coordinate sum $[p](2A_0 A_4-8 A_1 A_3+6 A_2^2)$ and the sum for **each** transverse coordinate $[p](32F_2^2 F_0^2+96F_1^4)$. Odd terms vanish by sign. Multiply their total by five and subtract $3p^4[p]F_0^4$.

| Certificate | Indices | Zero residues |
|:--|--:|--:|
| Eligible squarefree $t$ | 506,597 | 0 |
| Odd primes $p\le 10^6$ | 78,497 | 0 |

Nonzero reduction implies nonzero over the integers. This single modulus would be inconclusive for a zero residue. Equations (1)–(2) now prove the claim, including square multipliers with arbitrarily large prime factors.

We also tested direct signed enumeration through $10^4$, enumerated quaternions for odd primes through 200, and tested 1,992 instances of (1). For a sign check, $b_3=-156$ and $S(9)/S(1)=-75$, two different numbers. A separate product computation matches all one million shell coefficients using Pache's $\Delta_8\theta_3^3$. The prime coefficients agree with the corresponding coefficients of $\eta(z)^8\eta(2z)^8(2E_2(2z)-E_2(z))$ modulo the same modulus. This last numerical comparison is a control. We do not need a modular identification of the neighbor operator.

## What a simulation can and cannot fix

Fainsilber, Kurlberg and Wennberg [4, Eqs. 6–9] describe equal-weight scattering on integer spheres. Consider *one centered shell* of such directions. For a transition matrix $W$ preserving the uniform distribution, let $h_x=P(x)/n^2$. If the intended continuum update sends this fourth harmonic to $\lambda h$ with $\lambda\ne1$, the root mean square residual is at least

$$
\left|1-\lambda\right|\,\frac{|S(n)|}{N_n n^2},
$$

since its mean is $(1-\lambda) S(n)/(N_n n^2)$. Our result makes this bound strictly positive for every covered shell. The set includes genuinely increasing samples. For $n=p^2$ the same neighbor count with the constant polynomial gives $N_{p^2}=6(p+1-(\frac{-1}{p}))$.

The obstruction concerns *exactness*, not the size of an engineering error. Reweighting can evade it. On the $n=9$ shell, give the six axial points a total mass $13/40$ and the 24 points of type $(1,2,2)$ mass $27/40$, distributed equally within each orbit. The two values of $P$ are $162$ and $-78$, so the weighted fourth moment is exact. Both the shell and the weighting rule matter.

## Sources

1. C. Pache, [Shells of selfdual lattices viewed as spherical designs](https://hal.science/hal-00004264v1/file/harpacven.pdf), §9, especially Lemma 24 and Proposition 26 (2005).
2. E. Bannai and T. Miezaki, [Toy models for D. H. Lehmer's conjecture II](https://arxiv.org/abs/1004.1520), §7(3). Their main results concern plane lattices.
3. G. Chenevier, [Statistics for Kneser p-neighbors](https://arxiv.org/abs/2104.06846), §1. The line construction is standard. We also use Jacobi's classical four-square identity $r_4(p)=8(1+p)$ for an odd prime.
4. L. Fainsilber, P. Kurlberg and B. Wennberg, [Lattice points on circles and discrete velocity models for the Boltzmann equation](https://arxiv.org/abs/math/0405171).
5. G. Shimura, [On modular forms of half integral weight](https://doi.org/10.2307/1970831), Annals of Mathematics **97** (1973), 440–481, §1.
