## Abstract

A model of a vibrating chain can forbid energy transfers because its allowed combinations of waves satisfy extra conservation laws. Which laws survive if we include *every* exact resonance, and at what number of interacting waves is this list complete? For periodic Fermi–Pasta–Ulam–Tsingou chains of every odd length $N$ we determine the saturation order starting at six waves. Its value is governed by the largest prime factor $P$, with distinct regimes at $P$, $P+1$ and $P+2$. Lengths 35, 63 and 49 all have largest prime 7 and require orders 7, 8 and 9 respectively. The proof uses a shortest-relation argument with momentum enforced. We count diagonal quadratic invariants imposed by kinematics alone. The orders assume that no allowed interaction has zero strength. In a chain with only a quartic anharmonic term every odd-order process vanishes, and the 49-particle ring keeps its three extra invariants until at least 14 waves, not 9.

## Question and result

For the nearest-neighbor chain with equal masses, scale time so that
$$
  \omega_k=2\sin(\pi k/N),\qquad 1\le k<N.
$$
An $m$-wave resonance is a list of nonzero modes with signs $\sigma_j=\pm1$ satisfying
$$
  \sum_j\sigma_j k_j=0\bmod N,\qquad
  \sum_j\sigma_j\omega_{k_j}=0.
$$
Repeated modes are allowed. Let $\mathcal I_K$ be the real space of vectors $\Omega$ satisfying $\sum_j\sigma_j\Omega_{k_j}=0$ for all resonances with $m\le K$. In complex canonical mode variables a quadratic $\sum_k\Omega_k |a_k|^2$ generates phase rotations. A monomial with signs distinguishing $a_k$ from $\overline a_k$ is unchanged by every such rotation precisely when the signed sum is zero. This gives the common diagonal quadratic invariants, with no assumption on the sizes of the nonzero coefficients.

