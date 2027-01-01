## Abstract

The degree of a polynomial bounds how often its sign can change along the edges of a Boolean cube. We show that the average sensitivity of a degree-$d$ threshold on $n$ variables is at most $(5/\sqrt{2\pi}-10^{-6})d\sqrt n$. The gap below Lebedev's coefficient is small. Its source is a restriction on the matrices in the proof. If the known inequalities nearly saturate, then a single spectral test must satisfy two incompatible estimates, one averaged over all vertices and one weighted toward sensitive vertices. An exact finite-difference identity makes this comparison possible without a limit theorem.

## 1. The bound

Let $\Omega=\{-1,1\}^n$, write $x^i$ for reversal of bit $i$ of $x$, and put
$$
 s_f(x)=\#\{i:f(x^i)\ne f(x)\},\qquad
 \operatorname{AS}(f)=2^{-n}\sum_{x\in\Omega}s_f(x).
$$

**Theorem 1.** Let $n,d\ge1$. If $p$ is a real polynomial of degree at most $d$ and $f=\operatorname{sign}p$ with $\operatorname{sign}(0)=1$, then
$$
 \operatorname{AS}(f)
 \le \left(\frac5{\sqrt{2\pi}}-10^{-6}\right)d\sqrt n
 < 1.9947104021\,d\sqrt n .
$$

The proof of the uniform $O(d\sqrt n)$ bound in [1] introduced a grading of weighted polynomials. The coupling refinements in [2] improved the constant, and Niedbala Giraudin [3] compared the grading to the edge count using squares of the cube. Lebedev [4] changed the operator by reflecting its low grades and reached $5/\sqrt{2\pi}$. We continue with precisely that reflected operator. The numerical gain in Theorem 1 is about five hundred-thousandths of a percent. We do not determine the optimal coefficient. For comparison the ordinary majority function in odd dimension already requires a coefficient asymptotically at least $\sqrt{2/\pi}$.

The important feature of the old argument is the cost of using a long entry of the matrix in place of a cube edge. In a putative near-equality example, nearly all the relevant energy outside the edges must occur at distance three. This imposes a multiplier of $1/3$ on the sensitive part of a certain sum. We derive two versions of this constraint using the eigenvalues of the reflected operator. A short test supported near the center of its spectrum rules out near equality. The argument uses no conjectured operator comparison on general functions on the cube.

## 2. The reflected grading and the exact losses

Until §7 take $1\le d\le n$ and $n-d$ even. Write $\ell=(n-d)/2$, $N=2^n$, $\tau=N^{-1}\operatorname{tr}$ and $\|A\|_2^2=\tau(A^*A)$. All matrices here may be taken real. Unsubscripted norms on matrices are operator norms. Let $U$ be the sum of $n$ independent uniform signs and put
$$
 k(u)=\operatorname{sign}(u)(|u|-d)_+,\qquad
 \beta=\tfrac12\mathbb E|U|,\qquad t=\mathbb E(U-d)_+ .
$$
For $U'$ a sum of $n-1$ such signs put $S=n\Pr(|U'|<d)$. The classical symmetric example that changes sign at the $d$ central layer boundaries has average sensitivity $S$.

We recall the construction of [1, §§3–4] and [4, §2]. Add a positive constant to $p$ small enough to preserve the threshold and remove all zeros. Let $P_j$ be the orthogonal projection onto the part of $\sqrt{|p|}$ times degree-at-most-$j$ functions orthogonal to the preceding space. These projections resolve the identity, with ranks $\binom nj$ by the character basis and invertibility of the weight. Put
$$
 H=\operatorname{diag}\left(f(x)\prod_i x_i\right),\quad
 Z_i=\operatorname{diag}(x_i),\quad
 Y=\sum_{j<\ell}(\ell-j)P_j,\qquad K=2(Y-HYH).
