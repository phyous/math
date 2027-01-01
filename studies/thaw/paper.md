## Abstract

Using the constants printed in Table 1 of Langbert, Apai and Malhotra, we certify a locally attracting periodic orbit at $c=-50$ W m$^{-2}$ and $T_f=275$ K. This orbit does not match the trajectory shown in their Figure 2. Our certificate applies only to the orbit we find. Its period is $15{,}202.880052$ years, with three upward crossings of $273$ K. Evaluating two reference constants from their definitions instead of their rounded entries gives a four-crossing cycle of $20{,}324.244188$ years.

The largest Lyapunov exponent on each orbit is zero. On the first orbit we chose a starting phase and perturbation direction to make a finite-window effect visible. At the published separation and cadence, the exact two-trajectory test gives $-0.72566\pm0.0001$ per million years after five resets and $+0.380013\pm0.0001$ after 25. The positive value is about one hundredth of the largest values in the survey and cannot by itself explain them.

## Which climate, which test?

[Langbert, Apai and Malhotra, §§2–3, Table 1 and Figure 2](https://arxiv.org/abs/2607.12972v1) study a model in which ice can amplify cooling by reflecting more sunlight. A further feedback can act near the same temperature. How well does a positive estimate over a finite time distinguish chaos from motion along a stable cycle in this model? We consider the parameters given for the 275 K example with the constants printed in Table 1.

The forcing is constant. Take stellar flux $S=S_0=1365$ W m$^{-2}$, fourth feedback strength $c=-50$ W m$^{-2}$ and volcanic outgassing $V/W_0=1$. We use a Julian year of 31,557,600 seconds and the natural logarithm. With temperature $T$ in kelvin, carbon dioxide partial pressure $P$ in bar and feedback $f$, define
$$
 x=(T-273)/5,\qquad y=\log(P/0.0003),\qquad z=f,\qquad
 w(x)=\tfrac12+\arctan(x)/\pi .
$$
The albedo is $0.6-0.4w$ and the weathering coefficient is $70w$ bar per billion years, as in [Langbert and Apai, Appendix A, (A1)–(A2)](https://arxiv.org/abs/2602.10369v1). The three equations in the first source become $\dot X=F(X)$ for $X=(x,y,z)$, in years,
$$
\begin{aligned}
 \dot x&=0.0315576\left[136.5(1+w)-\tfrac{1365}4(1-\alpha_0)-11(x-3)+8y-50z\right],\\
 \dot y&=\frac{V}{300000}e^{-y}
       -\frac{70}{300000}w\exp((x-3-y)/2),\\
 \dot z&=0.001\left[\tanh((x-0.4)/2)-z\right].
\end{aligned} \tag{1}
$$
The $300000$ comes from $10^9$ times the reference pressure. We compare two conventions.

* **Table** uses $\alpha_0=0.241$ and $V=62.831$ literally.
* **Reference** evaluates both at the reference temperature of 288 K. It uses $\alpha_0=0.6-0.4w(3)\simeq0.240966553$ and $V=70w(3)\simeq62.83085324$.

Both reference values round to the entries in Table 1. Using the unrounded values changes the vector field. We use the reference convention only as a check on sensitivity to this choice.

**Scope of the comparison.** For the table convention, $\gamma_f=10^{-3}$ per year. On our certified orbit the minimum and maximum of $\log_{10}(P/\mathrm{bar})$ round to $-3.22$ and $-3.06$. Those of $f$ round to $-0.81$ and $0.23$. We did not reproduce the 275 K trajectory in Figure 2 (p. 7). The lower-right panel displays a visibly wider pressure range and its labeled feedback ticks run from $-0.4$ to $0.2$. We use the figure only to identify the comparison. The certificate establishes neither the dynamics of the trajectory in that panel nor which numerical settings produced it. Other attractors could coexist at the same parameters.

Let $\phi_t$ denote the exact flow. We measure displacements in the source's transformed variables $(T,\log P,f)$ with the Euclidean norm. Thus in (1) use
$$
 |v|_*^2=25v_x^2+v_y^2+v_z^2.
$$
At the start of each interval the displacement has length $d_0=10^{-8}$. Advance the two points for $\Delta=500000$ years and write $d_i$ for the separation. Restore the length to $d_0$ by multiplying the new displacement by $d_0/d_i$, keeping the reference point fixed. Equation (9) of the first source, expressed per million years, is
$$
 \widehat\lambda_N=\frac2N\log\prod_{i=1}^N\frac{d_i}{d_0}. \tag{2}
$$
The source requires at least five successful intervals and uses up to 25. We evaluate both lengths on the same trajectory. The source removes a long transient. The authors report that the sign and overall magnitude of their estimates were insensitive to moderate changes in $d_0$, $\Delta t$, integration duration and random initial conditions (§2.3, p. 6). They do not report a test of solver tolerance. For an orbit we can put the end of the transient at any chosen phase by starting earlier on the orbit.

## Results

**Theorem 1.** In each convention (1) has an attracting periodic orbit with the following properties. The first-return section is $x=0$ with $\dot x>0$. Derivatives use coordinates $(y,z)$. The derivative norm bound is for the entire indicated return, starting near the first crossing listed below.

| Convention | Upward crossings per primitive period | Period in years, error below $10^{-6}$ | Maximum absolute row sum of the return derivative |
|---|---:|---:|---:|
| Table | 3 | 15202.880052 | $<0.58$ |
| Reference | 4 | 20324.244188 | $<0.19$ |

The following rounded pressure and feedback values locate the crossings in order. The check uses higher precision.

| Convention | Pressure in millibars | Feedback | Years to next crossing |
|---|---:|---:|---:|
| Table | 0.850387855 | −0.782446544 | 5174.796115 |
| Table | 0.859601974 | −0.782590028 | 5129.905531 |
| Table | 0.862745509 | −0.783062957 | 4898.178406 |
| Reference | 0.860466256 | −0.782269449 | 5129.200396 |
| Reference | 0.863602752 | −0.783044012 | 5150.507374 |
| Reference | 0.866510173 | −0.782989913 | 4831.884317 |
| Reference | 0.849002793 | −0.783793464 | 5212.652101 |

An autonomous flow has a neutral direction on a periodic orbit because $D\phi_t(X)F(X)=F(\phi_t(X))$. The largest exponent on either orbit is exactly zero. For an infinitesimal perturbation along the flow, the product in (2) telescopes to the ratio of the final and initial speeds. Consequently the time of starting the test matters even after the transient.

**Theorem 2.** With phase uniform in elapsed time on each orbit, the following intervals enclose the fraction of phases giving a positive infinitesimal tangent estimate. The last column is a lower bound on the fraction where this estimate exceeds $0.1$ per million years.

| Convention | $N$ | Positive | Above $0.1$ |
|---|---:|---:|---:|
| Table | 5 | 34.3–34.7% | 33.8% |
| Table | 25 | 62.4–62.7% | 47.8% |
| Reference | 5 | 21.4–22.2% | 16.9% |
| Reference | 25 | 25.2–25.7% | 17.8% |

These are measures of phases, with a specified perturbation direction. They do not estimate frequencies under the survey's sampling scheme.

The next result uses **finite displacements**. We take the table orbit and measure from the third crossing in the list. Advance exactly $1672.29835421088353092$ years to reach $X_*$. This is about year 11977 from the first crossing. We chose a direction close to the flow and selected the phase by a numerical scan to make the sign effect visible before enclosing it. Set
$$
 \mathcal B=X_*+\left([-2^{-43},2^{-43}]
          \times[-2^{-54},2^{-54}]\times[-2^{-54},2^{-54}]\right).
$$
This small box contains the decimal point
$$
 X_d=(-4.9369833165999277011,\ 0.77576914747510811470,\ -0.40829385614910341754).
 \tag{3}
$$
Its temperature is about 248.32 K. Write $Eq=(0,q_1,q_2)^\top$.

**Theorem 3.** Every reference point $X\in\mathcal B$ converges to the table cycle up to a phase shift and has largest exponent zero. Start the two-trajectory experiment at any of these points, in direction $F(X)+Eq$ with $|q_1|,|q_2|\le 2^{-37}$, normalized to $d_0$. The finite procedure (2) gives, in inverse million years,
$$
 \widehat\lambda_5=-0.72566\pm0.0001,\qquad
 \widehat\lambda_{25}=+0.380013\pm0.0001. \tag{4}
$$
This includes the tangent direction $q=0$ at the orbit itself. The reference and measured trajectories stay in the source's admissible domain throughout the respective experiments. The limits on $q$ and the size of $\mathcal B$ are certification margins. No estimate of the full basin size is implied.

### A numerical control with a known answer

For comparison we used SciPy's backward differentiation formula (BDF) solver on the original variables in kelvin, bar and feedback units, starting the measurement at (3) with $q=0$. The reset takes place in $(T,\log P,f)$. One implementation advances the two three-dimensional states separately, each with its own adaptive steps. A second advances all six variables in one call per interval. Both use relative tolerance $\epsilon$ and absolute tolerances $\epsilon(0.01,10^{-6},10^{-4})$ for each triple. No analytic Jacobian was supplied. On one double-precision run the five-interval results were

| Relative tolerance | Separate steps | Shared steps |
|---|---:|---:|
| $10^{-6}$ | $+31.756$ | $+4.292$ |
| $10^{-10}$ | $+15.980$ | $-0.740$ |

The exact value for this test is negative by (4). At $10^{-6}$ with separate steps the very first interval ended with a separation of about $0.00576$ from an initial $10^{-8}$. In an experiment on such a small difference, controlling error relative to the values of the state variables leaves considerable room for error in the separation. The estimates depend on the numerical implementation, and shared steps alone do not guarantee accuracy. The comparison includes roundoff in forming the initial displacement, in converting the pressure and at every reset. Even the initial floating-point addition can put the realized direction outside the narrow certified cone. Formula (4) refers to the specified experiment before numerical rounding. No part of the discrepancy is attributed exclusively to the integrator.

In this five-reset control, one numerical implementation produced a value comparable to the largest estimates of $30$–$40$ per million years reported in §4 of the source. The comparison includes initialization, integration and rounding at resets. We do not know whether numerical error affected the survey. The paper does not state the solver tolerances, whether the two trajectories shared integration steps, or the specific initial states and perturbation directions needed to replay those estimates. Figure 2 also uses longer integration times than our windows. This control gives a benchmark for implementations of (2).

## Proof of the cycles

The proof uses outward enclosures in the accompanying program. We describe the inequalities so a different integration method could check them. All times used as step sizes or within a step below are in years.

### Taylor and derivative enclosures

Let $T_j(X)$ be the normalized time Taylor coefficients of $\phi_t(X)$ at zero. The program computes $T_0=X$ and, for $m\ge1$,
$$
 mT_m=[t^{m-1}]F\left(\sum_{j<m}T_jt^j\right).
$$
For $M_j=DT_j$ and the analogous series $J_i$ of $DF$ along the solution,
$$
 M_0=I,\qquad mM_m=\sum_{i=0}^{m-1}J_iM_{m-1-i}.
$$
For clarity, with $g=(70/300000)e^{(x-3-y)/2}$, $r=(V/300000)e^{-y}$, $b=\tanh((x-0.4)/2)$ and $s=0.0315576$, the Jacobian is
$$
 DF=
 \begin{pmatrix}
 s(136.5w'-11)&8s&-50s\\
 -g(w'+w/2)&gw/2-r&0\\
 0.0005(1-b^2)&0&-0.001
 \end{pmatrix}.
$$

On an initial box $A$ form the order $l=23$ polynomials $T(t),M(t)$ by interval evaluation. Propose tubes $U,W$ by evaluating them for $0\le t\le h$ and padding every entry by $2^{-91}$ and $2^{-77}$ respectively. Compute
$$
 R=T_{l+1}(U),\qquad S=M_{l+1}(U)W.
$$
Accept only if every entry of $h^{l+1}R$ and $h^{l+1}S$ has absolute value strictly below its padding. Up to a hypothetical first exit from the tubes, the time Taylor remainders are bounded entrywise by
$$
 t^{l+1}R,\qquad t^{l+1}S .
$$
These are interval inclusions with signs retained. For the derivative remainder, the coefficient at intermediate time $u$ is $DT_{l+1}(\phi_u(X))D\phi_u(X)$ by composition of flows. The strict bounds preclude a first exit and ensure existence through the step. The same argument bounds the velocity using $T'(t)+(l+1)t^lR$. Every accepted tube lies in $-14<x<25$, $-5<y<12$, $-1<z<1$, strictly within the source's $200$–$400$ K and $10^{-6}$–$1000$ bar bounds.

For the extrema of the table orbit we also evaluate $(\log(0.0003)+y)/\log 10$ and $z$ on every accepted tube. All four bounds use strict inequalities. Pressure in these logarithmic units stays between $-3.225$ and $-3.055$, and feedback stays between $-0.815$ and $0.235$. For the reverse bounds we check starting boxes of accepted steps on each flight, including only points reached before the next section crossing. Some box has its entire log pressure below $-3.215$ and another has it above $-3.065$. The corresponding feedback witnesses are below $-0.805$ and above $0.225$. This proves the rounded extrema without assuming that any grid point is an extremum.

The number of steps makes overestimation in repeated box mappings important. We use moving coordinates, a form of Lohner's method. For background on the Taylor and wrapping arguments see [Szczelina and Zgliczyński, §§3.1, 3.5–3.6](https://arxiv.org/abs/2206.13873). At a grid point enclose the solution family by
$$
 c+G(e+D\delta)
$$
where $c$ is a numerical center, $G$ an invertible frame, $e$ the enclosed error for the trajectory of the initial center, $D$ the enclosed derivative in this frame with respect to the two original section coordinates, and $\delta$ the initial centered square. This representation follows from the mean value theorem. Initially $e=0$, $D=G^{-1}E$. The initial box $A$ for each step contains both $c$ and this whole enclosure. In the table case it is enlarged further for the finite experiment below.

Enclose the image of $c$ by $C$ using its own polynomial and the same remainder, and enclose the derivative of the step on $A$ by $K$. For the next center $c'$ and frame $G'$, set
$$
 B=(G')^{-1}KG,\qquad
 e'=(G')^{-1}(C-c')+Be,\qquad D'=BD.
$$
The mean value theorem applies to the segment between $c$ and the true central state. The chain rule gives the derivative update. The frames approximately follow the velocity and a second transported vector. We use their interval inverses, without assuming numerical orthogonality.

### Return map

Let $F_x$ denote the first component of the vector field. At every step whose tube meets $x=0$, check a strict common sign for $F_x$ on its intersection with that plane. Thus there is at most one crossing per step. Signs at the endpoints of the solution family, starting with the initial upward crossing, identify the first subsequent upward crossing. In the final step bracket its time separately for the center and for the full initial square. Two strict opposite endpoint signs certify each bracket. At a candidate time $u$, the state is enclosed by the central flow plus $K(u)G(e+D\delta)$, with $K(u)$ the step derivative enclosure. For the center set $\delta=0$.

The derivative of the return on the section is enclosed by
$$
 E^\top\left(I-\frac{F e_x^\top}{F_x}\right)K(u)G D,
 \tag{5}
$$
where $e_x=(1,0,0)^\top$ and $F$ is evaluated on the crossing enclosure. Differentiating the scalar event equation gives the correction to fixed-time transport in (5).

The initial section square has radius $r_0=2^{-60}$ in each coordinate and the later ones have radius $16r_0$. The code centers them using the listed pressures and feedbacks at higher precision, taking the dyadic midpoint after conversion to $y$. Write $b_j$ for the enclosed image error from center $j$ to center $j+1$ and $D_j$ for (5) over that whole square. Starting with $a=0$, $H=I$, update
$$
 a\gets b_j+D_j a,\qquad H\gets D_jH .
$$
The cumulative image relative to its new center is enclosed by $a+H[-r_0,r_0]^2$. Every intermediate image fits in its next square. The final images lie strictly inside the initial square in both cases. Their derivative row sums are bounded as in Theorem 1. The two traces of the full return derivative lie within $0.001$ of $-0.4169$ and $+0.08344$, respectively. Banach's contraction theorem gives a fixed point in each initial square. The successive distinct section squares and the crossing checks give the primitive periods. The derivative bound implies local attraction on the section and hence attraction to the orbit in the flow. This proves Theorem 1.

### Time fractions

For a point on either orbit put $v(t)=|F(\phi_t(X))|_*$. The product of ideal tangent growth factors through $N$ resets equals $v(t+N\Delta)/v(t)$. To check Theorem 2 we bound $v^2$ over each step by the velocity polynomial above. Reduce $N\Delta$ modulo the enclosed period and compare each step with every step that its shifted time interval can meet on two copies of the orbit. Count the source step as positive or negative only when the comparison is strict throughout. For the last column test against $e^{N/10}$ times the initial squared speed. Sum the enclosed lengths and divide by the period. Undecided intervals are included in the upper bound and excluded from the lower. No uniform sampling approximation enters.

## Proof of the finite test

A direct enclosure of two states for 12.5 million years would have to resolve a small difference after many fast transitions. We separate the displacement into a time shift and a much smaller residual. Only that residual requires long-time transport.

### Fixed-time transport along a period

Write $\mathcal T$ for the table period. Lay out the 26 sampling phases $X_*,\phi_\Delta(X_*),\ldots,\phi_{25\Delta}(X_*)$ in cyclic **time order** along the periodic orbit. Call these marked times cuts. The code certifies their order and which integration step contains each. Specifically, let $\tau$ be the elapsed time to $X_*$ from the first upward crossing. Bracket
$$
 \tau+j\Delta-k_j\mathcal T,\qquad 0\le j\le25
$$
inside disjoint intervals of radius $2^{-26}$ years strictly inside $(0,\mathcal T)$, with integer $k_j$. This is checked using the flight times and the specified offset into flight three. The brackets would also cover the choice $\tau=11977$. A separate evaluation at the exact offset proves inclusion of (3) and of the binary floating-point initialization in transformed coordinates in $\mathcal B$. The computed image of the initial square fits within radius $2^{-61}$ at the beginning of flight three. We use that smaller radius for this separate evaluation.

In the table calculation every step starts with extra axis radii
$$
 \epsilon=(2^{-33},2^{-42},2^{-42})^\top
$$
added **before** computing the derivative and the Taylor remainder. Thus each fixed-time derivative enclosure applies to all points within these radii of the periodic orbit at that grid time. A grid time is a step boundary on the true periodic trajectory. At a section crossing the last step is taken only through the enclosed crossing time **of the periodic orbit**. All nearby trajectories are advanced by that same time here. Formula (5) would be inappropriate in this computation.

For each cut $i$ the code constructs two matrices.

* $K_i$ encloses the fixed-time derivative to the next cut in cyclic order.
* $L_i$ bounds entrywise in absolute value the derivative from the cut to every intervening grid time. This includes going **back** to the beginning of its containing step and going forward through the beginning of the step containing the next cut.

For example, if the cut is $s$ into a step of length $h$, transport back uses the inverse of the partial derivative enclosure $K(s)$, and transport to the end uses $K(h)K(s)^{-1}$. The last partial step uses the derivative up to the next cut. Matrix products at interior steps use the moving frames of the first proof. The code takes componentwise maxima of absolute derivative bounds in state coordinates $(x,y,z)$ to obtain $L_i$.

These bounds are initially conditional on staying in the enlarged grid boxes. For a family starting along a line segment from a known trajectory, use continuation in the segment parameter. As long as the grid bounds hold, all required flows and derivatives exist by the step checks. The short backward path within the first step continues by local invertibility of the smooth flow. Its endpoint cannot leave the enlarged initial box if the inverse derivative bound keeps the displacement strictly inside. Equivalently one can continue the preimage along the segment from the unperturbed preimage, using compactness of the grid box and invertibility up to a putative first exit. We give strict margins for all grid and cut bounds below. Integrating the derivative along the segment then precludes a first exit. This argument applies on each finite horizon.

### Uniform control over arbitrarily many periods

At a cut use a frame $C_i(Y)$ whose first column is $F(Y)$ at the actual trajectory point and whose other two columns are fixed. The latter are chosen from approximate eigenvectors of a numerical one-period matrix for convenience. The proof only needs verified invertibility and the resulting interval estimates. Enclose the frames and inverses on the cut enclosures enlarged by $2^{-26}$ in each state coordinate. If $i'$ is the next cut, enclose
$$
 B_i=C_{i'}(Y')^{-1}K_i C_i(Y).
$$
Here and below such formulas denote interval inclusions when an input is an enclosure. Set the first column of $B_i$ exactly to $(1,0,0)^\top$. This is valid identically, even on perturbed trajectories, by the velocity transport identity. The frame must follow the actual point for this step.

At cut zero, corresponding to $X_*$, let $W$ be the product of these matrices around one period. Write $|M|$ for a componentwise absolute upper bound. Set
$$
 \begin{pmatrix}p\\u\\v\end{pmatrix}
 =|C_0^{-1}|
 \begin{pmatrix}2^{-43}\\2^{-54}\\2^{-54}\end{pmatrix},
 \qquad
 \begin{pmatrix}q\\d\\e\end{pmatrix}
 =|W|\begin{pmatrix}0\\u\\v\end{pmatrix}.
$$
The program checks $2d<u$ and $2e<v$. Thus for the derivative along a segment from $X_*$ to any point of $\mathcal B$, the last two components in the moving frame after $j$ periods are bounded by $2^{-j}(u,v)$. The first changes by at most $2^{-j}q$ over the next period. Consequently $(p+2q,u,v)$ bounds the three absolute components at every return to cut zero, with $p+2q<10^{-10}$.

Index the cuts temporarily in cyclic order from cut zero. For each subsequent cut within a period, multiply this envelope by the absolute bound on $C_i B_{i-1}\cdots B_0$ in cyclic order. The resulting vector is smaller than $2^{-36}$ in each coordinate. Multiplication by $L_i$ gives less than $3\epsilon/5$ at grid times. These are the strict margins needed above. In particular the derivative estimates hold for the entire family for all positive time.

To see convergence, parameterize the initial segment by $s\in[0,1]$ and denote its images after $j$ periods by $Y_j(s)$. Then
$$
 Y'_j(s)=b_j(s)F(Y_j(s))+O(2^{-j})
$$
uniformly. The first components $b_j$ converge uniformly by the summable increment bound. Put $a_j(s)=\int_0^s b_j(r)\,dr$. The derivative of $\phi_{-a_j(s)}(Y_j(s))$ is $O(2^{-j})$ by velocity transport, since the small time shifts have uniformly bounded derivatives. At $s=0$ this curve starts at $X_*$. Hence $Y_j(1)$ tends to the orbit at a fixed phase, with convergence also between successive periods by continuous dependence. The block bounds likewise give uniformly bounded full derivatives along each trajectory, since the transverse block contracts in a weighted maximum norm and the first row has summable contributions from it. Within a period the bounds follow by smoothness on the common compact tube over a fixed duration. The transported velocity stays bounded away from zero asymptotically by convergence to the cycle. Thus the largest Lyapunov exponent is zero.

### A half-million years with one small residual

Let $X$ now be the reference point at an observed phase, $X'=\phi_\Delta(X)$ and $v$ the current normalized displacement. Represent it as
$$
 v=\ell(F(X)+Eq),\qquad \ell=d_0/|F(X)+Eq|_*.
$$
Here $q$ is again a two-vector, unrelated to the scalar bound in the previous paragraph. First undo the time shift $\ell$ on the perturbed point. Taylor's theorem and the mean value theorem give
$$
 \phi_{-\ell}(X+v)=X+\ell r,\qquad
 r\in H_-\left(Eq-\tfrac12\ell A\right), \tag{6}
$$
where $A$ encloses the acceleration $DF\,F$ along the short arc from $X$, and $H_-$ encloses the derivative of the backward flow over $\ell$ on the segment between $X+v$ and $\phi_\ell(X)$. The cancellation uses $\phi_{-\ell}(\phi_\ell(X))=X$.

Let $M$ enclose the derivative of the full fixed-time flow over $\Delta$ for the segment from $X$ to $X+\ell r$. Restore the shift after this transport. With $A'$ and $H_+$ the analogous short-time acceleration and forward derivative at the other end, the new displacement before normalization satisfies
$$
 v_{\rm out}=\ell(F(X')+g),\qquad
 g\in \tfrac12\ell A'+H_+M r. \tag{7}
$$
This step advances the actual perturbed point for exactly $\Delta$ by the flow law. The restored forward arc starts within the verified margin of $X'$.

For a short arc at either end, enclose the state by the reference enclosure padded by $w=2^{-20}$ in each coordinate. On that tube the program checks $|\ell F|<w/2$ and, with $J=DF$ on the tube,
$$
 |\ell J(I+[-2^{-12},2^{-12}]^{3\times3})|<2^{-12}
$$
entrywise. These are first-exit bounds for the state and its derivative by integration. All short-arc starting points lie inside the half-width. The signed derivative enclosure is $I\pm\ell J(I+[-2^{-12},2^{-12}]^{3\times3})$ with the appropriate sign. The reference enclosure includes the $2^{-36}$ allowance proved above.

Form $M$ from the $B_i$ products, multiplying first by the initial inverse frame and last by the terminal frame. From phase $j$ to phase $j+1$ the cyclic order wraps $k_{j+1}-k_j$ times, either 32 or 33 times. At every intermediate cut multiply the absolute derivative bound to that cut by $|\ell r|$. The result is below $2^{-27}$ entrywise, including the final cut. Multiplying each cut bound by its $L_i$ gives grid displacements below $\epsilon/3$. Together with the reference margins $2^{-36}$ and $3\epsilon/5$, these are strictly within the frame and step domains. The segment continuation argument therefore applies to the residual. The actual perturbed path follows this transported trajectory with the time shift, including the final short arc.

Finally write
$$
 (a,b_1,b_2)^\top=[F(X'),E]^{-1}g,\qquad
 \beta=1+a,\qquad q'=(b_1,b_2)^\top/\beta.
$$
Every $\beta$ is checked positive. The outgoing displacement is $\ell\beta(F(X')+Eq')$, so renormalization simply keeps $q'$ and recomputes $\ell$. The growth product through $N$ steps is exactly
$$
 \left(\prod_{j=1}^N\beta_j\right)
 \frac{|F(X_N)+Eq_N|_*}{|F(X_0)+Eq_0|_*}.
$$
Its enclosures are near $0.162977$ after five and $115.603$ after 25 intervals. Applying (2) with outward bounds gives (4). This proves Theorem 3.

## Interpretation and replication

The main distinction is between motion along a cycle and expansion away from it. The former alone produces an apparent finite growth rate because the climate evolves slowly during much of a cycle and rapidly during short transitions. A return map factors out the time shift. For a candidate periodic trajectory the section multipliers and a check of recurrence provide useful controls alongside the finite estimate.

[Niu, §5, Table 1 on p. 8 and the recommendations on p. 15](https://arxiv.org/abs/2607.22475) already reports small positive two-trajectory estimates on regular orbits of forced oscillators. Niu also reports a false positive of the 0–1 test (p. 12). Here the additional result is a certificate for the planetary model. It covers the local return maps, the finite-separation experiment in a specified neighborhood and the sign at two window lengths. It gives no estimate of how often the effect occurs in a parameter survey.

Run **uv run --python 3.12 check.py** for the proof and append **--bdf** for a separate run of the empirical comparison. The proof uses 150-bit Arb balls via python-flint. Numerical guesses for centers, step sizes, cuts and frames are checked by inclusions or inequalities. The empirical comparison depends on floating-point arithmetic and adaptive decisions and may give different values on other systems. The Lean file checks the event projection, finite rescaling, product cancellation and two inequalities for repeated transport. It does not formalize the differential equations or the interval computation.

## Sources

* C. Langbert, D. Apai and R. Malhotra. [When Stabilizing Feedbacks Wreak Havoc in Habitable Planets](https://arxiv.org/abs/2607.12972v1), especially Table 1, §§2.1 and 2.3, Eq. (9), §3.1, Figure 2 and §4. [Journal record](https://doi.org/10.3847/2041-8213/ae8a43). The benchmark and section numbers here use the preprint.
* C. Langbert and D. Apai. [Not Earth-like Yet Temperate?](https://arxiv.org/abs/2602.10369v1), Appendix A and Table 2.
* R. Szczelina and P. Zgliczyński. [High-order Lohner-type algorithm for rigorous computation of Poincaré maps in systems of delay differential equations with several delays](https://arxiv.org/abs/2206.13873), §§3.1, 3.5–3.6.
* K. Niu. [On the alleged chaos in periodically forced traveling-wave reductions of fractional WBBM models](https://arxiv.org/abs/2607.22475), §5 and pp. 8, 12, 15.
