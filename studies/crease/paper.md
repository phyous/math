## Abstract

A minimum over rays can first develop a crease when its generating function loses convexity at a single point. How accurately can one measure the integrated jump in the gradient from values alone? For a two-dimensional observation window, a quartic birth and bounded $C^k$ generating functions, $k\ge5$, we obtain the sharp worst-case errors
$$
 N^{-(k-2)/4}+\eta^{(k-2)/k}
 \qquad\text{and}\qquad
 N^{-(k-1)}+\eta^{(k-2)/k}
$$
up to constant factors, with $N$ measurements of absolute precision $\eta$. The first rate allows optimal placements fixed in advance. The second permits each location to depend on earlier readings. In contrast, distinguishing no crease from an integrated jump of at least $\tau$ takes only order $\log\log(1/\tau)$ sequential queries at adequate precision. All three statements also hold for the mass captured in a newly formed shock in the planar geometrical adhesion model. One motivation is the coefficient of event horizon area growth in *Vacuum gravitational collapse VI*. That interpretation depends on the proposed spacetime construction. The inverse results concern generating functions, without any assumption about Einstein evolution.

## 1. Two physical questions

In [OpenAI, *Vacuum gravitational collapse VI*, §1.2 and §§19.9.3–19.10](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-VI-Black-hole-formation-and-the-concealment-of-vacuum-singularities-December-30-2026/paper.pdf), a late incoming wave controls the first appearance of a black hole. The **last cut** records the last Bondi time in each direction. At the proposed formation threshold its gradient is still continuous. Just beyond, two arrival times tie on an arc $\Gamma$. The cut $f$ has two different slopes there. In the round sky metric $g$, put
$$
 J=\int_\Gamma |[df]|_g\,d\ell_g.
 \tag{1}
$$
Set $J=0$ if the arc is absent. According to (19.36) of that paper, horizon sections at large inverse conformal radius $R$ then have area $RJ(1+o(1))$ on the newly formed side. Its Propositions 19.21 and 19.22 derive detailed laws from the ordinary and distributional Hessians of fully known cuts. They include a linear onset in the wave parameter. These geometric results and the local generating description are the source's contributions.

Here the observer gets only finitely many **values** of one cut. In particular no Hessian, jump locations, calibration from neighboring cuts or map from pulse strength to shape is supplied. The question makes sense for numerical extraction from an angular grid. No claim is made that a telescope could read the last cut of such a spacetime. We have not independently verified the spacetime construction. The upper bounds below apply whenever its local description (19.21)–(19.24) holds with the stated uniform bounds. The indistinguishable examples are optical models. We do not realize them by vacuum initial data.

