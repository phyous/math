## Abstract

A physical affine-length experiment proposed for a recent vacuum collapse model gives the same leading power of the remaining emission time everywhere on the sky. Integrating measurements over many emissions singles out the endpoint of an exceptional horizon generator. We prove that **one emission suffices** for asymptotic localization. The direction can be read even with an unknown common scale, bounded direction-dependent calibration errors and arbitrary choices among tied first rays.

The distinguishing factor at ordinary angles grows only as the square root of a triple logarithm. We derive the full transition in a shrinking neighborhood of the exceptional direction. A quadratic return produces two powers of this factor in the frequency and removes one in the arrival gap. We also quantify the angular precision and the number of directions needed. If the two contraction rates differ, the shape reveals a tangent line with optimal angular error comparable to the ratio of the short and long radii. With bounded calibration error of sufficiently large fixed size, selecting a second round of observations from the first can save a factor growing exponentially in the square root of the triple logarithm.

The analysis takes the spacetime and specified optical estimates of OpenAI's *Vacuum gravitational collapse I* as hypotheses. It does not independently establish that collapse construction or decide smooth passage through the exceptional generator.

## 1. The measurement and the law

In [OpenAI, *Vacuum gravitational collapse I*, §9, pp. 57–59](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf), light sent ever closer to a singularity still reaches every direction $\theta$ at future null infinity. The light arrives before a last cut. On the Cauchy horizon the paper proves smooth passage away from one generator. Let $\theta_*$ denote that generator's endpoint on the cut. The location matters because a question of regularity remains there. Finding it gives no evidence by itself of a singularity on that generator.

Use either emitter of that paper, the timelike one with proper time or the null one with the given affine parameter. Let $s$ be its remaining parameter at emission in fixed units. For a ray realizing first arrival at angle $\theta$, let $g$ denote the gap in Bondi time from arrival to the cut and $f$ the ratio of received to emitted frequency. The physical experiment in Corollary 9.3 gives
$$
 P(s,\theta)=f(s,\theta)g(s,\theta).
 \tag{1}
$$
Specifically, give the first ray unit frequency at emission, parallel transport a future null vector paired to $-1$ with its tangent, and start a second ray with this velocity at successive points of the first. The limit of the remaining affine lengths of the second rays in the predictable spacetime, as the starting points tend to infinity, is $P$. The value does not require a Bondi clock. Throughout, a snapshot means these **limiting** values associated to a single emission, for the directions specified. It involves many rays and a limiting operation.

Corollary 9.3 proves $\log P/\log s\to1$ uniformly and identifies $\theta_*$ by integrating $1/P$ over emission history. The more precise estimate (20.1) of that paper allows an error in $\log(P/s)$ of order $\log(2+\log\log|\log s|)$. This still covers the entire signal we use.

Write $a=a(s)$ for the cylinder time of emission in the collapsing region. Use $L(\theta)$ from §9.1 and Appendix Ao1.1 there. It is the time, measured backwards in fixed blocks from a chosen section of the expanding region, for which the horizon generator labeled by $\theta$ stays near an angular sink. It is infinite exactly at $\theta_*$. The section is fixed sufficiently deep for all estimates below. Its bounded displacement, or a bounded error in $L$, only changes comparison constants. Put
$$
 \begin{aligned}
 h&=\min(a,L(\theta)),\qquad H(a)=\sqrt{\log\log a},\\
 B(a,\theta)&=1+\min\{a-h,H(a)\},\\
 G(a,\theta)&=G_{\rm sink}(h)+G_{\rm src}(a)-G_{\rm src}(h).
 \end{aligned}
 \tag{2}
$$
The functions $G_{\rm sink},G_{\rm src}$ are accumulated forward log frequency gains on the sink and source orbits over terminal intervals of the indicated lengths, interpolated as in Ao1.1. Only late $a$ are used. All comparisons $X\asymp Y$ have positive lower and upper constants independent of $a$, direction and choice of first ray.

**Theorem 1 (affine-length profile).** Under the optical inputs in §2,
$$
 \frac{f(s,\theta)}s\asymp e^{G(a,\theta)}B(a,\theta)^2,
 \qquad
 g(s,\theta)\asymp \frac{e^{-G(a,\theta)}}{B(a,\theta)},
 \qquad
 \frac{P(s,\theta)}s\asymp B(a,\theta).
 \tag{3}
$$
The bounds hold for **every** first ray. In particular $P\asymp s$ at $\theta_*$, while at every other fixed direction
$$
 P\asymp s\sqrt{\log\log|\log s|}.
$$
Here $a\sim |\log s|/(2-\kappa)$, with $\kappa$ the first horizon frequency exponent of the source. One cannot replace $a$ by just this leading equivalent in the narrow transition in (2).

The terminal gain cancels from $P$. The remaining factor measures, up to saturation and comparison constants, the duration the first ray spends near a nearly neutral source **before** the sink. In particular an unknown common multiplicative factor has no effect on selection by smallest measured length. For an observer with bounded relative errors, any value within a factor two of the infimum must satisfy $L\ge a-O(1)$. We give rates, adversarial lower bounds and finite sampling results in §§6–8.

## 2. Inputs from the collapse geometry

We specify the imported estimates so that the role of the long transit can be isolated. References starting with two letters here are to appendices of [Paper I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf). We use natural logarithms. Constants may depend on the fixed construction.