In [Comito, Lotriglia and Bustamante, §4.1 and Table 1](https://arxiv.org/abs/2502.21293v1) the calculation through five waves is by a resonant cluster matrix. Their §5 explicitly asks about the change in the number of invariants as six, seven and higher orders are included. We address the kinematic saturation question for odd lengths. That is only part of their question. We give the final count and the order at which it is reached, not the count at every order in between. [Bustamante, Hutchinson, Lvov and Onorato, §§6–7 and 11](https://arxiv.org/abs/1810.06902v1) give the pairing and cyclotomic constructions, bases of vanishing sums and algorithms for all resonances. Their Proposition 11.21 bounds the minimum size of a non-pairing resonance for $N=2p$. Our threshold concerns the last missing independent constraint across all orders in a different family. We use their constructions and give the low-weight obstructions separately.

**Theorem.** Suppose $N\ge3$ is odd. Write $P$ for its largest prime factor, $q=N/P$ and $\varphi$ for Euler's totient. Put $J_K=\dim\mathcal I_K$. Then $J_\infty=\varphi(N)/2$, and the smallest $K\ge6$ with $J_K=J_\infty$ is
$$
 K_*(N)=
 \begin{cases}
 6 & q=1\ \text{or}\ P=3,\\
 \max(6,P) & 1<q<P,\\
 P+1 & q\ge P,\ P\ge7,\ 3\mid N,\\
 P+2 & q\ge P,\ P\ge5,\ (P=5\ \text{or}\ 3\nmid N).
 \end{cases}
$$

The six-wave floor is part of the question. For example at $N=9$ the five-wave count is already final. A model retaining every kinematically allowed interaction through the stated order will lose no more diagonal quadratic conservation laws when higher exact resonances are added. At $N=49$ even an eight-wave truncation leaves three extra ones. Any model omitting interactions, or having some of zero strength, can retain more laws. We do not calculate the actual coefficients in a higher-order normal form or deduce a thermalization time.

## Folding the modes

Indices below are cyclic. Sextets
$$
 (k,l,-k-l)\quad\longleftrightarrow\quad(-k,-l,k+l)
$$
are allowed whenever all entries are nonzero. With $d(k)=\Omega_k-\Omega_{-k}$ and $d(0)=0$, they give $d(k+l)=d(k)+d(l)$. This also holds when an entry is zero by the definition of $d$. A finite cyclic group has no nonzero additive map to the reals. Thus $\Omega$ is symmetric at every order under consideration.

Write $\zeta=e^{2\pi i/N}$, $s(j)=\sin(2\pi j/N)$ and $h(j)=\operatorname{sgn}(s(j))\Omega_{2j}$ for $j\ne0$, with $h(0)=0$. This identifies symmetric coefficients with odd real functions on the cycle. A relation of signed sines with terms $\tau s(j)$ gives an integer row
$$
 F=\sum \tau(\delta_j-\delta_{-j}),\qquad
 \sum_x F_x\zeta^x=0,\qquad F_{-x}=-F_x.
$$
Here $\delta_j$ is the unit vector at $j$. The row imposes $\langle F,h\rangle=0$. Indeed the physical sign of a term is $\sigma=\tau\operatorname{sgn}(s(j))$. Either physical mode $2j$ or $-2j$ has frequency $2|s(j)|$, and both give the same $\Omega$. Thus each term contributes independently either $j$ or $-j$ to momentum after division by two, which is invertible modulo $N$. Conversely these choices describe every resonance after folding.

A reduced row uses $L=\|F\|_1/2$ terms, obtained by taking one representative of each opposite pair of coordinates and using its signed coefficient. Any longer representation has $m-L$ even, by cancellation. At length $L$, momentum is possible exactly when the reduced indices can be independently signed to sum to zero modulo $N$. At length at most $L+2$ it is always possible. If the defect is $D\ne0$, append a cancelling frequency pair with index $-D/2$ twice and opposite frequency signs, choosing both momentum contributions equal to $-D/2$.

For a prime $p\mid N$ write
$$
 C_{p,r}=\sum_{\ell=0}^{p-1}(\delta_{r+\ell N/p}-\delta_{-r-\ell N/p}),
 \qquad 1\le r\le(N/p-1)/2 .
$$
These rows vanish at $\zeta$ by a geometric sum and occur by order $p+2$. They span every allowed row over the reals. Indeed an integer row vanishing at $\zeta$ vanishes at every primitive root by cyclotomic conjugacy. In the finite Fourier transform this excludes precisely the unit frequencies. For a fixed $p$, the displayed rows span the odd functions periodic modulo $N/p$, whose Fourier frequencies are the multiples of $p$. Those sets cover the nonunits. Grouping frequencies in opposite pairs gives a real odd decomposition and proves the span assertion. There are $\varphi(N)/2$ remaining sine directions. This proves the dimension formula and the general upper bound. All primes smaller than $P$ cost at most $P$ waves.

## Two cheaper constructions

If $1<q<P$, assign minus signs to $d=(P-q)/2$ of the indices $r+\ell q$ in the $P$-cycle and plus signs to the others, for momentum only. The signed sum is $q(r+\sum_\ell\epsilon_\ell\ell)$. Translating the minus subset by $t$ modulo $P$ changes the expression in parentheses by $-2dt\bmod P$. Since $0<d<P$, we can make it zero modulo $P$.

If $P\ge7$ and $3\mid N$, replace the sine at $r$ by
$$
 -s(r+N/3)-s(r-N/3).
$$
This differs from the original row by a triple, already available. No index vanishes since $0<r<q/2<N/3$. Give both new terms positive momentum orientation and give $m=(P-3)/2$ of the remaining $P-1$ indices positive orientation. The total sign imbalance is zero. The weighted sum of the indices $\ell=1,\ldots,P-1$ vanishes modulo $P$ provided the positive subset sums to zero there. For even $m$ use opposite pairs. For odd $m$, $P\ge13$, take $1,2,-3$ and fill out with opposite pairs avoiding these three pairs of residues. This gives order $P+1$. The pair adjustment earlier covers every other upper bound.

## When a row is too short

We need a lower bound on the length at which an entire independent part of the row space can first be seen. Write
$$
 N=P^e M,\qquad H=P^{e-1},\qquad q=HM,\qquad P\nmid M .
$$
Use coordinates $(i,a)$ modulo $P^e$ and $M$. Choose primitive roots $\xi,\eta$ of these orders with $\zeta=\xi\eta$ by the Chinese remainder theorem, taking $\eta=1$ for $M=1$. For an integer row $F$ set
$$
 z_i=\sum_a F_i(a)\eta^a.
$$
Since the degree of the extension from $\mathbb Q(\eta)$ to $\mathbb Q(\eta,\xi)$ is $\varphi(P^e)$ by multiplicativity, the minimal polynomial of $\xi$ over $\mathbb Q(\eta)$ is $\sum_{t=0}^{P-1}X^{tH}$. Thus $\sum_i z_i\xi^i=0$ forces $z_i$ to be constant on each block $i\bmod H$. This follows by comparing coefficients after multiplying that polynomial by a polynomial of degree below $H$.

For odd $F$ we have $z_{-i}=-\overline z_i$. A nonzero block at $u\ne0\bmod H$ comes with its opposite and costs at least $2P$ in $\ell^1$ norm. A nonzero block at $u=0$ has purely imaginary value. A single signed odd-order root cannot be purely imaginary, so this block also costs at least $2P$.

**Equality.** At norm $2P$ a row with some $z_i\ne0$ is, up to sign, $C_{P,r}$ for one $r$. In two opposite blocks each row of the array must have norm one. A signed odd-order root has a unique such representation, so the same entry repeats along the block. In a centered block each row must have norm two. A nonzero purely imaginary sum of two signed odd-order roots must have opposite signs and opposite exponents. Indeed equal signs would require two cosines summing to zero, impossible at odd order, and opposite signs require equal cosines. The nonzero sine then determines the exponent uniquely since supplementary angles cannot both occur at odd order. This gives a repeated row $\delta_a-\delta_{-a}$. In either case holding $i\bmod H$ and $a\bmod M$ fixed gives a coset modulo $q$, as claimed.

**A separating invariant.** For $q>1$ we construct an odd function $h$ pulled back from $\mathbb Z/q$ that vanishes outside the units and has $h(1)\ne0$. For each prime power $b^t$ exactly dividing $q$ use the local function
$$
 f_b(x)=1_{x=1}-1_{x=1+b^{t-1}} \quad\bmod b^t.
$$
Take the product $f$ on the Chinese remainder coordinates and put $h(x)=f(x)-f(-x)$. Both local support points are units. At $-1$ a local factor is zero except for $b^t=3$, where it is $-1$. Thus $h(1)\ne0$. Each local Fourier transform is zero at frequencies divisible by $b$, by subtracting two characters. For fixed $i$ the function of $a\bmod M$ therefore contains only primitive $M$ frequencies. Every row with all $z_i=0$ annihilates $h$ by conjugacy, including the trivial case $M=1$. Yet
$$
 \langle C_{P,r},h\rangle=2P h(r).
$$
This separates $C_{P,1}$ from all relations shorter than $P$. Further, only unit cosets can break this invariant at length $P$. For a unit $r$ momentum requires $q\mid\sum_\ell\epsilon_\ell$. When $q>P$ this is impossible by odd parity. When $q=P$ it requires all signs equal, giving sum $\pm Pr\bmod P^2$, nonzero. This proves the lower bounds through order $P$.

## Ruling out one extra wave

It remains to exclude order $P+1$ for $q\ge P$, $P\ge5$ and either $3\nmid N$ or $P=5$. We give the low-weight detail since cancellations between different primes could otherwise defeat a cycle argument.

**Short vanishing sums.** On an odd cycle of length $D>1$ with least prime factor $b$, a nonzero integer row vanishing at a primitive root has norm at least $b$. Equality requires a constant-sign $b$-cycle with coefficients of magnitude one. An odd row costs at least $2b$.

For proof, induct by removing the largest prime power as in the block calculation. A nonzero projected block costs at least the largest prime in general, twice that prime for an odd row. Equality in the general bound requires that the largest prime be $b$, hence $D$ is a prime power. One constant block of unit entries gives the claimed cycle. If all projected rows vanish, the induction hypothesis applies separately to each nonzero row on the remaining factor. Equality in the general bound requires just one such row, lifting its cycle. For odd arrays the center row is odd and other rows occur in opposite pairs. The remaining factor 1 permits no nonzero vanishing row. This proves the bounds.

Consider a row with nonzero projection and reduced length exactly $P+1$. Shorter lengths were treated above and a reduced length $P$ cannot be padded by just one term. There is a single active pair of blocks or one active centered block. The excess over the minimum norm is two. Inactive rows cannot use it by the short-sum bound. In the paired case all rows of the active blocks are canonical unit rows except possibly one opposite pair of norm two. In the centered case they are canonical rows of norm two except possibly one opposite pair of norm three or the row $i=0$ of norm four. In both cases there are rows of minimum size fixing the canonical representation uniquely. The difference in an exceptional row from its canonical value vanishes at $\eta$.

If $3\nmid M$, such differences are impossible. In the paired case their norm is at most three. In the centered case a norm-three row differs by at most five, and equality five would need no cancellation with the canonical row, forcing both signs, contrary to the equality condition when $b=5$. At $i=0$ an odd difference of norm at most six is impossible. If $M=1$ there is no nonzero difference at all.

**The exceptional prime 5.** Suppose now $P=5$ and $3\mid N$. Then $M=3^a$ and $q\ge P$ implies $q\ge9$. Every vanishing difference on $M$ is constant on triples spaced by $M/3$, by the same minimal polynomial calculation. A nonzero difference with norm at most five must be one signed triple. Raising a canonical row's norm by one requires exactly one cancellation. At $i=0$ the odd difference of norm at most six must be two opposite signed triples and raising the norm by two requires both canonical entries to cancel. Consequently, after folding the opposite rows, the only possibility is a $5$-cycle with one term $j=r+\ell_0 q$ replaced by the negative of the two terms at $j\pm N/3$. Indeed those shifts fix the $5$-power coordinate and run through the other two members of its triple. The replacement is invisible to $h$ because its projected rows are zero. We only need to exclude unit $r$.

Write $\epsilon_+,\epsilon_-$ for the momentum signs of the two replacements and $Z$ for the sum of all six signs. Momentum modulo $q$ requires
$$
 rZ+(N/3)(\epsilon_+-\epsilon_-)=0\bmod q.
$$
For opposite signs we have $q/3\mid Z$, with $q/3$ odd and at least three. The even integer $Z$ has magnitude at most four, forcing $Z=0$. But $q$ does not divide $2N/3=10q/3$. For equal signs we get $q\mid Z$, hence $Z=0$. Reverse all signs if necessary so both new terms are positive. Exactly one of the four other indices, say $\ell_*$, is positive. Dividing the total momentum by $q$ gives, modulo five,
$$
 2\ell_0+2\ell_*-\sum_{\ell\ne\ell_0}\ell
 \equiv 2(\ell_*-\ell_0)\ne0 .
$$
Thus the exceptional split cannot work. This finishes the lower bounds and the theorem.

## Exact checks and limits

We generated the cyclotomic polynomial by monic integer division, encoded the remainders of $X^j-X^{N-j}$ in a carry-free signed base and matched short sums in two halves. For lengths at most $K-2$ momentum is always repairable. For the last two lengths the test explicitly explores the possible sign sums. The final rank is by integer elimination. The search one order below the theorem gives the following counts.

| $N$ | $K_*-1$ | $J_{K_*-1}$ | $J_{K_*}$ |
|---:|---:|---:|---:|
|21|6|7|6|
|25|6|12|10|
|35|6|17|12|
|45|6|14|12|
|49|8|24|21|
|63|7|20|18|

The upper constructions independently attain the required rank for every odd $N$ from 3 through 101. A separate enumeration in the original modes, with physical signs and momenta, reproduces all four odd lengths in Comito et al.'s Table 1. The five-wave counts for $9,15,21,27$ are $3,5,9,9$. Lean verifies the additive symmetry step over rationals (enough for a basis of an integer matrix kernel), the imbalance bound and the two small congruence obstructions in the exceptional case. The cyclotomic and shortest-relation arguments are written proofs.

**When couplings vanish.** This paragraph was added in the revision of 31 December 2026. The theorem counts what the resonance conditions allow. A given chain can have fewer active processes, and then it saturates later. Take a bond potential $y^2/2+\beta y^4/4$ with no cubic term. Its Hamiltonian has only terms of even degree. The normal-form generators then have even degree, and brackets of even-degree polynomials have even degree. Every odd-order resonant coefficient is therefore zero. For $N=49$ the block calculation above has $M=1$ and $H=7$. Each folded row is a combination $\sum_{r=1}^3c_rC_{7,r}$ with integer $c_r$, so its reduced length is $7(|c_1|+|c_2|+|c_3|)$. An active process has even order $m$, and $m$ minus the reduced length is even. For $m<14$ the reduced length must be zero, and the process gives no constraint beyond $\Omega_k=\Omega_{-k}$. The quartic 49-particle chain thus keeps all 24 invariants through 13 waves, compared with 21 at nine waves when no strength vanishes. We do not claim that 14 waves are enough. With a cubic term the value nine does apply in the cases we tested. A separate exact calculation modulo a large prime found nonzero strengths for a complete set of 24 six-wave and three nine-wave processes, for a purely cubic term and for cubic and quartic coefficients both equal to one. It is not part of `check.py`.

The conclusion depends on allowing repeated modes, excluding the translation mode and using the stated dispersion and periodic boundaries. Even lengths do not admit the division by two used throughout. Broadening the frequency tolerance to include near-resonances changes the problem. None of the counts measures transport in a particular time evolution. [Lin, Zhang and Zhao](https://arxiv.org/abs/2608.03180) (August 2026) report that exact resonances, even with nonzero coupling and a connected network, do not guarantee persistent energy diffusion.