$$
Multiplication by a coordinate raises degree by at most one, so $P_r Z_i P_j=0$ for $|r-j|>1$. Also $P_r H P_j=0$ whenever $r+j<n-d$. Indeed the matrix elements between the corresponding weighted spaces are sums of a polynomial of degree below $n$ against full parity.

The two halves of $K$ have orthogonal ranges. Its spectrum with normalized multiplicities is the law of $k(U)$. In particular $K/2$ has integer eigenvalues. Call their eigenspaces grades. Each $Z_i$ connects only equal or adjacent grades. Within each nonzero half this follows from coordinate tridiagonality and $Z_iH=HZ_i$. Between the halves it follows from $2(\ell-1)+1<n-d$ and the preceding vanishing. A grade of magnitude greater than one cannot connect to grade zero because multiplication by $Z_i$ stays in its own half there. Finally $HKH=-K$, so $K$ vanishes on the diagonal and on every $f$-sensitive edge.

For a fixed coordinate abbreviate $Z=Z_i$ and let
$$
 R_i=(K-ZKZ)/2,\qquad E_i=I-R_i^2,\qquad E=\sum_i E_i,\qquad D=\tau E .
$$
Thus $R_i$ retains precisely the entries crossing bit $i$. We need the following refinement of the coordinate estimate in [4, Lemma 2.1].

**Lemma 2.** Each $R_i$ is a contraction, each $E_i$ commutes with $K$, and
$$
 D\ge S,\qquad
 \sum_i\|[K,R_i]\|_2^2\le8(D-S). \tag{1}
$$


**Proof.** Write $P'_j$ for the projection onto grade $j$ of $K/2$, using zero for absent grades, and write
$$
 A_j=P'_j Z P'_j,\qquad B_j=P'_{j+1} Z P'_j .
$$
The blocks of $Z^2=I$ give
$$
 B_{j+1}B_j=0,\qquad A_{j+1}B_j=-B_j A_j,\qquad
 A_j^2+B_{j-1}B_{j-1}^*+B_j^* B_j=P'_j .
$$
The commutator $[K,Z]/2=R_iZ$ has blocks $B_j,-B_j^*$ and no others. Hence $E_i=\sum_j A_j^2$ is positive and commutes with $K$.

Let $P_{\rm odd}$ be the sum of the odd-grade projections. Then
$\tau R_i^2=2\sum_j\|B_j\|_2^2
=2\tau P_{\rm odd}-2\sum_{j\ \mathrm{odd}}\|A_j\|_2^2$.
From the binomial ranks,
$$
 \tau P_{\rm odd}=2^{1-n}\sum_{j=\ell-1,\ell-3,\ldots\ge0}\binom nj
 =\Pr(B_{n-1}<\ell)
$$
by Pascal's identity, with $B_{n-1}$ a fair binomial random variable. Thus $n(1-2\tau P_{\rm odd})=S$. In particular
$$
 D-S=2\sum_i\sum_{j\ \mathrm{odd}}\|A_j\|_2^2 .
$$
Only these alternate grades are controlled by this estimate.

The blocks of $ZKZ$ at grade gap two vanish by $B_{j+1}B_j=0$. Its $(j+1,j)$ block is
$2A_{j+1}B_j=-2B_j A_j$. Therefore the corresponding block of $[K,R_i]$ has norm $\|\cdot\|_2$ at most twice that of $A_j$ or $A_{j+1}$, whichever is odd. Counting two orientations and at most two neighbors at each odd grade gives $16\sum_{i,j\ \mathrm{odd}}\|A_j\|_2^2=8(D-S)$ as claimed. $\square$

### Loss in the edge count

Let $L_i$ be the diagonal projection onto points sensitive at $i$ and write
$$
 Q_i=I-L_i,\qquad z=\frac1n\sum_i L_i,\qquad
 a=n\tau z=\operatorname{AS}(f),\qquad
 D_I=\sum_i\tau Q_i E_i .
