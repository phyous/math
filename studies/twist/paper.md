## Abstract

We open one bond of a ring of identical phase oscillators, wait, and restore it. The initial state has a fixed positive winding number $q$. For all sufficiently large ring sizes $n$ we prove there is exactly one outage duration separating each pair of consecutive final windings $k+1$ and $k$. The threshold occurs **three quarters of a coupling time before** the open chain reaches the corresponding odd multiple of $\pi$ in total phase difference. We derive the next correction to this advance, of order $n^{-2}$, and the full constant correction to the leading diffusion time. For a single initial turn this gives a loss time $n^2\tau+C+o(1)$ with $\tau\approx0.04918268488$ and $C\approx-0.67952930$. Direct integrations reconnect the original oscillator equations and test four thresholds at sizes through 512.

## A temporary cut

Use the nearest-neighbor Kuramoto equation in a frame rotating at the common natural frequency,
$$
 \dot\theta_i=\sum_{j\sim i}\sin(\theta_j-\theta_i).
$$
Time is measured in inverse coupling units. Initially $\theta_i=2\pi qi/n$ on the cycle with vertices $0,\ldots,n-1$. Fix the integer $q\ge1$ and take $n>4q$. Open the edge between $n-1$ and 0 at time zero. After duration $T$ restore it permanently. A uniform twist of winding $k$ has every forward principal phase difference equal to $2\pi k/n$. We study the limit of these differences, ignoring common rotation.

Twisted states and their stability on cycles are established topics [1,2]. In [3, §V, Fig. 4], Coletta et al. analyze reclosing a loaded loop from a stationary open-path state. Their saddle-point boundaries occur at odd multiples of $\pi$ in an end-to-end angle. Here there is no imposed power transfer. The severed path is still moving when reconnected. Even if its end-to-end angle has not yet reached the half turn, the subsequent motion can put it in the lower winding.

During the outage use the continuous lifts
$$
 u_j=\theta_j-\theta_{j-1},\quad 1\le j<n,\qquad
 S(t)=\sum_{j=1}^{n-1}u_j(t).
$$
For the path put $u_0=u_n=0$ in its equations. With $D$ the Dirichlet second difference, $\dot u=D\sin u$, componentwise sine, and $u(0)=(2\pi q/n)\mathbf1$. The path stays in $[0,2\pi q/n]$ by comparison. Its components decrease by order preservation and the constant initial upper barrier. Reflection symmetry gives $S'=-2\sin u_1<0$ until the limit zero. Indeed a limiting stationary profile has zero Dirichlet second difference of its sine and hence vanishes.

For $k=0,\ldots,q-1$ put $M_k=(2k+1)\pi$. Let $t_{n,k}$ be the unique time at which $S=M_k$. Define
$$
 F(t)=\frac8{\pi^2}\sum_{r\ge1,\ r\ \mathrm{odd}}
       \frac{e^{-\pi^2r^2t}}{r^2},\qquad
 F(\tau_k)=\frac{2k+1}{2q}.
$$
This specifies a positive $\tau_k$, since $F$ decreases continuously from 1 to 0.

