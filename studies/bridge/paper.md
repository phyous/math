## Abstract

We prove a joint scaling law of depth, transverse motion and escape direction for a Henyey–Greenstein random flight conditioned on its **first** crossing of a plane at a given flight count. At every fixed anisotropy below one the limiting depth is a Brownian excursion, the transverse path is an independent Brownian motion, and the outward cosine has a separate boundary law with mean strictly above $2/3$. The familiar semicircular mean and parabolic variance follow from this limit and convergence of moments. The excursion prediction for this flight model predates the proof. We give a local version with the crossing position specified. Exponential tilting then gives a single relative asymptotic for the area density of reflected light, uniform from zero to any bounded absorption, including the transition from an inverse cube to an exponentially screened inverse square. The classical gamma law at fixed scattering order and a spatial change of scale let us compare two absorption rules. The count shortcut understates integrated return and overstates distant intensity by an exponentially growing factor at fixed positive absorption. An independent cyclic sampling formula makes the long excursions accessible without waiting for a return at the desired count.

## 1. Which light paths are being compared?

A photon starts on the plane $z=0$ and flies into $z>0$. The unit direction $U_1=u$ is fixed, with $v=u_3>0$. The lengths $E_i$ are independent exponentials of mean one, independent of the directions. After each flight the direction is updated by a Markov kernel $K$ with density relative to uniform **probability** $\pi$ on the sphere
$$
 k(u,w)=\frac{1-g^2}{(1+g^2-2g\,u\cdot w)^{3/2}},\qquad 0\le g<1 .
$$
Write $X_j=\sum_{i=1}^j E_i U_i$, $Z_j=X_{j,3}$, $X_0=0$ and
$$
 N=\inf\{j\ge1:Z_j<0\},\qquad Q=-U_{N,3}.
$$
For the exit position $R\in\mathbb R^2$ and length $S$ end the final flight at the actual crossing, by linear interpolation. We specify otherwise when using the full overshoot. There is no second plane, internal reflection or imposed time cutoff.

