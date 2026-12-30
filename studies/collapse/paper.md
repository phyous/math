## Abstract

Four equal balls on a line can make infinitely many impacts in finite time. For each integer $n\ge2$, consider the repeating order $(ab)^n(cb)^n$, where $a,b,c$ denote collisions of successive pairs from left to right. We determine exactly when this order occurs for an open set of initial conditions. We prove the conjectured upper endpoint reported by Castorrini and Dolmaire, identify a unique relevant lower root, resolve both boundary cases, and obtain the asymptotic window width $(7-4\sqrt3)\pi^2/(6n^3)$. The argument uses the linear action on relative velocities and oriented areas. A separate concavity argument verifies that no unintended collision intervenes. The result concerns this family of orders and leaves the overall threshold for four-ball collapse open.

## The stability question

The balls move freely between instantaneous binary impacts with constant coefficient of restitution $0<r<1$. All masses are equal. Write $p_i$ for the empty gap between balls $i,i+1$ and $q_i=v_{i+1}-v_i$ for its velocity, $i=1,2,3$. Require strictly positive time between consecutive impacts, with exactly one pair in contact at each. We call a repeating word **openly realizable** if a nonempty open set of initial conditions gives the word forever, with infinitely many collisions accumulating at a finite time. We also track convergence to a common periodically rescaled shape.