**Theorem.** For all sufficiently large $n$ at fixed $q$, within the range $2\pi k\le S(T)\le2\pi(k+1)$ there is exactly one separating duration $T_{n,k}$. Shorter durations in this range converge after reconnection to twist $k+1$, longer ones to twist $k$. At equality the system approaches a stationary configuration with a single exceptional edge. Writing $\tau=\tau_k$,
$$
 \begin{aligned}
 t_{n,k}&= n^2\tau+C_q(\tau)+o(1),\\
 t_{n,k}-T_{n,k}
    &=\frac34+\frac9{32n^2}\frac{F''(\tau)}{F'(\tau)}+o(n^{-2}).
 \end{aligned}
$$
The coefficient $C_q$ is given below. The $n^{-2}$ precision concerns the difference from the true open-path crossing time. It is not an $n^{-2}$ expansion of the absolute duration.

## The open-path calculation

Write $a=2\pi q$ and $H(t,x)$ for the solution of the heat equation on $(0,1)$ with zero Dirichlet boundary and initial value one. Its sine expansion has coefficient $4/(\pi r)$ on odd modes and zero elsewhere, and $\int_0^1 H(t,x)\,dx=F(t)$. Define $a_r=\pi^2r^2$ and
$$
 \begin{aligned}
 U(t)&=\sum_{r\ \mathrm{odd}>0}e^{-a_rt}(-4+2a_rt)/3,\\
 V(t)&=\int_0^t\!\!\int_0^1
       [-\partial_1 H(t-s,x)] H(s,x)^3\,dx\,ds,\\
 C_q(t)&=-\frac{U(t)+a^2 V(t)/6}{F'(t)} .
 \end{aligned}
$$
Here $\partial_1$ denotes time differentiation. We give estimates also needed to resolve the much shorter dynamics after reconnection. All estimates in scaled time $t$ are uniform on compact subsets of $0<t<\infty$ unless stated otherwise.

For the linear path let $H_n(t)=e^{n^2tD}\mathbf1$. Diagonalizing in the orthonormal discrete sine basis gives
$$
 \frac1n\sum_j H_n(t)_j=
 \frac{2}{n^2}\sum_{\substack{1\le r<n\\r\ \mathrm{odd}}}
   \cot^2\!\left(\frac{\pi r}{2n}\right)
   e^{-4n^2t\sin^2(\pi r/(2n))}
 =F(t)+\frac{U(t)}{n^2}+O(n^{-4}).
$$
The expansion follows by Taylor expansion at zero. To justify summing, split at $r=n^{1/4}$. The remainder below the split is bounded by $n^{-4}$ times a fixed polynomial in $r$ times $e^{-c r^2}$, and the upper tail is exponentially small by $\sin(\pi r/(2n))\ge r/n$. The same argument allows time derivatives.

Put $v(s)=e^{sD}u(0)$ in physical, unscaled time. Duhamel's identity gives
$$
 u(s)-v(s)=\int_0^s D e^{(s-b)D}(\sin u(b)-u(b))\,db.
$$
The $\ell^2$ operator norm of $D e^{bD}$ is $O((1+b)^{-1})$ by the spectrum. The forcing in parentheses has $\ell^2$ norm $O(n^{-5/2})$. Thus $\|u-v\|_2=O(n^{-5/2}\log n)$ up to any fixed multiple of $n^2$. To sum over sites, move $D e^{(s-b)D}$ onto $\mathbf1$. The resulting derivative is nonpositive by the killed-walk interpretation. Its integrated absolute mass is at most $n$. Replace $\sin u-u$ by $-a^3H_n(b/n^2)^3/(6n^3)$ with uniform error $o(n^{-3})$. We obtain
$$
 S(n^2t)=a\left[F(t)+n^{-2}\{U(t)+a^2 V(t)/6\}\right]+o(n^{-2}).
$$
For the integral limit, away from the two time endpoints the discrete sine expansions and their derivatives converge uniformly at $x=j/n$ to the heat expressions. At the singular endpoint $t-s=0$ the total mass on an interval of width $\delta$ is bounded, after division by $n$, by
$n^{-1}\sum_j(1-H_n(\delta)_j)\to1-F(\delta)$. At $s=0$ the derivative factor stays bounded. These bounds justify taking the limit uniformly. Inverting the strictly decreasing $F$ gives the first part of the theorem.

We will also need local derivatives near the severed edge. The following estimates use primes on $u$ for physical time derivatives:
$$
 \begin{aligned}
 u_1(n^2t)&=-\frac{a}{2n^2}F'(t)+o(n^{-2}),\\
 u'_j(n^2t)&=-\frac{aj}{2n^4}F''(t)+o(n^{-4})
                       &&(1\le j\le C\log n),\\
 \|u'(n^2t)\|_\infty&=O(n^{-3}).
 \end{aligned}
$$
For the linear solution these follow from the same sine series. The coefficient of $\sin(\pi rj/n)$ in $H_n$ is $(2/n)\cot(\pi r/(2n))e^{-4n^2t\sin^2(\pi r/(2n))}$ for odd $r$. Its endpoint expansion after differentiation has error $O((j+j^3)n^{-6})$ in physical $v'_j$. The bound on $u-v$ suffices for the first line. To pass the derivative estimates to $u$, put $z=u'$ and differentiate the equation, giving $z'=Dz+D[(\cos u-1)z]$. Start its variation-of-constants formula halfway back from the observation time. The initial propagated difference from $v'$ is $O(n^{-9/2}\log n)$ in sup norm, using the $\ell^2$ bound on $u-v$ and the commuting derivative $D$ on $\sin u-v$. The integral is bounded by
$$
 C n^{-3/2}\log n
 \sup_{b\in[n^2t/2,n^2t]}\|z(b)\|_\infty ,
$$
since the forcing multiplies by $O(n^{-2})$ and the sup operator norm of $D e^{bD}$ is at most $C\sqrt n/(1+b)$. Starting with $O(n^{-1})$ and applying this estimate on three successively shorter positive time ranges gives first $O(n^{-5/2}\log n)$, then $O(n^{-3})$, then $\|z-v'\|_\infty=O(n^{-9/2}\log n)$. This proves the displayed estimates.

## The boundary between windings

At reconnection use the closing difference $v=2\pi(k+1)-S(T)$ and write $x_0=\pi-v=S(T)-M_k$. Let $x_j=u_j(T)$ initially for $1\le j<n$. Restart time at zero. The new equations are
$$
 x'=B\sin x,\qquad B=J\Delta_n,\qquad
 J=\operatorname{diag}(-1,1,\ldots,1),
$$
where $\Delta_n$ is the cyclic second difference. The sign change is because the actual closing difference is $\pi-x_0$ and has the same sine as $x_0$. The other differences remain in $[-\pi/2,\pi/2]$ by the maximum principle, regardless of the closing edge.

Choose a small constant $\epsilon>0$ independent of $n$ with $\cos\epsilon\ge0.99$. If $x_0$ reaches $+\epsilon$ while the other coordinates lie strictly inside this interval $(-\epsilon,\epsilon)$, the final winding is $k+1$. Indeed $v=\pi-\epsilon$ has the largest sine, so $v$ decreases and its sine increases until $v=\pi/2$. While it does so no other sine can overtake it by comparison on the remaining path. The differences of closing sine minus each bulk sine stay nonnegative. At a zero gap the bulk sine derivative is nonpositive while the closing sine derivative is nonnegative. The motion cannot stay in this regime forever. For the actual edge angles $v,x_1,\ldots,x_{n-1}$ the energy $\sum_i(1-\cos\delta_i)$ decreases at rate $-\sum_i(\sin\delta_{i+1}-\sin\delta_i)^2$. Any limit point in the compact regime would have all sines equal and the other angles at least $\epsilon$, contradicting total sum $2\pi(k+1)$ for large $n$. Once all angles are in the monotone interval, the energy gives convergence to the unique equal-angle solution at that sum.

At $x_0=-\epsilon$ use the representative $v-2\pi=-\pi+\epsilon$ and reverse the signs in the comparison. The final winding is $k$. The same conclusions hold for initial $|x_0|\ge\epsilon$ on the respective sides of $M_k$ in the stated range, since the other initial angles are $O(1/n)$, or the closing angle is already in the monotone interval.

Consider initial $|x_0|\le\epsilon$. Until the first exit, all bulk coordinates stay strictly inside the box by path comparison, so any exit at the closing edge is transverse. We show that just one duration stays in the box forever. For two durations in this window take the difference $y$ of the restored solutions, shorter duration minus longer. The open-path estimates give initially
$$
 y_0>0,\qquad |y_j|\le\tfrac34 y_0,\quad j\ne0.
$$
Indeed the duration window lies on a compact interval of positive scaled times, and the derivative of $S$ has magnitude bounded below by a constant times $n^{-2}$, whereas the individual derivatives are $O(n^{-3})$.

As long as both solutions stay in the box, $y'=B\operatorname{diag}(b_i)y$ with $0.99\le b_i\le1$ by the mean value theorem. The cone just displayed is invariant and expanding. Inside it,
$y'_0\ge2(0.99-3/4)y_0$.
At a bulk face $|y_j|=3y_0/4$ its outward speed is at most
$(1+3/4-2(0.99)(3/4))y_0$, strictly less than $3y'_0/4$. Hence two trajectories cannot both stay in the box forever. The positive and negative exit sets are open by transversality, and nonempty at the two endpoints of the duration interval. Connectedness gives the single remaining duration, $T_{n,k}$. All durations on each side have the indicated exits. On the trapped trajectory every limit point must have equal sines, hence equal $x_i$ inside the box. The conserved sum gives $x_i=M_k/(n-2)$, so this is the single exceptional-edge equilibrium stated in the theorem.

## Why the advance is three quarters

The following estimates locate the trapped trajectory to second order in the time advance. The matrix $B$ has an exponentially localized positive-growth mode, normalized to $h_0=1$,
$$
 h_j=\frac{r_n^j+r_n^{n-j}}{1+r_n^n},\qquad
 \lambda_n=r_n+r_n^{-1}-2=2(1-h_1).
$$
Indeed substitution checks every coordinate. The limiting scalar equation has a simple root $1/3$, and the functions and first derivatives converge exponentially on a small neighborhood of that root. Thus $r_n=1/3+O(e^{-c n})$ and $\lambda_n\to4/3$. The left eigenfunctional is
$$
 \ell(x)=x_0-\sum_{j=1}^{n-1}h_j x_j .
$$
This follows from $JB=\Delta_n$ symmetric. We have $\sum_{j\ne0}h_j=1$ by applying $\ell$ to the constant vector, and $\ell(h)\to3/4$ by summing geometric squares. Set $\Pi x=h\ell(x)/\ell(h)$ and $Q=I-\Pi$.

**Claim.** At the trapped duration the restored initial data satisfy $\ell(x(0))=O(n^{-6})$.

For details let $b_j=1+\min(j,n-j)$ and $\|x\|_b=\max_j |x_j|/b_j$. Both projections are uniformly bounded in this norm by exponential localization. On $\ker\ell$, the closing coordinate is the weighted average of the other coordinates with weights $h_j$. Substituting this in the bulk rows of $B$ gives a Markov generator $G$ on the $n-1$ sites. It satisfies $Gb\le C\mathbf1$: only rows next to the missing site involve the weighted average, which is uniformly bounded, and all other second differences of $b$ are nonpositive. Therefore $e^{sG} b\le b+Cs\mathbf1$, so
$\|e^{sB}Q\|_b\le C'(1+s)$, including reconstruction of the closing coordinate.

Write $R(x)=B(\sin x-x)$. On the trapped trajectory $\|R(x)\|_b\le C\epsilon^2\|x\|_b$ by the bounded neighboring weight ratios. Propagate the $Q$ component forward from zero and the bounded positive-growth component backward from infinity:
$$
 x(t)= e^{tB}Qx(0)+\int_0^t e^{(t-s)B}Q R(x(s))\,ds
       -\int_t^\infty e^{\lambda_n(t-s)}\Pi R(x(s))\,ds .
$$
For $Z=\sup_{t\ge0}e^{-t/4}\|x(t)\|_b$, which is finite by trapping, this gives $Z\le C\|x(0)\|_b+C\epsilon^2 Z$. The constants are independent of small $\epsilon$ and large $n$ since $\lambda_n>1$. The initial bulk has weighted norm $O(n^{-2})$: $\sin u_j$ is spatially concave since $D\sin u=u'\le0$, and the boundary slope is $O(n^{-2})$. At zero the backward integral gives $|\ell(x(0))|\le C\epsilon^2 Z$, so $|x_0(0)|\le C n^{-2}+C\epsilon^2 Z$. Choosing $\epsilon$ sufficiently small absorbs both terms in $Z$, giving $Z=O(n^{-2})$. Finally use the full cubic bound $|\ell R(x(t))|\le C Z^3 e^{3t/4}$, since $\ell B=\lambda_n\ell$ and $\sum h_j b_j^3$ is bounded. Integrating the positive-growth component backward once more proves the claim.

Let $c_n=t_{n,k}-T_{n,k}$. The estimate $|x_0(0)|=O(n^{-2})$ and the open-path slope imply $c_n=O(1)$. Write $D_1=u_1(t_{n,k})$ and $E_1=u'_1(t_{n,k})$. Over bounded shifts from this time the derivative estimates give
$$
 u_j'(t_{n,k}+s)=jE_1+o(n^{-4})
$$
for fixed $j$. In fact the error for $j\le C\log n$ is $O(n^{-9/2}\log n+n^{-6}(j+j^3))$ by the same sine estimates. Twice summing the identity $D\sin u=u'$ in space gives
$$
 \sin u_j=j\sin u_1+\sum_{i=1}^{j-1}(j-i)u'_i .
$$
Expanding at the opening threshold, using $S'=-2\sin u_1$, therefore yields
$$
 \begin{aligned}
 x_0(0)&=2c_nD_1-c_n^2E_1+o(n^{-4}),\\
 x_j(0)&=jD_1+\left(\frac{j^3-j}{6}-c_nj\right)E_1+o(n^{-4}).
 \end{aligned}
$$
The bulk expansion can be summed against $h_j$ from each end by reflection. The error remains $o(n^{-4})$ after a logarithmic cutoff with sufficiently large constant, by the uniform estimates and exponential tail. Using
$\sum_{j\ge1}j/3^j=3/4$ and $\sum_{j\ge1}(j^3-j)/3^j=27/8$, the claim gives
$$
 (2c_n-3/2)D_1+
 \left(-c_n^2+\tfrac32 c_n-\tfrac98\right)E_1=o(n^{-4}).
$$
Since $E_1/D_1=n^{-2}F''(\tau)/F'(\tau)+o(n^{-2})$, the leading advance is $3/4$. The coefficient of $E_1$ there is $-9/16$, giving $9/32$ times the derivative ratio in the theorem.

## Computational checks

The script evaluates the heat integrals by Gauss–Legendre quadrature at two resolutions, with a sine series away from time zero and reflected Gaussian terms near zero. It integrates the nonlinear open chain to find $t_{n,k}$. For a trial reconnection time, it reconstructs node phases and evolves the original closed-ring equations until every wrapped difference enters the monotone arc. The final winding is then determined by summing those differences. This checks the advance without using the unstable-mode calculation to declare the outcome.

| Initial $q$ | Lost turn | $\tau_k$ | Predicted $C_q-3/4$ | Advance at 64 | Advance at 512 |
|--:|:--|--:|--:|--:|--:|
| 1 | 1 to 0 | 0.049182685 | −0.6795293 | 0.7492218 | 0.7499877 |
| 2 | 2 to 1 | 0.012271846 | −0.6806016 | 0.7473461 | 0.7499563 |
| 2 | 1 to 0 | 0.119182612 | +0.5214336 | 0.7493304 | 0.7499894 |
| 3 | 3 to 2 | 0.005454154 | −0.6806016 | 0.7444030 | 0.7499019 |

For $q=3,k=2$, the predicted coefficient of the $n^{-2}$ correction to the advance is $-25.7831$. The scaled deviations $n^2(c_n-3/4)$ were $-22.9254,-25.0269,-25.5912,-25.7258$ at $n=64,128,256,512$. This is a check on the sign and scale of the second term. The bisection window after 24 steps has width below $8\times10^{-8}$, apart from numerical integration error, which is amplified by this scaling. For $q=1,n=128$ a separate implicit path solver agrees to $5\times10^{-9}$ on the open-path crossing time. The numerical values illustrate an asymptotic theorem. They are not certified enclosures.

A practical failure of the half-turn rule occurs if one reconnects $0.1$ time units before $t_{n,k}$. The open path still has more than a half turn above winding $k$, but the restored system loses the extra turn for large $n$. The correction is small relative to the total outage time, yet changes the final state. Coupling heterogeneity, inertia, noise, finite switching times or growing $q$ can change the relevant scales. The result here gives a controlled oscillator benchmark, with no inference about safe operating times in power grids.

## References

1. R. Delabays, T. Coletta and P. Jacquod, [Multistability of Phase-Locking and Topological Winding Numbers in Locally Coupled Kuramoto Models on Single-Loop Networks](https://arxiv.org/abs/1512.04266), 2016.
2. K. Dénes, B. Sándor and Z. Néda, [Pattern selection in a ring of Kuramoto oscillators](https://arxiv.org/abs/1801.03028), especially the role of saddle states in predicting the final winding.
3. T. Coletta, R. Delabays, I. Adagideli and P. Jacquod, [Topologically Protected Loop Flows in High Voltage AC Power Grids](https://arxiv.org/abs/1605.07925), §V, Fig. 4 and the line-reclosing mechanism.
4. K. Yagasaki, [Feedback control of twisted states in the Kuramoto model on nearest neighbor and complete simple graphs](https://arxiv.org/abs/2601.02089). This studies feedback on twisted states. Our protocol is a single temporary change of connectivity.