1. **Clock and calendar** (Ih3.2, Ib1, Ao1.1). The emitter has $-ds/da\asymp s$. Put $l$ equal to the integer calendar year of emission. Then $l\asymp\log\log a$. Expansion time increases while calendar depth decreases. The local years $j_n$ in successive full periods of the transit are nonincreasing, change by at most one per step on the deep tail and are at most $l+O(1)$. They are $l+O(1)$ throughout the first $O(l)$ periods. The comparison errors called power-small there are bounded by $Ce^{-c j_n}$ for some $c>0$.
2. **Transit** (An1, Ao1.2–Ao1.3). Entry into the expanding annulus occurs at expansion time $-a+O(1)$. Except for bounded end and transition times, a first ray has an initial source segment of duration $a-h+O(1)$ and a terminal sink segment of duration $h+O(1)$. Either segment can be empty. We may discard any additional fixed bounded times at the ends. On a long source segment the ray stays in a small fixed source chart, and the comparison of its position and direction to the horizon uses the predictable side. The sink contribution to $\log(f/s)$ is $G_{\rm sink}(h)+O(1)$. Endpoint pairings and all bounded flights together cost $O(1)$. Sink slopes are uniformly positive and bounded on the chosen tail. The interpolated source gain has positive bounded slopes comparable at large depth $b$ to $1/\sqrt{\log\log b}$ by Ao1.4.
3. **Source coordinates** (Ib1, Ai2.1–Ai2.2, Ao1.4, [Paper IV, Lemma 4.4](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-IV-Stabilization-by-focused-gravitational-waves-December-30-2026/paper.pdf)). In period charts $(x,p,q)$ the ray maps, with the indicated small errors in fixed low derivatives, are
$$
 (x,p,q)\ \longmapsto\
 (F_n(x)+O(|p||q|),\,A_n p,\,D_n q)+O(e^{-c j_n}),
 \qquad F_n(x)=x+d_n-x^2+O(x^3).
 \tag{4}
$$
Here $A_n,D_n$ may depend on the state, and $A_n,D_n^{-1}$ contract in adapted norms. The frozen maps preserve the axis $p=q=0$. We have $d_n\asymp1/j_n$ and uniform derivative bounds for the Taylor expansions. Consecutive comparison charts and maps change by less than any fixed inverse power of $j_n$, in fact exponentially little in $j_n$. The actual upper orbit of the source has transverse coordinates $O(e^{-c j_n})$ and center coordinate exponentially close in $j_n$ to the positive fixed point of $F_n$, which is $\sqrt{d_n}+O(d_n)$. At the limiting orbit the increasing center direction points strictly to the predictable side.
4. **Side and causal access** (An1.1, Ao1.2, Aj1.1–Aj1.2). After passing to limiting phase on any fixed window, the rescaled metrics and horizon graphs converge with spare low derivatives to the periodic comparison at the tangency. From an emission within bounded time *after* the initial emission there is timelike access to a whole horizon cut at time $-a+O(1)$, with a fixed neighborhood in rescaled coordinates. This follows by using the selected phase as in the shortcut argument of Ao1.2. Thus on any sufficiently delayed fixed seam, still at bounded time from entry, one has a uniform timelike margin at the graph in a limit window. One may follow the generators to this seam and use timelike push-up and compactness. The pre side is a past set in the annulus. A first ray cannot pass through a point strictly timelike accessible from its emission.
5. **Arrival slopes** (Ao1.5, §9). At fixed angle the first arrival time is continuous in $a$, tends to the cut and is locally Lipschitz. Its derivative almost everywhere equals $(-ds/da)/f$ for any first ray. Equivalently the one-sided slope inequalities there suffice. Equation (1) is the affine experiment identity of Corollary 9.3.

We also use the two estimates (20.2) of Ao1.4 for the source segment. We recall them in §4. The argument below improves the multiplicative precision by resolving its first $O(\sqrt l)$ periods. Merely bounding the sum of longitudinal errors as in Ao1.4 would leave the logarithm of the new factor uncontrolled.


## 3. Resolving the first part of the source passage

We first exclude rays entering arbitrarily close to the stable sheet of the limiting neutral orbit. The word **first** in first arrival is essential here.

### A uniform starting displacement

Choose the start seam near the source after the bounded entrance time and after the cut in input 4. A fixed additional wait can be included so the hypotheses hold simultaneously whenever the source transit is sufficiently long. Consider sequences with both the emission time and the number of source periods tending to infinity. In a limiting window the upper orbit is the neutral periodic orbit. On every fixed number of periods the ray stays in the closure of the pre side.

Use a height $z$ above the limiting horizon, positive on pre, and angular coordinates $\xi$. Write $\dot\xi=V(t,\xi)$ for the generators. In a small source tube the maximum causal $\dot z$ in the time parametrization, with no angular velocity restriction, is
$$
 M(t,\xi,z)=O(z^2),\qquad
 \dot\xi_{\rm max}=V(t,\xi)+O(z).
 \tag{5}
$$
This is the normalization in Aj1.2. Briefly, before normalization the coefficient of $z$ in the first formula is the infinitesimal log contact multiplier. It has mean zero on the orbit. Rescale the height first by a periodic factor removing the coefficient on the orbit, then solve for a log factor off the orbit by integrating the remaining coefficient with opposite sign from the infinite past along generators. Backward angular contraction gives bounded derivatives there. This kills the coefficient on the tube. The second formula follows from the smooth, strictly convex ellipsoids of causal velocity on spacelike slices.

At **prescribed** angular velocity $V(t,\xi)$ the maximum $\dot z$ is still $O(z^2)$, by the quadratic loss from the smooth maximum in (5). Therefore one may follow any generator in angle at positive height with
$$
 \dot z=-C z^2
$$
by a timelike curve, taking $C$ large and starting sufficiently close to the graph. The lower endpoint of the feasible height-velocity interval stays strictly negative. The backward angular itinerary from a smaller source tube lies in the larger tube, using the backward contraction over sufficiently long blocks and bounded intermediate derivatives.