Cipra, Dini, Kennedy and Kolan studied the family $(ab)^n(cb)^n$ in 1999. Castorrini and Dolmaire [§4, pp. 18–19](https://arxiv.org/abs/2512.24812v2) give the lower polynomial test, state that the upper endpoint is open, and report numerical support for the proposed bounds through $n=125$. We address their specific endpoint question, using the full particle dynamics.

Put

$$
r_* = 7-4\sqrt3,\qquad
R(\theta)=\left(2\cos\theta-\sqrt{4\cos^2\theta-1}\right)^2,\qquad
\theta_0=\frac{\pi}{2n+1},\quad \theta_1=\frac{\pi}{2n}.
$$

For $0\le\theta\le\theta_1$ set $r=R(\theta)$ and define

$$
x=\sqrt r,\quad z=r^n,\quad
C=\cos(2n\theta),\quad S=\frac{\sin(2n\theta)}{\sin\theta},\quad
H=(1/x-x)S ,
$$

with continuous values at zero. Our scalar test is

$$
F=(1+z(2C-H))(z+2C+H)-9z .
$$

**Theorem.** For every $n\ge2$, $F$ has exactly one zero $\theta_-$ in $[0,\theta_1]$, and $\theta_0<\theta_-<\theta_1$. Define $r_-=R(\theta_-)$ and $r_+=R(\theta_1)$. Then the repeated word $(ab)^n(cb)^n$ is openly realizable precisely for

$$
r_-\ \le\ r\ <\ r_+ .
$$

In the interior an open neighborhood converges to a common shape after reflection and rescaling at each half-period. At $r_-$ the word persists on an open set but the shape has a neutral alternating direction. Below $r_-$ the initial conditions yielding the word have measure zero. At or above $r_+$ the required alternating block following a middle collision is impossible. The intervals are pairwise disjoint, accumulate at $r_*$ from above, and satisfy

$$r_+-r_- \sim \frac{\pi^2 r_*}{6 n^3}.$$

## Half a period as a linear map

Work just after a middle collision $b$, so $p_2=0$, $p_1,p_3,q_2>0$. At impact $i$, $q_i$ changes to $-r q_i$ and each existing neighbor receives an increment $k q_i$ with $k=(1+r)/2$. Let $A,B$ be these linear actions for $i=1,2$. They fix $p$ at the corresponding contact since $p_i=0$. Reflection reverses the coordinate order on both $p$ and $q$ via $J$. Thus after $(ab)^n$ and reflection, writing $U=J(BA)^n$ and $\tau$ for elapsed time, we have

$$
q'=Uq,\qquad p'=Up+\tau Uq,\qquad
p'\wedge q'=(\wedge^2 U)(p\wedge q).
$$

Indeed free flight adds a time multiple of $q$ to $p$, and every subsequent impact acts on both vectors. Reflection makes the same half-step applicable each time. These formulas initially assume the indicated impacts occur. We check legality separately.

Let $\gamma=(1+r)/(4x)$. Above $r_*$ we have $\gamma=\cos\theta$ with $\theta\in(0,\pi/3)$. At $r=r_*$ take $\theta=0$, and below it use $\gamma=\cosh\eta$ with $\theta=i\eta$, so $C=\cosh(2n\eta)$ and $S=\sinh(2n\eta)/\sinh\eta$. Define $s_j=\sin(j\theta)/\sin\theta$ with the same continuation.

**The upper obstruction.** Scale the incoming velocity for the first $a$ to $q_1=-1$ and write $q_2=xh$ with $h>0$. The required closing speeds at successive alternating contacts are

$$
x^{j-1}(s_j-hs_{j-1}),\qquad 1\le j\le 2n.
$$

The first two are $1$ and $k-xh$, and thereafter each is $k$ times its predecessor minus $r$ times the one before that. If $\theta\ge\pi/(2n)$, at $j=\lceil\pi/\theta\rceil\le2n$ this expression is nonpositive, excluding the word. Henceforth $r<r_+$, so $s_1,\dots,s_{2n}>0$.

**Spectrum.** The upper two coordinates of $BA$ evolve independently of the third. On these coordinates

$$
(BA)^n_{\rm upper}
=z\begin{pmatrix}
C+\gamma S&S/x\\
-xS&C-\gamma S
\end{pmatrix}.
$$

This follows by multiplying the one-step matrix and using the double-angle recurrence. Its determinant is $z^2$. The row vector $(1,2,3)$ is conserved by $A,B$, which fixes the remaining row of $(BA)^n$. Reversing rows and expanding the characteristic polynomial gives

$$
\begin{aligned}
\chi(y)&=y^3-t y^2+u y+z^2,\\
3t&=1+z(2C-H),\qquad 3u=-z(z+2C+H),\\
\chi(t)&=t u+z^2=-zF/9 .
\end{aligned}
$$

In particular the polynomial $Q_n(r)$ in Castorrini and Dolmaire (4.3) is $zF/9$. Indeed $t=P_n(r)$ and $P_n(1/r)=(1+z^{-1}(2C+H))/3$, by replacing $x$ by $1/x$.

Write $w=\sqrt z$. Since $n\ge2$ and $r<r_+\le3-2\sqrt2$, we have $w<3-2\sqrt2$. The factorization

$$
\frac{3\chi(w)}{w^2}
=-(1+w)(w^2-6w+1)-2(C+1)(w+w^2)-H w(1-w)
$$

is strictly negative. As $\chi(0)>0$, the three distinct eigenvalues have order

$$
\lambda>w>\mu>0>\nu .
$$

Also $\chi(t)=(\lambda+\mu)(\lambda+\nu)(\mu+\nu)$. The sign of $F$ will therefore determine which two-dimensional directions grow fastest relative to the others.

## One transition and no earlier window

First take $r<r_*$. We have $x e^\eta=(1+x^2+\sqrt{1-14x^2+x^4})/4\le1/2$. Expanding $S$ as a sum of $2n$ exponentials gives

$$
zH\le2n(x e^\eta)^{2n-1}\le1/2 .
$$

Thus $1+z(2C-H)\ge1/2$, $2C+H\ge2$ and $9z<1$, so $F>0$.

For $0\le\theta\le\theta_0$ we have $1\le S\le2n$, since $\theta\le2n\theta\le\pi-\theta$ and $|\sin(2n\theta)|\le2n\sin\theta$. Here $5/2<1/x-x\le2\sqrt3$ and $r<1/8$, by $\theta_0\le\pi/5$. Hence $2C+H>1/2$ and

$$
1+z(2C-H)\ \ge\ 1-\frac{2+4n\sqrt3}{8^n}>3/4 .
$$

It follows again that $F>0$.

Finally on $[\theta_0,\theta_1]$ we have $-1\le C<0$, $0\le S\le1$, $H<4$, and $z<0.03$. As $\theta$ increases, $C$ is nonincreasing, $H$ decreases strictly and $z$ increases. In particular $\sin(2n\theta)$ decreases to zero while $\sin\theta$ increases. Differentiating gives

$$
\begin{aligned}
F'={}&2(1+z^2+4zC)C'+(1-z^2-2zH)H'\\
 &+(4C^2-H^2-8+2z(2C-H))z' .
\end{aligned}
$$

Both leading coefficients are positive and the last is negative. At $\theta_1$ we have $C=-1$ and $H=0$, so $F<0$. This proves existence and uniqueness of the root. On this last interval $t\ge(1-6z)/3>w>\mu$.

It follows that below $r_-$, $\chi(t)<0$ forces $\lambda>|\nu|>\mu$. At $r_-$ we have $\lambda>\mu=|\nu|$ since $t>\mu$ and $\chi(t)=0$. Between the two endpoints $\lambda>\mu>|\nu|$.

## From eigenvalues to actual trajectories

**Exclusion below the window.** For any eigenvector the first two components cannot both vanish since $U(0,0,1)^\mathsf{T}=(1,0,0)^\mathsf{T}$. No two eigenvectors for distinct eigenvalues have proportional first two components. Indeed the second row gives

$$
(\rho+z s_{2n-1})q_2=-zxS q_1
$$

for eigenvalue $\rho$, forcing $q_2\ne0$ and determining $q_1/q_2$ uniquely. Below $r_-$ the unique eigenvalue of largest modulus for $\wedge^2 U$ is $\lambda\nu<0$. Its eigenvector has nonzero $12$ component by this projection property. Unless the initial oriented area has zero coefficient along that eigenvector, the $12$ component of the iterates eventually alternates sign. But this component must equal $p_1q_2>0$ at every reflected return.

The exception has measure zero on the section. The map to the three area coordinates $(p_1q_2,p_1q_3-p_3q_1,-p_3q_2)$ has full rank there, by varying $p_1,p_3,q_3$. A finite prefix of strictly separated impacts gives locally invertible smooth section maps since $r>0$ and contact velocities are nonzero. Adding free time to a section parametrizes the neighboring flow. These facts preserve the null-set conclusion for an arbitrary finite prefix or cyclic phase of the repeating word.

**A legal rescaling orbit.** For $r_-\le r<r_+$ take $q$ in the $\lambda$ direction with $q_1=-1$. Then

$$h=q_2/x=\frac{z S}{\lambda+z s_{2n-1}}<\frac{s_{2n}}{s_{2n-1}}.$$

Since $s_j^2-s_{j-1}s_{j+1}=1$, the positive ratios $s_j/s_{j-1}$ decrease for $2\le j\le 2n$. Every required closing speed in the alternating block is therefore strictly positive.

In the span of the $\lambda$ and $\mu$ eigenvectors choose the unique $p$ with $p_1=1,p_2=0$. Existence follows from the projection property. Temporarily allow the third gap to take any sign. The first two gaps alone realize the $2n$ impacts with positive times, since the most recently hit pair separates and the other closes. After reflection the formal end gap is $p'=Up+\tau\lambda q$. Its second component is zero. Since $Up-\mu p$ is parallel to $q$ and $q_2>0$, necessarily $p'=\mu p$.

In particular the first gap before reflection ends at $\mu p_3>0$ because the last impact is $b$. This proves $p_3>0$ initially. The third gap ends at $\mu p_1>0$. Its slope is unchanged at $a$ and decreases at $b$ by the negative impulse to the third relative velocity. It is concave throughout, so it stays strictly positive between these endpoints. This rules out every unintended collision. For a useful normalization, the determinant on the first two coordinates gives $z^2p_1q_2=\mu p_3\lambda q_2$ and hence $p_3=z^2/(\lambda\mu)=-\nu$.

**Stability and finite time.** The legal block is a relatively open condition near the constructed section data. On successive reflected returns $j$ consider normalized vectors and areas

$$
\widehat q_j=\lambda^{-j} U^j q_0,\qquad
\widehat W_j=(\lambda\mu)^{-j}(\wedge^2 U)^j(p_0\wedge q_0).
$$

The two normalized powers are uniformly bounded in $j$ by diagonalizability and $\lambda>\mu\ge|\nu|$. They fix the constructed vector and area. From them one recovers $\mu^{-j}p_j$ continuously using the $12,23$ entries divided by $\widehat q_{j,2}$, with a minus sign for the latter. Thus sufficiently close initial data remain inside the legal neighborhood for every return, by induction. Each normalized block duration is bounded there. Actual durations have an additional factor $(\mu/\lambda)^j$, so their sum is finite. Moreover $\lambda<1$ because the kinetic energy in the center-of-mass frame decreases strictly in a legal block and reflection preserves it. Hence gaps and relative velocities converge to zero. One can also run the initial $b$ impact backwards a short positive time to get an open set with all balls initially separated.

In the interior both normalized powers converge to rank-one projections, giving a common shape up to the two overall scales. At the lower endpoint the normalized area map additionally has eigenvalue $-1$. A nonzero component in that direction alternates forever, giving two limiting normalized shapes on alternate returns. This distinguishes persistence of collision order from attraction of shape.

## Window sizes and checks

Since $\theta_->\pi/(2n+1)>\pi/(2n+2)$, the next window lies strictly below this one. Write $\theta_-=\pi/(2n+\alpha_n)$ with $0<\alpha_n<1$. Then $C=-\cos(\alpha_n\theta_-)$ and $S=\sin(\alpha_n\theta_-)/\sin\theta_-$. Uniformly in this range, $F=-2+2\sqrt3\,\alpha_n+o(1)$ as $n\to\infty$. Thus $\alpha_n\to1/\sqrt3$. Expanding $R(\theta)=r_*(1+2\theta^2/\sqrt3+O(\theta^4))$ now gives the asserted width.

| $n$ | Lower endpoint | Upper endpoint |
|---:|---:|---:|
| 2 | 0.12754409759169 | 0.17157287525381 |
| 3 | 0.09451940724749 | 0.10102051443364 |
| 4 | 0.08418702776404 | 0.08642723372589 |
| 50 | 0.07187772076403 | 0.07187865932766 |
| 100 | 0.07181711193552 | 0.07181722958610 |

The replay evaluates the angle test, then brackets the two sign changes directly with integer powers of the impact matrices for every $2\le n\le125$. It compares the five rows to Table B.1 of Castorrini and Dolmaire. At $n=1000$ it gives $n^3(r_+-r_-)\simeq0.11805$ against the limit $0.11810$. As a separate check it integrates actual impact times using four individual velocities and freely selects the earliest collision among all three pairs. A perturbed $n=20$ orbit gives 1,280 impacts in order. Near the lower endpoint for $n=2$, tuned to within $10^{-90}$ in the eigenvalue tie, a 0.1% outer gap perturbation alternates between relative gap-ratio shifts of $-0.000999001$ and $+0.001$. At $n=2,r=0.12$ a perturbation leaves the pattern after 27 completed half-periods. Finite trajectories alone cannot prove stability.

Lean verifies the normalized block recurrence for all $n$, the determinant and characteristic reductions, the root-splitting factorization and the grouped derivative identity. The inequalities, admissibility and stability proof above are analytic. This is an ideal constant-restitution model. Real contacts need not remain instantaneous or have constant restitution at low speeds. The analysis gives no classification of other periodic or aperiodic words.

## References

- B. A. Cipra, P. Dini, S. Kennedy and A. Kolan, [Stability of one-dimensional inelastic collision sequences of four balls](https://doi.org/10.1016/S0167-2789(98)00248-6), *Physica D* **125**, 183–200 (1999). We use the formulation of their conjecture given in the two following open manuscripts.
- T. Dolmaire and E. Hübner-Rosenau, [One-dimensional inelastic collapse of four particles](https://arxiv.org/abs/2411.10324v1), §§2, 4 and 6. The invariant-plane formulation and the open endpoint and accumulation questions are especially relevant.
- R. Castorrini and T. Dolmaire, [Four collapsing one-dimensional particles](https://arxiv.org/abs/2512.24812v2), §4, equations (4.3)–(4.6), and Table B.1. Their numerical tests and projective reduction motivate the explicit sign analysis here.