[Zeller, §§2.1–2.3 and Appendix B](https://arxiv.org/abs/2603.10147v1) poses six questions based on finite trajectories. Is an apparent exponent near 0.57 permanent? Is the middle depth Rayleigh, and does its effective dimension vary with the directional persistence? Is there a common parabolic shape? We take §2.2 literally, conditioning on $N=n$. The event of staying nonnegative up to time $n$, and selection by an endpoint tolerance, are different experiments.

There is important subsequent work. [Zeller and Cordery, §§10–14](https://arxiv.org/abs/2606.15025v1) give numerical evidence for the ordinary square-root scale for the maximum. Their [finite-slab paper, §§4.1–4.3](https://arxiv.org/abs/2607.00290v3) gives the variance coefficient and already states the Brownian excursion prediction. Their [point-spread paper, §§3–6](https://arxiv.org/abs/2608.28940v1) predicts the lateral Gaussian, inverse cube and weak-absorption screening. We give a proof with boundary constants for this continuous-direction process, a uniform extension through positive absorption, and corrections to specific endpoint and absorption statements. We do not claim priority for the excursion prediction, the diffusion coefficient, the power laws, the transport dispersion relation or Milne theory. The scattering-order fits in [Zeller and Cordery, §§4–8](https://arxiv.org/abs/2601.00173v7) concern a different function of order.

In the independent case [Kaigh (1976)](https://doi.org/10.1214/aop/1176996189) treats an integer walk conditioned on a late return to zero. In the present problem the flight directions are dependent and the path crosses the boundary with an overshoot. Given a Brownian excursion, the one-time laws are classical. Section 5.3 obtains them from the radial bridge. The work needed here is the exact-count conditioning, joint law including the last direction, and moment control.

Angular order expansions with an $n^{-3/2}$ term already occur in [Uesugi and Irvine (1970), pp. 128–129 and Appendix](https://articles.adsabs.harvard.edu/pdf/1970ApJ...159..127U). Their (A9) uses a trial power. [Mukai et al. (2012), equations (39)–(43)](https://amt.copernicus.org/preprints/5/881/2012/amtd-5-881-2012.pdf) approximate a tail over scattering orders at fixed angles. Theorem 2 instead controls area density at diverging lateral separation, with relative error uniform in absorption.

For independent increments see [Caravenna and Chaumont](https://arxiv.org/abs/1204.6148). For Markov walks compare [Grama, Lauvergnat and Le Page, Theorems 2.3–2.5](https://arxiv.org/abs/1607.07757) on survival, and [their finite-state local theorems](https://arxiv.org/abs/1707.06129). Our proof below derives the needed conditioning estimates by splitting at two deterministic times. It also covers the direction-dependent exponential lengths arising after a change of measure.

## 2. Statements

Set $\ell_*=(1-g)^{-1}$ and $\sigma^2=2\ell_*/3$. Define the entrance value
$$
 H(v)=\ell_*(v+\mathbb E_u Q).
 \tag{1}
$$
The expectation is for the ordinary unconditioned walk, including early exits. This is a probabilistically normalized harmonic function. No fitted launch depth is required.

**Theorem 1 (exact count).** For fixed $g$ and incident direction,
$$
 \Pr_u(N=n)\sim\frac{H(v)}{\sigma\sqrt{2\pi}}\,n^{-3/2}.
 \tag{2}
$$
Given $N=n$, the position, linearly interpolated in flight index and divided by $\sigma\sqrt n$, converges in continuous path space to an independent planar standard Brownian motion and a standard unit-time Brownian excursion in depth. This holds whether one stops the last flight at the plane or completes it. Supremum norms converge in every positive moment. The limiting exit cosine, independent of these paths, has density
$$
 q\mapsto q H(q)/\sigma^2\quad(0<q<1).
 \tag{3}
$$
Its mean is strictly greater than $2/3$. The direction on the flight *before* the crossing is a different quantity. For $g=0$, the limiting mean of $-U_{n-1,3}$ is exactly $1/4$.

Thus at $t=j/n$ the limiting scaled depth has the law of the length of a three-dimensional normal vector with independent components of variance $t(1-t)$. In the interior this is Maxwell. Scaled means and variances converge uniformly to
$$
 2\sqrt{2/\pi}\sqrt{t(1-t)}
 \quad\text{and}\quad (3-8/\pi)t(1-t).
$$
For Zeller's peak mean $A$, peak standard deviation $B$ and $D=B^2/n$,
$$
 \frac A{\sigma\sqrt n}\longrightarrow \sqrt{2/\pi},\qquad
 \frac B{\sigma\sqrt n}\longrightarrow \frac{\sqrt{3-8/\pi}}2,\qquad
 D\longrightarrow \frac{3-8/\pi}{6}\ell_* .
 \tag{4}
$$
In the order of limits $n\to\infty$ at each fixed $g$, the two power exponents for $A$ in $n$ and limiting $D$ in $\ell_*$ are $1/2$ and $1$. Their sum is $3/2$. The means divided by their peak approach $2\sqrt{t(1-t)}$, the variances divided by their peak approach $4t(1-t)$. This resolves the asymptotic alternatives of Q1–Q6. We make no assertion about fitted slopes in a short window, derivatives of an error term, or a joint limit with $g\uparrow1$.

For the next theorem take normal incidence $u=e_3$. Define $p_{a,n}(r)$ as the density per unit **area** at $r e_1$ of the measure $\mathbb E[e^{-a S}1_{\{N=n,\ R\in\cdot\}}]$, and $p_a=\sum_n p_{a,n}$. Here $a\ge0$ is an absorption rate per unit length, not a survival probability.

The marginal density in (3) has a classical interpretation. In the no-reflection case of [Amic, Luck and Nieuwenhuizen, §§2.3–2.6](https://arxiv.org/abs/cond-mat/9608093v1), the angular flux identities (2.37) and (2.41) give $\tau_1(v)=3v(v+\mathbb E_v Q)$. Thus (3) is their Milne factor $\tau_1(q)/2$ and its mean is the extrapolation factor $\tau_0$. Our conclusion concerns its appearance in the joint law at an exact return count. The small-wavevector expansion (2.64) there also anticipates the role of this boundary factor. It concerns a different observable and does not itself give a pointwise density estimate uniform in absorption.

**Theorem 2 (area density and screening).** With $\kappa,b,s_x,s_z,C_a$ defined in §§3 and 5, uniformly over $0\le a\le A_0$ for each fixed finite $A_0$,
$$
 p_a(r)\sim
 \frac{\sqrt{2\pi}\,s_x^3 C_a}{r^3}
 \left(1+\frac{b r}{s_x^2}\right)e^{-\kappa r}
 \quad (r\to\infty).
 \tag{5}
$$
All coefficients are continuous, $s_x,s_z,C_a>0$, and $b,\kappa$ vanish at zero and are strictly positive at positive absorption. In particular
$$
 p_0(r)\sim H(1)/(2\pi r^3),\qquad
 \Pr(|R|>r)\sim H(1)/r .
$$
For fixed $a>0$ the leading density is $\sqrt{2\pi}s_x b C_a r^{-2} e^{-\kappa r}$. As $a$ tends to zero, $\kappa\sim\sqrt{2a}/\sigma$ and $b\sim\sigma^2\kappa$. Thus if $r\sqrt{2a}/\sigma\to z<\infty$ the absorbed to unabsorbed density ratio tends to $(1+z)e^{-z}$. Substituting the diffusion approximation for $\kappa$ inside an exponential for all large $r$ at fixed $a$ would require a different claim.

**Theorem 3 (classical order law and spatial rescaling).** For any incident direction, $S$ conditional on $N=n$ has the gamma law with shape $n-1$ and rate one. At normal incidence, for $n\ge2$,
$$
 \mathbb E[e^{-aS}\mid N=n]=(1+a)^{1-n},\qquad
 p_{a,n}(r)=(1+a)^{3-n}p_{0,n}((1+a)r).
 \tag{6}
$$
The flight count here includes the crossing flight. We prove these identities and a sampling formula in §§7–8.

## 3. The free walk and a change of measure

This section treats all $a$ at once. At $a=0$ simply take $\kappa=0$, $\lambda=h=1$, the original direction kernel and $b=0$.

### 3.1. Tilt and coefficients

For $a>0$ choose $0<\kappa<1+a$ so that the positive operator on continuous functions of direction
$$
 T f(u)=\frac{K f(u)}{\lambda(u)},\qquad \lambda(u)=1+a-\kappa u_1
$$
has largest eigenvalue one. Here and below subscripts on a unit vector denote components. To justify the choice, write $\rho(a,t)$ for the Perron root with $t$ in place of $\kappa$. The kernel is continuous and strictly positive on a compact space. The positive simple eigenvalue and normalized positive eigenfunction exist by the compact positive operator theorem and are locally analytic in the parameters by simple-eigenvalue perturbation. At zero tilt the root is $(1+a)^{-1}$. As $t\uparrow1+a$ it diverges by comparison with the rank-one kernel $(\min k)/(1+a-tu_1)$, whose eigenvalue has logarithmic divergence. Reflection gives evenness in $t$. The logarithm is convex by Hölder applied to the exponential moment of a free path with weights $\exp(t X_{n,1}-a\sum E_j)$, then taking log, dividing by $n$ and passing to the limit. Thus the positive crossing is unique, with positive derivative.

Let $h$ be the positive eigenfunction at the crossing, normalized by $h(e_3)=1$. It is invariant under every orthogonal transformation fixing $e_1$. Use lengths of rate $\lambda(u)$ conditional on the current direction and update directions by
$$
 K_a(u,dw)=\frac{k(u,w)h(w)}{\lambda(u)h(u)}\,\pi(dw),\qquad
 \pi_a(du)=\frac{\lambda(u)h(u)^2\,\pi(du)}{\int\lambda h^2\,d\pi}.
$$
The update is stochastic and reversible for $\pi_a$. Write $k_a$ for its symmetric density relative to $\pi_a$. The mean displacement in stationarity is $b e_1$, where
$$
 b=\int u_1/\lambda(u)\,d\pi_a(u)=\partial_t\log\rho(a,\kappa).
$$
For the last equality differentiate the eigenvalue equation and use the left eigenmeasure $\pi_a/h$. Let $\Sigma_a=\operatorname{diag}(s_x^2,s_z^2,s_z^2)$ be the limiting covariance per flight of the centered displacements. Symmetry gives this diagonal form. Independent length fluctuations conditional on directions give a strictly positive lower bound in every direction.

For completeness, at zero absorption $K$ sends each coordinate $u_i$ to $gu_i$, by integrating the scalar scattering cosine against the density in §1. In stationarity each coordinate of a displacement has second moment $2/3$ and covariance $g^j/3$ at lag $j\ge1$. Summation gives $s_x^2=s_z^2=\sigma^2$. Differentiating the normalized log moment twice at $(0,0)$ in $t$ therefore gives $\partial_t^2\log\rho(0,0)=\sigma^2$. The differentiation commutes with the limit by the isolated simple eigenvalue expansion of $T^n$ in a small complex neighborhood, with nonzero leading coefficient and exponentially small relative remainder. Consequently
$$
 \log\rho(a,t)=-a+\sigma^2t^2/2+O(a^2+a t^2+t^4).
$$
Convexity and the positive quadratic coefficient imply $\kappa\to0$ as $a\downarrow0$. This proves the small-absorption equivalents in §2. All rates, angular densities and $h$ are bounded above and away from zero on the stated compact parameter interval. All implicit constants below can be taken uniform on it, for fixed $g$. This is a classical transport eigenvalue construction. See also [work on the discrete spectrum for this kernel](https://doi.org/10.1088/1402-4896/adf80f).

### 3.2. Uniform free limits

In this paragraph and §4 use the process with kernel $K_a$ and rate $\lambda$. We draw $U_{j+1}$ even at a stopping time on flight $j$. Put $F(u)=u/\lambda(u)-be_1$ and
$$
 \chi=\sum_{l\ge0}K_a^l F,\qquad
 M_j=X_j-jbe_1+\chi(U_{j+1}).
$$
The series converges uniformly by the common positive lower bound on transition densities and $\pi_a F=0$. $M$ is a martingale for the filtration through the next direction, starting at $\chi(U_1)$. The increments have a uniform exponential moment. The conditional covariance is a bounded continuous function of the incoming direction. Its average over $j$ converges in probability to its stationary mean uniformly in initial directions, since geometric mixing bounds the variance of the sum by $O(j)$. The same holds on every macroscopic subinterval. The stationary mean equals $\Sigma_a$ by martingale orthogonality and the bounded correction. This proves existence and continuity of the covariance used above. The martingale functional central limit theorem gives convergence of the centered free walk on scale $\sqrt n$ to Brownian motion with this covariance. For a varying parameter, the assertion is read along every sequence $a_n\to a$. The exponential moment gives the Lindeberg condition and the following bound for $m$ free steps from any direction,
$$
 \Pr\{\max_{j\le m}|X_j-jbe_1|>x\}
 \le C\exp[-c\min(x^2/m,x)].
 \tag{7}
$$
Indeed for either sign of a coordinate the conditional moment generating function of the martingale difference is at most $\exp(Ct^2)$ for small $t$. Stop its exponential supermartingale at a crossing and optimize over $t$, absorbing the bounded correction.

A middle segment of $m$ flights has initial direction drawn from $K_a(u,\cdot)$ and terminal weight $k_a(U_m,w)$. Let $G_m$ be its centered displacement density in dimension $d=1$ (depth only) or $d=3$. Uniformly in both marks $u,w$ and the displacement $z$,
$$
 m^{d/2}G_m(u,\sqrt m z,w)=\phi_d(z)+o(1),
 \qquad \sup G_m\le C m^{-d/2}
 \tag{8}
$$
for all sufficiently large $m$. Here $\phi_d$ is the centered normal density for the corresponding covariance. To prove this, condition on directions. Each length contributes the Fourier factor $\lambda(s)/(\lambda(s)-i t\cdot s)$ in direction $s$, up to centering, with $t$ vertical for $d=1$. The transform has absolute value at most $C A(t)^m$, where
$$
 A(t)=\sup_u\int \frac{\lambda(s)}{\sqrt{\lambda(s)^2+(t\cdot s)^2}}K_a(u,ds).
$$
The angular density bounds and the uniform scalar projection of a uniform sphere point give $A(t)\le1-c\min(|t|^2,1)$ and $A(t)=O(\log(2+|t|)/|t|)$ at infinity. Thus a fixed power is integrable even for $d=3$. At frequency $t/\sqrt m$ drop the last $\lfloor m^{1/4}\rfloor$ displacements at cost $O(|t|m^{-1/4})$ in the transform. Their transitions mix the terminal weight to one uniformly. The free limit now gives Gaussian convergence on the rescaled frequency domain. Inversion gives (8) by Gaussian domination near frequency zero and exponential suppression of the integrable remainder outside.

Condition this free segment on a centered displacement in a compact set on scale $\sqrt m$. On any initial fraction strictly below one the remaining density in (8) divided by the full density is bounded and gives the corresponding Brownian bridge likelihood in the limit. This proves finite-dimensional convergence and tightness there. Reversing the segment interchanges $u,w$ by reversibility, and the reversed centered increments in reverse order have the same kernel description. Thus we also have tightness at the far end. In depth alone the two unspecified transverse coordinates remain independent Brownian motions, while specifying all coordinates yields three independent scalar bridges. All these conclusions hold along convergent scaled endpoint sequences and hence uniformly on compact sets. For scaled positive endpoint heights $x,y$ bounded away from zero, imposing positivity throughout the segment multiplies its limiting density by
$$
 1-\exp(-2xy/s_z^2)
 \tag{9}
$$
when heights are in units of $\sqrt m$. This is the Brownian reflection formula. The bridge minimum has no atom at zero. The same argument applies with bounded continuous tests of the whole segment.

Densities here can be defined by splitting a long segment and integrating its pieces. For specificity, on each half the conditioned marginal has the continuous remaining-density version above. These versions hold also at specified endpoints by taking a limit from nearby Lebesgue points. For fixed sufficiently large $m$, tightness of both halves follows from the bounded density ratios. On the first $m-m_0$ flights, with $m_0$ fixed large enough for (8), the version is unique by the same ratio. For the full path one can disintegrate the remaining lengths directly. With directions fixed, solve for $d$ lengths with nonsingular projected direction matrix. Such a matrix exists almost surely by angular densities. Equivalently, a continuous version for any product of bounded continuous single-flight tests follows by uniformly approximating on a compact set with smooth tests of the lengths, for which integration by parts gives the same integrable Fourier bound as in (8) up to constants depending on $m$ and the tests. Angular dependence can be handled by finite sums of products. Tightness of both halves removes the compact restriction. This determines the law, and all intermediate heights have no atoms by absolute continuity of each half relative to a free half, read backwards at the second end. Consequently the positivity restriction is unambiguous.

## 4. Entering from the boundary

Continue with the tilted process and let $x\ge0$ denote a starting depth. Denote the first negative depth time by $\tau$ and set
$$
 V_a(x,u)=x+\chi_3(u)-\mathbb E_{x,u}\big[Z_\tau+\chi_3(U_{\tau+1})\big],
 \qquad H_a(u)=V_a(0,u).
 \tag{10}
$$
We justify finiteness, the boundary scale and the entrance law together.

Start with $u_3>0$, and for $L>x+1$ stop at the first departure $T$ from $[0,L)$. An overshoot at either side has, conditional on direction and crossing, the law $|U_{T,3}|$ times an exponential of rate $\lambda(U_T)$. This follows from memorylessness and gives uniform exponential tails. Stop the vertical martingale at $T\wedge j$. Its expectation and the bounded correction give
$$
 \mathbb E Z_{T\wedge j}^+\le x+C,\qquad
 \Pr(T\le j,\ Z_T\ge L)\le(x+C)/L .
$$
On the unexited event the squared depth is at most $L$ times the depth. On an upper exit use the last probability and the conditional overshoot bounds. On a lower exit use just the latter. Hence the stopped second moment of the martingale is at most $C(1+x)L$. To see that this bounds the expected number of steps, the conditional variance of a vertical martingale increment given current direction $s$ includes the variance of $\chi_3$ under $K_a(s,\cdot)$. It has a uniform positive lower bound, since $\chi_3-K_a\chi_3=u_3/\lambda(u)$ is nonconstant and the densities are uniformly positive. Orthogonality now gives $\mathbb E T\le C(1+x)L$. These arguments also cover arbitrary directions in the interior.

Letting $L\to\infty$ proves $\tau<\infty$ almost surely, since each $T$ is finite and reaching $L$ first has probability tending to zero. Formula (10) is finite, $V_a=x+O(1)$, and optional stopping at $\tau\wedge j$ gives
$$
 \lim_{j\to\infty}\mathbb E_{x,u}[Z_j\,;\tau>j]=V_a(x,u)\ge0 .
$$
Indeed $\Pr_{x,u}(\tau>j)\le C(1+x)/\sqrt j$ by taking $L=\sqrt j$ in the exit bounds (use the trivial bound for large $x$). Thus the correction on surviving paths disappears. This also gives continuity in $a$ and the inward starting direction by truncating the exit expectation at $j$, using the overshoot bound on later exits and absence of ties at finite times. The Markov property yields the harmonic equation with killing on crossing. Positivity at an inward start follows by a sufficiently long first flight. Optional stopping at $T$ and the strong Markov property give
$$
 L\,\Pr_{x,u}(Z_T\ge L)=V_a(x,u)+O((1+x)/L).
 \tag{11}
$$
In fact the right harmonic value on reaching $L$ averages to $L+O(1)$ conditional on that event, and vanishes at a lower exit.

We record the full entrance measure, including the centered transverse displacement $Y_j=X_{j,\perp}-j b e_1$. For $k/n\to t>0$, start at zero with $u_3>0$. In the coordinates
$$
 \left(\frac{Y_{k,1}}{s_x\sqrt n},\
       \frac{Y_{k,2}}{s_z\sqrt n},\
       \frac{Z_k}{s_z\sqrt n}\right)
$$
the law restricted to $\{\tau>k\}$, multiplied by $\sqrt n$, converges weakly as a finite measure to
$$
 \frac{H_a(u)}{s_z}\, \mathcal N(0,t I_2)\otimes q_t(z)\,dz,
 \qquad
 q_t(z)=\sqrt{2/\pi}\,z t^{-3/2}e^{-z^2/(2t)},\quad z>0 .
 \tag{12}
$$

Here are details of the boundary limit. For the vertical endpoint alone, put $L=\eta s_z\sqrt n$, and discard paths with $T>\epsilon n$ at cost $O(\eta/\epsilon)$ in the scaled measure by the expectation bound. The early upper exit can be continued with the free invariance principle, with scaled height $\eta+o(1)$ by the overshoot tail, arbitrary direction and remaining time between $t-\epsilon+o(1)$ and $t+o(1)$. For fixed $\eta>0$, killing at zero is a continuity event in this limit. Let
$$
 P_t^+(x,y)=\frac{e^{-(x-y)^2/(2t)}-e^{-(x+y)^2/(2t)}}{\sqrt{2\pi t}} .
$$
Its quotient by $x$ tends in $L^1(dy)$ to $q_t(y)$ as $x\downarrow0$, uniformly for $t$ in compact subsets of $(0,\infty)$ by Gaussian domination. Multiply by (11), and send $\eta\downarrow0$ with $\epsilon=\sqrt\eta$ after the walk limit. Using the full upper-exit mass in place of its early part costs at most the same discarded bound.

For the joint assertion, the initial transverse shift matters in principle. By the stopped martingale second moment estimate applied to the transverse coordinates, using their bounded conditional variances and $\mathbb E T\le CL$ at $x=0$, we have $\mathbb E|Y_T|^2\le C(L+1)$. Thus in the scaled measure the cost of discarding $|Y_T|>\eta^{1/4}\sqrt n$ is $O(\sqrt\eta)$. On the rest, the independent transverse Brownian law in the continuation, with time shifted by at most $\epsilon$, gives (12). For a bounded Lipschitz test the small shift is multiplied by the surviving mass, bounded in the scaled measure. This proof also holds along convergent parameter sequences, with fixed inward direction.

We will use a uniform tail estimate for the entire surviving prefix, with $D_j=X_j-jbe_1$ and $x=0$,
$$
 \Pr\{\tau>m,\ \max_{j\le m}|D_j|>w\sqrt m\}
 \le C m^{-1/2}e^{-c w}\qquad(w\ge1).
 \tag{13}
$$
Partition time into intervals from $\lfloor m/2^{i+1}\rfloor$ to $\lfloor m/2^i\rfloor$, keeping nonempty ones. Assign each interval a displacement threshold $c_0 w\sqrt m\,2^{-i/4}$, with their sum below $w\sqrt m$. Survival to the initial time costs at most $C 2^{i/2}/\sqrt m$, including the last one starting at zero. Conditional on that history, (7) bounds the crossing of the interval threshold by $C\exp(-c w2^{i/4})$ since $2^i\le m$. Summing proves (13).

## 5. Joining the two surviving ends

### 5.1. An exact decomposition

Use $\mathcal R(u_1,u_2,u_3)=(u_1,u_2,-u_3)$. We describe the measure after weighting by $e^{-aS}$ and, if using the tilted walk, multiplying by $e^{\kappa R_1}$. Pin the final depth to zero by density, and require all intermediate depths positive. The desired measure is the tilted pinned path measure multiplied by
$$
 h(u)\frac{q}{\lambda(w)h(w)},\qquad w=U_n,\quad q=-w_3>0 .
 \tag{14}
$$
Indeed the first $n-1$ flight densities and transitions under the tilt differ from the original ones by the factor $\exp(\kappa X_{n-1,1}-a\sum_{i<n}E_i)\,h(w)/h(u)$. At height $y$ the crossing contributes $e^{-\lambda(w)y/q}$ after absorption and tilt, whereas the tilted density for finishing at height zero is $\lambda(w)e^{-\lambda(w)y/q}/q$. The last length is $y/q$. This proves (14), including for fixed lateral endpoint by disintegration.

Choose $0<s<t<1$. Keep a left block of $\lfloor ns\rfloor$ flights, and a right block of $n-\lfloor nt\rfloor$ flights, with the middle block of size $m$ between them. Reverse the order of the right flights and apply $\mathcal R$ to their directions. Its depth from zero is then the original depth viewed backwards. Its transverse displacement is added with the original sign. Reversibility and reflection invariance of $k_a,\pi_a,\lambda$ give the following integral.

* Use an ordinary tilted walk starting in direction $u$ on the left, killed on becoming negative.
* Independently run a killed walk on the right starting in direction $\mathcal R w$, integrating $w_3<0$ with measure $q\,\pi_a(dw)/(\lambda(w)h(w))$.
* Join the blocks by the middle kernel of §3.2 with its positivity restriction. Its two marks are the last direction on the left and the reflection of the last direction of the reversed block. Its required depth displacement is the right height minus the left height. When fixing the transverse endpoint as well, subtract both block displacements from the target to specify the middle displacement.
* Multiply by $h(u)$.

The terminal transition in (8) exactly supplies the link to the right block. This is an integral identity before taking any limit. Reflection of the vertical component alone is important, since reversal with all three signs changed would alter the tilted rates.

### 5.2. The two local limits

Define
$$
 J_a=\int_{w_3<0}\frac{q\,H_a(\mathcal R w)}{\lambda(w)h(w)}\,\pi_a(dw).
$$
It is continuous and positive by (10)–(11) and dominated convergence. With only the depth pinned, (12) in both blocks and (8)–(9) in the middle give the limit of the mass multiplied by $n^{3/2}$,
$$
 \frac{h(u)H_a(u)J_a}{s_z^3}
 \int_0^\infty\int_0^\infty q_s(x)P_{t-s}^+(x,y)q_{1-t}(y)\,dx\,dy
 =\sqrt{2/\pi}\,\frac{h(u)H_a(u)J_a}{s_z^3}.
 \tag{15}
$$
Indeed the integral equals the mixed boundary derivative of $P_1^+$ at zero by the semigroup property. The uniform upper bound (8) and the finite entrance measures justify first restricting to heights bounded above and away from zero, then removing the restriction. The limiting heights have no mass at zero. This reasoning along converging parameter sequences gives uniformity over the compact absorption interval.

For all three coordinates pinned the transverse Gaussian convolutions from (12) and the middle kernel give the unit-time Gaussian in the two standardized coordinates. In particular for normal incidence,
$$
 \begin{aligned}
 C_a&=\frac{\sqrt{2/\pi}\,h(e_3)H_a(e_3)J_a}{2\pi s_x s_z^4},\\
 e^{\kappa r}p_{a,n}(r)
 &= n^{-5/2} C_a
 \left[\exp\left(-\frac{(r-bn)^2}{2s_x^2 n}\right)+o(1)\right].
 \end{aligned}
 \tag{16}
$$
The error is uniform for bounded $|r-bn|/\sqrt n$ by the same compact restriction argument, also restricting the scaled transverse positions of either block. For the summation we need the complementary bound, for sufficiently large $n$,
$$
 e^{\kappa r}p_{a,n}(r)\le C n^{-5/2}\exp(-c|r-bn|/\sqrt n).
 \tag{17}
$$
Split into four nearly equal blocks. If the centered displacement is large one of them must account for at least a quarter of its magnitude. For a large end block apply (13), survival on the opposite end and (8) on the middle half. For a large internal block use (7) there, survival on both ends and (8) on the other internal block. For the upper bound, the angular links at block cuts cost at most a constant by boundedness of $k_a$ and can be replaced with independent stationary starts. This proves (17) at the level of densities. To use the pointwise version one may first lower the quarter threshold slightly with a strict inequality and then use the continuous pinned version of §3.2, or enlarge to the corresponding open neighborhood of endpoints before applying the bound.

For each of the finitely many smaller $n$, the left side of (17) is exponentially small as $r\to\infty$. Here is a direct bound that avoids a small-step density assumption. The first flight is vertical, so among the other $n-1$ displacements at least one has transverse norm at least $r/(n-1)$. Bound the angular link densities above, using independent uniform directions thereafter and the uniform positive lower bound on rates. If the selected flight is the final partial flight, its area kernel at incoming depth $y$ and transverse increment $z$ is bounded by
$$
 C y(y^2+|z|^2)^{-3/2}\exp(-c\sqrt{y^2+|z|^2}),
$$
by the solid angle of an area element. Otherwise its full three-dimensional increment $w'$ has density bounded by $C e^{-c|w'|}/|w'|^2$. Hold its vertical component and all other variables fixed. The final crossing depends on this component, but the two selected transverse coordinates enter by translation and hence with unit Jacobian. Integrate the displayed full-flight bound in its vertical component on $|w'_\perp|\ge r/(n-1)$. In each case the remaining factors are integrable, giving the assertion for each fixed $n$. These formulas also specify versions of the small-count area densities away from the incident point.

### 5.3. Count, paths and angles at zero absorption

Now $a=0$. The correction in §3 is $\chi(u)=\ell_*u$. The expected depth overshoot is $\mathbb E_u Q$ and the expected correction at exit is $-g\ell_*\mathbb E_u Q$. Formula (10) therefore gives (1).

For a direct normalization argument, integrate incoming directions $u_3>0$ against $u_3\pi(du)$. For each $n$ the pinned path then carries a product of both normal cosines and a symmetric angular density. Reversing all flights and reflecting vertically preserves this measure and interchanges both cosines. Summing in $n$ is legitimate by almost sure exit. Thus $\int u_3\mathbb E_u Q\,d\pi(u)=\int u_3^2\,d\pi(u)$ on the inward hemisphere. In particular
$$
 J_0=\int_0^1 qH(q)\,dq/2=\ell_*/3=\sigma^2/2.
$$
Putting this into (15) proves (2). Including a bounded continuous test of $w$ in the same integration proves (3).

For the path limit on an interior interval $[s,t]$, the integrand of (15) is the joint endpoint density there after division by $\sqrt{2/\pi}$. Between the endpoints use the positive Brownian bridge of (9). These are precisely the restrictions of the norm of a three-dimensional standard Brownian bridge from zero to zero. Indeed integration of the Gaussian transition density over spheres gives radial transition density $(y/x)P_t^+(x,y)$, and the ratios telescope on conditioning, with the derivatives $q$ at the two zero endpoints. The transverse increments on the interval have the independent Brownian law by §3.2. The initial transverse offset at $s$ has the independent normal law in (12). The exit direction factors out of this joint law.

There is no loss at the endpoints. For a prefix of length $m\le n/4$ use (13) on it, survival on a fixed positive fraction at the right and the free depth density in between. After dividing by (2), for $z\sqrt{n/m}\ge1$ the probability of a prefix displacement exceeding $z\sqrt n$ is at most
$$
 C\sqrt{n/m}\exp(-c z\sqrt{n/m}).
$$
Apply the reversed estimate to the terminal segment measured from its own endpoint. For a uniform exponential bound on the scaled supremum, split at halves, bounding each half by (13) with a remaining quarter available for (8) and a quarter for survival. The full displacement is at most the sum of the two segment suprema measured from opposite ends. The unused part of the final flight has an independent rate-one exponential length. These bounds prove tightness and convergence of all supremum moments. Moment convergence along every sequence $j/n\to t$ gives uniform profile convergence by compactness and proves (4). At an interior time fraction the direction itself tends to $\pi$. For example insert a marked flight there between two middle kernels, restricting positions to compact sets with positive heights. Its length exceeding $\epsilon\sqrt n$ is negligible by the exponential tail and the two free bounds. Each kernel has a leading term independent of the angular mark, which therefore retains its stationary law. Removing the position cutoffs uses path convergence. This rules out a nonzero linear ramp in the limiting bulk.

### 5.4. Which flight is the last?

[Zeller, §3.6, (9)–(11)](https://arxiv.org/abs/2603.10147v1) uses index $0$ for the incident direction and describes a value $-2/3$ at $n-1$. In this indexing the direction used to cross is $U_n$. First we prove $H(v)$ strictly increasing. The new vertical cosine under $K$ is stochastically increasing with the previous one. To see it, reflect the sphere across the plane interchanging two incident directions. On the hemisphere closer to the higher one, both the cosine and the density for that incidence are at least their reflected counterparts, the latter because $k$ increases weakly in the dot product. Pair the terms in the difference of expectations for any increasing test. Coupling by common quantiles and common lengths preserves the order of depths up to exit. Taking limits of surviving expected depths as in §4 proves $V_0(x,u)$ nondecreasing in both $x$ and $u_3$. Thus so is $K V_0$ with $K$ acting on directions. In
$$
 H(v)=\int_0^\infty e^{-l}(K V_0)(lv,u)\,dl
$$
the increase between any two distinct $v$ is strict for sufficiently large $l$ since $K V_0(x,u)=x+O(1)$. Law (3) strictly reweights the density $2q$ toward larger values. The claim about its mean follows by positive covariance. For the classical isotropic boundary problem compare [d'Eon and McCormick, §6 and Table 2](https://arxiv.org/abs/1905.07825v1).

For the direction one flight earlier, retain the first length $l$ and next direction $s$ in the reversed block. The right mass $J_0$ is now resolved into the measure
$$
 q\,\pi(dw)\,e^{-l}dl\, K(\mathcal R w,ds)\,V_0(lq,s),\qquad w_3=-q<0 .
$$
This follows from (12) starting at $x=lq$, proved by exactly (11) and the same entrance argument, with the bound $C(1+x)$ after rescaling survival. The original previous outward cosine is $s_3$. At $g=0$, $K(\mathcal R w,ds)=\pi(ds)$ and
$$
 \int s_3 V_0(x,s)\,\pi(ds)=1/3 .
$$
Indeed the exponential integral along each ray gives $s_3\partial_x V_0=V_0-KV_0$ for $s_3\ne0$, by differentiating the one-sided convolution in $x$. Integration proves constancy, since the right side is locally bounded and has zero angular integral. This works also in the absolutely continuous sense, with the boundary value by the same ray formula. At $x=0$ the negative directions have value zero and the integral is $J_0=1/3$. The mean of $s_3$ under the resolved measure divided by $J_0$ is therefore $\int_{w_3<0}q\,\pi(dw)=1/4$. The two indexing choices do not give the same observable.

## 6. From a local law to a uniform far field

The two ranges $br=O(1)$ and $br\to\infty$ together prove (5) along every sequence in the stated compact parameter interval. Use subsequences to take limits of the coefficients.

First suppose $br\to B<\infty$. Rescale $n=r^2 t$. Multiply the sum of (16) by $r^3/C_a$, retaining the tilt. Equations (16) and (17) give the integral
$$
 \int_0^\infty t^{-5/2}
 \exp\left[-\frac{(1-Bt)^2}{2s_x^2 t}\right]dt
 =\sqrt{2\pi}\,s_x^3(1+B/s_x^2)
 \tag{18}
$$
with $s_x$ at its limit. Indeed near zero the summand on this mesh is dominated by $C t^{-5/2}e^{-c/\sqrt t}$ and at infinity by $Ct^{-5/2}$. Each bound is monotone sufficiently near the corresponding end. The fixed small counts are negligible by §5.2. For the integral, differentiate in $A>0$ the identity
$$
 \int_0^\infty t^{-3/2}e^{-A/t-Dt}\,dt
 =\sqrt{\pi/A}\,e^{-2\sqrt{AD}}\qquad(D\ge0).
$$
The identity follows by setting $u=\sqrt{A/t}$ and pairing the two terms of the Jacobian of $u-\sqrt{AD}/u$ by inversion, or directly at $D=0$. Take $A=1/(2s_x^2)$ and $D=B^2/(2s_x^2)$ and restore the cross term.

Now suppose $br\to\infty$. Put $m=r/b$ and $w=\sqrt m/b$, so that $w\to\infty$ and $w/m=1/\sqrt{br}\to0$. In $m/2\le n\le2m$ take $t=(n-m)/w$. The sum there divided by $C_a m^{-5/2}w$ converges to $\sqrt{2\pi}s_x$, by (16) and the bound $C e^{-c|t|}$ from (17). The remaining counts are negligible even on this scale. Above $2m$ the exponential factor in (17) is at most $e^{-c'\sqrt{br}}$, so their sum is $O(m^{-3/2}e^{-c'\sqrt{br}})$. Below $m/2$ split into bins $m/2^{j+1}<n\le m/2^j$ for $j\ge1$. Each costs at most
$$
 C m^{-3/2}2^{3j/2}\exp(-c'\sqrt{br}\,2^{j/2})
$$
apart from the fixed small counts already treated. Their sum is $o(m^{-5/2}w)$ since $m/w=\sqrt{br}$. Finally $m^{-5/2}w=b/r^2$. This proves the large-$br$ form and hence (5). At zero absorption $C_0=H(1)/((2\pi)^{3/2}\sigma^3)$ by (15)–(16), giving the stated constants.

The distinction between the two ranges also has a path interpretation. Among arrivals at radius $r$ weighted by absorption, when $br$ has finite limit the conditional $N/r^2$ has limiting density proportional to the integrand of (18). When $br\to\infty$ the conditional $(N-m)/w$ tends to a centered normal law with variance $s_x^2$ along sequences of convergent coefficients. Insert bounded continuous tests in the two sum arguments. The inverse-cube statement alone does not fix the central profile at small radii.

## 7. An absorption identity at every count

The first identity in (6) is the classical optical-depth law. [Irvine (1966), §§Vb–VIa](https://articles.adsabs.harvard.edu/pdf/1966ApJ...144.1140I) gives the rescaling for arbitrary phase functions. [Uesugi and Irvine, p. 133, (A1)–(A2)](https://articles.adsabs.harvard.edu/pdf/1970ApJ...159..127U) display the gamma density explicitly. Their order $k$ counts collisions, so $k=N-1$ here. We recall the argument to keep track of the crossing convention and the area change at a fixed detector.

With the **full** $n$ lengths, conditioning on $N=n$ only restricts the directions and the proportions $E_j/\sum E_i$. Scaling all lengths by a common factor preserves every sign test. The sum remains gamma with shape $n$ and rate one by the independent gamma and simplex decomposition. The unused portion past the plane is, conditional on the preceding history and crossing direction and on crossing, an independent rate-one exponential by memorylessness. Dividing the Laplace transforms proves the first assertion of (6).

For the second identity, integrate out the last length by its crossing probability. The combined weight for the path up to the plane is $\exp[-(1+a)S]$ times $n-1$ length differentials and the angular law. Substitute $E_i'=(1+a)E_i$ for those $n-1$ lengths. All signs remain unchanged and the crossing position scales by $1+a$. The Jacobian and the two-dimensional area change give the exponent $3-n$ in (6).

In the flight convention of [Zeller and Cordery, §2 and (12)](https://arxiv.org/abs/2608.28940v1), the ratio of the count-conditional expectation to $(1+a)^{-n}$ is exactly $1+a$ at every count. It cannot grow without bound in $n$. In particular the conditional mean and variance of $S$ are both $n-1$. This correction does not extend to a fixed exit bin because (6) also moves the bin. Nor does it diagnose how any recorded Monte Carlo table was produced. The equivalent optical-depth change with a count of scattering **events** is classical and explicitly described in [the finite-slab paper, §3.2](https://arxiv.org/abs/2607.00290v3). There are $n-1$ completed scattering events before the crossing under our indexing.

### 7.1. A different error at a fixed receiver

A count shortcut can simultaneously underestimate total return and greatly overestimate distant return. Put $D=1+a$. Giving each exit the weight $D^{-N}$ instead of $e^{-aS}$ yields, exactly,
$$
 \widehat p_a(r)=\sum_n D^{-n}p_{0,n}(r)=D^{-3}p_a(r/D)
$$
by (6). Integrating over the exit plane gives the ratio $1/D$ of total weights. However, at a fixed radius the local ratio satisfies, uniformly on the absorption interval of Theorem 2,
$$
 \frac{\widehat p_a(r)}{p_a(r)}
 \sim\frac{1+b r/(D s_x^2)}{1+b r/s_x^2}
      \exp\left(\frac{a\kappa r}{D}\right).
$$
Indeed $r/D$ tends to infinity uniformly, so use (5) twice. For every fixed $a>0$ the ratio grows exponentially. For $a\to0$ and $r\to\infty$ with $r a^{3/2}\to x<\infty$ it tends to $\exp(\sqrt{2}\,x/\sigma)$. This is a second distance scale, well beyond the ordinary screening scale $a^{-1/2}$. The ratio concerns small signals there. The calculation applies specifically to the per-flight factor $1/(1+a)$ in §2 of the August paper. The exponential shortcut $e^{-aN}$ instead amounts to substituting $e^a-1$ for $a$ in the formula for $\widehat p_a$.

## 8. A sampling identity without return-time rejection

Here is a separate finite-count check on the scaling argument. Take a stationary free chain of $n\ge2$ flights with first direction uniform, displacements $E_i U_i$ and sum $W$. Pick $e$ uniformly on the unit circle perpendicular to $W$. Project onto $e$. Among the $n$ partial sums starting with zero and excluding the final sum, find the unique minimum. Read the flights cyclically starting immediately after it. Write $i,j,l$ for the first, second and last indices in this order. Put $\mu=e\cdot U_i>0$, $q=-e\cdot U_l>0$. Replace the first vector by $\mu E_i e$, keep the rest, and use $e$ as the inward normal. The path now has normal incidence. Its length is $\sum E_k-(1-\mu)E_i$ and its transverse crossing point is $W-E_i(U_i-\mu e)$.

For any bounded measurable observable $F$ of the path up to the plane, invariant under joint rotations or evaluated in a uniformly rotated frame with this normal, the formula is
$$
 \begin{aligned}
 n\,\mathbb E_{e_3}[F\,1_{\{N=n\}}]&=\mathbb E[\omega F_{\rm rotated}],\\
 \omega&=\frac{E_i q}{|W|}
 \frac{k(U_n,U_1)\,k(e,U_j)}{k(U_l,U_i)\,k(U_i,U_j)} .
 \end{aligned}
 \tag{19}
$$
The numerator $k(U_n,U_1)$ uses the **original** order. It may also be replaced by the harmonic mean of $k(U_b,U_{b+1})$ around the full cycle, allowing $U_{n+1}=U_1$.

To prove the formula, average the desired plane direction uniformly by rotational invariance. Given the free path, the scalar product of that direction and $W$ has density $1/(2|W|)$ at zero and the conditional direction is uniform on the perpendicular circle. This realizes the pinned-depth integral. Precisely, one can integrate on the level surface $e\cdot W=0$ by the coarea formula. On this surface its spherical gradient in $e$ has norm $|W|$, while eliminating the last length at a crossing uses derivative $q$. The zero-displacement and partial-tie sets contribute no surface measure because directions and positive lengths have densities and these impose additional independent equalities off collinear sets. For $n=2$, opposite collinear directions and equal lengths also have zero surface measure. Finiteness follows as well from the nonnegative change of variables below with $F=1$.

Insert the missing angular edge $k(U_n,U_1)$. The resulting measure is cyclically invariant. Exactly one cyclic shift has all intermediate projected heights positive. This is the discrete minimum transformation, related to [Vervaat's bridge transformation](https://doi.org/10.1214/aop/1176995155). Thus rotating at the minimum costs the factor $1/n$ for a specified positive ordering. Dividing out the two angular edges incident to the new first direction leaves its uniform angular measure, and multiplying by $k(e,U_j)$ supplies the correct second-direction density. With first projected height $x>0$ held fixed, inserting weight $2E_i$ gives density
$$
 \int_0^1 x t^{-2}e^{-x/t}\,dt=e^{-x}
$$
because a uniform direction has cosine density $1/2$ and the length is $x/t$. Hence the replaced segment is a normal first flight of the desired law. This step can be done after eliminating the last length, so every other height test is unchanged. Finally $q$ converts the pin to a true crossing as in (14). The factors combine to (19), including the case $j=l$ when $n=2$. For the harmonic-mean version, conditional on the unrooted cycle the free chain has cut probabilities proportional to the reciprocals of the missing edge densities. Averaging the closure factor over those probabilities gives the stated replacement. This last conditioning reduces variance for unnormalized observables when finite. No uniform efficiency claim as $g\uparrow1$ follows.

## 9. Computational checks and their limits

Compile the sampler in a temporary copy of the study with `c++ -std=c++17 -O3 paths.cpp -o paths`, then run `python3 check.py` and `python3 challenge.py`. These first two scripts use only the C++ and Python standard libraries and need no input files. The separate angular computation in Section 9.3 uses NumPy and SciPy.

### 9.1. An independent isotropic calculation

When $g=0$ the vertical increments **after** the first are iid symmetric with characteristic function $\varphi(t)=\arctan(t)/t$. Let $T_j$ be their partial sums and $M_j=\max(0,-T_1,\ldots,-T_j)$. Normal incidence and the exponential first length give $\Pr(N>j+1)=h_j=\mathbb E e^{-M_j}$. [Spitzer's identity](https://doi.org/10.1090/S0002-9947-1956-0079851-X), symmetry and Fourier inversion of $e^{-|x|}$ give
$$
 \begin{aligned}
 \sum_{j\ge0}h_j z^j&=\exp\left(\sum_{i\ge1}\frac{z^i}{i}a_i\right),\\
 a_i&=\mathbb E e^{-(-T_i)^+}=\tfrac12+
 \frac1\pi\int_0^{\pi/2}(\theta/\tan\theta)^i\,d\theta.
 \end{aligned}
$$
Thus $h_0=1$, $j h_j=\sum_{i=1}^j a_i h_{j-i}$, and the count probability is $h_{n-2}-h_{n-1}$. This is a different computation from the projection sampler. For example $\Pr(N=2)=(1-\log 2)/2$.

For the asymptotic coefficient, multiply this generating function by $\sqrt{1-z}$ and let $z\uparrow1$. Summation of the logarithm by monotone convergence gives
$$
 H_{\rm Ch}(1)=\exp\left\{-\frac1\pi\int_0^{\pi/2}
 \log(1-\theta/\tan\theta)\,d\theta\right\}.
$$
This is the classical Chandrasekhar function in [d'Eon and McCormick, (52)](https://arxiv.org/abs/1905.07825v1). If (2) has coefficient $c$, then $h_j\sim 2c/\sqrt j$, giving the same generating-function limit $2c\sqrt\pi$ by a Riemann sum. Numerically $H_{\rm Ch}(1)=2.90781053$ and $c=0.82027821$. The notation in (1) uses a different normalization. The finite-count quadrature uses 512 and 1,024 Simpson panels. For the boundary integral we remove $2\log\theta$ analytically and use 1,024 and 2,048 panels. The two grids agree within $10^{-8}$ in the numbers compared. This is a convergence check, without interval certification.

There is also a check that needs no quadrature. If the discard percentage in §2.2 of the March paper refers to the fraction of ordinary launches still inside after 400 flights, the quoted bound below 0.1% cannot hold. For $g=0$, compare a walk with all directions uniform, conditional on a positive first increment. The first height in that walk is $E_1$ times a uniform variable on $(0,1)$, dominated by $E_1$ at normal incidence. Couple all subsequent increments. For the fully isotropic walk Sparre Andersen's formula follows by taking the Laplace parameter to infinity in the same maximum identity, yielding $(1-z)^{-1/2}$ by symmetry. Survival implies a positive first increment, so conditioning on it doubles the probability. Therefore for normal incidence
$$
 \Pr(N>400)\ \ge\ 2\binom{800}{400}/4^{400}\ >\ 0.056 .
$$
The numerical recurrence gives $h_{399}\simeq0.08183$. Neither number measures the fraction of retained bridges in a selected count bin. Censoring after 400 leaves earlier individual count strata unchanged.

### 9.2. Simulations

The estimate of $c_n=n^{3/2}\Pr(N=n)$ is $\sqrt n$ times the mean of (19). Other columns use self-normalized weights. Write $Y=Z_{n/2}/(\sigma\sqrt n)$, and $Q'=-U_{n-1,3}$. The table is for isotropic scattering. Parentheses give one delete-one-block jackknife standard error in the last digits. The first numeric column is the independent calculation.

$$
\begin{array}{r|rr|rrr}
 n&c_n&\widehat c_n&\widehat{\mathbb E Y}&\widehat{\mathbb E Q}&\widehat{\mathbb E Q'}\\ \hline
 4&.55393&.5534(16)&.4081(17)&.6631(7)&.1036(20)\\
 10&.68047&.6791(21)&.5197(16)&.6879(9)&.1860(21)\\
 40&.77843&.7768(21)&.6499(13)&.7040(8)&.2338(17)\\
 200&.81143&.8160(26)&.7330(14)&.7103(7)&.2442(24)\\
 1000&.81849&.8159(36)&.7718(21)&.7105(11)&.2548(28)\\
 5000&.81992&.8217(51)&.7873(17)&.7120(12)&.2505(30)
\end{array}
$$

The target midpoint mean is 0.79788. At 5,000 flights the variance estimate was $0.11345\pm0.00078$ against the limit $0.11338$, and the quarter to midpoint mean ratio was $0.86446\pm0.00274$ against $\sqrt{3}/2$. A parabolic **mean** would give $0.75$. The scaled mean square transverse displacement was $1.995\pm0.011$ against 2. These are midpoint and quarter observations, not maximizations of a noisy profile.

We fixed the main observables and return controls before simulation. The first trial covered $g=0,0.5,0.9$ at counts $2,4,10,40,200,1000$ plus $5000$ at $g=0$. We used 32 separate seed blocks, 6,400 cycles per block through 200 and 3,200 thereafter. We also ran 100,000 ordinary rejection attempts per block and parameter pair through 40. At $g=0.5,n=40$, for example, the scaled midpoint mean was $0.6251\pm0.0032$ by cycling and $0.6202\pm0.0026$ by rejection. At all three anisotropies the two-flight controls integrate $q/(1+q)$ against the actual outgoing angular law. The length tests include its first two centered moments and (6) at $a=0.01$.

After seeing weight concentration at $g=0.9$, we added the harmonic-mean option on the same seeds and the separate previous-flight diagnostic. For example at $n=200,g=0.9$ the raw statistic $(\sum\omega)^2/\sum\omega^2$ was only 14 out of 204,800 cycles, with 23% of total weight in one cycle. Cut averaging raised that statistic to 295. It remained below 300 for every tested count from 4 onward at this anisotropy. We draw no precise convergence conclusions from those estimates. The tests print all cells, including the unstable ones. The largest isotropic count discrepancy was 1.78 estimated standard errors over all seven counts. The replay uses broad numerical tolerances to catch implementation errors. Neither the tolerances nor the quoted jackknife errors are simultaneous confidence guarantees. No inference about a physical material, a measured optical data set, or a rate of convergence in (5) follows from these simulations.

### 9.3. A check by angular quadrature

An independent calculation uses angular transport in a half-space. Run `uv run --python 3.12 transport.py` with the dependencies specified in the file. At zero absorption, approximate the angular average in the harmonic equation $u_3 V_x=(I-K)V$ using Gauss rules on each hemisphere and the zonal Legendre expansion through degree $2M-2$ for $M$ nodes per hemisphere. Add a constant and all decaying exponential modes to $x+\ell_* u_3$, imposing zero trace at $x=0$ in negative directions. Integrating the first flight in these modes gives the boundary law and both angular moments. The following are numerical predictions for the limiting quantities, with $c=\lim n^{3/2}\Pr(N=n)$.

$$
\begin{array}{r|r|rrrr}
 g & M & H(1) & c & \lim\mathbb E Q & \lim\mathbb E Q'\\ \hline
 0 &40&1.678825&0.820278&0.710446&0.250000\\
 0.5 &60&3.374218&1.165773&0.711956&0.550887\\
 0.9 &195&16.963644&2.621047&0.714326&0.695623\\
 0.95 &370&33.950210&3.709225&0.714663&0.706626
\end{array}
$$

The angular means here are conditional on $N=n$. Repeating with four fifths as many nodes changes each entry by less than $10^{-8}$. These limiting values allow a comparison where the stochastic weights in Section 9.2 are unstable. For classical boundary constants see [d'Eon and McCormick, §6 and Table 2](https://arxiv.org/abs/1905.07825v1).

The check extends to positive absorption at $g=0$. Here $D=1+a=\kappa\coth\kappa$, $\nu=\kappa/\sinh\kappa$ and $h=D/\lambda$. Take continuous limits at zero. Subsequent directions are independent with law $\pi/\lambda$. Differentiating $\log\rho(a,t)=\log(\operatorname{arctanh}(t/D)/t)$ gives
$$
 s_z^2=(D/\nu^2-1)/\kappa^2,\qquad
 b=\kappa s_z^2,\qquad s_x^2=2D/\nu^4-2s_z^2-b^2.
$$
In fact $b=\kappa s_z^2$ for all $g$. Allow a three-dimensional tilt vector in §3.1 and differentiate its log Perron root twice in a direction perpendicular to $\kappa e_1$. This yields $s_z^2$ by the same spectral expansion there, and $b/\kappa$ by radial symmetry.

Under the tilted law the mark $m=u_3/\lambda$ is distributed as $\sinh(\kappa U)/\kappa$, with $U$ uniform on $[-1,1]$. To see this, differentiate the probability of $u_3+\kappa m u_1\le Dm$ in $m$. The derivative of the threshold difference contributes $\lambda$, cancelling the tilt, so the density is the ordinary uniform-sphere projection density $1/(2\sqrt{1+\kappa^2m^2})$ on $|m|<1/\nu$. Write $H_a[m]$ for $H_a$ at an incoming direction with this mark. Its first depth is $m$ times a unit exponential. On the circle cut by the projection plane the conditional mean of $\lambda$ under the original uniform law is $D/(1+\kappa^2m^2)$ by the center of the circle. Returning to the measure in $J_a$ gives
$$
 J_a=\frac12\int_0^{1/\nu}\frac{m H_a[m]}{(1+\kappa^2m^2)^{3/2}}\,dm .
$$

The characteristic function of each later depth increment is
$$
 \phi(t)=\frac{1}{\kappa}\int_0^{\tanh\kappa}
       \frac{dv}{1+((t/\kappa)^2-1)v^2},
$$
by $v=\tanh(\kappa U)$. Use Section 9.1 with $e^{-M_j/m}$ and the survival coefficient $\sqrt{2/\pi}H_a[m]/s_z$ of (12) to obtain
$$
 H_a[m]=\frac{s_z}{\sqrt2}
 \exp\left\{-\frac{1}{\pi}\int_0^{\pi/2}
 \log\left(1-\phi(\tan(\theta)/m)\right)d\theta\right\}.
$$
The script compares this calculation of $H_a[1/D]$ and $J_a$ against the angular transport solve, integrating the latter over the original angular coordinates for $J_a$. At $\kappa=0,0.05,0.6,1.2,2$ the methods agree within $3\times10^{-11}$ on the tested grids. At $\kappa=1.2$, for example, $a\simeq0.439445$, $H_a[1/D]\simeq1.482786$, $J_a\simeq0.227514$ and $C_a\simeq0.0262465$. Neither agreement nor grid stability supplies a certified bound on quadrature errors or on the asymptotic remainders.

### 9.4. Formal scope

Five Lean statements check the equivalence of the cyclic minimum and positive cut, uniqueness, the finite reciprocal averaging identity, cancellation of the unused exponential factor, and the strict sign in the paired covariance calculation, using rational arithmetic. The continuum disintegration, probability limits, spectral arguments and optical interpretation are analytic work outside that formal check.
