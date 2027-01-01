## Abstract

How many observations are needed to recover the common rotation of $q$ equally spaced mixing lines from planar sums of independent non-Gaussian signals? For the fourth-order Gram–Charlier family we prove the exponent conjectured by Xiao, Fang, Chen, Jia, Calhoun and Bi. We also obtain the power of $q$ and the leading constant. At fixed excess kurtosis $0<a\le4$, the required sample size for their quarter-spacing criterion is

$$
 n^*(q)=\frac{\Phi^{-1}(3/4)^2}{C_a\sqrt q}\,
          e^{q\Gamma_a}\bigl(1+O_a(q^{-1})\bigr),
$$

where $\Phi$ is the standard normal distribution function. A strictly interior three-variable maximum determines both $\Gamma_a$ and $C_a$. The proof integrates squared Fourier differences over imaginary shifts with a weight obtained from the tilted covariance. The surviving angular harmonic then has a unique nondegenerate maximum up to symmetries. A binary test and the radial estimator of Xiao et al. agree even in the leading constant. The same sharp calibration to squared Hellinger distance holds when the excess kurtosis is learned from an independent pilot, uniformly even near zero. At $a=4$ one more hidden source eventually multiplies the sample requirement by about $10.685$.

## 1. The statistical question

Write $u(\alpha)=(\cos\alpha,\sin\alpha)$. Each observation is an independent draw of

$$
 X=\sqrt{2/q}\sum_{k=0}^{q-1}u(\theta+\pi k/q)S_k,\qquad
 S_k\ \text{independent with density}\
 \phi(s)\left[1+\frac{a}{24}(s^4-6s^2+3)\right],
 \tag{1}
$$

with $\phi$ the standard normal density. We know $q\ge2$ and $a\in(0,4]$. The rotation $\theta$ is unknown modulo $\pi/q$. At every angle we require error on this circle strictly less than $\pi/(4q)$ with probability at least $3/4$. Let $n^*(q)$ be the least number of observations achieving this, and let

$$
 H_q^2=\int(\sqrt{p_0}-\sqrt{p_{\rho}})^2,\qquad
 \rho=\pi/(2q),
$$

where $p_\theta$ denotes the density of an observation in any common invertible linear scaling.

