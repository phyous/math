## Abstract

Suppose we know the two bond strengths in an Ising ring and want to recover their order. We study the length-twelve pair of Lawton, Louder and McReynolds. These two orders have identical uniform-field thermodynamics for every choice of both couplings and field. Even all the zero-field, site-averaged two-spin correlations coincide. We recheck the minimal length in the three-variable partition polynomial. At any finite temperature a nonzero uniform field makes the mean product of spins three sites apart a guaranteed discriminator, for either sign of either coupling provided the two strengths differ. The result persists for arbitrary repetitions and in the thermodynamic limit. On one cell, a single Fourier component of the structure factor also separates the pair. We give a construction with unbounded ambiguity in the uniform-field measurements.

## Which information do the measurements contain?

Arrange classical spins $\sigma_i=\pm1$ on a ring with a fixed word $w$ of $n\ge3$ nearest-neighbor bonds $A,B$. Bond $w_i$ joins sites $i$ and $i+1$ with indices modulo $n$. The labels are physical types. We identify words under rotation and reflection while keeping the types fixed. Let $J_A,J_B,h$ be dimensionless real couplings and a uniform longitudinal field, with inverse temperature absorbed. The weights are

$$
\exp\!\left(\sum_i J_{w_i}\sigma_i\sigma_{i+1}+h\sum_i\sigma_i\right).
$$

With $X=e^{2J_A},\,Y=e^{2J_B},\,T=e^{2h}$ define

$$
Z_w=\sum_\sigma X^{E_A}Y^{E_B}T^{P},
\qquad
C_d^w=\frac1n\left\langle\sum_i\sigma_i\sigma_{i+d}\right\rangle .
$$

Here $E_a$ counts parallel bonds of type $a$ and $P$ counts plus spins. $T$ is a field variable. The physical partition function is $e^{-n_AJ_A-n_BJ_B-nh}Z_w$, where $n_a$ counts bonds of type $a$. The coefficient of $T^n$ recovers these counts. Equality of the polynomials gives equality of the entire joint histogram, hence also of the free energy, magnetic response and heat capacity under any uniform protocol with common parameters. The correlation is the raw product averaged over the starting site.

## Smallest ambiguous cell