A second question uses an established model of the cosmic web. In two dimensions a shock can first appear as a short line that captures a positive area of initial material. How much mass is on the shock if we know only a sample of the final velocity potential? [Frisch, Bec and Villone, (33)–(36) and Fig. 4](https://arxiv.org/abs/cond-mat/9912110) already give the quartic preshock description and an elliptical example. [Valageas and Bernardeau, §II.B, (13)–(22)](https://arxiv.org/abs/1009.1974) specify the geometrical adhesion rule for assigning mass. This prescription matters because the velocity field alone does not select a unique dynamical law for mass on multidimensional shocks. Section 8 obtains matching recovery bounds **within that prescription**.

## 2. What is known to the observer

On a known coordinate window $(s,v)\in[-1,1]^2$ the data are noisy values of
$$
 f(s,v)=\min_{p\in[-2,2]}\{\Phi(p,v)+sp\}.
 \tag{2}
$$
The coordinate $s$ is transverse to the possible crease, whose inclination and position are unknown. Write $A=\Phi_{pp}$ and $a=-\min A$. Thus $a$ is signed. A crease occurs for $a>0$.

Here are concrete uniform hypotheses to fix the class and the constants. The same upper bounds hold on fixed smaller or larger coordinate boxes with uniform positive margins of these kinds.

* The generating function $\Phi$ on $[-2,2]\times[-1,1]$ has continuous partial derivatives through order $k$, all bounded by $10^3$ including order zero. The Hessian of $A$ in **both** variables lies between $I$ and $8I$.
* The minimum of $A$ is at $c$ with $|c|<1/8$, with $|a|\le a_0$ for a sufficiently small fixed $a_0>0$. In the disk $|z|\le1/2$ of points $z=(p,v)$ we have $|\Phi_p|\le3/4$. At $p=\pm2$ require $\pm\Phi_p(\pm2,v)\ge2$. These last margins make the stationary angles we need observable and prevent boundary minima.
* The metric $g$ in (1) is known, positive definite and $C^1$ on the window. It may, for instance, come from a fixed smooth chart on the sphere.

A translation, fixed rescaling or reduction to a small neighborhood changes constants. More generally, the proof uses fixed positive upper and lower Hessian bounds, finite derivative bounds and space around the possible birth points to take local samples. Such bounds arise locally from a strict nondegenerate minimum of $A$ through zero. In (2) the unknown $\Phi$ may vary throughout the class. Having just one known calibrated one-parameter curve of cuts could make the problem much easier.

A query at $(s,v)$ returns a real value within $\eta$ of $f(s,v)$. The errors can have either sign and need not be independent. Cost counts queries alone. We allow arbitrary deterministic processing and exact choice of coordinates. The risk is the supremum of absolute error over the model and allowed errors. Minimax risk means the infimum over the indicated designs and estimators. Constants below may depend on the model bounds, $g$ and $k$. We use $X\lesssim Y$ for a uniform upper bound by a constant times $Y$ and $X\asymp Y$ for both inequalities.

**Theorem 1 (fixed designs).** On a uniform product grid with spacings $h_s,h_v$, the minimax error for $J$ is
$$
 \asymp r^{k-2},\qquad
 r=\max\{h_s^{1/3}, h_v,\eta^{1/k}\}.
 \tag{3}
$$
With at most $N$ arbitrary locations chosen before observing values the optimum is
$$
 \asymp N^{-(k-2)/4}+\eta^{(k-2)/k}.
 \tag{4}
$$
These orders also give the separation required to distinguish $J=0$ from $J\ge\tau$. In other words a large constant times the displayed error suffices and a small constant times it is impossible.

**Theorem 2 (sequential design).** When each query may depend on past readings, the minimax error for $J$ is
$$
 \asymp N^{-(k-1)}+\eta^{(k-2)/k}.
 \tag{5}
$$
For $J=0$ versus $J\ge\tau$, the optimal number of queries is
$$
 \asymp \log\log(1/\tau)
 \quad\text{if }\eta\le c_0\tau^{k/(k-2)}
 \tag{6}
$$
for a sufficiently small fixed $c_0>0$. No number suffices for $\eta\ge C_0\tau^{k/(k-2)}$ with $C_0$ sufficiently large.

The assertions are asymptotic for small spacings, small error and large budgets, or $\tau\downarrow0$ in (6). For example, with five derivatives and exact data, doubling a large fixed-design budget changes the error scale by a factor $2^{-3/4}$. Doubling an adaptive budget changes it by $1/16$. These factors compare powers, without asserting a limiting prefactor or a budget at which the adaptive method is worthwhile. The upper bounds use sets of all generators consistent with the recorded values. They are information bounds, with no claim of an efficient solver for those sets.

## 3. The part of a generator that no ray samples

Call $p$ **exposed** at $v$ when the tangent to $\Phi(\cdot,v)$ there supports the graph from below, allowing further points of contact. We always work at interior momenta. To test all exposures at once, define
$$
 K(p,v;q)=2\int_0^1(1-t) A((1-t)p+tq,v)\,dt,\qquad
 H(p,v)=\min_{q\in[-2,2]}K(p,v;q).
 \tag{7}
$$
For $q\ne p$, $K$ is twice the tangent remainder divided by $(q-p)^2$. Thus the hidden region is $D=\{H<0\}$. Elsewhere the angle $s=-\Phi_p$ gives a minimizing ray, whenever this angle is in the observation window.

The important feature of (7) is **joint** strong convexity in $(p,v,q)$. Indeed the Hessian is bounded below by the constant positive quadratic form
$$
 2\int_0^1(1-t)\big(((1-t)u+tw)^2+y^2\big)\,dt
$$
on displacements $(u,y,w)$. Minimizing over $q$ preserves a uniform strong convexity bound in $(p,v)$ by interpolating the two minimizing triples. At each fixed $v$, the minimum in $p$ of $H$ equals that of $A$, achieved at its minimizing momentum $p_0(v)$ by taking $q=p$. In particular the overall minimum is $-a$ at $c$. The minimizing $q$ is unique. Near $c$ it is interior and smooth enough by the implicit function theorem, uniformly since $K_{qq}$ is bounded below and at $c$ we have $q=p$. There $H$ has bounded second derivatives.

If $a\le0$ there is no hidden region. Otherwise put $d=\sqrt a$. For sufficiently small $a_0$, the closure of $D$ is contained in that regular neighborhood and inside $|z|<1/4$. It contains a disk of radius $c_1d$ about $c$ and is contained in a disk of radius $C_1d$. Its boundary is a strictly convex smooth oval, with gradient magnitude of $H$ comparable to $d$. Here and below smoothness of these objects means the finite orders used in the proof.

For $v_-<v<v_+$, the vertical range of $D$, write its horizontal interval as $(l(v),b(v))$ with width $W=b-l$. Both endpoints are exposed at a common tilt $s=\sigma(v)$. Indeed $A(\cdot,v)$ is negative at its minimum, positive outside one interval and has two simple zeros. At either endpoint of the hidden interval, $H=0$ and $A>0$. To see the strict inequality, a zero of $A$ there would have nonzero derivative and a tangent with a cubic crossing, contradicting exposure. Consequently the minimizing $q$ in (7) is different from $p$ at such an endpoint. The common supporting line touches again on the other strictly convex branch. Between its contacts there are no exposed points, since the two convex branches and the intervening concave one allow no third minimum and the lower convex envelope is linear there. Thus $q$ is the opposite endpoint. Outside the open range the function is strictly convex in $p$, even when its curvature vanishes at a single point.

Writing $\alpha(v)=\min_p A(p,v)$, the two endpoints are at distances comparable to $\sqrt{-\alpha(v)}$ from $p_0(v)$ by the second derivative bounds for $H$. The function $\alpha$ is uniformly strongly convex with bounded second derivative near its minimum, by the same argument applied to $A$. Comparison with parabolas vanishing at its two zeros yields
$$
 W(v)\asymp\sqrt{(v-v_-)(v_+-v)},\qquad
 v_+-v_-\asymp d,\qquad
 \int_{v_-}^{v_+}\frac{dv}{W(v)}\lesssim 1.
 \tag{8}
$$
The square-root jump profile (8) and the linear onset of $J$ have direct antecedents in *Vacuum gravitational collapse VI*, Lemma 19.20, Eq. (19.23) and Proposition 19.21. We give uniform versions for the generating class used in the sampling problem.

We call the two boundary points at $v_\pm$ the tips. At each boundary point the distance to the closer tip is comparable to $W$. In fact $p_0(v)$ is uniformly Lipschitz. Close to a tip the horizontal displacement of order $W$ dominates its drift of order $|v-v_\pm|$, and farther from both tips the vertical distance alone suffices.

The crease is the graph of $\sigma$. By differentiating the equality of the two minimum values,
$$
 \sigma=-\Phi_p(l,v),\qquad
 W\sigma'=-\big(\Phi_v(b,v)-\Phi_v(l,v)\big).
 \tag{9}
$$
In particular $\sigma'$ is bounded. The two gradients of $f$ differ up to sign by $W(ds-\sigma' dv)$. Thus
$$
 J=\int_{v_-}^{v_+} W\,F(\sigma,v,\sigma')\,dv,\qquad
 F(s,v,u)=\sqrt{\det g}\,|ds-u\,dv|_g^2.
 \tag{10}
$$
Here the metric is evaluated at $(s,v)$ and the covector norm uses its inverse. Formula (10) follows by computing the norm of the graph tangent $(u,1)$. On the relevant compact range $F$ is positive, bounded and Lipschitz, so $J\asymp |D|\asymp a$ for $a>0$.

Only the exterior and boundary of $D$ are needed. An interior perturbation compactly supported in $D$ and small enough to preserve the strict gap to the supporting chord gives the very same cut. In particular one should not expect to recover the exact negative minimum of $A$ inside a developed crease.

## 4. From inconsistent rays to consistent derivatives

Let $\Phi_1,\Phi_2$ fit the same recorded values and put $B=\Phi_1-\Phi_2$. At any sample, choose a minimizing $p_i$ for each. Then
$$
 B(p_1,v)\le 2\eta,\qquad B(p_2,v)\ge-2\eta.
 \tag{11}
$$
For example $f_2(s,v)\le\Phi_2(p_1,v)+sp_1$. This test needs no measured derivatives and does not require $p_1=p_2$.

We will use the following elementary polynomial observation. On a disk of radius $h$, suppose both one-sided tests in (11) hold on respective $\epsilon h$-dense subsets, for sufficiently small fixed $\epsilon$ depending only on $k$. Sites may lie slightly outside the disk, at distance at most $\epsilon h$. Suppose $\eta\lesssim h^k$. Then, throughout any fixed enlargement of the disk,
$$
 |\partial^j B|\lesssim h^{k-j},\qquad 0\le j\le k-1.
 \tag{12}
$$
This notation bounds every partial derivative of the indicated order. Indeed the order $k-1$ Taylor polynomial on the unit rescaled disk has remainder $O(h^k)$ there and on the enlargement. Its gradient on the doubled disk is bounded by $C_k$ times its supremum norm on the unit disk by finite dimensionality. Test near the point of largest absolute value with the appropriate sign. The loss $\epsilon C_k$ times the norm can be absorbed. Derivative bounds now follow from polynomial norm equivalence and Taylor's formula for the derivatives. The same bounds extend a distance $O(h)$ from any point where all of them are known, using the uniform $k$th derivative bound.

### Fixed grid

Take any exposed $z=(p,v)$ for $\Phi_1$ in $|z|\le1/3$. A disk of radius $2Lr$ wholly in its exposed region lies at distance $O(Lr)$ from $z$. If there is a hidden region, move outward along a separating normal to its convex closure. Otherwise stay at $z$. Take $L$ a sufficiently large constant and $r$ small. All points used lie within the angular margins in §2.

We explain why a disk of radius $Lr$ with this center has both kinds of test points within distance $Cr$ of each target, with $C$ independent of $L$. Take the nearest grid row $v'$ and the desired momentum $p'$ on it. The interval $p'\pm Lr/2$ on that row is exposed. On every exposed interval of length $h$ the tilt $-\Phi_{1,p}$ decreases by at least $c_2 h^3$. Indeed $A_1\ge0$ there and its integral is at least a constant times $h^3$, by a quadratic lower bound at its minimum on the interval, including a one-sided minimum. Choose a sampled tilt within $h_s$ of $-\Phi_{1,p}(p',v')$ and two other grid tilts to its left and right at distances between $r^3$ and $2r^3$. This is possible for $h_s\le r^3$. All three minimizing momenta for $\Phi_1$ lie within $Cr$ of $p'$, by the tilt bound and the margin $Lr/2$. In particular all the intermediate slopes are there too.

On the row, $f_i$ is concave in $s$. Each minimizing momentum at the middle reading is a supporting slope, bounded between the right and left difference quotients. The two quotients change by at most $4\eta/r^3$ on replacing $f_1$ by $f_2$. This is $O(r)$ by $k\ge5$. Consequently even an unknown minimizing momentum for $\Phi_2$ at the middle reading lies within $Cr$ of $p'$. This proves the claim, with the row displacement at most $r$.

Apply (11)–(12) and exchange the two generators. Thus throughout the union of their exposed regions in $|z|\le1/3$, and in a fixed multiple of $r$ around it,
$$
 |\partial^j B|\lesssim r^{k-j},\qquad 0\le j\le k-1.
 \tag{13}
$$
In particular all four endpoints at every common row are covered. Taking a separate disk with an outward normal at each target avoids any bound on the derivative of $l$ or $b$ at a tip.

### Integrating over the lost momenta

We claim that (13) implies
$$
 |D_1\mathbin{\triangle}D_2|\lesssim r^{k-2}.
 \tag{14}
$$
Fix $(p,v)\in D_1\setminus D_2$. With the endpoints of the first interval put $u=p-l>0$, $w=b-p>0$. Let $L(p)$ be the height of $\Phi_1(p,v)$ above the common tangent. Since both values and first derivatives agree with the tangent at $l,b$, fourth-order Hermite interpolation gives
$$
 L(p)\ge u^2w^2/24.
$$
Indeed subtract a multiple of $(p-l)^2(p-b)^2$ chosen to vanish in the residual at $p$, and apply Rolle's theorem four times using the endpoint multiplicities and $\Phi_{1,pppp}\ge1$. By canceling the first derivative in the two remainders,
$$
 u K_1(p,v;l)+w K_1(p,v;b)
 =-2(1/u+1/w)L(p).
 \tag{15}
$$
Both corresponding values of $K_2$ are nonnegative by exposure. At either $q=l,b$,
$$
 |K_1-K_2|(p,v;q)\lesssim r^{k-2}.
 \tag{16}
$$
For $|q-p|\ge r$, use (13) at both $p,q$ and divide the tangent remainder by $|p-q|^2$. For smaller displacements (13) bounds $B_{pp}$ on the segment. Equations (15)–(16) imply $uw\lesssim r^{k-2}$. The length lost on the row is therefore at most $Cr^{k-2}/W_1$. Integration by (8) and the reverse comparison prove (14).

For later use, if the first derivatives of $B$ on the exposed endpoints are bounded by $E$, then
$$
 |J_1-J_2|\lesssim |D_1\mathbin{\triangle}D_2|+E.
 \tag{17}
$$
On rows with disjoint intervals, including absent ones, use the sum of widths. On overlapping rows the sum of the two endpoint displacements equals the length of the symmetric difference. Call it $L_v$. Equations (9) give
$$
 |\sigma_1-\sigma_2|+
 |W_1\sigma'_1-W_2\sigma'_2|\lesssim E+L_v.
$$
This also bounds $\min(W_1,W_2)|\sigma'_1-\sigma'_2|$ since $|W_1-W_2|\le L_v$. Use the Lipschitz bound in (10) and integrate. This proves the grid upper bound by taking the result for any consistent model, and proves the fixed-budget upper bound with spacings of order $N^{-3/4}$ and $N^{-1/4}$ respectively.

## 5. Why a fixed design cannot improve the powers

For small offsets $v_0,s_0$ about zero, start at birth with
$$
 \Phi_0(p,v)=p^4/4+(v-v_0)^2 p^2/2-s_0p-5v^2.
 \tag{18}
$$
The Hessian of $A_0$ is $\operatorname{diag}(6,2)$. Add either sign of
$$
 \tfrac12 c_3 r^{k-2}p^2\,\chi(p/r,(v-v_0)/r)
 \tag{19}
$$
for a smooth cutoff $\chi$ equal to one near zero and supported inside the unit square about zero. Choose $c_3$ small. The uniform hypotheses hold, since derivatives through order $k$ of the perturbation are bounded by a constant times $c_3$ and fourth derivatives go to zero. The minimum of $A$ stays at $(0,v_0)$ by stationarity and strict convexity. One case has no crease and the other has $J\asymp r^{k-2}$.

The two observed functions differ by at most $C r^k$ everywhere, by taking the same trial momentum in both minima. Their difference is confined to
$$
 |s-s_0|\le C r^3,\qquad |v-v_0|\le r.
 \tag{20}
$$
Indeed, if the minima differ, some minimizing momentum lies in the support of the perturbation. Its stationary equation gives (20), since the perturbation of $\Phi_p$ is $O(r^{k-1})$ there. Thus a small multiple of $\eta^{1/k}$ works even with unrestricted adaptive sampling by returning midpoints of the two values. Alternatively put (20) between columns or rows of a uniform grid, with $r$ a small multiple of $h_s^{1/3}$ or $h_v$. For arbitrary $N$ locations fixed in advance, each excludes at most $Cr^4$ area of possible centers $(s_0,v_0)$. A small multiple of $N^{-1/4}$ leaves an empty box. This proves all lower bounds of Theorem 1, including the detection claim. It also proves the noise obstruction in Theorem 2.

## 6. Sequential localization and detection

The following way to target the test sites in (11) is useful in both sequential problems. At any stage take a **predictor**, meaning any generator still consistent with all old readings. We may fix a choice rule in advance. All guarantees used for scheduling a batch must hold for every model consistent **before** the batch. We do not assume the predictor will survive it.

### Local refinement

Suppose a disk of radius $2r$ in the $(p,v)$ plane is exposed for every remaining model, lies inside $|z|<1/2$ and satisfies
$$
 |\Phi_p-\Phi_{\mathrm{pred},p}|=o(r^3)
 \tag{21}
$$
uniformly there. Take a fixed finite $\epsilon r/2$-net of its concentric disk of radius $r$ and sample $(s,v)=(-\Phi_{\mathrm{pred},p}(p,v),v)$ at those sites. The actual minimizing momentum for each model lies within $\epsilon r/2$ of the intended momentum by the cubic tilt bound on the larger disk. Thus the pairs that survive the batch satisfy (12) in any fixed enlargement at cost $O(1)$, provided $\eta\le r^k$. The little-oh in (21) can throughout be replaced by a sufficiently small constant times $r^3$.

### Focusing on birth

To initialize, take the fixed grid of §4 at a sufficiently small constant scale $R_0$. At first, either all hidden regions are absent or the estimates (13) hold in particular on their boundaries. For the following initialization we choose $a_0$ so small that every hidden region has radius $O(R_0)$, for example $a_0\le R_0^2$. Hence (13) and the Taylor extension following (12) give derivative bounds $O(R_0^{k-j})$ in the whole inner disk. This choice fixes the neighborhood of birth once, independently of accuracy or query count.

Call $R$ the current scale. Suppose the derivative bounds $O(R^{k-j})$ hold near all candidate centers $c_i$ and the centers are in one $O(R)$ neighborhood. Then
$$
 |a_1-a_2|\lesssim R^{k-2},\qquad
 |c_1-c_2|\lesssim R^{k-3}.
 \tag{22}
$$
Compare $A_1,A_2$ at the two minima for the first bound. For the second use the gradient of $A_2$ at $c_1$ and uniform strong convexity. Initially the same argument works on the entire inner disk even before we know that the centers are close.

If a model with no crease and one with a crease are both possible, every positive $d_i=\sqrt{a_i}$ satisfies $d_i\lesssim R^{(k-2)/2}$. Take $r=R^{5/4}$, or a larger scale below $R$ if stopping at a target. Then all centers are within $o(r)$ of the predictor's center and every hidden disk has radius $o(r)$. A disk of radius $2r$ displaced by $4r$ from that center is entirely exposed. Condition (21) follows by Taylor extension of the previous bounds since
$$
 R^{k-1}/r^3\le R^{k-1-15/4}\longrightarrow0 .
$$
Local refinement on the displaced disk gives the new estimates around every candidate center. The constants are uniform under iteration. Each new interpolation uses the fixed derivative bound of the class and a disk at a fixed relative distance, so its constants do not multiply the old ones. The old estimates enter only in deciding where the new sites fit. Taking $R_0$ sufficiently small validates the strict margins at every step.

For detection, stop when only one answer remains possible under the promise, or refine to a small constant times $\tau^{1/(k-2)}$. At that scale (22) and $J\asymp a_+$ make the alternatives incompatible. Here $a_+=\max(a,0)$. Noise of at most a sufficiently small constant times $\tau^{k/(k-2)}$ is allowed. The number of batches is $O(\log\log(1/\tau))$ because the negative logarithm of the scale grows by a fixed factor.

### A sequential adversary

The matching lower bound needs a moving center. Work with (18) at $s_0=v_0=0$. At the start of a step with radius $R$, the generator in a neighborhood of the origin is exactly (18) with a current tilt $s_0$. Its birth is still at $p=v=0$. All earlier queries lie outside the active box $|s-s_0|\le C R^3$, $|v|\le R$. Choose the initial radius small. At the current query add
$$
 \pm c_4 R^{k-1}p\,\chi(p/R,v/R)
 \tag{23}
$$
with sign chosen to move the central tilt **away** from the queried $s$. The new distance in that coordinate is at least $c_4 R^{k-1}$. Return the value for this altered model. Changes are confined to the active box by the stationary argument of (20), since its generator was exactly the tilted polynomial on the support. Set the next radius to $R'=c_5 R^{(k-1)/3}$ with $C c_5^3<c_4/2$. The next box is nested, avoids the present query and has latent support inside the region where the current cutoff is constant. All these conclusions hold with the same fixed large $C$ by decreasing the starting radius.

The transition annuli of the successive bumps are disjoint. Inside the flat parts they are linear in $p$, with summable slopes, so the derivative bounds through order $k$ persist by taking $c_4$ small. The minimum of $A$ remains zero at the origin. After $N$ queries add either sign of (19) at the next unused radius. All readings agree exactly, and the alternative with a crease has $J\gtrsim R_N^{k-2}$. Since $-\log R_N=O(((k-1)/3)^N)$, any sufficiently small multiple of $\log\log(1/\tau)$ queries leaves an alternative above $\tau$. This proves (6).

## 7. Following the entire crease

A decision near birth and a precise area estimate are different tasks. A developed arc permits many independent changes along its length. We first give the recovery proof of (5).

### Entering the boundary stage

Take a large integer budget parameter $m$, allowing $Cm$ queries with a constant $C$. Use the centering procedure with **halving** scales, stopping at
$$
 R_{\mathrm{stop}}=\max\{m^{-(k-1)/(k-2)},\eta^{1/k}\}
$$
or sooner as specified below. We can clamp the last step to the indicated stopping scale. At each step compute $d_{\max}=\sup_i\sqrt{(a_i)_+}$ over all remaining models. If $d_{\max}<R$, every hidden region lies in a fixed multiple of $R$ about the current center. For the halved scale $r\ge R/2$ the same displaced-disk refinement of §6 works by choosing the displacement a larger fixed multiple of $r$, enough to clear every hidden disk. It gives estimates through any fixed multiple around the centers. If the stopping scale is reached in this regime, the bounds cover the whole union of hidden regions. Equations (14) and (17), which need the derivative bounds only there and on the boundaries, give error $O(R_{\mathrm{stop}}^{k-2})$.

Otherwise enter the boundary stage the first time $d_{\max}\ge R$. From initialization or the preceding step $d_{\max}\lesssim R$. By (22), every $d_i$ is positive and comparable to $d=d_{\max}$, and the centers differ by $o(d)$. Fix one such center $o$ and this value $d$ once and for all. Every remaining hidden region contains a disk of radius $c_6d$ about $o$ and lies within $C_6d$ of $o$. The initial derivative estimates apply on all their boundaries.

### Refining the boundaries

Write $\rho_i(\theta)$ for the polar radius of $\partial D_i$ about $o$. In each radial direction the derivative of $H_i$ at the boundary is at least a constant times $d$, by $H_i(o)\le-c_7d^2$ and convexity. The estimate at $o$ follows from the initial center closeness. The gradient of $H_i$ is $O(d)$ there, so $|\rho'_i|\lesssim d$ and arclength is comparable to $d\,d\theta$.

Suppose we have bounds (12) at scale $R\lesssim d$ for every pair at all their boundary points. At a boundary point $z=(p,v)$ of $D_i$, take its opposite endpoint $q$ on the same row, or $q=p$ at a tip. For any candidate $j$ whose radius in this direction is smaller,
$$
 c_8d(\rho_i-\rho_j)
 \le H_j(z)\le K_j(p,v;q)-K_i(p,v;q)
 \lesssim R^{k-2}.
 \tag{24}
$$
The first inequality continues the radial derivative bound by convexity. The second uses $K_i=0$. The last uses only jets at two points of $\partial D_i$, exactly as in (16). We obtain a uniform bound $C R^{k-2}/d$ on radial differences and hence on the Hausdorff distance of the boundaries.

To halve $R$ to $r$, cover the predictor boundary by $O(d/r)$ disks of radius $r$. At each center move outward along the predictor normal by $4r$ and use a sampling disk of radius $2r$. By (24) the displacement of every compatible boundary is $o(r)$, so all these disks are exposed for every candidate. This also follows by comparing support functions of the convex regions. The old derivative bounds at the predictor boundary extend to the disks and yield (21). Local refinement therefore reestablishes the bounds at scale $r$ for all remaining boundaries, using a fixed enlargement of each sampling disk. Continue until
$$
 R\asymp\max\{d/m,\eta^{1/k}\}
 \tag{25}
$$
with $R\ge\eta^{1/k}$. If the starting scale is already comparable, skip the halvings. The center phase used $O(1+\log m)$ queries and the geometric sum in this phase uses $O(m)$.

### An extra round near the tips

A uniform mesh along the boundary would cost a logarithm in the following integration. We use shorter steps at the two tips. Let $L_i(z)$ denote distance on $\partial D_i$ to its nearer tip in the ambient plane, and put
$$
 h_i(z)=\max\{\eta^{1/k}, R(R/d)^{1/4}, R(L_i(z)/d)^{1/5}\}.
 \tag{26}
$$
This function is uniformly Lipschitz along the boundary. Indeed the last term dominates the middle term only when $L_i\ge R(R/d)^{1/4}$, where its derivative with respect to $L_i$ is bounded by $1/5$. Each $h_i\lesssim R$.

For two candidate regions the corresponding tips have distance $O(R^{(k-2)/2})$. To check this, put $\epsilon=C R^{k-2}/d$, the bound from (24). Their maximum $v$ coordinates differ by at most $\epsilon$. A point of the first boundary within $\epsilon$ of the second upper tip is then within $2\epsilon$ of the first maximum in vertical coordinate. It has distance at most $C\sqrt{d\epsilon}$ to the first tip by (8) and the distance comparison following it. Use the same argument at the lower tip. These displacements and the boundary distances are $o(R(R/d)^{1/4})$. Thus nearby points of corresponding boundaries can use comparable radii in (26).

Cover the predictor boundary with disks of the indicated local radii. It takes $O(d/R)$ of them. In detail, distance from either tip is comparable to $d$ times the circular angular distance from it, using the bound on $\rho'_i$ in one direction and $\rho_i\gtrsim d$ in the other. Thus
$$
 \int_{\partial D_i}\frac{d\ell}{h_i}\lesssim
 \frac dR\int_0^\pi x^{-1/5}\,dx\lesssim d/R.
$$
Use successive arclength steps of a small constant times the radius, which stays comparable over each step by Lipschitz continuity. The same outward sampling disks as before are available. For (21), $R^{k-1}=o((R(R/d)^{1/4})^3)$ since $k\ge5$ and $d$ is bounded. This establishes the derivative estimates at each surviving boundary point with its own radius $h_i$. Indeed corresponding points are closer than the smallest radius, and moving a small fraction of a radius changes it by at most a fixed fraction. The cost is again $O(m)$.

At $z\in\partial D_i$ the opposite point on its row has comparable radius since both tip distances are comparable to $W_i$. For clarity, this refers to the distance to the nearer tip at **each** point. Repeat (24) with the more precise bound
$$
 d(\rho_i-\rho_j)_+
 \lesssim \frac{h_i^{k-1}}{\max\{W_i,h_i\}}.
 \tag{27}
$$
When $W_i\ge h_i$, divide the two value errors and the first derivative error times $W_i$ by $W_i^2$ in the secant remainder. Otherwise use the second derivative estimate along the short segment.

Integrate radially to bound the area of the symmetric difference. It is at most a constant times the integral of $d|\rho_i-\rho_j|$ over angles. In (27) use the estimate from the larger region and sum both bounds. With $x$ angular distance to the closer tip, $W_i\asymp dx$. The term $h=R x^{1/5}$ contributes at most
$$
 C(R^{k-1}/d)\int_0^\pi x^{(k-1)/5-1}\,dx\lesssim R^{k-1}/d .
$$
For the constant floor $h=R(R/d)^{1/4}$, use it only where the distance term is smaller, hence $x\lesssim h/d$. Its contribution is $O(h^{k-1}/d)$. For the noise floor $h=\eta^{1/k}$ the integrand is uniformly $O(h^{k-2})$. A zero floor can be omitted. Therefore
$$
 |D_i\mathbin{\triangle}D_j|\lesssim R^{k-1}/d+\eta^{(k-2)/k}
 \lesssim m^{-(k-1)}+\eta^{(k-2)/k}.
 \tag{28}
$$
For the last step use (25), $d$ bounded and $\eta^{1/k}\lesssim d$. Equation (17) adds at most $O(R^{k-1})$. Adjusting $m$ by the fixed cost factor proves the upper estimate in (5).

### Many independent changes on a formed crease

Run any deterministic adaptive algorithm with $N$ samples, with exact answers from
$$
 \Phi_0=p^4/4+(v^2-d^2)p^2/2-5v^2
 \tag{29}
$$
for a fixed sufficiently small $d>0$. The crease is $s=0$ with endpoints in momentum $\pm b(v)$ where $b(v)=\sqrt{d^2-v^2}$. Divide $|v|<d/2$ into $2N$ open blocks of length $r=d/(2N)$, ignoring their endpoints. At least $N$ blocks contain no sample row. Inside those blocks put a nonnegative smooth function $\xi(v)$ made of rescaled copies of one fixed nonzero bump supported strictly inside each block. Then $\int\xi\,dv\gtrsim1$ with constants depending on $d$, and $|\xi^{(j)}|\lesssim r^{-j}$. Add the perturbation
$$
 B=c_9r^k\xi(v) F_0((|p|-b(v))/r),
 \tag{30}
$$
zero off the blocks, where $F_0$ is supported inside $(-1,1)$ and equals $-x$ near $x=0$. For large $N$ its support avoids $p=0$. Taking $c_9$ small preserves all uniform hypotheses. By symmetry the tilt stays zero. At $p=b(v)$ the perturbed first derivative is $-c_9 r^{k-1}\xi(v)$ and the unperturbed curvature is $2b(v)^2$ bounded away from zero. The positive minimum moves outward by an amount comparable to $r^{k-1}\xi(v)$ by the mean value theorem. Hence (10) increases by at least a constant times $N^{-(k-1)}$. All queried values stay unchanged, so the same queries are made. This completes Theorem 2.

## 8. Mass in a planar adhesion shock

For a second use of these bounds, consider a compact Lagrangian patch with variables $(p,y)$ and a smooth linear Lagrangian potential $U(p,y)$. The term “linear” refers to the prescribed extrapolated potential in [Valageas and Bernardeau, (13)](https://arxiv.org/abs/1009.1974), which may be highly nonlinear as a function. In their convention $U(q)=|q|^2/2-t\psi_0(q)$ at fixed $t>0$. The Eulerian potential to sample is
$$
 H_{\rm E}(x)=\sup_q(x\cdot q-U(q))= |x|^2/2+t\psi(x,t).
$$
The geometrical rule sends unit initial mass $dq$ by the gradient of the lower convex envelope $U^{**}$. We assume an isolated birth patch, with no competing outside contacts. For the local formulas one can take a closed rectangular initial domain, $U_{yy}$ bounded above and below by positive constants, and
$$
 \Phi(p,v)=\min_y\{U(p,y)+vy\}
 \tag{31}
$$
interior for $|v|\le1$ with the bounds of §2. Require that every slope $x$ for which $U(q)-x\cdot q$ has multiple minimizers on the patch lies in the observation window. Thus no unobserved shock competes for the same material. The mass is only for this isolated patch. The distinction between geometrical adhesion and transport by a sticky flow matters here. [Liu and Pego, §6](https://arxiv.org/abs/2511.09800) give a planar example where two incoming singular filaments merge and the singular masses from transport and convexification differ. Corollary 3 concerns the stated geometrical prescription. It gives no recovery guarantee for transported mass in that example.

We have $f(s,v)=-H_{\rm E}(-s,-v)$, so (2) is exactly the observation problem, with a known quadratic correction and time factor if measuring $\psi$. At the unique inner minimizing $y$,
$$
 y=\Phi_v,\qquad \Phi_{vv}=-1/U_{yy}<0.
$$
The mass captured on the shock is
$$
 M=\int_D -\Phi_{vv}\,dp\,dv .
 \tag{32}
$$

Here is a justification including the association between the hidden set and the material transported onto the line. At an interior Lagrangian point, $U=U^{**}$ precisely when a supporting plane touches $U$. Its only possible slope is $\nabla U=(-s,-v)$. For that $v$, minimizing in $y$ and then checking all $p$ is exactly the exposure test (7). The set lost under convexification is therefore the image of $D$ by $(p,v)\mapsto(p,\Phi_v)$ in this patch. To locate its destination, a supporting plane of $U^{**}$ touches it on the convex hull of the minimizers of $U-x\cdot q$. Indeed on a compact domain each envelope value is a minimum over convex combinations at the given barycenter, and equality with a supporting plane forces equality at every contributing point. An interior point lost under convexification consequently lies in a nontrivial contact segment. Such a segment maps to the paired slope on the shock wherever the gradient exists, hence almost everywhere. Conversely, among points where $U=U^{**}$ only the paired endpoints and tips can map to those slopes. They have area zero, since they are images of the oval boundary. This proves (32) by change of variables.

To see explicitly that no hidden point is missed by the coordinate change, the open hidden set in Lagrangian coordinates is the union of the open segments between the paired contacts, up to any exposed points on such segments. There are no exposed points in their interiors since each supporting plane has just two contacts. Each open segment stays inside the range of (31) near its endpoints. It cannot exit through the boundary of that range. At a first exit its original tangent has transverse slope $v=1$ or $v=-1$, where (7) has no hidden points, a contradiction. It cannot exit at a momentum endpoint because both contact momenta are interior.

**Corollary 3.** Under these hypotheses Theorems 1 and 2 hold unchanged with $M$ in place of $J$, on the class allowing the examples below.

Indeed $M\asymp|D|$. For two candidates, the area estimates pay for changing the domain of integration. For the remaining integrand difference on one domain, use
$$
 \left|\int_{D_i} B_{vv}\,dp\,dv\right|
 \le \mathrm{length}(\partial D_i)\sup_{\partial D_i}|B_v|.
$$
The right side is bounded by the derivative error used in (17) times a fixed constant. This eliminates any need to reconstruct hidden second derivatives.

For the lower bounds, the polynomial examples and perturbations above have $\Phi_{vv}$ uniformly negative. Extend them by their displayed formulas to all $v$, keeping $|p|\le2$ and the bumps zero outside their stated supports. Recover $U$ by the inverse partial transform
$$
 U(p,y)=\sup_v\{\Phi(p,v)-vy\}.
$$
For $|y|\le Y$ with a sufficiently large fixed $Y$, the inner and inverse transforms are smooth to order $k$ with uniform bounds. This follows by solving $y=\Phi_v$ and differentiating the envelope once before taking the remaining derivatives. For $|v|\le1$, the unconstrained minimizing $y$ in (31) lies strictly inside that range. All relevant ties are unchanged.

For completeness, no additional multiple supporting slopes are introduced by this truncation. For fixed $v$ outside $[-1,1]$ the reduced function in $p$ uses either the displayed extension or the constrained endpoint $y=\pm Y$. In the former case its second derivative is positive. In the latter case write $\tilde v$ for the maximizer in the inverse transform at that endpoint. Then $|\tilde v|>1$ and $U_{pp}=\Phi_{pp}-\Phi_{pv}^2/\Phi_{vv}>0$. The first derivatives match at transitions. For these examples there are finitely many transitions on each such row because the deciding values $\Phi_v(p,v)$ there are polynomial in $p$. The function is strictly convex. For $|v|\le1$ the only possible ties are the common tangent pairs of §3, also when unrestricted slopes in the first coordinate are allowed, since the ends of the momentum interval are on strictly convex exposed branches.

In the perturbation (30), write $D_0$ for the old hidden disk. Its expansion adds positive mass of order at least $N^{-(k-1)}$. The old-region correction has the same favorable sign because
$$
 -\int_{D_0} B_{vv}\,dp\,dv
 =2\int b'(v) B_v(b(v),v)\,dv
 =2c_9 r^{k-1}\int (b')^2\xi\,dv\ge0 .
$$
The first identity integrates a moving interval and uses evenness. The second uses $F_0(0)=0$ and $F_0'(0)=-1$. All the other indistinguishable pairs compare absence with positive area. This proves the corollary.

## 9. A solvable calibration and finite checks

The lower bounds concern an unknown smooth generator. To see the difference a known shape can make, take a transverse row whose center is known to be $s=0$ and whose profile is exactly
$$
 f(s)=C+Ds+\min_p\{\lambda p^4/4-a p^2/2+sp\},\qquad \lambda>0.
$$
Assume the minima are interior. Five exact readings at $0,\pm h,\pm8h$ identify **both** unknowns $\lambda,a$, even with an unknown affine background. Indeed put $t=a/(\lambda^{1/3}h^{2/3})$ and take the positive root $q$ of $q^3-tq=1$. It lies above $\sqrt{t_+}$. Substituting $p=\mp(h/\lambda)^{1/3}q$ at $\pm h$ gives
$$
 \frac{2f(0)-f(h)-f(-h)}{h^{4/3}}=\lambda^{-1/3}G(t),
 \qquad
 G(t)=
 \begin{cases}
 q+q^4/2 & t\le0,\\
 2q-1/(2q^2) & t>0 .
 \end{cases}
$$
The ratio of this reading to the one at $8h$ is $G(t)/G(t/4)$. It increases strictly from $1/4$ to $2$, passing through one at birth. To check, $G'=q^2-t_+$ and
$$
 tG'/G=
 \begin{cases}
 2(q^3-1)/(q^3+2) &t\le0,\\
 2(q^3-1)/(4q^3-1)&t>0 .
 \end{cases}
$$
Both expressions increase with $q$, which increases with $t$. Differentiating the log ratio gives positive derivative for $t\ne0$ on both sides, and continuity joins them. The endpoint limits follow from $q\sim1/|t|$ at negative infinity and $q\sim\sqrt t$ at positive infinity. Once $t$ is known the amplitude fixes $\lambda$. This is a calibration check only. Adding unknown higher terms invalidates this exact five-value inversion.

For an explicit invisibility test use (18)–(19) at $k=5$, $c_3=1/32$, zero offsets and
$\chi(x,y)=(1-x^2)_+^6(1-y^2)_+^6$. Put $r=1/8$ and take 128 equally spaced midpoints of $[-1,1]$ as $s$ columns. Allow **every** $v$. The two models have identical readings in all those columns. The stationary angles from the bump have $|s|<4r^3$, short of the nearest column. One model has $J=0$. For the other, in conformal coordinates for $g$,
$$
 \frac{\pi\mu}{1+12 c_3 r}\le J\le\pi\mu,\qquad \mu=c_3r^3.
$$
In fact the positive boundary root on a row satisfies
$$
 p^2+v^2=\mu(1-x^2)^5(1-7x^2)(1-y^2)^6,\qquad x=p/r,\quad y=v/r .
$$
The right side is at most $\mu$ on the bump. On the disk $p^2+v^2\le\mu$ it is at least $\mu(1-12x^2-6y^2)$ by the elementary product inequality for factors in $[0,1]$. This sandwiches the hidden region between disks of the stated areas because the sign of the first derivative at positive $p$ distinguishes the two sides of the minimum. The straight crease has $J=|D|$. This finite example uses the explicit derivative and Hessian bounds, independently of any asymptotic choice of starting scale.

Run `python3 check.py`. The script bounds bump derivatives through order five by exact rational Bernstein coefficients and checks the stationary-angle exclusion at five resolutions. It estimates $J/\pi$ at the first resolution as $0.00005899213$. On 27 sheared models it compares the mapped boundary polygon to the material-area integral and checks 1,053 paired rays. For this test replace $p$ by $p-Lv$ in the first two terms of (29) and add $-\beta vp$. Integration over $(p-Lv)^2+v^2<d^2$ gives $M=\pi d^2(10-d^2/4)$, while the tilted jump gives $J=\pi d^2(1+\beta^2)$ in conformal coordinates. The polygon calculation has relative discrepancies below $10^{-7}$. The script also inverts 45 five-value calibrations from direct minimization. The floating-point comparisons are consistency tests.

From the repository root run `lean formal/Crease.lean` with Lean 4.37.1. The six lemmas check algebra in the joint curvature and quartic identities, the secant cancellation and endpoint layer bound, monotonicity numerators and the powers used in sequential localization. They do not formalize the inverse theorems.

## 10. Relation to other results and scope

The geometry of creases on black hole horizons is well established. [Gadioux and Reall, §§2–3](https://arxiv.org/abs/2303.15512), [Gadioux, Hennigar and Reall, §§2–3](https://arxiv.org/abs/2407.07962) and [Meneses-Rojas, Theorems 3.1–3.2](https://arxiv.org/abs/2512.22048) treat the structure of crossover and caustic sets. Our data are samples of the minimizing value on a different surface, with the last-cut connection specifically due to *Vacuum gravitational collapse VI*. The area identification for geometrical adhesion is an application of its usual convex hull construction.

Nonuniqueness of earlier potentials under Hamilton–Jacobi evolution is also known. For instance [Esteve and Zuazua, Theorem 2.3](https://arxiv.org/abs/2003.06914) characterize earlier profiles that produce the same final data. We target a quantity shared by compatible exact profiles, then ask how much it varies under **incomplete** observations. [Bonito et al., Theorem 2.2](https://arxiv.org/abs/2606.04190) study sampling rates for convex functions themselves. [Wishart, Theorem 1](https://arxiv.org/abs/1107.5859) and [Hidalgo et al., Propositions 1–2](https://arxiv.org/abs/2203.00349) give statistical results for locating kinks. The oracle, singularity and estimand here differ. In particular there is no fixed jump-size assumption at the tips.

The advantage of choosing queries adaptively and the occurrence of doubly logarithmic costs have precedents in zero finding. See [Sikorski (1985)](https://doi.org/10.1016/0885-064X(85)90011-1) and the average-case analysis of [Novak, Ritter and Woźniakowski (1995)](https://doi.org/10.1090/S0025-5718-1995-1312098-3). Here the oracle gives noisy values of a minimum and the decision concerns an integrated derivative jump.

The new claims are the sharp deterministic rates for this smooth generating class, including the different sequential costs of detecting birth and estimating an extended crease. The procedure exploits a known transverse coordinate, controlled curvature in momentum space and the absence of other competing branches. Multiple unresolved creases, pixel averages, uncertain coordinates, finite-time estimates of the last cut, random noise and the computational cost of model selection could change the conclusions.