The known covariance is the identity, and at large $q$ every fixed-order moment loses the angle. In [Xiao et al., §§2–3 and Appendix A.7, pp. 15–18](https://arxiv.org/pdf/2611.11852v1#page=16) the first surviving angular frequency is $2q$. Its amplitude changes with radius. Theorem 1 there bounds $n^*(q)$ between $1/(4H_q^2)$ and $\lceil64/H_q^2\rceil$. Theorem 2 identifies the exact exponential rate of total variation. At $a=4$ this constrains the sample exponent to roughly $[1.529,3.058]$. The authors' Proposition 3 improves the upper endpoint to about $2.369$ by optimizing a complex-frequency statistic. Their conjecture on p. 17 is that the optimized upper exponent is exact. Their Table 1 also suggests a square-root correction to $H_q^2$. Finite fits alone cannot exclude a different exponent, an oscillating multiplier, or changes of power at special values of $a$.

### Theorem 1

Use the following three-variable formula. Set

$$
 h=\sqrt{a/24},\qquad j=\frac{1}{4h},\qquad
 F(z)=4\log\frac{1+\sqrt{1+z}}{2},\qquad
 L(x)=\Re F(ix),\quad \ell(x)=L'(x),
$$

with principal branches for $\Re z\ge0$. For $D,T\ge0$, $N>\sqrt{D^2+T^2}$, write

$$
 w=T+iD,\quad r=|w|,\quad S=(N+r^2/N)/2,\quad
 V=N-S,\quad x=2(S-D),
$$

$$
 G(N,D,T)=-2jS+2\log(N/4)+\Re F(w)-L(x).
 \tag{2}
$$

Then $G$ has exactly one stationary point in the interior. It is the global maximum. At that point $J=-\nabla^2 G$ is positive definite. With all quantities evaluated there, set

$$
 \Gamma_a=-G,\qquad
 C_a=\frac{2\sqrt{2\pi}}{h^2 N\sqrt{\det J}}\,
 \left(\tfrac12+2h\ell(x)\right)
 \left(\tfrac12+2h\ell(x)+4hx\ell'(x)\right).
 \tag{3}
$$

For each fixed $0<a\le4$, $\Gamma_a$ equals the positive infimum conjectured in Appendix A.7 of Xiao et al., and

$$
 H_q^2=C_a\sqrt q\,e^{-q\Gamma_a}\left(1+O_a(q^{-1})\right),
 \qquad
 n^*(q)H_q^2=\Phi^{-1}(3/4)^2+O_a(e^{-c_a q})
 \tag{4}
$$

for some $c_a>0$. The second conclusion holds with $3/4$ replaced in both the criterion and the quantile by any fixed probability in $(1/2,1)$, with constants allowed to depend on it.

The approximation is for large source count at fixed $a$. It gives no uniform error as $a\downarrow0$. At $a=0$ the angle is unidentifiable.

## 2. Turning the density denominator into a Fourier weight

Work with $Y=\sqrt{q/2}\,X$, so $Y$ is the unscaled sum in (1), and take $p_\theta$ in this scaling. Let $K$ be the log moment generating function per summand averaged over the mixing directions. With angular averages denoted by brackets,

$$
 K(v)=\frac{|v|^2}{4}+
 \left\langle\log(1+h^2|v|^4\cos^4\alpha)\right\rangle
 =\frac{|v|^2}{4}+L(h|v|^2), \quad v\in\mathbb R^2.
 \tag{5}
$$

Indeed the one-dimensional moment generating function is $m(z)=e^{z^2/2}(1+h^2z^4)$. Also
$F(z)=2\langle\log(1+z\cos^2\alpha)\rangle$, by differentiation and
$\langle(1+z\cos^2\alpha)^{-1}\rangle=(1+z)^{-1/2}$, the latter following by tangent substitution and analytic continuation. Write $A(v)=\nabla^2 K(v)$. It is uniformly positive definite over the real plane. Each projected second derivative of $\log m$ on the real line is a tilted variance, positive everywhere and tending to one at infinity. Averaging the squared direction cosines gives the claim. The Hessian and its determinant are also bounded above. Define

$$
 I(y)=\max_v\{v\cdot y-K(v)\}, \qquad \nabla K(v_y)=y.
$$

The optimizer exists uniquely by uniform convexity and is bounded on compact $y$ sets.

### Lemma 2. Tilted densities

On every fixed compact set of $y$, uniformly in the rotation,

$$
 p_\theta(qy)=\frac{e^{-q I(y)}}{2\pi q\sqrt{\det A(v_y)}}
             \bigl(1+O(q^{-1})\bigr).
 \tag{6}
$$

The ratio of any two such densities is $1+O(e^{-c q})$ for some $c>0$ depending on the compact set. For the angular average $\bar p$ of $p_\theta$,

$$
 \frac1{\bar p(qy)}=
 q^2\int_{\mathbb R^2} \det A(v)\,e^{q(v\cdot y-K(v))}\,dv
       \bigl(1+O(q^{-1})\bigr).
 \tag{7}
$$

**Proof.** On compact real $v$ sets and sufficiently small $|s|$, the summand $\log m((v+i s)\cdot u(\alpha))$ is bounded and analytic in a fixed strip about the real $\alpha$ axis, using the logarithm real on the real arguments of $m$. This follows by compactness and strict positivity there. Periodicity is $\pi$. Shifting the Fourier integral within the strip gives exponential decay of its Fourier coefficients, uniformly in the indicated parameters. Averaging over the $q$ mixing angles retains only indices divisible by $q$ in this period. Consequently

$$
 \mathbb E_\theta e^{(v+i s)\cdot Y}
   =e^{qK(v+i s)}(1+O(e^{-c q})),
$$

where $K$ in a small complex neighborhood denotes the analytic angular average.

For inversion outside this neighborhood use the tilted characteristic factors
$m(\beta+i\gamma)/m(\beta)$, with $\beta=v\cdot u$ and $\gamma=s\cdot u$. Their moduli are strictly below one for $\gamma\ne0$, since each tilted law is absolutely continuous even at $a=4$. On any fixed frequency annulus bounded away from zero a positive fraction of the directions have $|\gamma|\ge |s|/2$ by the identity $\sum_k\gamma_k^2=q|s|^2/2$. Compactness gives exponential suppression. For large $|s|$ the product is at most $[C(1+|s|)^4]^q e^{-q|s|^2/4}$. These estimates bound the omitted integral by $O(e^{-c q})$ after dividing by the moment generating function.

Tilt at $v_y$ and invert. On multiplying by $e^{qI(y)}$, the resulting density equals, to exponentially small additive error,

$$
 \frac1{(2\pi)^2}\int_{|s|<\delta}
 e^{q[K(v_y+i s)-K(v_y)-i s\cdot y]}\,ds.
$$

This expression is independent of $\theta$. Its exponent divided by $q$ has quadratic part $-s^T A(v_y)s/2$, and real part at most $-c|s|^2$ for small fixed $\delta$. After scaling $s$ by $q^{-1/2}$, the first correction is an odd cubic times $q^{-1/2}$ and integrates to zero. The remaining relative error is $O(q^{-1})$ by Taylor expansion through cubic order on the scaled ball of radius $q^{1/12}$, with an integrable Gaussian times a polynomial bounding the scaled remainder. The outside tail is smaller than any power of $q^{-1}$. This proves (6) and the exponential ratio bound. The same real Laplace calculation at $v_y$ on the right side of (7) gives $2\pi q\sqrt{\det A(v_y)}\,e^{qI(y)}(1+O(q^{-1}))$, since the linear term of the smooth weight also integrates to zero. Uniform convexity controls the tails. This proves (7).

### Lemma 3. An integrated complex-frequency formula

Use $\widehat p(z)=\int e^{iz\cdot Y}p(Y)\,dY$ and $\Delta=p_0-p_\rho$. For every fixed $M>0$,

$$
 H_q^2=(1+O(q^{-1}))
 \frac{q^2}{(2\pi)^2}\int_{\mathbb R^2\times\mathbb R^2}
 \det A(2b)\,e^{-qK(2b)}
 \left|\widehat\Delta(s+i b)\right|^2\,ds\,db
 +O(e^{-Mq}).
 \tag{8}
$$

**Proof.** On $|Y|\le R q$ use the exponential ratio bound in Lemma 2 to replace the squared Hellinger integrand by $(1+O(e^{-c q}))\Delta^2/(4\bar p)$. Apply (7). Both the original tail and the tail of the resulting nonnegative mixture are $O(e^{-Mq})$ if $R$ is large.

For details, $\Pr_\theta(|Y|>Rq)$ has this bound by exponential Markov on the four signed coordinate axes. For the mixture, $\det A$ is bounded, $K(v)\ge |v|^2/4$, and completing a square bounds its weight $q^2\int\det A(v)e^{v\cdot Y-qK(v)}dv$ by $Cq e^{|Y|^2/q}$. Invert the moment generating function at $2Y/q$ and use the Gaussian factor in $m$ with its polynomial. This gives

$$
 p_\theta(Y)\le e^{-|Y|^2/q}
 \left[C(1+|Y|/q)^4\right]^q .
$$

Indeed the remaining frequency integral is bounded by a constant to the power $q$ using $(1+|s|)^{4q}e^{-q|s|^2/4}$. Squaring the density leaves enough Gaussian decay after applying the mixture weight. This proves the tail assertion. Finally apply ordinary Plancherel to $e^{v\cdot Y/2}\Delta(Y)$ and substitute $v=-2b$. The Jacobian four cancels the factor $1/4$. The mixture is crucial here. It allows squared Fourier differences at every imaginary shift to contribute with a positive weight.

## 3. The complex Fourier maximum

For $z=s+i b$ put $d=z_1^2+z_2^2$ and $\zeta_\pm=z_1\pm i z_2$. Factor $1+h^2 y^4=(1+i h y^2)(1-i h y^2)$. For a sign $\varepsilon$ define

$$
 A_{\varepsilon,\pm}
  =\frac{(1\pm\sqrt{1+\varepsilon i h d})^2}{4},
 \qquad
 P_{\varepsilon,\pm}=-\frac{\varepsilon i h}{4}\zeta_\pm^2 .
$$

In the product over the $q$ mixing angles, the quadratic factors at $\theta=0$ give
$A_{\varepsilon,+}^q+A_{\varepsilon,-}^q-P_{\varepsilon,+}^q-P_{\varepsilon,-}^q$.
Indeed for $d\ne0$ write $z=\sqrt d\,u(\psi)$ with $\psi$ complex, so $e^{\pm i\psi}=\zeta_\pm/\sqrt d$. Factor
$1+\varepsilon i h d\cos^2\beta$
as
$A_{\varepsilon,+}(1-c e^{2i\beta})(1-c e^{-2i\beta})$
with $c=-\varepsilon i h d/(4 A_{\varepsilon,+})$. Apply the roots-of-unity product formula to $\beta=\psi-\pi k/q$ for the $q$ distinct indices, choosing a nonzero $A$ as the plus branch. By continuity the result holds also when $d=0$. Shifting the lines by $\rho$ reverses the signs of the last two terms only. Multiplication gives

$$
 \widehat\Delta(z)=-2e^{-qd/4}
 \sum_{\varepsilon,f,g\in\{-1,1\}}
       (P_{\varepsilon,g} A_{-\varepsilon,f})^q .
 \tag{9}
$$

Use the coordinates

$$
 S=h(|s|^2+|b|^2),\quad D=h(|s|^2-|b|^2),\quad T=2h|s\cdot b|,
 \quad V=2h|\det(s,b)|,\quad N=S+V.
$$

Here $D$ is allowed to be negative temporarily. Then $V^2=S^2-D^2-T^2$, $h\max|\zeta_\pm|^2=N$ and $4h|b|^2=x=2(S-D)$. At fixed modulus of $h d$, the largest possible $|1\pm\sqrt{1\pm i h d}|$ uses the principal root, outer plus sign and the inner sign giving real part $T$ for $\pm i h d$. To see this, $|1+u|$ and $\Re(1+u)$ both increase with $\Re u$ at fixed $|u|$, as does $\Re\sqrt{1+u}$. The inner choice is strict for $T>0$. The Gaussian contributions in (8) combine to $-(|s|^2+|b|^2)/2$ per summand. Consequently

$$
 e^{-qK(2b)}|\widehat\Delta(s+i b)|^2\le 256\,e^{qG(N,D,T)}.
 \tag{10}
$$

Whenever $T,V>0$ the leading term in (9) is unique, so on compact subsets of that region the left side equals $4e^{qG}(1+O(e^{-c q}))$. This excludes oscillatory cancellations exactly where the maximum below occurs. At $N=0$ the difference vanishes. The expression decays uniformly in the tails since $G\le-2jS+O_a(\log(2+S))$ for large $S$. Exchanging $s$ and $b$ flips only $D$, and $L$ is strictly increasing on the positive axis by (5). Thus a negative $D$ cannot maximize $G$.

### Matching the proposed exponent

On $D,T,V>0$ take the sign of $s\cdot b$ positive by conjugation and write

$$
 z=\tilde v\,u(\varphi+i\vartheta),\qquad
 \tilde v=v e^{i\xi},\qquad
 v>0,\quad 0<\xi<\pi/4,\quad\vartheta>0 ,
$$

using reflection if necessary. Indeed $d=\tilde v^2$, and the moduli of $\zeta_\pm/\tilde v$ are reciprocal. Conversely all these triples occur. We have
$|b|=v(\sin^2\xi\cosh^2\vartheta+\cos^2\xi\sinh^2\vartheta)^{1/2}$.
For direct comparison with [Xiao et al., Lemma 4 and Proposition 3](https://arxiv.org/pdf/2611.11852v1#page=13), let $y_1=e^{i\pi/4}/(\sqrt h\,\tilde v)$, $y_2=i y_1$, and $w_k+w_k^{-1}=2y_k$, $|w_k|<1$. Then

$$
 \frac1{(1+w_k^2)^2}=
 \frac{(1+\sqrt{1-y_k^{-2}})^2}{4},\qquad
 \frac{w_k^2}{(1+w_k^2)^2}=\frac1{4y_k^2}.
$$

Here $y_1^{-2}=-i h d$, $y_2^{-2}=i h d$. Since $|y_1|=|y_2|$, the larger $A$ modulus corresponds to the smaller $|w_k|$, in this case $k=2$. Equivalently $|w_1|>|w_2|$. The largest logarithmic amplitude from (9), before squaring and without the constant factor, is therefore

$$
 2\vartheta-\Re(\tilde v^2)/4-2\log|1+w_1^2|
 -2\log|1+w_2^2|+2\log|w_1|.
$$

Also $K(2b)$ is precisely their $\widetilde\Lambda(2|b|)$ by (5) or the real-angle product. Thus $-G$ is their $\Gamma_a(v,\xi,\vartheta)$. The strict root condition in their infimum selects $\xi>0$ on $|\xi|<\pi/4$. The interior maximum proved next establishes equality with their infimum.

## 4. Uniqueness and curvature for all kurtoses

The following argument rules out a change in the polynomial power at any allowed positive $a$. All decimal bounds in it are terminating rational numbers.

By (2), $G$ tends to $-\infty$ as $N\to0$ or $N\to\infty$. Include the boundary $N=r>0$ temporarily. There $G_N=2/N>0$. At $T=0$ the inward derivative in $T$ is $\Re F'(iD)>0$ by the angular integral. At $D=0$ the inward derivative in $D$ is $2\ell(x)>0$. A maximum therefore exists in the interior.

### Stationary equations

Write $c(z)=\Re(1+z)^{-1/2}$, $b_y=c(iy)$ for $y\ge0$. From $z F'(z)=2(1-(1+z)^{-1/2})$,

$$
 \ell(y)=2(1-b_y)/y,\qquad
 b_y=\sqrt{(R+1)/(2R^2)},\quad R=\sqrt{1+y^2},
 \tag{11}
$$

with the limit taken at zero. Differentiation in $N,D,T$ and along common scaling respectively gives at every stationary point

$$
 \begin{aligned}
 V&=1/(j+\ell(x)),\\
 D&=\tfrac12 N V(2\ell(x)-\Im F'(w))\ \ge N V\ell(x),\\
 T&=\tfrac12 N V\Re F'(w),\\
 jS&=1+b_x-c(w).
 \end{aligned}
 \tag{12}
$$

The inequality uses $F'(w)=2\langle\cos^2\alpha/(1+w\cos^2\alpha)\rangle$. In particular $S<2/j$ and $j\ge\sqrt{3/8}>0.612$.

### Two bounds at every stationary point

We prove

$$
 x<1.3,\qquad V^2<4/3 .
 \tag{13}
$$

First, $\ell$ is increasing up to a unique positive maximum, which is beyond $1.3$. Indeed, the sign of $\ell'(y)$ for $y>0$ is the sign of $b_y-yb_y'-1$. Since $b_y-yb_y'=b_y(3R^2+R-2)/(2R^2)>0$, squaring reduces it to the sign of

$$
 -(R-1)(8R^5-R^4-16R^3-11R^2+4R+4).
$$

The quintic has one positive root in $R-1$ by the rule of signs and is negative at $R=\sqrt{1+1.3^2}$.

Suppose $x\ge1.3$. Then $b_x<0.701$. We use the elementary lower bound
$c(w)\ge\min\{(1+r)^{-1/2},b_r\}$.
For $B=|1+w|$,

$$
 4c(w)^2=1+2/B+(1-r^2)/B^2 .
$$

Its derivative in $B$ changes sign at most once, from positive to negative. The minimum over $\sqrt{1+r^2}\le B\le1+r$ occurs at an endpoint. The two bounds decrease with $r$. Start with $r\le S<3.27$. In (12), using upper bounds $3.27$, $2.20$, $1.90$ for $r$ in succession gives $S<2.20$, $1.90$, $1.85$, respectively. Hence $c(w)>0.592$ and $x\le 2S<3.7$.

For each remaining interval, the table gives an upper bound $B_0$ on $b_x$ and a lower bound $l_0$ on $\ell(x)$ from (11), using the endpoints and unimodality.

| Interval for $x$ | $B_0$ | $l_0$ |
|---|---:|---:|
| $[1.3,1.5]$ | 0.701 | 0.457 |
| $[1.5,2]$ | 0.657 | 0.431 |
| $[2,3.7]$ | 0.569 | 0.320 |

From (12), $x/2=S-D\le j V S-V^2\ell(x)$. Therefore

$$
 x\le 2V(1+B_0-0.592-l_0 V),\qquad
 0\le V\le1/(0.612+l_0).
$$

In every row the quadratic maximum on this interval is below its row's left endpoint, a contradiction. This proves $x<1.3$ and $\ell'(x)>0$. If $V^2\ge4/3$, then
$x\ge2(S-r)\ge V^2/S>0.408$,
so $\ell(x)>\ell(0.408)>0.27$. The equation for $V$ implies $V^2<4/3$, proving (13). The auxiliary rational roundings can all be checked by squaring positive quantities. The replay uses integer square roots with outward rounding.

### Curvature

The angular integral bounds the modulus of the analytic second derivative by

$$
 |F''(w)|\le 2\left\langle\frac{\cos^4\alpha}{1+r^2\cos^4\alpha}\right\rangle
       =\frac{2(1-b_r)}{r^2}.
$$

With $R=\sqrt{1+r^2}$, (13) gives
$V^2<4/3\le (R+1)^2/(2R+1)=r^2 b_r^2/(1-b_r^2)$.
Thus $b_r>V/S$, and since $r^2=N(S-V)$,

$$
 |F''(w)|<\frac{2}{NS}.
 \tag{14}
$$

For a variation $(a_0,z)$ in $(N,(D,T))$, set $p=(D,T)$. The quadratic form of the negative Hessian, omitting the term $-\Re F(w)$ in $-G$, is

$$
 \frac{2a_0^2}{N^2}+\frac{2}{NV}\left|z-\frac{a_0 p}N\right|^2
       +\ell'(x)(\delta x)^2.
$$

By weighted Cauchy–Schwarz the first two terms dominate $2|z|^2/(NV+r^2)=2|z|^2/(NS)$. The omitted term has absolute value at most $|F''(w)|\,|z|^2$. Thus (14) proves strict positivity for $z\ne0$, and $a_0\ne0$ alone gives strict positivity as well.

### A single maximum

To preclude several isolated maxima, continue in $h$ down to zero with coordinates $(N,D,T)=h(\nu,\delta,\tau)$. After subtracting $2\log h$ the objective at zero extends smoothly to

$$
 -\tfrac14(\nu+(\delta^2+\tau^2)/\nu)+2\log(\nu/4).
$$

It has just one stationary point, $(8,0,0)$, with nonsingular Hessian, even allowing both signs of $\delta,\tau$. For positive $h$ all stationary points in the domain have $S/h<8$ and $V/h=4/(1+4h\ell(x))$ bounded away from zero by (12) and (13). They stay in a compact region of the scaled coordinates with $\nu>\sqrt{\delta^2+\tau^2}$. Limits at any positive $h$ cannot reach either coordinate face because of the inward derivatives. Consequently for each positive $h$ there are finitely many stationary points, and their number is locally constant by the implicit function theorem, compactness and the curvature result. As $h\downarrow0$ every limit is $(8,0,0)$, where local uniqueness holds in the smooth extension. Since a maximum exists for every positive $h$, the number is one throughout.

## 5. The leading constant in squared Hellinger distance

The transformation from the four real frequency coordinates to $N,D,T$ and an azimuth $\varphi$ has, for each choice of the signs of the dot product and determinant, volume element

$$
 ds\,db=\frac{dN\,dD\,dT\,d\varphi}{8h^2 N}.
 \tag{15}
$$

For verification, first multiply each planar vector by $\sqrt h$. Write the first scaled vector as $\sqrt p\,u(\varphi)$ with $p=(S+D)/2$, and the second in that moving frame with components $\pm T/(2\sqrt p)$, $\pm V/(2\sqrt p)$. The scaled element is $dp\,dT\,dV\,d\varphi/(8p)$. At fixed $T$ the absolute Jacobian of $(p,V)$ with respect to $(S,D)$ is $p/V$, and $\partial S/\partial N=V/N$. This gives (15) off null sets.

The maximum in §4 has $D,T,V>0$. In a fixed small neighborhood there is a uniform exponential gap between the largest and all other terms of (9) in modulus to the power $q$. Outside these neighborhoods (10), uniqueness, and the tail decay after (10) give an exponentially smaller contribution. In (8) take $M>|\Gamma_a|+1$. The determinant $\det A(2b)$ depends only on $x$. Its two eigenvalue factors are the tangential and radial derivatives in (5), exactly those in (3). Integrating over the azimuth and the four sign choices, (8) becomes, to relative error $O(q^{-1})$,

$$
 \frac{q^2}{(2\pi)^2}\cdot4\cdot4\cdot2\pi\,
 \frac{\det A(2b_*)}{8h^2 N_*}
 \frac{(2\pi/q)^{3/2}}{\sqrt{\det J}}\,
 e^{-q\Gamma_a},
$$

where stars denote maximizing coordinates. This is the ordinary three-dimensional Laplace expansion, with error as in Lemma 2, since the objective and weight are smooth and the Hessian is nonsingular. It gives the first formula in (4). Positivity of $\Gamma_a$ follows already from $H_q^2\le2$ and the positive factor multiplying $\sqrt q$. This proves the exponent conjecture without estimating any oscillatory radial integral.

## 6. The limiting statistical experiment at the required accuracy

We give the comparison for any fixed confidence $\eta\in(1/2,1)$. The strict quarter-spacing error bound is important. In the phase coordinate $\alpha=2q\theta$ it means strict circular error below $\pi/2$.

At $Y$ with polar coordinates $(R,\psi)$ the density can be written

$$
 p_\theta(Y)=\bar p(Y)\,[1+B(R)\cos(2q\psi-\alpha)+C(R)\cos(4q\psi-2\alpha)].
 \tag{16}
$$

Indeed the characteristic function is Gaussian times a polynomial of degree at most $4q$, so the density has the same form. Reflection and rotation by $\pi/q$ give (16), as in Xiao et al., Lemma 2. At zero average density take $B=C=0$. The radial law is independent of $\theta$, and $|B|,|C|\le 2$ by Fourier integration. On $R\le R_0 q$ both are $O(e^{-c q})$ for any fixed $R_0$, by Lemma 2. Choose $R_0$ large enough that the complement has probability $O(e^{-(2\Gamma_a+1)q})$ by the tail estimate of Lemma 3. In what follows $c$ may decrease from line to line.

Put $U=B(R)\cos(2q\psi)$ and $W=C(R)\cos(4q\psi)$, and use a subscript $\mathrm{av}$ for expectation under $\bar p$. The pair $\alpha=0,\pi$ has densities $\bar p(1+W\pm U)$. The square-root identity on the chosen ball and the tail estimate give

$$
 m_q=\mathbb E_{\mathrm{av}} U^2
     =H_q^2(1+O(e^{-c q})).
 \tag{17}
$$

Here the errors from the tail are relatively exponentially small by the first part of (4). By angular symmetry, odd powers of $U$ integrate to zero against any function of $R,W$.

For the upper bound use the estimator with phase equal to the argument of
$\sum_i B(R_i)e^{2iq\psi_i}$, the radial estimator of Xiao et al. At $\alpha=0$ the event $\sum_i U_i>0$ implies success. By rotation the same lower probability of success applies at all phases. Under the plus law,

$$
 \mathbb E_+ U=m_q,\qquad
 \operatorname{Var}_+ U=m_q(1+O(e^{-c q})),\qquad
 \mathbb E_+ |U-m_q|^3=O(e^{-c q}m_q).
$$

These statements follow from (16), the uniform smallness on the ball and the negligible tail. For sample sizes with $nH_q^2$ bounded above and away from zero, the [Berry–Esseen inequality](https://doi.org/10.1090/S0002-9947-1941-0003498-3) gives probability $\Phi(\sqrt{nH_q^2})+O(e^{-c q})$ for this event. In particular the strict inequality at the phase boundary causes no asymptotic loss.

For the reverse bound, the success regions at phases $0,\pi$ are disjoint. Any successful estimator therefore yields a binary test with average success at least $\eta$ at equal priors. The optimal test compares the product likelihoods. On the ball, each half log likelihood ratio is

$$
 Z=\operatorname{arctanh}(U/(1+W))
    = U+O(e^{-c q}|U|).
$$

Set $Z=0$ outside the ball. The truncation changes the test only on an event of exponentially small probability, since $n=O(1/H_q^2)$. By oddness in $U$ on the ball, $\mathbb E_+ Z=\mathbb E_{\mathrm{av}} U Z=m_q(1+O(e^{-c q}))$. The same variance and centered third moment estimates as for $U$ follow. The minus law reverses its sign in distribution. Consequently even the optimal binary test has success at most $\Phi(\sqrt{nH_q^2})+O(e^{-c q})$, including any rule for ties.

Take two fixed positive values of $nH_q^2$ on either side of $\Phi^{-1}(\eta)^2$, rounding sample sizes to integers. Monotonicity by discarding data first puts the minimum in this range. Applying the bounds there to the minimum and one less observation, then inverting the smooth, strictly increasing normal probability, gives the second assertion in (4). The one-observation step in $nH_q^2$ is itself exponentially small.

## 7. If the excess kurtosis is unknown

[Xiao et al., §5, p. 9](https://arxiv.org/pdf/2611.11852v1#page=9) ask whether plugging an estimate of $a$ into the radial weights preserves the sample guarantee. Merely estimating the parameter consistently could still let the weight error swamp an exponentially small harmonic. Here the answer is affirmative, even for $a$ approaching zero.

### Theorem 4

There is one estimator using only $q,n$ and the data such that, uniformly for $0<a\le4$ and all rotations, whenever $nH_q^2$ stays in a fixed compact subinterval of $(0,\infty)$ its success probability is

$$
 \Phi(\sqrt{nH_q^2})+O(e^{-cq}).
 \tag{18}
$$

No estimator, even knowing $a$, can improve this probability uniformly over angles by more than $O(e^{-cq})$. For every fixed $\eta\in(1/2,1)$ the same estimator succeeds with probability at least $\eta$ for every $q\ge2$, $0<a\le4$ and $n\ge K_\eta/H_q^2$ with a finite constant $K_\eta$ independent of $q,a$. Here the benchmark $H_q^2$ uses the true $a$. The sample size is supplied. The guarantee does not provide a stopping rule for an unknown benchmark.

**Estimator.** Use $m=\min\{\lfloor n/2\rfloor,\lceil n^{3/4}+ne^{-q}\rceil\}$ pilot observations in the original scaling (1). For $n\ge2$ clip

$$
 \frac q4\left(\frac1m\sum_{i\le m}|X_i|^4-8\right)
$$

to $[0,4]$, obtaining $\hat a$. Use the phase estimator of §6 on the remaining observations with $B_{\hat a}$ in place of $B_a$, where the subscript denotes the parameter in (16). At $a=0$ take $B_0=0$. Use an arbitrary angle for $n<2$ or a vanishing sum. The pilot is based on $\mathbb E|X|^4=8+4a/q$, the identity in Xiao et al., §5. It follows by expanding the fourth moment and summing the fourth cumulants times the fourth powers of the column norms. The eighth moment is bounded by an absolute constant since $\log m_{\rm src}(t)=t^2/2+\log(1+at^4/24)\le C t^2$ for the source moment generating function and the column projections have squared sum one on each axis.

### Comparing nearby radial weights

In this section write $H_a$ for $H_q$ at parameter $a$, and $\|\cdot\|_a$ for the $L^2$ norm under $\bar p_a$. For any fixed $\delta>0$, uniformly in $nH_a^2\ge\delta$ and $0<a\le4$, we claim for large $q$ that

$$
 \Pr\{\|B_{\hat a}-B_a\|_a>e^{-cq}H_a\}=O(e^{-cq}).
 \tag{19}
$$

We first treat every compact range $a_0\le a\le4$ with $a_0>0$, then control small $a$ separately. Constants may change between bounds.

On a compact range all the estimates of §§2–6 hold uniformly. Indeed the analytic strips and tilted variance bounds follow by compactness, and the unique stationary point depends smoothly on $a$ by §4. It stays uniformly interior with uniformly definite Hessian, giving uniform local expansions and a uniform gap outside fixed neighborhoods. This also applies on $[a_0/2,4]$. In particular $\inf\Gamma_a>0$ there and $\Gamma_a$ is Lipschitz.

For $b\in[a_0/2,4]$ within $1/q$ of $a$, $H_b/H_a$ is bounded by (4). On the ball $|Y|\le R_0 q$ used in §6, the density ratios $\bar p_b/\bar p_a$ are bounded above and below by positive constants. This follows from (6), since the maximizing tilts are bounded there and (5) varies by $O(|a-b|)$ on bounded tilts. As functions of $b$, the density and the harmonic coefficient $\bar p_b B_b$ are polynomials of degree at most $q$ by expansion of the independent source densities and angular projection. Consequently on this ball

$$
 \|\partial_b(\bar p_b B_b/\bar p_a)\|_a\le C q^4 H_a,
 \qquad
 \sup_Y|\partial_b(\bar p_b/\bar p_a)|\le C q^4 .
 \tag{20}
$$

Here and in the first norm the ball restriction is understood. Indeed the undifferentiated bounds are $C H_a$ and $C$, respectively, by comparability and (17). Use the parameter interval of radius $1/q$ clipped to $[a_0/2,4]$. Its length is at least $1/q$ for large $q$. For a polynomial with values in a normed space on $[-1,1]$, expansion in Chebyshev polynomials bounds each coefficient norm by twice the supremum via the cosine integral. The degree-$k$ basis derivative has supremum at most $k^2$ by $|\sin(kt)|\le k|\sin t|$. Summing and rescaling gives (20). Taking the quotient and bounding the tail of the ball with $|B|\le2$ yields

$$
 \|B_b-B_a\|_a/H_a\le C q^4|b-a|+O(e^{-cq}).
 \tag{21}
$$

### Small kurtosis

We give separate estimates so that $a$ can be arbitrarily small. Constants denoted by $C$ below are absolute and can be enlarged, always before choosing the small cutoff $a_0$. Let $k=\lceil q/2\rceil$. For $0<a\le1$,

$$
 C^{-q}a^k\le H_a\le C^q a^k,\qquad
 \|B_a\|_{L^4(\bar p_a)}+\|C_a^{\rm ang}\|_{L^4(\bar p_a)}
 \le C^q a^k ,
 \tag{22}
$$

where $C_a^{\rm ang}$ denotes the coefficient called $C$ in (16), distinct from the constant in (3).

To see the upper bounds, let $\nu$ be the law of $X$ with Gaussian sources. The density relative to $\nu$ is the conditional expectation given $X$ under this Gaussian model of $\prod_j(1+a \mathrm{He}_4(S_j)/24)$, where $\mathrm{He}_d$ here denotes a probabilists' Hermite polynomial. Use the corresponding rescaling for $Y$. The sum of the $L^4(\nu)$ norms of its coefficients in $a$ is bounded by $(1+\|\mathrm{He}_4(S_1)/24\|_4)^q$ by independence and conditional contraction. The coefficients of degree $i$ are polynomials in $X$ of degree at most $4i$ by Gaussian conditioning. Thus angular projection kills all terms of degree $i<k$ in both nonconstant harmonics. Write $P_a=d\bar p_a/d\nu$ and $Q_a=P_a B_a$. The same norm bound, up to a factor two, holds after projection. Also $P_a\ge(1-a/4)^q$ since $\mathrm{He}_4\ge-6$. This proves the fourth-moment bound in (22). For $H_a$, the pointwise expression for the squared difference in (16) lies between $U^2/2$ and $2 B_a^2$ after dividing by $\bar p_a$. Indeed $0\le C_a^{\rm ang}\le1$ by the positive highest harmonic (the top-degree term in §8) and nonnegativity at $\cos(2q\psi)=0$. Hence $\cos^2(2q\psi)\le1+W\le2$. This argument also gives $H_a^2/4\le\mathbb E_{\rm av}U^2\le2H_a^2$ for all $0<a\le4$ and every $q$.

For the lower bound in (22), the exact recurrence in §8 gives

$$
 |\mathbb E_0 \mathrm{He}_{4k}(X_1)-\mathbb E_\rho \mathrm{He}_{4k}(X_1)|
 \ge 8 (4k)!\left(\frac a{96q^2}\right)^k .
 \tag{23}
$$

Indeed along the first axis the difference of the two Gaussian-normalized characteristic polynomials is
$-4[(-z)^q \mathcal P_q(-z)+z^q \mathcal P_q(z)]$
in the notation of §8. Here $\mathcal P_q$ denotes the recurrence polynomial there. Its constant and linear coefficients are $1,2q$, so the absolute coefficient of $z^{2k}$ in the difference is $8$ for even $q$ and $16q$ for odd $q$. Now $z^2=-a|\omega|^4/(96q^2)$, giving (23) by Hermite generation. By Cauchy–Schwarz on the two square roots the left side is at most $H_a C^q\sqrt{(4k)!}$. For this estimate use the $L^2(\nu)$ density bound above and the Gaussian inequality $\mathbb E \mathrm{He}_d(Z)^4\le (d!)^2(3e)^{2d}$. The latter follows from extracting the coefficient with all four exponents $d$ in $\exp(\sum_{i<j} t_i t_j)$, multiplying by $(d!)^4$, and bounding the nonnegative series at all $t_i=\sqrt{d/3}$. Since $(4k)!\ge(4k/e)^{4k}$, this proves (22).

In particular, if $a_0$ is sufficiently small then $H_a\le e^{-c q}$ uniformly for $0<a\le a_0$. The same choice, decreased further if necessary, gives

$$
 \Pr_{\rm av}\{|B_a|+|C_a^{\rm ang}|>e^{-cq}\}
       \le e^{-cq}H_a^2
 \tag{24}
$$

by (22) and the fourth-moment inequality, since $2k\ge q$. This radial exceptional set replaces the tail in §6. Its probability under the two endpoint laws is the same. Every error bound there uses only exponentially small coefficients off the exceptional set, bounded coefficients everywhere and exceptional probability exponentially small relative to $H_a^2$. Thus the binary calibration in §6 holds uniformly also for $0<a\le a_0$.

For $b$ within $a/(2q)$ of $a\le a_0\le1/2$, comparison of the individual source factors gives

$$
 |P_b/P_a-1|+|P_a/P_b-1|\le Cq |b-a|/a .
$$

For positive $\mathrm{He}_4$ the log derivative is bounded by $1/b$, and for negative $\mathrm{He}_4$ it is bounded absolutely on $b\le1$. The same product bounds hold after conditioning and averaging. Since $Q_b$ starts at degree $k$, its coefficient norm estimates give $\|\partial_b Q_b\|_{L^2(\nu)}\le C^q a^{k-1}$ on this interval. Using the lower bound for $P_a$ and taking the quotient as before yields

$$
 \|B_b-B_a\|_a/H_a\le C^q |b-a|/a .
 \tag{25}
$$

### Passing to the estimator

For $nH_a^2\ge\delta$ and large $q$, $n$ grows at least exponentially in $q$, uniformly over $a$. The pilot uses at least $n^{3/4}$ observations and an exponentially small fraction of the sample. By Chebyshev and the eighth moment bound,
$\Pr(|\hat a-a|>n^{-1/3})\le C q^2 n^{-1/12}$.
On the complementary event (21) gives (19) on the compact range. For $a\le a_0$, (22) gives $n^{-1/3}/a\le C^q\delta^{-1/3} a^{2k/3-1}$. For sufficiently large $q$ the exponent of $a$ is at least $q/4$. Choosing $a_0$ small enough first ensures this ratio is below $1/(2q)$ and remains exponentially small even after multiplication by the $C^q$ in (25). This proves (19).

Conditional on the good pilot, put $\hat U=B_{\hat a}\cos(2q\psi)$. By angular symmetry its plus-law expectation differs from $\mathbb E_+ U$ by $\mathbb E_{\rm av} U(\hat U-U)=O(e^{-cq}H_a^2)$. Its variance also differs by $O(e^{-cq}H_a^2)$ by (19) and Cauchy–Schwarz, using $p_0/\bar p_a\le5$. The same centered third-moment bound as in §6 holds since $|\hat U-U|\le4$. The probability of a tie is within the normal approximation error by continuity of the normal law. Applying the approximation as in §6 proves (18), including the matching upper bound on uniform success by binary testing.

For $nH_a^2$ large, (19) and Chebyshev on the remaining independent observations bound failure by $O(e^{-cq})+O(1/(nH_a^2))$, uniformly for large $q$. To see the finite guarantee for the finitely many smaller $q$, fix such a $q$. The pilot uses at least $e^{-q} n$ observations. If $n\ge K/H_a^2$ and $a\le a_0$, its probability of relative error above any fixed $\epsilon>0$ is at most $C_q H_a^2/(K a^2\epsilon^2)\le C_q'/(K\epsilon^2)$ by (22). Take $\epsilon$ small in (25). For $a\ge a_0$, the same conclusion about weight accuracy follows by uniform continuity and the pilot's absolute error bound. Indeed for fixed $q$ the densities are Gaussian times polynomials, the average density is positive off a null set, and $|B|\le2$. Dominated convergence gives continuity of $(a,b)\mapsto\|B_b-B_a\|_a$ and of $H_a$, which is positive by (23). In both ranges this ensures $\|B_{\hat a}-B_a\|_a\le H_a/16$ with probability as close to one as desired by taking $K$ large. Since $H_a^2/4\le\mathbb E_{\rm av}U^2\le2H_a^2$, the conditional mean of $\hat U$ is at least a positive constant times $H_a^2$, with variance at most a constant times $H_a^2$. Chebyshev gives the stated guarantee. Taking the maximum of finitely many constants completes the proof.

## 8. Numerical consequences and checks

These evaluations solve (12) numerically. They illustrate (3) and carry no claim of certified decimal rounding.

| Excess kurtosis $a$ | $\Gamma_a$ | $C_a$ | Limiting ratio $n^*(q+1)/n^*(q)$ |
|---:|---:|---:|---:|
| 1 | 3.91127684 | 17.956721 | 49.9627 |
| 4 | 2.36884734 | 24.187530 | 10.6851 |

For example, at $a=4$ the asymptotic sample requirement is about $0.018809\,e^{2.36884734q}/\sqrt q$, with the exponent rounded for display. The effect of an additional source is exponential even though the variance stays fixed and the unknown rotation is a single number. For finite $q$, (4) is an asymptotic statement. In particular the required $n$ cannot be certified for a specific experiment by substituting into a rounded equivalent.

For a check that does not use complex tilting or Laplace's method, the replay constructs the exact radial polynomials for the original $X$. Write $y=|\omega|^2$, $z=i h y/(2q)$ in its characteristic function. On a circle one quadratic product has the form

$$
 \mathcal P_q(z)-2(-z)^q\cos(2q\psi),\quad
 \mathcal P_0=2,\quad \mathcal P_1=1+2z,\quad
 \mathcal P_k=(1+2z)\mathcal P_{k-1}-z^2\mathcal P_{k-2}.
$$

This is the power-sum recurrence for the two roots in §3. Multiplication by the conjugate product gives the angular coefficients, with only even powers $y^m$. Gaussian inversion uses the Hermite operator $\exp(-\Delta_{\mathrm{Lap}}/2)$ on the polynomial, since $2m$ is divisible by four. The planar Laplacian sends $y^m\cos(2k\psi)$ to $4(m^2-k^2)y^{m-1}\cos(2k\psi)$. All coefficients can be made integers by multiplying by $(96q^2)^q$ for integer $a$. The replay integrates the resulting densities directly in $|X|^2/2$ and angle, using the rationalized difference of square roots.

| $q$ | $H_q^2$ at $a=4$ | $H_q^2/(C_4\sqrt q\,e^{-q\Gamma_4})$ |
|---:|---:|---:|
| 10 | $4.14518522\,10^{-9}$ | 1.051298 |
| 21 | $2.79039829\,10^{-20}$ | 1.012253 |
| 56 | $4.44340297\,10^{-56}$ | 1.003600 |
| 100 | $3.21161997\,10^{-101}$ | 1.001995 |

The replay uses a radial mesh of $1/3$, 24 angular midpoints on the symmetry interval and $2q+72$ decimal digits in radial evaluations. Repeating with a mesh of $1/2$, 16 angular midpoints and $2q+48$ digits gives less than $10^{-9}$ relative change in all eight cases tested for $a=1,4$. The two shared cases $q=10,56$ agree with [Xiao et al., Table 2](https://arxiv.org/pdf/2611.11852v1#page=18). The replay also checks the rational bounds in §4 and the full complex product difference including null and collinear vectors. For §7 it expands the two direction products directly for $q=2,\ldots,32$ and recovers the leading coefficients in (23). In twenty plug-in tests with $q=2,3,8,13,18$ and $a=4,1,10^{-3},10^{-8}$, decreasing $a$ by one part in $10^5$ changes the weight by at most $0.000105$ of its $L^2(\bar p_a)$ norm in radial quadrature. At $q=18$, $a=10^{-3}$, halving $a$ changes the weight by more than 95% of its norm. Numerical comparisons are diagnostics. The analytic argument controls the limit, including all $a$ between the displayed examples.

## Scope and sources

The result applies to an exactly equally spaced, known mixing geometry and the common fourth-order Gram–Charlier family. Section 7 allows the excess kurtosis to be unknown. It does not treat unknown source distributions outside this family, unequal spacing, or general overcomplete independent component analysis. Even a change in spacing that makes covariance informative can alter the difficulty, as explained in §5 of [W. Xiao, Y. Fang, H. Chen, S. Jia, V. D. Calhoun and Y. Bi, *Identifiable but Hard to Estimate: Rotation in Equally Spaced Overcomplete ICA*, 9 November 2026](https://arxiv.org/abs/2611.11852v1). That paper supplies the precise conjecture, the harmonic estimator, the complex-frequency comparison and the finite benchmarks. For the quantitative normal approximation in §6, see [A. C. Berry, *The Accuracy of the Gaussian Approximation to the Sum of Independent Variates*, 1941](https://doi.org/10.1090/S0002-9947-1941-0003498-3).