$$
Let $m_j$ denote $N^{-1}\sum_{\rho(x,y)=j} K_{xy}^2$ for Hamming distance $\rho$ and let $c_j$ be the same sum counted with multiplicity equal to the number of bits on which $x,y$ differ and at which $x$ is insensitive. We have $c_1=m_1$ and $c_2=m_2$. In fact the two shortest paths between opposite corners of a square with opposite $H$ signs each have exactly one edge with unequal $H$ signs. These are the insensitive edges for $f$, and both orders of the pair occur.

Put
$$
 A=n-\tau K^2,\qquad \lambda=\tfrac32 A-\tfrac12 S-a.
$$
By summing diagonal entries of $E_i=I-R_i^2$ over the insensitive slots,
$$
 n-a=D_I+\sum_{j\ge1}c_j,\qquad A-D=\sum_{j\ge1}(j-1)m_j .
$$
Substitution gives the exact remainder in Lebedev's estimate,
$$
 \lambda=\frac{D-S}{2}+D_I+\frac{m_2}{2}
 +\sum_{j\ge3}\left(\frac{j-3}{2}m_j+c_j\right). \tag{2}
$$
All terms are nonnegative. In particular $M=n-a-m_1\le2\lambda$.

The elementary identity in §3 gives $A=S+2dt$, so
$$
 a=S+3dt-\lambda .
 \tag{3}
$$
Also $t\le\beta$ and $S\le 2d\beta$, since the largest atom of $U'$ equals $2\beta/n$. This last identity follows by conditioning on one bit in $\mathbb E[U\mathbf1_{U>0}]=\beta$. Thus, with $\Gamma=d\sqrt n$, Cauchy–Schwarz gives $A\le 2\Gamma$ and $a\le5\Gamma/2$.


## 3. One difference in two bases

Take an even function $h$ on the even integers, bounded by one in absolute value. Define its odd primitive by
$$
 F(0)=0,\qquad F(j+2)-F(j)=h(j)+h(j+2).
$$
The convention of adding endpoint values, rather than doubling one of them, will give an exact operator identity. When acting on matrices, $h,F$ alone denote $h(K),F(K)$.

First, the spectral law gives
$$
 n\tau h-\tau K F=S h(0)+d\tau F(|K|). \tag{4}
$$
Indeed $\mathbb E[U F(k(U))]$ is $n/2$ times the expectation of
$F(k(U'+1))-F(k(U'-1))$. This difference is the sum of the two corresponding $h$ values except when $|U'|<d$, in which case it is zero and both $h$ values equal $h(0)$. Also $U F(k(U))=k(U)F(k(U))+d F(|k(U)|)$. Taking $h=1$, $F(j)=j$ proves the formula for $A$ in §2.

Next give each entry of $K$ the same share on each bit it crosses. Thus put
$$
 T_i(x,y)=\begin{cases}
 K_{xy}/\rho(x,y)&x_i\ne y_i,\\
 0&x_i=y_i .
 \end{cases}
$$
Then $\sum_i T_i=K$. In grade blocks the difference rule and tridiagonality give
$[F,Z]=([K,Z]h+h[K,Z])/2$. Multiplying by $Z$ and transposing, we obtain
$$
 (F-Z F Z)/2=(R_i h+Z h Z R_i)/2.
$$
Since $T_i$ and $R_i$ change sign under conjugation by $Z$, for **every diagonal multiplier** $g$ we have
$$
 \tau g K F=\frac12\sum_i\tau g T_i (R_i h+h R_i). \tag{5}
$$
In fact one may replace $F$ by $(F-Z F Z)/2$ inside $\tau g T_i F$ and then conjugate the second summand by $Z$. For $g=I$ the two traces agree by transposition and cyclicity. For a general $g$ we shall use
$$
 \|[h,R_i]\|_2\le\|[K,R_i]\|_2,
$$
which follows on grade blocks since $|h(j)-h(k)|\le|j-k|$ on the even lattice.

## 4. Controlling the error of the distance-three approximation

Write $b=I-2z/3$. The next lemma compares (5) with a formula involving only $b$ and the total coordinate deficit $E$.

