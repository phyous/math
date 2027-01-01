## Abstract

A single uniform transformation strain in three-dimensional isotropic elasticity is conjectured to produce uniform strain inside a bounded connected inclusion only when its shape is ellipsoidal. The difficult loading has a repeated principal value. We give explicit intervals of rigidity at both ends of the remaining range for **every** positive definite covariance matrix of the inclusion and every orientation. There are no boundary, diameter, proximity or lower volume assumptions. After an affine change to isotropic covariance, the deficit in any direction in the chord formula of Mortazavi and Zhang is less than three times its spherical mean unless the body is an ellipsoid. The estimate combines a lower bound from a cubic moment of projected lengths with an upper bound from Coulomb rearrangement. For example, when the standard deviation along the loading axis is twice either transverse standard deviation, with isotropic transverse covariance and no cross term, rigidity holds at $c\ge 0.673593$ in Mortazavi's normalization, inside the previous general interval ending at $1$. A single scalar field measurement also bounds the distance in volume to an ellipsoid. Its square-root exponent cannot be improved for that measurement.

## 1. The loading and the question

Let $A\subset\mathbb R^3$ be bounded and measurable, of volume $V>0$, centered at its volume centroid. For a unit vector $e$ put
$$
 \varphi(x)=\int_A|x-y|^{-1}\,dy,\qquad
 \psi(x)=\int_A|x-y|\,dy,\qquad \sigma=\partial_{ee}\psi.
$$
We consider the two laws
$$
 \partial_e\varphi \text{ affine on } A,\qquad
 \sigma-c\varphi \text{ quadratic on } A.                         \tag{1}
$$
The polynomials have degrees at most one and two respectively, common to all of $A$, with equality almost everywhere.

Mechanically the inclusion undergoes uniform stress-free strain $\alpha I+(\beta-\alpha)e\otimes e$, with $\beta\ne\alpha$, in an infinite homogeneous solid of Poisson ratio $-1<\nu<1/2$. Displacement $u$ vanishes at infinity. With
$$
 c=\frac{2(\alpha+\nu\beta)}{\beta-\alpha},
 \qquad w=\frac{2(1-\nu)}{\beta-\alpha}u,
 \qquad h=\frac{\partial_e\varphi}{4\pi},
$$
the isotropic elastic solution is
$$
 w=\frac{\nabla(\sigma-c\varphi)}{4\pi}-4(1-\nu)e h .