Let $k$ be a positive integer. At the $k$th seam after the start, every point in the smaller tube with
$$
 0\le z\le c_0/(1+k)
 \tag{6}
$$
is timelike accessible in the limiting geometry from the emission, with $c_0>0$ independent of $k$. Indeed start anywhere in a fixed accessible strip on the first seam and use $z(t)=z(0)/(1+Ctz(0))$ for this angular itinerary. At zero use push-up along the generator. All these comparisons apply for each **fixed** $k$. The strict paths on a bounded window persist for nearby windows. Hence a sequence of first rays cannot limit to a point of (6), by timelike shortcut. The paths to the actual pre endpoints are retained because these endpoints are on the predictable side.

In the limiting chart, $|q_k|=0$ since the transverse unstable component stays bounded on the entire future source segment and expands. Also $|p_k|\le C_1\rho^k$ for some $0<\rho<1$. By positive center transversality and bounded chart derivatives the limiting height at the $k$th seam is at most
$$
 C_2\big(\max(x_k,0)+\rho^k\big).
$$
The small chart here may be chosen inside the smaller tube by the source comparisons. Choose $k$ fixed large enough that the exponential term is less than half of (6). It follows by compactness that after these extra $k$ periods, for every sufficiently long source transit at sufficiently late emission, the center value exceeds the actual upper orbit by a fixed positive amount. Indeed if this failed along unbounded transits a subsequential limit on every fixed window would contradict the bound just proved. Rename this later seam as seam zero. A bounded change in the transit count changes the comparison in (3) only by fixed factors.

### A quadratic return and its derivative

Write $N$ for the remaining number of full source periods, and $m=\min(N,\lfloor\sqrt l\rfloor)$ with $l$ the integer year in §2. Bounded $N$ costs bounded factors by compactness, so take both $m,l$ large. On these first $m$ steps use the frozen return $F$ at the first seam throughout. The map and chart errors remain $O(e^{-c l})$ by the calendar and slow change in input 3, decreasing $c$ if necessary.

Let $x_+$ be the upper fixed point of $F$, $r=F'(x_+)$, and $1-r\asymp l^{-1/2}$. The transverse recurrences of (4) give, for $0\le n\le m$,
$$
 |p_n|\le C(\rho^n+e^{-c l}),\qquad
 |q_n|\le C(\rho^{m-n}+e^{-c l}).
$$
In particular the **product** in (4) is exponentially small in $m$, even when the last step approaches the exit from the chart. Compare the actual center itinerary with the scalar iteration
$$
 Y_0=x_0-x_+,\qquad
 Y_{n+1}=F(x_++Y_n)-x_+=rY_n-bY_n^2+O(Y_n^3),
 \qquad b=1+O(l^{-1/2}) .
 \tag{7}