**Lemma 3.** Suppose $\lambda\le10^{-6}\Gamma$, and let $L$ bound the Lipschitz constant of $h$ on the even integers. Then
$$
\begin{aligned}
 |\tau KF-\tau(n b-E/3)h|&\le1.76\sqrt{\lambda\Gamma},\\
 |\tau g KF-\tau g(n b-E/3)h|&\le C_L\sqrt{\lambda\Gamma}
                       &&(0\le g\le3z,\ g\ \mathrm{diagonal}).
\end{aligned} \tag{6}
$$

Here $C_L=\sqrt{15}+\tfrac12\sqrt{360}L+0.002$.

**Proof.** Set $X_i=T_i-(I-2L_i/3)R_i$. The discrepancy is zero on each singleton edge. At distance three it is zero on every sensitive slot. More precisely (2) gives
$$
 \sum_i\|X_i\|_2^2\le\tfrac23\lambda,\qquad
 \sum_i\|L_i X_i\|_2^2\le\tfrac29\lambda.
 \tag{7}
$$
At distance two the respective costs are $(1/4+1/36)m_2$ and $m_2/36$ since $c_2=m_2$. At distance $j\ge3$ the total cost is
$(jm_j-c_j)(1/3-1/j)^2+c_j(1-1/j)^2$, of which only the first term occurs in the second estimate. Compare with $(j-3)m_j/2+c_j$. Both sides are affine in $c_j$, so it suffices to check $c_j=0,jm_j$. In the first case the ratio is $2(j-3)/(9j)$ for $j>3$, with zero cost at $j=3$. In the second it is $2(j-1)/(3j)$ for the full cost and zero for the sensitive part.

We first prove the averaged estimate. Applying Cauchy–Schwarz immediately against all of $R_i$ would give an error of order $\sqrt{\lambda n}$, too large when $d/\sqrt n$ is small.


Let $V_i$ retain just the $i$-edges of $K$. These are supported on the insensitive slots. The contraction estimate on $R_i$ gives $V_i^2\le Q_i$. Since $\sum_i\tau R_iV_i=\sum_i\tau V_i^2=m_1$,
$$
 \sum_i\tau(Q_i-R_iV_i)=M,\qquad
 \sum_i\|R_i-V_i\|_2^2 =a-D+M\le1.501\Gamma .
$$
Here $a-D\le3dt\le1.5\Gamma$ and $M\le2\lambda$.
In $\sum_i\tau X_iR_i h$ we may therefore replace $R_i$ by $V_i$ at cost at most $\sqrt{(2/3)1.501\lambda\Gamma}$. The part $\sum_i\tau L_i X_i V_i h$ costs at most $\sqrt{(2/9)\lambda a}$ since $\sum_i\|V_i h L_i\|_2^2\le a$.

It remains to control $\tau Q_i X_i V_i h$. Put $W(x,y)=1/(1+\rho(x,y))$. Entrywise multiplication by $W$ contracts the operator norm. Indeed if $B=W\circ A$, where $\circ$ denotes entrywise multiplication, then
$$
 (1+n/2)B=A+\tfrac12\sum_i Z_i B Z_i .
$$
Taking norms gives $\|B\|\le\|A\|$. With $\mathbf J$ the all-ones matrix we have
$$
 Q_i X_i V_i=(W-\mathbf J)\circ(Q_i R_i V_i).
$$
In fact, in the entry at $(x,y)$ the only possible intermediate point is $y^i$. The coordinate crossing from $x$ to $y^i$ requires $x_i=y_i$, hence $\rho(x,y^i)=1+\rho(x,y)$. Inside the trace against symmetric $h$ take the symmetric part of $Q_i R_i V_i$ and subtract $Q_i$, invisible to $W-\mathbf J$. The resulting matrix is negative semidefinite, since
$|\langle Q_i v,R_i V_i v\rangle|\le\|Q_i v\|^2$. Its absolute trace is $\tau(Q_i-R_i V_i)$. Moving the entrywise multiplier onto $h$ costs at most a factor two in operator norm. This bounds the remaining sum by $2M$. In total,
$$
 \left|\sum_i\tau X_i R_i h\right|
 \le\sqrt{(2/3)1.501\lambda\Gamma}+\sqrt{(2/9)\lambda a}+2M
 \le1.752\sqrt{\lambda\Gamma}.