$$
For a connected open inclusion, (1) is equivalent to constancy of $(Du+Du^\top)/2$. These are [Mortazavi, Lemma 2.1 and equations (1.3), (2.2)](https://arxiv.org/abs/2612.48237v1), with $e$ arbitrary by rotation. The result below permits a nonzero rigid rotation. For a general measurable set we assume (1) directly. An ellipsoid here and below means equality up to a null set.

[Kang and Milton, Theorems 1.5 and 3.3](https://arxiv.org/pdf/math/0609374#page=5) and [Liu, Theorem 1.2](https://doi.org/10.1098/rspa.2007.0219) give earlier all-load rigidity results related to the Dive–Nikliborc converse for quadratic Newtonian potentials. [Ammari et al., Theorem 1.1 and (2.10)](https://arxiv.org/pdf/0909.1969v1#page=3) prove single-load rigidity for simply connected Lipschitz inhomogeneities with all equal or all distinct interior strain eigenvalues under remote loading. The associated transformation eigenstress is the isotropic contrast applied to that strain, up to sign, preserving multiplicities. Here precisely two eigenvalues agree. [Yuan, Huang and Wang, Theorem 3.3 and (33), (67)–(68)](https://arxiv.org/pdf/2203.00365v1#page=8) treat an earlier constrained endpoint problem with chosen moduli and an interior strain matched by a containing ellipsoid. Their $\gamma=c-1$, so the choice $\gamma=0$ in their proof corresponds to $c=1$ here.

[Song, Theorem 1](https://doi.org/10.5281/zenodo.25554554) gives rigidity for $c\le-2$ and $c\ge1$. [Mortazavi, Theorem 2.2](https://arxiv.org/abs/2612.48237v1) includes those ranges and all $c\le0$ when $e$ is a principal inertia direction or rotation vanishes. We ask for an explicit inward shift at both endpoints with arbitrary tilt. In particular the upper endpoint presents a problem even at zero rotation.

For a connected Lipschitz inclusion invariant under rotations around an axis parallel to $e$ whose closure meets that axis, the first law alone yields a spheroid for every $c$. See [Mortazavi §7.2](https://arxiv.org/pdf/2612.48237v1#page=18), drawing on the [proof of Qian's Corollary 3B](https://github.com/QingyunQian/OpenProblemHunter/blob/d8bca21f79502c7c02894e30fcd553efc87777c1/problems/PC-090197-eshelby-global-rigidity/proof.md#L328-L336).

Song's [open-range estimates, Theorems 1.1–1.3](https://github.com/ssong26/Eshelby_Open_Range/tree/v1.0.0) give quantitative shape control and an extension near the negative endpoint using normalized diameter. D. Zhang's public [endpoint note, §§1–2](https://github.com/dawn-yearn/strong-eshelby-conjecture/blob/a0a069f043f9d67cb3b7cc4f4b9872140f70b8f0/releases/v0.3.0/notes/endpoint_gap.md) uses covariance matching, cap filling and Coulomb rearrangement. It bounds a volume deficit near the endpoints and describes a conditional passage to isolation. The authors of these two sources use $c/2$ in our notation. Zhang's [inertia criterion, §2](https://github.com/dawn-yearn/strong-eshelby-conjecture/blob/a0a069f043f9d67cb3b7cc4f4b9872140f70b8f0/releases/v0.3.0/proofs/arbitrary_tilt_inertia.md) covers the entire nonpositive interval under particular restrictions on covariance and tilt. We do not improve every special case. The new step below removes the unknown volume deficit from the endpoint test and gives explicit bounds on both sides without an isolation theorem.

## 2. Explicit load bands

Let
$$
 \Sigma=\frac1V\int_A xx^\top dx,\quad
 S=(5\Sigma)^{1/2},\quad
 \Lambda=\frac{\|S\|_{\rm op}^3}{\det S},\quad
 b=\frac{e^\top\Sigma e}{\lambda_{\max}(\Sigma)} .
$$
Covariance is positive definite since no plane has positive volume. Let $g_1\ge g_2>0$ be the two eigenvalues of the restriction of the quadratic form $\Sigma/\lambda_{\max}(\Sigma)$ to $e^\perp$. These ratios are invariant under common dilation. For $U\in[1,3]$ define
$$
 P(U)=\frac1{U^2}\max\left\{\Lambda^{-2},(b/\Lambda)^{2/3}\right\},
$$
$$
 N(U)=\max\left\{\frac{3}{U\Lambda}-\frac{1}{U^2\Lambda^2},
 \sqrt{\frac{2[g_1+(3U-2)g_2]}{U^3\Lambda}}\right\}.              \tag{2}
$$

**Theorem 1.** If (1) holds and $A$ is not an ellipsoid, then
$$
             -2+N(3)< c < 1-P(3).                             \tag{3}
$$
One can use the stronger closed interval $[-2+N(U),1-P(U)]$ with
$$
 r^3=V/|S B_1|,\qquad U=1+r^2+r^4 ,
$$
where $B_1$ is the unit ball. In particular $r<1$ for a nonellipsoid.

In the scalar covariance case (3) is $-10/9<c<8/9$. The nonpositive part in that example was already excluded by Mortazavi. For a tilted example take covariance eigenvalues $100,4,1$ and $e$ halfway between the first two principal axes. Here $\Lambda=50$ and $b=0.52$. Regardless of proximity to any ellipsoid, the upper endpoint moves inward by at least $0.0104^{2/3}/9$. A version requiring only the covariance condition number $\kappa$ follows from $\Lambda\le\kappa$, $b\ge1/\kappa$. In particular $P(3)\ge 1/(9\kappa^{4/3})$ and $N(3)\ge 1/\kappa-1/(9\kappa^2)$.

## 3. The scalar identity with error retained

Write $d\omega$ for normalized area on the sphere. With $M=V\Sigma$ define
$$
 q(\theta)=\theta^\top M^{-1}\theta,\quad
 H(\theta)=\int_0^\infty s|A\cap(A+s\theta)|\,ds,\quad
 d(\theta)=1-\tfrac12 q(\theta)H(\theta),\quad D=\int d\,d\omega.
$$
The exact identity below at zero residual is [Mortazavi, Lemma 6.2](https://arxiv.org/abs/2612.48237v1) and [Zhang's loading identity](https://github.com/dawn-yearn/strong-eshelby-conjecture/blob/a0a069f043f9d67cb3b7cc4f4b9872140f70b8f0/releases/v0.3.0/notes/chords.md). We retain the residual to quantify near equality. Define
$$
 F=\frac1{4\pi}\nabla(\sigma-c\varphi)-2e h,\qquad
 R=\int_A (M^{-1}x)\cdot F(x)\,dx-c .
$$
This is the trace of the least-squares linear coefficient of $F$ on $A$ minus $c$. Then for every $A$,
$$
 R=\int \big(1-c-3(e\cdot\theta)^2\big)d(\theta)\,d\omega .        \tag{4}
$$
Indeed $\partial_{ee}|z|=|z|^{-1}-(e\cdot z)^2|z|^{-3}$. On differentiating, the term parallel to $e$ cancels against $2e h$ and $F$ has the odd kernel
$$
 \frac z{4\pi |z|^3}\left(c-1+3\frac{(e\cdot z)^2}{|z|^2}\right).
$$
Its singularity is locally integrable. Exchange the two points to replace $x$ in the pairing by $(x-y)/2$, then put $x-y=s\theta$. The pairing becomes the integral of $(c-1+3(e\cdot\theta)^2)(1-d(\theta))$ against $d\omega$, proving (4). Also $\Delta\psi=2\varphi$, $\Delta\varphi=-4\pi\mathbf1_A$ give $\operatorname{div}F=c\mathbf1_A$. Under (1), $F$ is affine on $A$ with trace $c$, so $R=0$. For measurable sets the trace follows since $F\in W_{\rm loc}^{1,2}$ by the bounded Fourier multipliers for its derivatives and a Sobolev function has zero gradient almost everywhere on its zero set.

## 4. Controlling every direction using the mean

Use $B=S^{-1}A$, of volume $v=r^3|B_1|$, covariance $I/5$, and denote its directional deficit and mean by $d_0,D_0$. Its ball of equal volume has radius $r$. Since a ball minimizes the second moment about zero at given volume, $r\le 1$ with equality only for the unit ball. This follows directly by comparing what lies outside $B_r$ to what is missing inside it, weighted by $|x|^2-r^2$.

**Lemma 2.** For every direction,
$$
 0\le d_0\le 1-r^6,\qquad D_0\ge 1-r^2,\qquad d_0\le U D_0 .       \tag{5}
$$

*Proof.* For nonnegativity we follow [Mortazavi, Lemma 6.1](https://arxiv.org/pdf/2612.48237v1#page=16) in covariance-normalized coordinates. Take a line parallel to a fixed unit vector $n$. Let $I$ be its section of $B$ in signed coordinates $s$ measured from $n^\perp$, and $\ell=|I|$. This line contributes to $H_0(n)$ the integral
$$
 \int_{s>t,\ s,t\in I}(s-t)\,ds\,dt
 =2\int_I s\,a(s)\,ds,\qquad a(s)=|I\cap(-\infty,s)|-\ell/2 .
$$
The rank $a$ sends length on $I$ to length on $[-\ell/2,\ell/2]$. Thus $\int_I a^2=\ell^3/12\le\int_I s^2$, and $2sa\le s^2+a^2$ bounds the contribution by $2\int_I s^2$. Integrating across lines gives $H_0\le2v/5$ and $d_0\ge0$. For the opposite inequality, $s-t\ge a(s)-a(t)$ on ordered pairs. The same rank map now gives a lower bound $\ell^3/6$ on the contribution. Both estimates permit disconnected sections.

Write $\ell(y)$ for the section lengths on $n^\perp$. The comparison profile is
$$
 L(y)=2r^3\sqrt{(1-|y|^2)_+}.
$$
It is the projection of volume measure on the **unit** ball multiplied by $r^3$, so $L$ and $\ell$ have equal mass and second moments. In particular
$$
 \int L^2(\ell-L)
 =4r^6\int(1-|y|^2)_+(\ell-L)
 \ \ge\ 4r^6\int(1-|y|^2)(\ell-L)=0 .
$$
The inequality holds since outside the disk $\ell\ge0=L$. Convexity of the cube on nonnegative arguments yields
$$
 H_0(n)\ge \frac16\int \ell^3
 \ge\frac16\int L^3=\frac{2v}{5}r^6.
$$
This proves the pointwise upper bound in (5). More precisely, the remainder in the cubic tangent inequality is $(\ell-L)^2(\ell+2L)$. The control of individual directions is effective even if the body nearly fills its covariance ellipsoid.

For the mean we use the equal-volume comparison in [Zhang, endpoint note, (3)](https://github.com/dawn-yearn/strong-eshelby-conjecture/blob/a0a069f043f9d67cb3b7cc4f4b9872140f70b8f0/releases/v0.3.0/notes/endpoint_gap.md). Polar coordinates and the Riesz rearrangement inequality give
$$
 1-D_0=\frac5{8\pi v}\int_B\!\!\int_B \frac{dx\,dy}{|x-y|}
 \le\frac5{8\pi v}\int_{B_r}\!\!\int_{B_r}\frac{dx\,dy}{|x-y|}=r^2.
$$
For the rearrangement one may truncate the kernel at a large height and outside a ball containing both difference sets, then increase the height. In the last equality the potential inside $B_r$ is $2\pi(r^2-|x|^2/3)$ by spherical integration. Combining the two comparisons gives $d_0\le(1-r^6)=(1+r^2+r^4)(1-r^2)\le U D_0$. $\square$

## 5. How the orientation enters

The change of direction $\theta=S n/|Sn|$ gives
$$
 d(\theta)=d_0(n),\qquad d\omega(\theta)=J(n)\,d\omega(n),\qquad
 J(n)=\frac{\det S}{|Sn|^3}\ge\frac1\Lambda.                    \tag{6}
$$
The first equality follows by changing the overlap volume and the lag in $H$ and using $M=\det(S)\,S M_0 S^\top$, where $M_0$ is the second moment of $B$. The Jacobian follows by comparing volumes of cones truncated at unit radius.

Assume henceforth that $A$ is not an ellipsoid. Then $D_0>0$. Write $z=D/D_0$, so $1/\Lambda\le z\le U$, by (5)–(6) and $\int J\,d\omega=1$. The two spherical probability densities
$$
 p(n)=d_0(n)/D_0,\qquad f(\theta)=d(\theta)/D
$$
are bounded respectively by $U$ and $U/z$. For any density bounded by $C\ge1$ and any unit vector $a$, its average of $3(a\cdot\theta)^2$ lies between
$$
 C^{-2}\quad\text{and}\quad 3-3/C+C^{-2}.                     \tag{7}
$$
Indeed $|a\cdot\theta|$ is uniform on $[0,1]$ under $d\omega$. Filling the bottom or top interval of length $1/C$ at density $C$ gives the extrema. For the lower bound, subtract the squared cutoff from the squared coordinate before comparing densities. The integrand of the difference is then nonnegative on both sides of the cutoff. The upper comparison is reversed.

Put $X=\int 3(e\cdot\theta)^2f\,d\omega$ and $Y=3-X$. Applying (7) in physical coordinates gives
$$
 X\ge z^2/U^2,\qquad Y\ge 3z/U-z^2/U^2\ge 2z/U .
$$
In covariance coordinates, $J\ge1/\Lambda$ and $|Sn|\le\|S\|_{\rm op}$ give
$$
 zX\ge \frac3{\Lambda\|S\|_{\rm op}^2}
 \int (Se\cdot n)^2p(n)\,d\omega(n)\ge b/(\Lambda U^2).
$$
Likewise the matrix $S(I-ee^\top)S/\|S\|_{\rm op}^2$ has nonzero eigenvalues $g_1,g_2$, by taking the two product orders of the projected matrix and its transpose. Each corresponding direction contributes at least $1/U^2$ in (7), and their unweighted sum at least $3/U-1/U^2$ by applying the upper bound in the remaining direction. Hence
$$
 zY\ge\frac{g_1+(3U-2)g_2}{\Lambda U^2}.
$$
In particular $X^3\ge (zX)^2/U^2$ and $Y^2\ge2zY/U$. Combining these with $z\ge1/\Lambda$ proves $X\ge P(U)$ and $Y\ge N(U)$. Under (1), equation (4) says $c=1-X=-2+Y$. Both bounds in (2) decrease strictly with $U$ on $[1,3]$, and $U<3$. This proves Theorem 1.

For a body occupying a very small fraction of the covariance ellipsoid there is another useful refinement. From (5),
$$
 1-D\le J_{\max}r^2,\qquad J_{\max}=\det S/\lambda_{\min}(S)^3.
$$
Whenever $J_{\max}r^2<1$, (7) can thus be used with $C=(1-r^6)/(1-J_{\max}r^2)$. At fixed covariance ratios, the only possible exceptional loading tends to zero as $r\to0$.

## 6. Optimal bounds from the angular density relaxation

More information survives if we keep the whole directional weight in (6). For fixed $S,e$ let
$$
 c_*=\frac{\int J(n)(1-3(e\cdot Sn)^2/|Sn|^2)p(n)\,d\omega(n)}
           {\int J(n)p(n)\,d\omega(n)} .
$$
Optimize over all densities $0\le p\le3$ with $\int p=1$. This is a relaxation. A feasible density need not come from any body. The lower and upper extrema, denoted by $c_-,c_+$, depend only on the covariance and axis. One may equivalently find the roots in $c$ of the minimum and maximum of
$$
 \int H_c p\,d\omega,\qquad H_c=J(n)(1-c-3(e\cdot Sn)^2/|Sn|^2).
$$
Indeed the optimized integrals decrease continuously and strictly, with slopes between $-J_{\max}$ and $-1/\Lambda$ in the difference quotient sense. At either root the extremizing density puts value three on the bottom or top third of the values of $H_c$, by the same threshold subtraction as in (7). Level sets at these roots have zero area. The function is real analytic and takes both signs for $-2<c<1$. The two roots lie in this interval by (2), applied to the relaxed density with $U=3$. Thus an actual nonellipsoidal solution needs
$$
                          c_-<c<c_+ ,                           \tag{8}
$$
since its $p$ is bounded strictly below the cap of three. Optimality here concerns the relaxation alone.

For covariance proportional to $\operatorname{diag}(1,1,L^2)$ and $e$ along the third coordinate, (8) reduces to a single real parameter. Write
$$
 \begin{gathered}
 u=|n_3|,\quad s(u)=\frac{Lu}{\sqrt{1+(L^2-1)u^2}},\quad J=s'(u),\\
 T(a)=\frac{x-x^3-y+y^3}{x+1-y},\quad x=s(a),\quad y=s(a+2/3).
 \end{gathered}
$$
For $L\ge1$ and $v=s(2/3)$ the result is
$$
 c_-=-v-v^2,\qquad c_+=\max_{0\le a\le1/3}T(a).
$$
For $L\le1$ it is
$$
 c_-=\min_{0\le a\le1/3}T(a),\qquad c_+=1-s(1/3)^2 .
$$
To see this, write $w=s^2$. The weight $H_c$ equals
$$
 L(1-(1-L^{-2})w)^{3/2}(1-c-3w).
$$
For $L\ge1$ it decreases up to the sign change and has at most one minimum afterwards, as the derivative divided by the positive square-root factor is affine in $w$. For the maximizing density the threshold is negative at the root, since the selected integral is zero and positive values occur. The top third therefore consists of the two tails in $u$, allowing one empty. For the minimum the threshold is positive and the bottom third is $[2/3,1]$. When $L\le1$ the function has at most one maximum before the sign change and decreases afterwards. This exchanges the roles of the two tails and a single interval. Integrating with $J\,du=ds$ gives the formulas.

The following numbers round **outward**. The lower column is a lower bound on $c_-$ and the upper column an upper bound on $c_+$. The nonpositive part of the spheroidal example is displayed to test the relaxation. It is already rigid by Mortazavi since the axis is principal.

| $L$ | Lower | Upper |
|---:|---:|---:|
| 0.1 | −1.088538 | 0.998752 |
| 0.2 | −0.828685 | 0.995025 |
| 0.5 | −0.622570 | 0.969697 |
| 1 | −1.111112 | 0.888889 |
| 2 | −1.634777 | 0.673593 |
| 5 | −1.928282 | 0.756455 |
| 10 | −1.981463 | 0.880738 |
| 100 | −1.999813 | 0.993829 |

The orientation terms in (2) get some powers exactly right for this relaxation. In fact,
$$
 1-c_+\sim 3(15/16)^{2/3}L^{-4/3}\quad (L\to\infty),
 \qquad 2+c_-\sim 6\sqrt{L/\sqrt8}\quad (L\to0).
$$
Here are details. For large $L$ minimize $(x^3+1-y^3)/(x+1-y)$. Set $d=5/(8L^2)$. Choosing $x=d^{1/3}$ gives order $d^{2/3}$ because then $a\to0$ and $1-y\sim d$ by the explicit $s$. Hence every minimizer has $x\to0$, giving $a\to0$ and the same equivalence for $1-y$. The two terms in the numerator then force $x/d^{1/3}$ to remain bounded and bounded away from zero. Indeed the second forces $x+1-y\gtrsim d^{1/3}$, and the first then bounds $x^2$ by a constant times $d^{2/3}$. With $x=d^{1/3}v$, division by $d^{2/3}$ gives $v^2+3/v+o(1)$ uniformly on compact positive intervals. Every fixed $v>0$ can be tested for large $L$, and the minimum is $3(3/2)^{2/3}$.

For small $L$ minimize
$$
 \frac{3x-x^3+(2+y)(1-y)^2}{x+1-y}.
$$
With $d=L/\sqrt8$, testing $1-y=\sqrt d$ gives order $\sqrt d$, since $a\to1/3$ and $x\sim d$. Thus $y\to1$ at a minimum, which again gives $a\to1/3$ and $x\sim d$. The first term forces $x+1-y\gtrsim\sqrt d$ and the second bounds $1-y$ by a constant times $\sqrt d$. Taking $1-y=\sqrt d\,v$ reduces the normalized minimum to that of $3(v+1/v)$, giving the other equivalence. In (2) the corresponding powers follow from $(\Lambda,b)=(L^2,1)$ for $L\ge1$ and $(\Lambda,g_1,g_2)=(1/L,1,1)$ for $L\le1$.

**A tilted example.** For $S=\operatorname{diag}(4,2,1)$ and $e=(1,1,1)/\sqrt3$, the calculation in the review gives
$$
                        -1.36 < c_- \le c_+ < 0.91 .
$$
For any $\lambda$, $\int \epsilon H_cp\,d\omega\le\lambda+3\int(\epsilon H_c-\lambda)_+\,d\omega$. At $(\epsilon,c,\lambda)=(1,0.91,-0.123)$ and $(-1,-1.36,-0.268)$ the right sides are less than $-0.0066$ and $-0.0036$ respectively. The supplementary script bounds the integrals by rational intervals on the three pairs of cube faces projected radially onto the sphere. This example has a distinct spread along each principal direction and a load aligned with none of them.

## 7. A quantitative inverse estimate

Let $\delta>0$ be the distance of the applied $c$ from the closed interval in (3), or from the closed relaxed interval of §6. The estimates apply with no field laws assumed. Write $E=rS B_1$ for the centered equal-volume ellipsoid. Then
$$
 1-r^2\le\Lambda |R|/\delta=:\eta,\qquad
 \frac{|A\triangle E|}{V}\le
 2\min\left\{1,\sqrt{\frac{9\eta}{10(1-\eta)}}\right\}
 \quad\text{if }\eta<1 .                                       \tag{9}
$$
Indeed $R=(c_*-c)D$ by (4), $D\ge D_0/\Lambda$, and (5) applies. The ellipsoid case is immediate without defining $c_*$. To prove the volume estimate put $m=|B\setminus B_r|/v=|B_r\setminus B|/v$. At given $m$, minimize the second-moment increase by removing the outermost layer of $B_r$ and adding a layer just outside. This gives
$$
 \frac35(1-r^2)\ge
 \frac35 r^2\left[(1+m)^{5/3}+(1-m)^{5/3}-2\right]
 \ge\frac23r^2m^2 .
$$
The bracket is at least $10m^2/9$ by the second derivative and convexity of $s^{-1/3}$, with continuity at $m=1$. The required fraction is $2m$.

The scalar $R$ can also be bounded by conventional measures of field error. Use root mean square norms over $A$ with Frobenius norm for matrices. For any affine map $Lx+a$ with $\operatorname{tr}L=c$,
$$
 |R|\le\sqrt{\operatorname{tr}\Sigma^{-1}}\ \|F-Lx-a\|_{\rm rms}.      \tag{10}
$$
This is Cauchy–Schwarz after subtracting the affine contribution. For a connected bounded Lipschitz domain let $C_P$ bound the rms deviation of a function from its mean by $C_P$ times its gradient rms, and $C_K$ be a Korn constant such that
$$
 \|Dw-\overline{Dw}\|_{\rm rms}
 \le C_K\|\operatorname{sym}Dw-\overline{\operatorname{sym}Dw}\|_{\rm rms}.
$$
Such a constant follows by applying Korn's inequality modulo rigid motions to $w$ minus the affine function with gradient $\overline{\operatorname{sym}Dw}$. Bars denote volume means. Then
$$
 |R|\le\sqrt{\operatorname{tr}\Sigma^{-1}}\ C_PC_K
 \left(1+\sqrt3+\frac{1-2\nu}{1-\nu}\right)
 \|\operatorname{sym}Dw-\overline{\operatorname{sym}Dw}\|_{\rm rms}.
$$
Indeed $F=w+2(1-2\nu)e h$. Inside $A$,
$$
 2(1-2\nu)\partial_e h=c-\operatorname{div}w,\qquad
 (I-ee^\top)\nabla h=-\frac{(Dw-Dw^\top)^\top e}{4(1-\nu)} .
$$
These follow from the divergence and the antisymmetric derivative. Subtract means to bound the gradient variation of $F$ by that of $w$ with the displayed factor. Now use $L=\overline{DF}$, $a=\overline F$ in (10) and the two inequalities. The constants can depend on geometry. No uniform bound on Korn's constant over all these domains is assumed.

**Sharpness for the scalar test.** In spherical coordinates let $A_\epsilon$ have radial function
$$
 R_\epsilon(n)=1+\epsilon(n_1^3-3n_1n_2^2).
$$
This is the cubic member of [Mortazavi's linearization family, §7.2](https://arxiv.org/pdf/2612.48237v1#page=18). We use it here to test the exponent for one scalar residual. The sets are smooth and connected for small positive $\epsilon$. Integrating powers of $R_\epsilon$ shows that volume, centroid and covariance differ from those of the ball by $O(\epsilon^2)$. The first derivatives vanish since the displayed cubic harmonic is orthogonal to all spherical polynomials of degree at most two. Thus $1-r^6=O(\epsilon^2)$, and (5)–(6) imply $R=O(\epsilon^2)$ for any fixed load. Taking $c=2$ ensures a fixed gap. But even allowing a different approximating ellipsoid, the relative symmetric difference is bounded below by a positive constant times $\epsilon$. For a direct proof take the bounded test function equal to the same cubic polynomial on the ball of radius two and zero outside it. Its integral over $A_\epsilon$ has positive first derivative at zero, the sphere integral of the squared harmonic. Any ellipsoid differing by $o(\epsilon)$ in volume of symmetric difference would have uniformly bounded axes and center. Indeed its volume tends to that of the ball, and a fraction tending to one lies in the ball of radius two. Along a longest axis of half-length $a$ the fraction in such a ball is at most $3/a$ by the cross-sectional area bound. Consequently all moments up to degree three differ by $o(\epsilon)$, using the untruncated polynomial on a common bounding ball. The ellipsoid's centroid must be $o(\epsilon)$, so all its third moments about zero are $o(\epsilon)$ by central symmetry. This contradicts the nonzero first derivative. This example establishes the exponent for $R$ alone. A full field norm can contain more information.

## 8. Checks and limits

The calculation uses the two load laws and the chord comparison. We have not solved the strong conjecture inside the remaining interval. In particular, taking the union over arbitrarily large covariance ratios need not give a uniform gap. Our volume metric also differs from the boundary norms in local stability results, such as [Zhang and Cui on a single loading near spheroids and generic ellipsoids](https://github.com/DelicateNorman/pc-90197/blob/e9cc9181fa6bb06d9eaf26b6ddb10f3547c00199/proof.pdf), and from [Ni's analysis for dilatational strain](https://arxiv.org/abs/2610.13400v2).

Run `python3 check.py`. The table uses rational enclosures of $s$ and subdivision in the split parameter $a$. For proposed bound $c$ the sign to prove is that of
$$
 (x+1-y)(c-T(a))=P_c(x)+c-P_c(y),\qquad P_c(z)=z^3-(1-c)z.
$$
The cubic is convex on the nonnegative half-line, with only one possible interior minimum. Integer square roots enclose every radical used in the test. Each optimized endpoint has a feasible split within $0.000002$ of its stated bound. Floating-point searches only supply candidate numbers, and a separate sorting test uses 6,000 angular cells.

For four boxes the replay also contrasts angular integration with volume integration of the two-point kernel using the exact overlap of rectangular solids. For the box with half-lengths $1,2,3$ and squared axis components $0.4,0.1,0.5$, both routes give $D\approx0.09907635$ and the candidate load $c_*\approx-0.0102192$. This checks (4) without assuming uniform strain. The box checks are numerical. An independent derivation using the equal-volume ball directly in the cubic tangent bound also obtained the factor three. The Lean file checks finite algebraic steps in the rank, projection, concentration, angular and interval arguments. The integral identities, physical equivalence and geometric estimates are proved on paper.