$$
The initial value lies in a fixed small positive interval away from zero by the preceding argument. Choose charts small enough that the center Lipschitz constant is $1+\eta$ or less, with $(1+\eta)\rho<1$ for a fixed transverse factor with slack. Then the amplified errors $C m(1+\eta)^m(\rho^m+e^{-c l})$ are still exponentially small in $m$. We have
$$
 x_n=x_++Y_n+O(e^{-c' m}),\qquad 0\le n\le m.
$$

The scalar iteration stays positive and decreases. Since $Y_n-Y_{n+1}\ge c Y_n^2$, its sum of squares is bounded. Moreover
$$
 \frac{r^{n+1}}{Y_{n+1}}-\frac{r^n}{Y_n}\asymp r^n,\qquad
 \frac{F'(x_++Y_n)}{r}
 =\left(\frac{Y_{n+1}}{rY_n}\right)^2(1+O(Y_n^2)).
$$
The first relation follows by dividing (7) by $Y_nY_{n+1}$ with $Y_{n+1}\asymp Y_n$. In the second, the terms linear in $Y_n$ agree. Since $m\le\sqrt l$, every $r^n$ used here is comparable to one. Summing the first relation and multiplying the second yields
$$
 \frac{r^m}{Y_m}\asymp 1+m,
 \qquad
 \prod_{n<m}\frac{F'(x_++Y_n)}{r}
 \asymp (1+m)^{-2}.
 \tag{8}
$$

For clarity, a contact multiplier is the factor multiplying the contact form on the ray space under propagation. It is the reciprocal of the frequency gain in the chosen unit normalization. Restricted to the frozen axis, evaluating the contact identity on the center tangent gives the derivative of $F$ times the ratio of the contact pairings of this tangent at output and input. These pairings are bounded above and away from zero. Their ratios telescope. The actual log multipliers differ from the frozen scalar ones in total by $O(1)$, since their derivatives are uniformly bounded and
$$
 \sum_{n<m}\big(|p_n|+|q_n|+e^{-c l}+e^{-c'm}\big)=O(1).
$$
The same comparison on the upper orbit gives its product comparable to $r^m$. Thus (8), inverted, is precisely the extra frequency gain over the first $m$ periods, up to bounded factors. Keeping only the decay of the displacement rather than its derivative would miss a power.

## 4. The remainder of the transit

It remains to show that if $N>m$, the later source periods cost only a bounded additional log error. The available comparison with $F$ need not last across the remaining years.

Let $y_n$ be the absolute center difference from the actual upper trajectory and $v_n$ the norm of the transverse difference. The estimates (20.2) in Ao1.4 imply
$$
 \begin{aligned}
 y_{n+1}&\le (1-c/\sqrt{j_n})y_n+C v_n,\\
 v_n&\le C\left(\rho^n+\rho^{N-n}
       +\sum_{i<N}\rho^{|i-n|} e^{-\delta j_i}y_i\right)
 \end{aligned}
 \tag{9}
$$
with $\delta>0$, $0<\rho<1$ and $j_n$ the local year. The first bound uses the predictable side to choose the positive branch and drops a favorable quadratic term. The second follows by forward stable and backward unstable summation. We may choose the terminal section sufficiently deep so that all $j_n$ are sufficiently large. Other bounded parts of the flight have already been removed.

In this case $m=\lfloor\sqrt l\rfloor$. We have $y_m\lesssim 1/\sqrt l$ by (8) and closeness of the upper trajectory to $x_+$. Iterating the first inequality and summing from $m$ through $N$ gives
$$
 \sum_{n=m}^N y_n\le C\sqrt l\,y_m+
 C\sum_{n=m}^{N-1} \min(\sqrt{j_n},N-n)\,v_n.
 \tag{10}
$$
Indeed after an input at step $n$ the local year can only decrease, so the geometric sum costs at most $C\sqrt{j_n}$ and there are only $N-n$ terms.

Substitute the second inequality of (9). The two end terms cost at most $C\sqrt l\,\rho^m+C\sum_{k\ge1}k\rho^k=O(1)$. In the convolution the total coefficient of $y_i$ is bounded by
$$
 C e^{-\delta j_i}\sum_n\rho^{|i-n|}\sqrt{j_i+|i-n|}
 \le C' e^{-\delta j_i}\sqrt{j_i}.
$$
For $i<m$ the inputs are bounded and the local years of the first $m$ steps are $l+O(1)$, so their total contribution is bounded. For $i\ge m$ the coefficient is below $1/2$ on a sufficiently deep tail, allowing absorption in (10). Thus $\sum_{n=m}^N y_n=O(1)$ even for arbitrarily long transits. By the same convolution estimate without weights $\sum_{n=m}^N v_n=O(1)$. The Lipschitz log gains therefore cost only $O(1)$ above the upper-orbit sum on the remaining steps.

Since a period has fixed length, $N$ differs from $(a-h)$ divided by that length by $O(1)$. Also $\sqrt l\asymp H(a)$. Combining (8), (10) and the sink and endpoint comparisons proves the first assertion of (3).


## 5. Integrating the first-arrival slopes

Hold $\theta$ fixed throughout the integral. Inputs 1 and 5 and the frequency estimate give
$$
 g(s,\theta)\asymp
 \int_a^\infty e^{-G(b,\theta)} B(b,\theta)^{-2}\,db .
 \tag{11}
$$
The envelopes use only the receiver label and calendar time. We need no regular choice of a branch through caustics or ties.

Suppose first $a\ge L(\theta)$. On $a\le b\le2a$ put $x=b-a$, $H=H(a)$ and $B=B(a,\theta)$. Then $G(b,\theta)-G(a,\theta)\asymp x/H$ and $B(b,\theta)\asymp\min(B+x,1+H)$ by the source slopes and (2). The first $B$ units in (11) give a lower bound $c e^{-G(a,\theta)}/B$. For the upper bound after factoring out $e^{-G(a,\theta)}$ use
$$
 \int_0^\infty e^{-c x/H}\big((B+x)^{-2}+H^{-2}\big)\,dx
 \lesssim B^{-1}+H^{-1}\lesssim B^{-1}.
$$
The part $b>2a$ in (11) after this factor is negligible since the accumulated gain there is at least $c b/\sqrt{\log\log b}$. If $a<L(\theta)$, use the strictly positive bounded sink slopes up to $L(\theta)$ and the just proved bound starting there when $L$ is finite. This gives the upper bound with $B=1$. The first unit always supplies the matching lower bound, even at the switch. This proves the gap estimate and (1) now proves Theorem 1.

### One snapshot and its errors

Write the observed array as
$$
 Y(\theta)=c\,P(s,\theta)e(\theta),\qquad
 c>0,\qquad 1\le e(\theta)\le R .
 \tag{12}
$$
The unknown common calibration $c$ can change arbitrarily between snapshots. The receiver errors may also vary arbitrarily. A bound between $1/D$ and $D$ on each factor corresponds to $R=D^2$ after changing $c$.

Since $B=1$ at $\theta_*$, any angle with $Y\le2\inf Y$ has $B\le C R$. Thus if $R=o(H(a))$ the selected label satisfies $L\ge a-O(R)$. It tends to $\theta_*$ even without knowing $a$, $s$, $R$ or the last cut. For fixed $R$ the ratio $Y/\inf Y$ stays bounded at $\theta_*$ and diverges at every other fixed angle. When $R\ge C_0 H(a)$ for a sufficiently large constant, every true array can instead be made constant by choosing the error factors, by the all-sky range in (3). This shows why the triple logarithm matters even though both $f$ and $g$ vary much more.

## 6. Angular scales

We describe the additional local geometry used to convert depth into an angular precision. Let $D$ be the fixed duration between sink sections and let $\lambda\le\mu$ be the positive absolute angular contraction exponents per unit expansion time at the limiting sink. Put $\beta=\lambda+\mu$, the area contraction exponent of Ao2.2. Work under the mild pinching
$$
 0<\lambda\le\mu<2\lambda .
 \tag{13}
$$
We use the close-to-scalar sink of Paper I, Ad1.2, with its comparison errors taken sufficiently small relative to $b_0$. See also Ad4.2, which places the two slow rates between $-1.1b_0$ and $-0.9b_0$, with the other three below $-0.8$ in those units. Condition (13) should be kept explicit for more general models. Here is why it fits the indicated setting. In the clock of Ad1.2, the two slow directions contract like $e^{-b_0}$ per unit and the fast three like $e^{-(1-b_0)}$ or faster. With the errors small, a narrow cone about the slow plane maps inside itself, with slow projection factors between $e^{-1.2 b_0}$ and $e^{-0.8 b_0}$. The complementary fast cone is invariant backwards with expansion at least $e^{1/2}$ for small $b_0$. In particular vectors outside a fixed slow cone have fast components increasing backwards at this rate while they remain outside, by the block estimates of Ad1.2. Equivalently use the maximum of the two projected norms and cones of slope one. The two-dimensional tangent plane of the horizon has both its exponents small by Ac1.1 and cannot contain any such fast vector. Applying the slow bounds over many periods and converting the time units by a common positive factor gives (13).

For the sky chart we use two bounded derivatives at the marked direction. The necessary horizon regularity is finite. Between a fixed sink section and the far optical strip it follows from the finite continuation. For the last part use [Paper II, Theorem 14.1 and Lemma 14.5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-II-Gravitational-radiation-and-the-endpoints-of-null-infinity-December-30-2026/paper.pdf). Near a transverse crossing one can use the optical defining function $y$ as parameter. State derivatives of the ray equations through two orders cost $O(y^{-1/2})$, integrable. The first and second variational equations then have bounded solutions to the boundary. Projection to angular labels uses tangential regularity there, including the boundary round metric and flow. Ao1 supplies the nonsingular first derivative. This uses no assumption of smoothness at $\theta_*$ beyond the source's high finite orders.

### Disks and their linear approximations

Let $\mathcal D_k$ be the set of labels staying near the sink backwards through the seam of depth $kD$. The convention in the count for $L$ can cost one block. We may use small coordinate disks centered on the actual sink orbit at each seam. The disks below are their images at depth zero on the sky. Uniform contraction implies nesting. Changing between sufficiently small fixed radii or between uniformly comparable coordinates changes depth by only a bounded number of blocks, since a uniformly bounded number of forward iterates sends the larger disks into the smaller ones. Enlarging $D$ by a fixed integer multiple if necessary gives the same property with a bounded time error. Such changes are immaterial in (3).

Use smooth local sky coordinates centered at $\theta_*$, with invertible linear changes allowed. Write $T_k$ for the two by two derivative carrying the center at depth $kD$ to that chart, and put
$$
 r_k=\|T_k\|,\qquad t_k=\sigma_{\min}(T_k),\qquad
 \Omega_k=|\det T_k|=r_k t_k .
$$
Distinguish these angular radii from the scalar multiplier in §3. There are positive constants $c,C$ such that, with $\mathbb B$ the unit planar ball,
$$
 c T_k\mathbb B\ \subset\ \mathcal D_k\ \subset\ C T_k\mathbb B ,
 \qquad
 \operatorname{area}(\mathcal D_k)\asymp\Omega_k,\quad
 \operatorname{diam}(\mathcal D_k)\asymp r_k .
 \tag{14}
$$
The angular rates are
$$
 \log r_k=-\lambda kD+o(k),\quad
 \log t_k=-\mu kD+o(k),\quad
 \log\Omega_k=-\beta kD+o(k).
 \tag{15}
$$

To prove these facts write the map in coordinates as a product of centered maps $\Phi_1\circ\cdots\circ\Phi_k$, starting with $\Phi_k$ at the earliest seam. We may take the final chart derivative to be the identity, appending a smooth fixed map with this derivative. By convergence through low orders from Ac2.3 and Ai2.2 the one-block derivatives $A_i$ at zero approach a fixed matrix. On taking a sufficiently long block, (13) and the powers of this limiting periodic return allow
$$
 0<p\le \sigma_{\min}(A_i),\qquad
 \|D\Phi_i\|\le q<1,\qquad q^2<p .
 \tag{16}
$$
Indeed powers of a two-dimensional matrix and of its inverse have the spectral exponential bounds with arbitrarily small slack, also in the case of a repeated eigenvalue. Move the final section deep enough and take small disks. The maps have uniformly bounded second derivatives. Thus
$$
 T_{k+j}\mathbb B\subset q^j T_k\mathbb B,\qquad
 p^j T_k\mathbb B\subset T_{k+j}\mathbb B .
 \tag{17}
$$

For a trajectory starting at $x$ in the disk of radius $\epsilon$, after $i$ steps its norm is at most $q^i|x|$ and its derivative norm at most $q^i$. Apply the inverse of the **partial linear product** after each step to express the point back at the initial seam. The change of this expression at step $i+1$ has derivative bounded by $C p^{-(i+1)}q^{2i}\epsilon$, by Taylor's theorem. These are summable by (16), even after appending the fixed sky chart with an adjusted constant. Thus the final map after application of $T_k^{-1}$ differs from the identity by a Lipschitz error below $1/2$, taking $\epsilon$ sufficiently small. It fixes zero. Its image contains the disk of radius $\epsilon/2$ by contraction and is contained in twice the original disk. This proves (14), and also gives $r_k^2\lesssim t_k$.

Determinants give the third statement of (15) by averaging log increments. For the first, the upper bound follows by taking long fixed blocks with arbitrarily small slack. When the two exponents are equal the determinant already supplies the lower bound. If distinct, a cone around the slower eigenline is carried into itself by all sufficiently deep blocks, with slow projection contracting at most at rate $\lambda$ plus arbitrarily small slack. The finitely many remaining maps have bounded inverses. This proves the lower bound and then the second statement of (15).

### A shape statistic without an emitter clock

Put $k=\lfloor a/D\rfloor$ and take fixed error range $R$. Any factor-two minimizer in (12) estimates $\theta_*$ to within $O(r_k)$ by (14)–(17). Even the ratio $\mu/\lambda$ is accessible without time labels. Define
$$
 E_Y=\{\theta:Y(\theta)\le(\inf Y\sup Y)^{1/2}\}.
$$
Here the expression inside the root is the product of the infimum and supremum. Assume measurable readings for area calculations. The all-sky range is comparable to $H(a)$, so for all sufficiently late emissions
$$
 \mathcal D_{k+2}\subset E_Y\subset\mathcal D_{k-O(\sqrt{H(a)})}.
$$
In the inner inclusion any bounded convention change in $L$ is harmless, as $B$ stays bounded there. By (14)–(15),
$$
 \frac{\log\operatorname{area}(E_Y)}{\log\operatorname{diam}(E_Y)}
 \longrightarrow 1+\frac{\mu}{\lambda}.
 \tag{18}
$$
Only a single array is needed for each estimate in this limit.


## 7. What calibration can hide

Fix one model with the above estimates. Consider its possible orientations on a marked round sky. The target is the oriented location of $\theta_*$. Even if the model, the emission time and the constants in its estimates are known, the orientation and calibration are unknown. Orientations act by rotations on directions. A direction query returns (12), with the same emission and same common calibration for every query. Measurements from a single emission can also be thought of as an array available for selective reading. Choosing where to look next does not change the emitted signal. All lower bounds below hold with deterministic errors as functions of direction, chosen before any random observations.

**Theorem 2 (angular precision).** For sufficiently large fixed $R$, the optimal worst-case angular error of one complete array is of order $r_k$, where $k=\lfloor a/D\rfloor$. The upper bound holds for every fixed $R$. More generally, for $R$ above a sufficiently large constant and $R=o(H(a))$, there are positive constants $c,C$ such that the optimal error is between
$$
 c r_{k-\lfloor cR\rfloor}
 \quad\text{and}\quad C r_{k-\lceil C R\rceil}.
 \tag{19}
$$
Here optimal means infimum over estimators of the supremum over the stated observations and orientations. The constants in (19) may depend on the model. In particular for large fixed error range the angular scale in terms of remaining emission time is $s^{\lambda/(2-\kappa)+o(1)}$.

The upper bound follows by the factor-two selection in §5. The lower bound must rule out an estimator that fits the *entire* sky, including the shape away from the exceptional direction. We first prove a comparison under a small true rotation.

**Lemma 5.** For every sufficiently large $m$ there is a rotation $U_m$ moving $\theta_*$ by a distance comparable to $r_m$ such that
$$
 \left|\min(L(\theta),mD)-\min(L(U_m\theta),mD)\right|
 \le C_1\quad\text{for all }\theta.
 \tag{20}
$$
Indeed take a vector $v_m$ on the long axis of $T_m\mathbb B$ of length $r_m$. Choose a rotation about a tangent axis sending the chart center to $v_m$, with rotation angle $O(r_m)$. In the chosen chart the change at $x$ near zero is $v_m+O(r_m|x|)$, by two bounded derivatives of the chart and smooth dependence of rotations. For the inverse use $-v_m+O(r_m^2+r_m|x|)$. For $x\in\mathcal D_i$ and $i\le m$, (17) puts $v_m$ in $T_i\mathbb B$, and the error is $O(r_i^2)=O(t_i)$. Thus $U_m^{\pm1}\mathcal D_i$ lies inside $C' T_i\mathbb B$. Equations (14), (17) put this inside $\mathcal D_{i-C_2}$ for an integer $C_2$ independent of $i,m$, whenever $i\ge C_2$. The assertion follows in both directions, including angles outside the chart by considering the inverse rotation.

Compare the model with its rotation using labels $\theta$ and $U_m\theta$. For $m=k-j$ the two $B$ values differ by at most $C_3(1+j)$, by (20) and the cutoff in (2). Their ratio and reciprocal are therefore bounded by $C_4(1+j)$. By (3) both ratios for the actual affine lengths are at most $C_5(1+j)$. Choose $j=\lfloor cR\rfloor$ with $c$ sufficiently small. Then a common admissible observation exists in both orientations. For example, with equal common scales one may take the larger length at every point. For a branch-independent measurable construction one may instead take a common upper envelope $C s$ times the larger $B$, using the uniform constants of (3) and increasing $C_5$. Thus the two candidate locations, separated by order $r_m$, cannot be distinguished. This proves (19).

## 8. How many directions need to be measured?

For the same orientation problem take $R$ sufficiently large and fixed. Measure error by angular distance and require probability at least $2/3$ of error at most $K r_k$ for **every** orientation and calibration. Randomness is only in sampling and estimation. Assume measurable arrays. Choose $K$ fixed sufficiently large, depending on the model and $R$. For this design comparison the observing depth and the unoriented model can be known. Denote by $M_{\rm fixed}$ the smallest number of readings when all directions must be selected in advance, and by $M_{\rm seq}$ the smallest worst-case bound when readings may be chosen sequentially.

**Theorem 3 (direction counts).** With $\Omega_k$ as in §6, there exist constants $c,C>0$ such that for all sufficiently late emissions,
$$
 M_{\rm fixed}\asymp\Omega_k^{-1},
 \qquad
 c\,e^{-C H(a)}\Omega_k^{-1}
 \le M_{\rm seq}\le
 C\,e^{-c H(a)}\Omega_k^{-1}.
 \tag{21}
$$
Two rounds suffice for the last upper bound. Both counts have leading power $s^{-\beta/(2-\kappa)+o(1)}$. The gain in (21) uses the actual disk area scale, since a general $o(a)$ in its logarithm can swamp $H(a)$.

**Fixed directions.** Draw $C/\Omega_k$ independent uniform directions on the sphere and take the smallest observation. By (14), with sufficiently large probability some direction lies in the rotated $\mathcal D_k$. There $B=O(1)$, so the selected direction has $L\ge a-O(1)$ and error $O(r_k)$. This gives the upper bound with a large enough $K$.

For the lower bound take $m=k-j$ with $j$ a fixed integer so large that the rotation in Lemma 5 moves the target by more than $2K r_k$, possible by (17). Outside the union of the two depth-$m$ disks, both depths are at most $mD+O(1)$ so their difference is bounded by a constant **independent of $j$** by (20). The two lengths there have bounded ratio in either order with constants independent of $j$. Choose $R$ at least this large, allowing also a common measurable envelope as in §7. The two observed arrays can agree outside that union, which has area $O(\Omega_m)=O_K(\Omega_k)$.

Rotate the entire construction uniformly at random and choose the two alternatives with equal probability. Any fixed list of $M$ directions hits the union with probability at most $C_K M\Omega_k$ by the union bound. This also applies to a random list independent of the orientation and observations. On a miss, coupling the two experiments with the same randomness gives identical observations, and at most one of the two estimates can be correct. Average success is at most $1/2+C_K M\Omega_k/2$. This yields the claimed lower bound.

**Sequential directions.** For a lower bound take $m=k-\lceil H(a)/D\rceil-C_6$ with $C_6$ fixed so the profile is saturated outside $\mathcal D_m$. Thus one can report the same constant everywhere outside the rotated disk, with admissible calibration by (3). Randomize the orientation uniformly. For fixed random choices of the estimator follow its list of queries under constant replies. Before a hit these are exactly the queries in the actual experiment. The probability of any hit in $M$ steps is at most $C M\Omega_m$. Even on a miss the estimate could be correct by chance, but the constant-reply estimate has unconditional probability $O(K^2 r_k^2)$ of lying in the target ball by uniform orientation. Hence a fixed positive success probability needs at least $c/\Omega_m$ steps. Equation (17) gives the lower bound in (21).

For an upper bound choose a small fixed $\epsilon>0$ and take
$$
 m=k-\lfloor\epsilon H(a)\rfloor .
$$
In the first round draw $C/\Omega_m$ independent uniform directions. With probability at least $5/6$ one lies in the rotated $\mathcal D_m$. There $B\le C_7+\epsilon D H(a)$. Choose the direction of smallest observation. By (3) and the fixed error bound, for sufficiently small $\epsilon$ and large $a$ its $B$ is at most $H(a)/2$. Its angular error is then at most $C_8 r_{k-\lceil C_8 H(a)\rceil}$ by (14). In the second round sample uniformly in the round ball with this center and twice this error radius, enlarging the constant so the entire rotated $\mathcal D_k$ is inside on the successful first-round event. Taking
$$
 \left\lceil C_9 r_{k-\lceil C_8 H(a)\rceil}^{\,2}/\Omega_k\right\rceil
$$
independent directions suffices for conditional hit probability at least $5/6$. The smallest second-round reading then gives the same accuracy as in the fixed design. The joint success probability exceeds $2/3$.

By (15) this second count is $o(\Omega_m^{-1})$, since the squared radius decays exponentially in $k$, whereas $\Omega_m/\Omega_k\le e^{O(H(a))}$ by (17). The same nested inclusions give $\Omega_m^{-1}\le C e^{-c H(a)}\Omega_k^{-1}$. This proves (21). Any constants in these sampling statements concern asymptotic rates in the idealized experiment.


## 9. An exactly soluble comparison and the limits of the result

A scalar normal form illustrates the power lost by replacing the nonlinear return with its linearization. Freeze $H\ge1$ and let $x\ge0$ measure duration in the source regime, starting at the switch. The flow
$$
 y(x,u)=\frac{e^{-x/H}u}{1+H(1-e^{-x/H})u}
$$
solves $\dot y=-y/H-y^2$ with initial value $u$. Its displacement derivative at $u=1$ is
$$
 J(x)=\frac{e^{-x/H}}{[1+H(1-e^{-x/H})]^2}.
$$
In the comparison with reciprocal frequency $J$ and gap $\int_x^\infty J(t)\,dt$, the ratio corresponding to $P/s$ is exactly
$$
 \frac{\int_x^\infty J(t)\,dt}{J(x)}
 =\frac{H}{1+H}\big(1+H(1-e^{-x/H})\big).
 \tag{22}
$$
It rises from order one to order $H$. With only the linear term, the same ratio is $H$ at every nonnegative $x$. The example fixes a clock and normalization for illustration. Equation (3) for the actual ray family is a comparison up to constants, without a universal profile coefficient.

The companion calculation checks (22) by direct integration, tests derivative and gap powers under cubic perturbations of an iterated return, and challenges the effect of rotations on elongated disks. The Lean checks concern only finite identities and inequalities. None of these tests simulates a collapse spacetime or verifies existence of the metrics assumed here.

Optical signatures of a naked singularity have a much wider history. For example, [Ortiz, Sarbach and Zannias, 2015, Figs. 5–9 and §VI](https://arxiv.org/abs/1505.07017v2) analyze redshift images of an external source through a collapsing dust cloud, including the growth of a shadow. Here the sky indexes distinct receivers of one emission near a singularity in a proposed vacuum model. The affine experiment itself and its integrated discrimination are those of Paper I, Corollary 9.3. The improvement is to resolve the canceled factor in that experiment and to quantify the information in a single emission.

All measurements here are idealized. The limiting physical lengths involve measurements arbitrarily far along a first ray. Our errors are multiplicative on those lengths. A fixed absolute noise floor can erase the entire signal as $s\to0$. The angular sampling analysis concerns which parts of one such array to inspect. It does not give a way to place a detector retroactively. Even the asymptotic gain for sequential sampling grows extremely slowly as a function of the physical clock. Finally the exceptional direction is a label of the source's regularity question. Its optical signature does not settle that question.

## 10. Recovering an axis on the sky

There is a second orientation question when $\lambda<\mu$. The contracting disks become thin. Is there a **fixed** tangent line one can infer from them? A varying linearization or the uncertainty in the center could affect this question. We treat unoriented lines in three-dimensional space, measured by their acute angle. The tangent plane at the true endpoint is the usual plane perpendicular to its unit vector on the round sky.

**Theorem 4.** In the setting of Theorem 2 with $\lambda<\mu$, the long axes converge to a line $\ell$ in this tangent plane. The line can be estimated from a complete snapshot. For sufficiently large fixed $R$, the optimal worst-case angular error under the rotations and calibrations of §7 is
$$
 \asymp t_k/r_k,\qquad k=\lfloor a/D\rfloor .
 \tag{23}
$$
The upper bound allows a known bound on the calibration range and on the model comparison constants. It needs neither the true location nor a clock. With an unknown fixed error bound one still obtains angular error at most $\exp(-(\mu-\lambda)kD+o(k))$.

### Why the axes approach a single line

Use local coordinates with derivative an isometry at the sky center, so that Taylor errors in the embedded sphere are quadratic. Fixed bounded changes of basis affect the two singular scales only by constant factors. We first prove the following uniform inequality for some $\rho<1$,
$$
 \frac{t_{i+j}}{r_{i+j}}\le C\rho^j\,\frac{t_i}{r_i}
 \qquad(i,j\ge0).
 \tag{24}
$$
Move a finite initial product into the fixed chart derivative. The remaining $A_i$ approach a real matrix with two eigenvalues $u,v$ with $|u|>|v|>0$, since a nonreal conjugate pair would have equal rates. Work in its eigenbasis. Take $\alpha<|u|$ and $d>|uv|$ so close that $d<\alpha^2$. Far enough along, each $A_i$ has determinant of absolute value at most $d$, and preserves the double cone $|x_2|\le|x_1|/2$ while leaving the absolute first coordinate at least $\alpha|x_1|$. The transposes preserve the wider cone $|x_2|\le|x_1|$.

For any product $M$ of these matrices and any vector $x$ in the narrower cone,
$$
 |Mx|\ge c\|M\|\,|x|.
$$
Indeed both $(1,1)M$ and $(1,-1)M$ belong to the wider row cone. At least one has norm comparable to $\|M\|$ and its pairing with $x$ is at least a fixed fraction of the product of the norms in absolute value. This comparison persists after multiplication on the left by a fixed invertible matrix. Apply it to $T_i$ acting on $A_{i+1}\cdots A_{i+j}(1,0)^\top$. Thus $r_{i+j}\ge c r_i\alpha^j$ while $\Omega_{i+j}\le C\Omega_i d^j$. Equation (24) follows from $t_i/r_i=\Omega_i/r_i^2$. Enlarging constants covers the omitted finite prefix.

Let $\ell_i$ be the long axis of $T_i\mathbb B$ at sufficiently late stages. By (17), a vector of length $r_{i+1}$ along $\ell_{i+1}$ has perpendicular component at most $q t_i$ relative to $\ell_i$, and $r_{i+1}\ge p r_i$. The angle is $O(t_i/r_i)$. Summing with (24) proves convergence with error $O(t_i/r_i)$. Any chord of $\mathcal D_i$ of length comparable to $r_i$ therefore has direction within $O(t_i/r_i)$ of the same line. Indeed its transverse component relative to $\ell_i$ is $O(t_i+r_i^2)=O(t_i)$ by (14) and the chart bound. This also characterizes the line intrinsically for any comparable choice of the disks.

### Upper and lower bounds

With the stated bounds known, replace the level defining $E_Y$ in §6 by $C_0\inf Y$ with a sufficiently large fixed $C_0$. Equations (2), (3) and (12) show that this new set contains $\mathcal D_{k+2}$ and lies in $\mathcal D_{k-C_1}$ for a fixed integer $C_1$. Take the direction of any chord of at least half its diameter. Its length is comparable to $r_k$, giving the upper bound by (17). With unknown fixed constants, use $E_Y$ itself. Its diameter is at least $c r_k$, while its transverse width relative to $\ell$ is $O(t_{k-O(\sqrt H)})$ by the preceding estimates. This proves the upper exponent using (15).

Finally rotate around the axis through $\theta_*$ by $\delta=t_k/r_k$ radians. This moves the target tangent line by angle $\delta$ while fixing the center. In either sense of rotation, the displacement of any point of $\mathcal D_i$, $i\le k$, is at most $C\delta r_i\le C' t_i$ in the sky chart, by (24). For all sufficiently deep such $i$, (14) and (17) then put the rotated disk in $\mathcal D_{i-C_2}$ for one fixed integer $C_2$. As in (20), truncating depth at $kD$ makes the changes bounded everywhere. The true lengths on the two skies are within fixed factors by (2)–(3). The common observation construction of §7 applies when $R$ is sufficiently large. No estimator can distinguish the two line directions from that array, proving (23). The same lower bound would hold if the true center were supplied. No distinguished tangent line is asserted when the two contraction rates coincide.