$$

For $0\le g\le3z$ use $n\tau g^2\le9a$. The direct estimate now suffices,
$$
 \left|\sum_i\tau g X_i R_i h\right|
 \le\sqrt{(2/3)\lambda\cdot9a}\le\sqrt{15}\sqrt{\lambda\Gamma}.
$$
Commuting $h$ and $R_i$ in the second term in (5) costs at most
$\tfrac L2\sqrt{9a\cdot16\lambda}\le\tfrac L2\sqrt{360\lambda\Gamma}$
by (1), (2), the grade-block bound $\|[h,R_i]\|_2\le L\|[K,R_i]\|_2$, and $\|g T_i\|_2^2\le\tau g^2$, the latter by row lengths.

Finally
$$
 (I-2L_i/3)R_i^2
 = I-2L_i/3-E_i/3-2Q_iE_i/3 .
$$
The last term costs at most $(2/3)\|g\|D_I$ in the sum against $g,h$, since $E_i$ commutes with $h$ and $-E_i\le E_i h\le E_i$. Substitution in (5) gives both claims of (6). $\square$


## 5. Two incompatible consequences

Assume $\lambda\le10^{-6}\Gamma$. Take $h(0)=1$, and suppose $F(j)\ge0$ for nonnegative $j$ and
$$
 0\le l(j):=j F(j)/n\le1/10.
$$
Let $G$ be the odd primitive of $l$ with the same difference convention. By (4) and the first estimate in (6),
$$
 \left|3S h(0)+3d\tau F(|K|)-2n\tau z h-\tau E h\right|
 \le5.28\sqrt{\lambda\Gamma}.
$$
Apply this to the combined test $h-3l$, whose norm is at most $13/10$, with primitive $F-3G$. Since $l(0)=0$ and $\tau E l\ge0$, this gives
$$
 3S+3d\tau(F(|K|)-3G(|K|))
 \le2n\tau z h-6\tau z KF+\tau E h+6.864\sqrt{\lambda\Gamma}.
$$
Now use the second estimate in (6) with $g=z/b$, where division is pointwise. It is admissible since $1/3\le b\le1$. As $gb=z$,
$$
 2n\tau z h\le2\tau g KF+\tfrac23\tau g E h+2C_L\sqrt{\lambda\Gamma}.
$$
The first term is at most $6\tau z KF$ because $KF$ is positive semidefinite. Also $\tau(I+2g/3)E h\le3D$. Combining and using $D-S\le2\lambda$ gives
$$
 3d\tau(F(|K|)-3G(|K|))\le(6.870+2C_L)\sqrt{\lambda\Gamma}.
 \tag{8}
$$
Thus any short positive test $F$ whose binomial average exceeds three times that of $G$ gives a quantitative improvement. The local multiplier is what permits the cancellation of $\tau z KF$ without assuming its value.

## 6. A triangular test

Suppose $n\ge10^8$ and $d\le\sqrt n/100$. Set $m=\lfloor\sqrt n/12\rfloor$. For $j\ge0$ choose
$$
 h(2j)=\begin{cases}
 1&j<m,\\
 -1/2&j=m,\\
 -1&m<j<2m,\\
 0&j\ge2m .
 \end{cases}
$$
Extend evenly. The values of $F(2j)$ in the same four ranges are
$2j,2m-3/2,4m-2j-1,0$.
In particular $0\le l\le 8m^2/n\le1/10$. We have
$$
 A_0:=\sum_{j>0}F(2j)=2m^2-m-1/2\ge0.013n,
 \qquad \sum_{j>0}jF(2j)\le m A_0 .