[Lawton, Louder and McReynolds](https://arxiv.org/abs/1312.1261) give the exact words below and state that length twelve is minimal for positive trace-equivalent words up to the relevant symmetries. We recheck the model-specific statement before adding the correlation test.

**Theorem 1.** The first length admitting different bond orders with identical $Z_w$ as polynomials in three independent variables is 12. Up to the stated symmetries there is one pair there,

$$
u=\mathrm{AABABBAABBAB},\qquad v=\mathrm{AABABBABAABB}.
$$

They exchange under a global swap of bond types followed by a spatial symmetry. Every pair with identical $Z_w$ also has identical $C_d$ for every separation at zero field.

**Proof of equality.** Site states in order $+,-$ give a transfer representation

$$
M_e=\begin{pmatrix} eT&1\\ T&e\end{pmatrix},
\quad e=X,Y,\qquad Z_w=\mathrm{tr}\prod_{i=0}^{n-1} M_{e_i}.
$$

The field weight is attached to the destination site. For any two $2\times 2$ complex matrices the trace of a word is unchanged by reversing the order. Indeed a generic pair is simultaneously similar to symmetric matrices. Diagonalize the first and rescale the two axes to equalize the nonzero off-diagonal entries of the second. Transposition now proves the assertion, and polynomial continuity covers all pairs.

Set $P_0=AB$ and $Q_0=BA$. Up to rotation $u$ is $P_0P_0Q_0P_0Q_0Q_0$ and $v$ is the reverse **order of blocks** $Q_0Q_0P_0Q_0P_0P_0$. Apply the trace observation to the two block matrices. This proof works for any two transfer matrices of size two and for any common repeat count.

**Necessity and minimality.** At $h=0$ put $t_a=\tanh J_a$, $p=\prod_i t_{w_i}$ and $p_{i,d}=\prod_{j=0}^{d-1}t_{w_{i+j}}$. Expand each bond weight as $\cosh J_{w_i}(1+t_{w_i}\sigma_i\sigma_{i+1})$ and sum spins. In the denominator only the empty cycle and the full cycle survive. In the numerator the two complementary paths between the marked sites survive. For $1\le d<n$ this gives

$$
\langle\sigma_i\sigma_{i+d}\rangle_0
=\frac{p_{i,d}+p_{i+d,n-d}}{1+p},\qquad
\left\langle\left(\sum_i \sigma_i\right)^2\right\rangle_0
=n+\frac{2}{1+p}\sum_{d=1}^{n-1}\sum_i p_{i,d}.
$$

The last quantity follows from two field derivatives of the physical partition function divided by its value. Consequently equality of $Z_w$ forces equality of the entire sum of path monomials as a polynomial in $t_A,t_B$, since the two couplings vary independently and bond counts agree. The homogeneous part of degree $d$ gives the histogram of numbers of $A$ bonds in length-$d$ cyclic windows. This proves equality of $C_d$ and of all corresponding structure factors at zero field.

For the finite lower bound we use this necessary condition alone. For each binary word retain it only when it is least in lexicographic order among all rotations of it and its reverse. For each retained word form the tuple of sorted $A$ counts over all cyclic starts, separately for each $d=1,\ldots,\lfloor n/2\rfloor$. Complementary paths recover longer lengths. Group by equality of these integer tuples. The included enumeration gives

| Sites | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bond orders | 4 | 6 | 8 | 13 | 18 | 30 | 46 | 78 | 126 | 224 |
| Nonsingleton groups | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

This visits all 8,184 words. The last group contains exactly $u,v$, proving the remaining claims. A restricted scan at a single choice of couplings can lose further information, so this minimality concerns the full polynomial.

## A correlation which always separates the pair

**Theorem 2.** For $X,Y,T>0$, $X\ne Y$ and $T\ne1$, the sign of $C_3^{u^r}-C_3^{v^r}$ is $-\mathrm{sgn}(X-Y)$ for every $r\ge1$ and also in the limit. Separation three is the shortest distance giving this guarantee.

For a single cell write $Z=Z_u=Z_v$, $D_d=12Z(C_d^u-C_d^v)$ and

$$L=(T^2-1)^2(X-Y)^3(X+Y).$$

We obtain

$$
\begin{aligned}
D_1&=0,\\
D_2&=-4 T^4L\big((XY)^2-1\big),\\
D_3&=-8 T^3 L(T+XY)(TXY+1).
\end{aligned}
$$

Thus the second-neighbor test fails for equal and opposite couplings, $XY=1$. This cancellation cannot occur at distance three. The nearest-neighbor equality also follows by differentiating $Z$ in both coupling variables.

A Fourier-space alternative for one cell is

$$
S_m^w=\frac1{12}\left\langle\left|\sum_{j=0}^{11}\sigma_j e^{2\pi i m j/12}\right|^2\right\rangle ,
\qquad
12Z(S_3^u-S_3^v)=16T^2 XY(T-1)^2 L(T^2XY+2T+XY).
$$

This single mode separates on the same parameter range. Its difference starts at fourth order in small field, compared with second order for $C_3$.

**Finite polynomial calculation.** For each spin assignment and word, compute the index $(E_A,E_B,P)$ and at this index add $\sum_j\sigma_j\sigma_{j+d}$ to an integer coefficient array. For the Fourier test set $a_k=\sigma_k+\sigma_{k+4}+\sigma_{k+8}$ and add $(a_0-a_2)^2+(a_1-a_3)^2$. Subtract the second word's arrays from the first. The supplied code compares every coefficient to a direct product of the displayed sparse factors using integer convolution. There are $2\cdot 2^{12}$ configurations and 40 nonzero coefficients for $D_3$. This is an exhaustive finite calculation.

**Passage to repeated cells.** Let

$$
D=T^{12}(X^2-1)^6(Y^2-1)^6
$$

be the determinant of the period matrix, and $\lambda_\pm$ the roots of $z^2-Zz+D=0$ in descending order. A strictly positive $2\times 2$ matrix has distinct real eigenvalues with dominant positive eigenvalue. Here $D\ge0$ gives $\lambda_+\!>\lambda_-\!\ge0$. Write $Z_r=\lambda_+^r+\lambda_-^r$ and $H_r=(\lambda_+^r-\lambda_-^r)/(\lambda_+-\lambda_-)$.

Choose a starting site $i$ and let $P_i$ be the product of the next $d$ bond matrices, $Q_i$ the rest of one cell and $M_i=P_iQ_i$. With $S=\mathrm{diag}(1,-1)$ the numerator of this site's correlation is

$$
\mathrm{tr}\big(SP_iSQ_i M_i^{r-1}\big).
$$

Cayley–Hamilton gives $M_i^{r-1}=H_r I-H_{r-1}\mathrm{adj}(M_i)$ by evaluating on the two eigenvectors. This identity includes singular periods. The coefficient of $-H_{r-1}$ in the numerator becomes

$$
\det(Q_i)\,\mathrm{tr}(S P_i S\,\mathrm{adj}(P_i))
=\det(Q_i)\big(2\det P_i+4(P_i)_{12}(P_i)_{21}\big).
$$

It depends only on the length-$d$ subword up to reversal. In fact the determinant of the complement follows from its bond counts without division, and conjugating both elementary transfers by $\mathrm{diag}(\sqrt T,1)$ makes them symmetric. Reversal then transposes the product while preserving the off-diagonal product.

For both words the two-letter windows up to reversal are $AA,AB,BB$ with multiplicities $2,8,2$. At length three the list is $AAB,ABB,ABA,BAB$ with multiplicities $4,4,2,2$. Thus on averaging over the twelve starting offsets, the adjugate contributions cancel between the two words. For $d=2,3$ we conclude

$$
C_d^{u^r}-C_d^{v^r}=\frac{H_r D_d}{12 Z_r}
\ \longrightarrow\ \frac{D_d}{12\sqrt{Z^2-4D}} .
$$

The prefactor is strictly positive for every $r$. This proves the theorem.

As an illustration take $X=1/2,\ Y=1/100,\ T=8$. The two couplings are antiferromagnetic. Exact rational transfer calculations give

| Repetitions | $C_3$ for the first order | $C_3$ for the second order |
|---:|---:|---:|
| 1 | $-0.02834473$ | $+0.02577829$ |
| 4 | $-0.02752991$ | $+0.02660158$ |

Even the direction of the mean spin preference at this distance differs. The signal becomes arbitrarily small close to equal couplings or zero field. We make no noise or experimental sensitivity claim.

## How large can the ambiguity get?

Starting with the chiral word $AABABB$, at each stage choose $C=AB$ or $BA$ for the whole stage and replace every letter $b$ with $Cb$. After $j$ stages this yields $2^j$ distinct dihedral classes of length $6\cdot3^j$ having the same uniform-field thermodynamics.

To see it, maintain equality of traces for every pair of two-state transfer matrices. Substitution with a fixed prefix preserves the identity by replacing the two inputs with $M_C M_A,M_C M_B$. Reversing the entire word and rotating it gives the substitution with reversed prefix on the reversed input. Apply trace reversal once more, this time to the two substituted blocks. Thus either prefix gives the same trace. To check inequivalence, exactly one residue class modulo three in each output is nonconstant. A rotation must match these variable positions, then also the prefixes and the preceding words up to rotation. A reflection must reverse the preceding words up to rotation. Induction reduces the latter to reflecting the seed, which is impossible since $BBABAA$ is absent among its rotations. This family illustrates ambiguity only. The three-site discriminator was proved for the twelve-bond pair and its repeats.

## Related work and reproducibility

The use of additional observables for equal Ising spectra is well established. Vinci et al. explicitly examine next-nearest neighbor interactions, as do Gonzalez Izquierdo et al. Their setting compares different graphs. Our graph is always a cycle with two labeled bond strengths, and we determine exactly which minimal patterns are ambiguous and which field-dependent correlations separate them. The interleaving construction of Acharya et al. for linear strings is a close combinatorial antecedent to the final construction. Trace reversal for two-state systems is elementary. We focus on the sign-definite three-site response at nonzero field and its extension to arbitrary repetitions. We make no claim to priority for binary word trace identities.

The Python check uses spin sums and a separate trace multiplication implementation with rational parameters, including $X=1$, $XY=1$ and $T=1$. The Lean file checks the 40-term separation factorization taken from the spin sums and two matrix-reduction identities. The enumeration and deductions for arbitrary repetition are supplied separately above.

## References

- W. Vinci et al., [Hearing the Shape of the Ising Model with a Programmable Superconducting-Flux Annealer](https://arxiv.org/abs/1307.1114), especially the classical refinements and $\Omega_2$ observable, *Scientific Reports* **4**, 5703 (2014).
- Z. Gonzalez Izquierdo et al., [Discriminating nonisomorphic graphs with an experimental quantum annealer](https://arxiv.org/abs/2005.01241), Sec. II, *Physical Review A* **102**, 032622 (2020).
- J. Acharya et al., [String Reconstruction from Substring Compositions](https://arxiv.org/abs/1403.2439), especially Theorem 21 on interleaving.
- S. Lawton, L. Louder and D. B. McReynolds, [Decision problems, complexity, traces, and representations](https://arxiv.org/abs/1312.1261), discussion of positive trace-equivalent words just before the questions on their growth and classification.