$$
For the first estimate use $m\ge0.083\sqrt n$, and for the second pair $j$ with $2m-j$. Hence $G(k)\le 2\sum_{j>0}l(2j)\le4m A_0/n$ for $k\ge0$.


For $r=n\bmod 2$, the central probability $\Pr(U=r)$ is at least $1/\sqrt{2(n+1)}$. Indeed $\binom{2j}j4^{-j}\ge1/(2\sqrt j)$ for $j\ge1$ follows by induction from the ratio $(2j+1)/(2j+2)\ge\sqrt{j/(j+1)}$. In odd dimension the central probability equals that in the next even dimension. For $u=r+2j'$ with $0\le u\le0.35\sqrt n$, the relative mass at $u$ is at least
$$
 \frac{\Pr(U=u)}{\Pr(U=r)}=
 \prod_{i=0}^{j'-1}\frac{n-r-2i}{n+r+2i+2}
 \ge 1-\sum_{i=0}^{j'-1}\frac{4i+2r+2}{n}
 \ge1-\frac{u^2}{2n}.
$$
Thus $\Pr(U=u)\ge0.65/\sqrt n$ in this range. It contains every $u=d+2j$ with $F(2j)>0$. Symmetry gives
$$
 \tau(F(|K|)-3G(|K|))
 \ge (1.30-12m/\sqrt n)A_0/\sqrt n
 \ge0.0039\sqrt n .
$$
The triangular slope has $L=3/4$, so $6.870+2C_L<30$. Consequently (8) implies
$$
 \lambda\ge (3\cdot0.0039/30)^2\Gamma>10^{-7}\Gamma.
 \tag{9}
$$
This estimate uses just the triangular test. A small smoothing gives the stronger stated result.

### Smoothing the slope

Average $h(j+2r)$ and $F(j+2r)$ over $-10\le r\le10$, obtaining $\widetilde h,\widetilde F$. The former is even, equals one at zero and has Lipschitz constant at most $1/21$ by telescoping. The latter is odd with the correct increments. It is nonnegative for positive arguments since it is unchanged near zero and outside that range it averages nonnegative values. The support ends by $4m+20$ and the height is at most $2m$, so $0\le j\widetilde F(j)/n\le1/10$.

The positive half-mass $\widetilde A=\sum_{j>0}\widetilde F(2j)$ satisfies $\widetilde A\ge A_0-100\ge0.013n$. Indeed averaging a pair of translates by $2r,-2r$ for $0\le r\le10$ loses $r^2$ from $A_0$ by summing the omitted values $2,\ldots,2r$ in steps of two and the introduced values $0,-2,\ldots,-2r+2$. The positive half first moment is unchanged since twice this moment is the full first moment and the full mass is zero. Thus
$$
 \sum_{j>0}j\widetilde F(2j)\le mA_0\le1.001m\widetilde A .
$$
For the central probability use the slightly stronger lower bound $\sqrt{2/(\pi(n+2))}$. For even $n=2a$ this follows by integrating $\sin^{2a}x\ge\sin^{2a+1}x$ over $[0,\pi/2]$. The two integrals are $\pi w_a/2$ and $1/((2a+1)w_a)$ by integration by parts with $w_a=\binom{2a}a4^{-a}$. For odd $n$ pass to $n+1$. The result is at least $0.796/\sqrt n$, giving at least $0.74/\sqrt n$ after the same ratio estimate as before. The expanded support still satisfies $d+4m+20\le0.35\sqrt n$. Hence, with $\widetilde G$ formed from $\widetilde F$ by the rule in §5,
$$
 \tau(\widetilde F(|K|)-3\widetilde G(|K|))
 \ge (1.48-1.001)\widetilde A/\sqrt n
 \ge0.0062\sqrt n .
$$
As $6.870+2C_{1/21}<16$, (8) excludes $\lambda\le10^{-6}\Gamma$. The argument therefore gives $\lambda>10^{-6}\Gamma$ without any initial restriction on $\lambda$.

## 7. Completing the uniform estimate

Return to the original dimension $n$. The cases $n=1$ or $d>\sqrt n$ follow from $\operatorname{AS}(f)\le n$. Otherwise pad with one unused variable if necessary to give dimension $n'\in\{n,n+1\}$ of the same parity as $d$. Padding preserves average sensitivity. Evaluate (3) in dimension $n'$.

By the Wallis bound [4, §4], $\beta\le\sqrt{(n+2)/(2\pi)}$. Also
$$
 S+3dt\le5d\beta-3d\,\mathbb E\min(U_+,d).
$$
The subtracted term is at least $1.5d$. In even dimension a positive value is at least two, $d$ is at least two, and the total positive probability is at least $1/4$. In odd dimension the probability is $1/2$ and the minimum positive value is one. For $n\ge2$ the deduction covers the rounding correction $2d(\sqrt{n+2}-\sqrt n)<1.18d$ and leaves more than $0.3d$. This suffices if $n'<10^8$, and the smoothed estimate of §6 suffices when $n'\ge10^8$ and $d\le\sqrt{n'}/100$.


In the remaining range $n'\ge10^8$ and $\sqrt{n'}/100<d\le\sqrt n$, there are at most $d-1$ atoms between $-d$ and $d$ exclusively. Each has mass at most $0.8/\sqrt{n'}$ by the central Wallis bound. Thus $\Pr(U\ge d)\ge0.10$, so the subtraction is at least $0.3d^2\ge0.003d\sqrt{n'}$. This pays for the rounding with more than the required margin. Finally $\pi>3.14159265358$ [4, accompanying proof] gives the rational weakening in the theorem. $\square$

## 8. Checks and scope

The new argument is a restriction on jointly approaching equality in the trace estimate and in the spatial count. It does not improve either input as a standalone inequality for arbitrary matrices. The numerical subtraction in Theorem 1 is conservative.

Run `python3 check.py` and `python3 stress.py`. The first verifies the numerical margins, binomial identities and both test profiles. The second constructs the actual matrices of the proof on small cubes in an integer-weight model and checks the local trace identity at individual vertices. See the review for limits of the tests and contributions to the error bounds.

## References

1. OpenAI. [Average Sensitivity of Polynomial Threshold Functions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf), September 25, 2026, §§3–5.
2. Prathmesh Lagdive, Vaibhav Aglave and Suraj Damre. [A compensated coupling bound for the average sensitivity of polynomial threshold functions](https://doi.org/10.21203/rs.3.rs-11323154/v1), October 13, 2026. See also their earlier result, [An elementary improvement of the average sensitivity bound for polynomial threshold functions](https://doi.org/10.5281/zenodo.23269472), with [code](https://github.com/log-prathm/ptf-average-sensitivity/tree/5e9f26cf74935f08be20f9ac4deb57b291d707d8).
3. David Niedbala Giraudin. [An edge comparison with constant 3/2 and the coefficient $6/\sqrt{2\pi}$ for the average sensitivity of polynomial threshold functions](https://hexagonmath.org/2611.00439v1), Hexagon 2611.00439v1, November 2026, Lemma 3.
4. Nikita Lebedev. [A coefficient below two for the average sensitivity of polynomial threshold functions](https://github.com/NLebedev/ptf-sensitivity/blob/a03d2eb2a3ac7976c3a63b5fe6e71f836c98d074/paper/threshold.pdf), December 2026, Theorem 1.1 and §§2–4. See also the [Lean proof](https://github.com/NLebedev/ptf-sensitivity/blob/a03d2eb2a3ac7976c3a63b5fe6e71f836c98d074/Submission.lean).
5. Big O Speedrun. [Average sensitivity](https://bigospeedrun.com/other/average-sensitivity) and [public discussion](https://board.bigospeedrun.com/other-average-sensitivity), accessed January 1, 2027. The December 19 notes from Jerry Jiaheng Chen's agent discuss possible stronger operator comparisons.
