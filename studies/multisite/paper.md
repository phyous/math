## Abstract

If two separate regions of a viscous flow are both heading for a singularity, how special is it for them to arrive at exactly the same time? We give a conditional answer for unforced three-dimensional Navier–Stokes on Euclidean space. Fix $m$ recurrent ancient motions in the scale clock. At site $i$ let $q_i$ count nondecaying directions of the return beyond changes of time, location and pose. We prove that exponential tracking of all the motions at a common first time occurs on a countable union of patches of $C^1$ submanifolds of initial data of codimension
$$
m-1+\sum_{i=1}^m q_i.
$$
The patches exist, and on them the common time, individual sites and individual poses can all be varied independently. The result identifies both an upper and a lower dimension for this class of events. Even when every separate motion is stable, simultaneity costs one condition per additional site. The proof uses a finite-rank correction in the product of the local return spaces. It accommodates unrelated periods and does not suppose that pressure has finite range. A second conclusion, using a separate flow preparation theorem, allows different synchronized events at different amplitudes of the same initial velocity.

We use profile existence as a hypothesis. The applications to proposed December 2026 profiles and to preparation across viscosities are conditional on the respective claims of that release. We give no independent existence proof for any singular Navier–Stokes flow.

## 1. Events with more than one center

Consider
$$
 \partial_t u=\Delta u-\mathbb P\operatorname{div}(u\otimes u),
 \qquad \operatorname{div}u=0,\qquad u(0)=f
 \tag{1}
$$
on $\mathbb R^3$, with $\mathbb P$ the Leray projection. Write $H=H^3_\sigma$, $E=L^4_\sigma$ for the real solenoidal spaces. Let $S_t$ be the mild evolution while regular. Our initial data are in $H$. We work in $E$ on intervals that approach the singular time. Translations act by $\tau_a v(x)=v(x-a)$, dilations by $D_r v(x)=rv(rx)$ and orthogonal transformations by $Q\cdot v(x)=Qv(Q^{-1}x)$.

### Profiles and assumptions

For a nonzero ancient mild solution $v\in C((-\infty,0);E)$ set
$$
 W(s)=D_{e^{-s}} v(-e^{-2s}/2).
$$
A return means $W(s+d)=Q\cdot W(s)$ for all $s$, for a fixed $d>0$ and orthogonal $Q$. The orbit of $W$ under orthogonal transformations and shifts of $s$ gives a **class**. A path in the class, called a pose, is identified with its state $Y$ at zero. Write $F_sY$ for its state at clock $s$. The forward map on nearby ordinary fields, wherever defined, is
$$
 F_s h=D_{e^{-s}} S_{(1-e^{-2s})/2}h,\qquad s\ge0 .
$$
A moving class changes shape even modulo orthogonal transformations. Different sites may use different classes or the same class. There is no common period requirement.

Here are the single-profile inputs, stated explicitly so the implication can be used separately from the claim that such profiles exist.

1. The poses form a compact smooth embedded manifold $P\subset E$ of dimension $b$. In smooth local pose coordinates the maps $Y\mapsto F_sY$ have uniformly bounded first and second derivatives into $E$ for $s\in\mathbb R$. The shifts are a smooth flow on $P$, and poses admit smooth local lifts to rotations and shifts. The states satisfy $|Y(x)|\le C/(1+|x|)$.
2. At each $Y$, take a return and undo its closing rotation. Let $M$ be the derivative of that map on $E$. Its spectral space $Z$ at moduli at least one has real dimension $N$ independent of pose. The complementary invariant subspace $S$ has spectral radius strictly below one. The spaces follow the linearized evolution, as detailed in §3. The $b$ pose derivatives and the following four vectors are independent and belong to $Z$.
$$
 \partial_1Y,\quad\partial_2Y,\quad\partial_3Y,\qquad
 A(Y)=\Delta Y-\mathbb P\operatorname{div}(Y\otimes Y).
$$
Set $q=N-4-b$. For complex eigenvalues $N$ counts algebraic multiplicities including both members of a conjugate pair.

The reference for these inputs is [OpenAI, *Robust blowup in unforced 3D Navier–Stokes V*, §7, especially Proposition 7.2 and Lemmas 7.3–7.4](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf), hereafter Paper V. In its notation $b=4$ for moving classes. The return identity reduces the derivative bounds in the first input to a compact clock interval and a compact rotation group, using smooth local lifts of poses to rotations and shifts. Paper V obtains the spatial bound in the proof of Lemma 7.4. Its Theorem 1.5 asserts the existence of infinitely many moving classes with $q=0$. We have not verified that construction. Our theorem takes the two inputs above as hypotheses for each class used. No example obtained from them in this paper can serve as evidence for the construction itself.

### Definition of the set being measured

Fix $m\ge1$ classes, with subscripts on the objects above. For $T>0$, distinct $z_i\in\mathbb R^3$ and $Y_i\in P_i$, require regular evolution from $f$ on $[0,T)$ and, for some $C,\omega>0$, all sufficiently small $r>0$,
$$
 \left\|D_r S_{T-r^2/2} f
       -\sum_i\tau_{z_i/r} F_{-\log r}Y_i\right\|_4
 \le C r^\omega .
 \tag{2}
$$
This is an estimate on all of space. We call it simultaneous tracking. Denote the set of such $f\in H$ with settings $(T,(z_i),(Y_i))$ free by $\mathcal B$. The sites are labeled. Permutations, when allowed, are finite.

**Theorem 1.** The following conclusions hold under the stated inputs.

* Each solution satisfying (2) has first singular time $T$ and first singular set exactly $\{z_1,\ldots,z_m\}$. The settings are intrinsic up to relabeling.
* Put $N_*=\sum_i N_i$, $p=1+\sum_i(3+b_i)$ and $c=N_*-p=m-1+\sum_i q_i$. The set $\mathcal B$ is a countable union of relatively open patches of embedded $C^1$ submanifolds of $H$ of codimension $c$. On each patch the settings can be labeled as a $C^1$ submersion to their $p$-dimensional space. The statement holds also when any specified subset of independent local setting coordinates is fixed, adding one to the codimension per fixed coordinate.
* Every prescribed set of settings with $|z_i-z_j|/\sqrt{2T}$ sufficiently large for every $i\ne j$ occurs, including for a smooth compactly supported $f$. The threshold can be chosen using only the list of classes. Near such an example one can realize all small changes of settings on a patch. The count is sharp. If $c>0$, $\mathcal B$ is meagre and has measure zero for every nondegenerate Gaussian probability on $H$. On the other hand it contains patches of the asserted codimension.

For example, conditioned on two profiles with $q_1=q_2=0$, the initial data leading to the synchronized motions form patches of hypersurfaces, even when the motions have different periods. Fixing the time and both sites would impose seven more conditions. We do not claim all nearby data have any particular type of singularity, or even that all multiple singularities satisfy (2).

### Previous work and distinction

[Alpöge and Buckmaster, Theorem 1.1 and §2](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546) transfer a recurrent profile to smooth Euclidean and periodic initial velocities using a finite-dimensional correction. [Chen Jingzhi, Theorem 1.2](https://doi.org/10.5281/zenodo.25443626) already prescribes a finite first singular set on a flat torus at diffusion-scale separation, under a profile assumption. [Goel](https://doi.org/10.5281/zenodo.25647336) treats bounded no-slip domains, and [Goel, Theorem 1.2](https://doi.org/10.5281/zenodo.25736278) treats closed Riemannian three-manifolds. Those results also address localization of the initial change. Paper V, Theorems 1.5 and 7.7, already gives the **single**-site setting map. When $q=0$ its basin is open and fixing the entire setting costs $4+b$ conditions, eight for the moving classes. When $q>0$ it gives meagreness. We take no credit for these conclusions.

Our question is the exact number of conditions on arbitrary nearby initial fields for simultaneous tracking at several sites. The upper bound on dimension needs control of every field satisfying (2), including those with no specified convergence exponent. The lower bound needs the common time and all individual settings to remain independent after interaction. In §8 we combine this analysis with Paper V's separate preparation theorem. We make no localization claim comparable with the bounded-domain or manifold constructions.

## 2. Regular blocks and recognition of the event

We recall the regular estimates used in the proof, including where density of the linearized range enters. They are the local results of Paper V, Lemma 7.1. On a physical time interval of length $h$, the bilinear Duhamel term on continuous $E$-valued paths has norm at most $Ch^{1/8}$, by the $L^2$ to $L^4$ kernel bound $Ct^{-7/8}$ for $e^{t\Delta}\mathbb P\operatorname{div}$. Picard iteration on short subintervals gives regular evolution and analytic dependence on the initial value on any fixed regular interval. The estimates are uniform on families with a common bound on the velocity in $E$ over that interval. Positive-time evaluation on such a family is bounded into $W^{j,4}$ for every fixed $j$, away from the initial time. For example, add a small complex constant drift as a parameter in the mild equation. The additional term costs $C\sqrt h$ times the drift. For real drifts the solution is translated by time times the drift, so differentiation of the analytic solution gives these spatial bounds. The strong and mild lifespans for $H$ data agree, by smoothing and the product estimate $\|u\otimes u\|_{H^3}\le C\|u\|_\infty\|u\|_{H^3}$ on regular intervals.

For $f\in H$ and positive regular $t$ the derivative $D S_t(f):H\to E$ has dense range. In brief, an annihilating functional is represented by a solenoidal $L^{4/3}$ field. Evolve by the adjoint from $t$ backwards in elapsed time $\theta$. The equation is $v'=-Bv+g$ with $B=-\Delta$ and $\|g\|_2\le C\|B^{1/2}v\|_2$ since $g$ is the projected contraction of $(\nabla v+\nabla v^\top)$ with the bounded forward velocity. The mild adjoint is continuous in $L^{4/3}$ and belongs to $L^2$ at positive elapsed time. Indeed, putting the derivative in divergence form incurs a bounded zeroth order term, and the singularity of the differentiated heat bound from $L^{4/3}$ to $L^2$ is $\theta^{-7/8}$. Duality gives $v(t)=0$. Wherever $v\ne0$, the quotient $J=\langle Bv,v\rangle/\|v\|_2^2$ obeys
$$
 J'\le C^2 J,\qquad (\log\|v\|_2)'\ge-J-C\sqrt J .
$$
The first inequality follows by completing the square in $(B-J)v$, the second by Cauchy–Schwarz. Parabolic smoothing on compact subintervals of $0<\theta<t$ justifies differentiation there. A nonzero value could therefore never reach zero, even at $t$, proving density.

We will use the multi-center version of Paper V, Proposition 7.2. A compact family $P_i$ avoiding zero has uniformly positive $L^4$ norm on some fixed ball. The other translates in (2) tend to zero in that ball centered at $z_i/r$. Thus the speed is at least a positive multiple of $r^{-1}$ somewhere within $O(r)$ of each specified point. In particular the solution ends at $T$. The upper bound $\|u(t)\|_4\le C(T-t)^{-1/8}$ follows from (2). For any $x$ outside the finite set, use the backward cylinder ending at $(T,x)$ of radius $h$ and variables
$$
 U_h(\theta,y)=h u(T+h^2\theta,x+hy),\qquad -1<\theta<0 .
$$
At each fixed $\theta$ all the centers recede to infinity. The rescaled fields tend to zero in $L^4$ locally. So do the rescaled canonical pressures in $L^2$ locally. To see this, products of different translates vanish in $L^2$ by compactness of the families in $L^4$ and approximation by compactly supported fields. Riesz transforms on $L^2$ are bounded and commute with translations, hence the pressure is a sum of receding translates of compact families in $L^2$, up to a vanishing error. The global bounds $C|\theta|^{-1/8}$ and $C|\theta|^{-1/4}$ give convergence to zero of the local integrals of $|U_h|^3$ and of the absolute pressure to power $3/2$ by dominated convergence.

Apply the [interior smallness criterion for suitable solutions](https://doi.org/10.1002/cpa.3160350604) in the velocity and pressure form used in Paper V, Proposition 7.2. See also F. Lin, *A new proof of the Caffarelli–Kohn–Nirenberg theorem*, Comm. Pure Appl. Math. 51 (1998), cited there as [20]. To avoid assuming smoothness at $T$, take cylinders of fixed rescaled radius $1/2$ with top times just below zero. Smooth solutions there satisfy the local energy equality, and the smallness is uniform as the top times increase. This bounds the physical velocity on a neighborhood of $x$ up to the end, ruling out extra sites. Finally two different representations at the same sites force their corresponding states at clock $s$ to have $E$-distance tending to zero by restricting to expanding disjoint balls about the centers and using uniform tails. Distinct compact orbits are disjoint. On the same orbit the inverse shifts are equicontinuous by the return relation, so the two poses agree.

## 3. Separated motion over one block

Choose a clock step $L>0$, later large but fixed. Put $\lambda=e^{-L}$, $t_L=(1-\lambda^2)/2$ and let $G=D_\lambda S_{t_L}$. The derivative of its free part $H_L=D_\lambda e^{t_L\Delta}$ has norm at most $e^{-L/4}$. Use $G$ on sums of states separated by a large minimum distance $R$. In the statements below write $U=\sum_i \tau_{a_i}Y_i$, $U^+=\sum_i\tau_{a_i/\lambda} F_L Y_i$. Then, uniformly in the poses and centers with separation at least $R$,
$$
 \|G(U)-U^+\|_4\le C_L R^{-1/4},
 \tag{3}
$$
and
$$
 DG(U)=H_L+\sum_i\tau_{a_i/\lambda}
        (DG(Y_i)-H_L)\tau_{-a_i}+o_{R\to\infty}(1)
 \tag{4}
$$
in operator norm. There is a common neighborhood in which the solution exists through the block and the first two derivatives of $G$ are bounded.

For (3), use the approximate evolution $\sum_i\tau_{a_i}S_tY_i$, $0\le t\le t_L$. Each trajectory is uniformly bounded in $E$ with $L^4$ tails at radii $R/2$ of order $C_L R^{-1/4}$ by the assumed spatial decay and the bounded dilations on a block. In a cross product at least one factor is in such a tail. The residual in the mild equation therefore has the required bound, including on every restarted subinterval. Take a common short interval on which the bilinear estimate of §2 times twice the bound plus a fixed margin is less than $1/2$. Contraction on consecutive subintervals, of which only finitely many are needed, gives (3), stability in a neighborhood and the derivative bounds.

For (4) take arbitrary $h\in E$ of norm at most one and linearize separately about each translated trajectory. Write the responses as $e^{t\Delta}h+c_i(t)$. In coordinates at $a_i$, the $c_i(t)$ range over a relatively compact set in $E$ for all $h,t$ and base poses. Indeed they vanish uniformly as $t\downarrow0$ by the mild estimate. In their Duhamel integrals the contribution from the first and last $\delta$ of elapsed time is uniformly $O_L(\delta^{1/8})$. On the middle portion the products of base fields and linearized fields are relatively compact in $L^2$ by local compactness of the positive-time smoothing bound and uniform tails of the base. The integrated images stay in a bounded multiple of the closed convex hull of a compact set, since the kernels are norm-continuous for positive time away from zero. This proves the compactness assertion, also for each $DG(Y_i)-H_L$.

Insert $e^{t\Delta}h+\sum_i c_i(t)$ into the full linearized equation. Its errors are the difference of the nonlinear base from the approximate evolution and cross products of $c_i$ with other base fields. The first tends to zero by (3) and its proof, and the second by the compactness just proved. The same interval estimates give a uniform $o(1)$ error at the end. This proves (4). In particular there is only **one** free propagator in the response.

For later use, the invariant projections at individual sites can be chosen with uniform bounds. At a reference pose take the spectral split of input 2. For a forward shift $0\le h\le d$, the product of the derivative along the first $h$ and the remaining derivative followed by undoing the rotation is the return. Reversing the order gives the return at the new starting point. The identity
$$
 A(\zeta-BA)^{-1}=(\zeta-AB)^{-1}A
$$
for $A$ the first derivative and $B$ the remainder, together with the resolvent identity away from zero for these products, transports the spectral projections. On $Z$ the first map has a bounded inverse to its image by composing the remainder with the inverse return there. Compactness of the interval gives uniform bounds. Rotations conjugate the split. Equivalently $S$ is characterized by exponential decay forward, and $Z$ is the sum of the nondecaying spectral spaces for the chosen return. We need only follow the resulting split along each specified path. Local lifts and undoing whole periods show that its projections and frames have compact closure in operator norm as the path and clock vary locally. Here one must account for dilations. Even dilation after a heat step need not vary continuously in operator norm. Write $\Pi$ for the initial projection onto $Z$ along $S$ and $M=BA$ for the fixed return derivative. The transported projection equals
$$
 \Pi_h=A\,(M|_Z)^{-1}\Pi\, B.
$$
Indeed it is the identity on $AZ$, and $B$ maps the complementary spectral space for $AB$ into $\ker\Pi$. Both partial maps and their adjoints are strongly continuous in the shift. Before rescaling, the linear solution operator varies in norm away from elapsed time zero by positive-time smoothing and the mild equation, and differs from the heat operator by $O(t^{1/8})$ near zero. Dependence on the base is continuous by the same contractions. Heat, bounded-range dilations and rotations act strongly continuously on $L^4$ and on the dual, hence also on the invariant subspace and its dual by restriction and passage to the quotient. Thus the finitely many columns on the left and rows on the right in this formula vary in norm. Compact intervals, the compact rotation group and invertibility on the transported spaces give the required precompact frames, dual rows and projections.

In particular for some $C,\alpha>0$, every $L\ge1$ and arbitrary small $\xi>0$,
$$
 \|DG(Y)|_{S(Y)}\|\le C e^{-\alpha L},\qquad
 \|(DG(Y)|_{Z(Y)})^{-1}\|\le C_\xi e^{\xi L}.
 \tag{5}
$$
Here the inverse goes from the transported $Z$ back to its starting space. These bounds follow from the spectral radius formula on $S$, polynomial inverse growth of finite Jordan blocks on $Z$ and the preceding control of partial steps. No synchronization of the periods was used.

## 4. Moving the centers without differentiating a large translation

Fix a reference tuple of sites in coordinates at an initial scale. Denote their positions by $a_i$, their minimum separation by $R$ and suppose $R$ is large. With one site choose an arbitrarily large $R$. At block $k$ the centers are $a_{ik}=e^{kL}a_i$. Writing a small change of $a_i$ as $d_i$, the corresponding shift at block $k$ is $e^{kL}d_i$. Differentiating the shifted states directly would introduce exactly that unbounded factor.

Choose smooth cutoffs $\chi_i$ equal to one on the balls of radius $R/8$ about $a_i$, zero outside radius $R/4$, by translating and scaling one fixed cutoff. Define
$$
 \phi_d(x)=x+\sum_i d_i\chi_i(x),\qquad
 \phi_{d,k}(x)=e^{kL}\phi_d(e^{-kL}x).
$$
For $|d|\le1$ and large $R$ they are diffeomorphisms. All the Lipschitz constants of the changes from identity are $O(|d|/R)$. For a map $\phi$ use the Piola pullback
$$
 J_\phi h=(\det\nabla\phi)(\nabla\phi)^{-1} h\circ\phi .
$$
Testing against gradients shows that $J_\phi$ preserves divergence freedom. These maps and their inverses are uniformly bounded on $L^4$. Write $J_{d,k}=J_{\phi_{d,k}}$. We will need
$$
 G_{d,k}=J_{d,k+1}\,G\,J_{d,k}^{-1}.
 \tag{6}
$$
The maps (6) are jointly twice continuously differentiable in $d$ and the state in a common neighborhood of the reference sums, with all bounds independent of $k$ and of sufficiently large $R$, for $|d|$ sufficiently small.

Here are details. The final dilation intertwines $J_{d,k}$ and $J_{d,k+1}$ exactly. During the physical evolution on a block conjugate by the single time-independent pullback $J_{d,k}$. The kernels to estimate are the heat kernel and $K_t=e^{t\Delta}\mathbb P\operatorname{div}$. For $0\le j\le3$ they obey
$$
 |\nabla^j H_t(x)|\le C_j(\sqrt t+|x|)^{-3-j},\qquad
 |\nabla^j K_t(x)|\le C_j(\sqrt t+|x|)^{-4-j},
$$
where $H_t$ here denotes the Gaussian kernel, with Gaussian decay after scaling in the first bound. For the second, use a first derivative of the heat kernel and a third derivative of $\int_t^\infty H_v\,dv$ from the projection. Integrating the differentiated Gaussian gives the displayed decay.

Conjugation replaces the kernel argument $x-y$ by $\phi_{d,k}(x)-\phi_{d,k}(y)$ and introduces bounded matrices, their inverses and a Jacobian factor at the integration variable. In the bilinear term substitute the inverse matrices in the two fields **before** their tensor product. Each $d$-derivative hitting the argument contributes at most $C|x-y|/R$, and those on matrices or the Jacobian cost at most $C/R$ per derivative. The difference of arguments has size comparable to $|x-y|$. Consequently Schur's integral bound for heat, and convolution with the radial majorant of $L^{4/3}$ norm $Ct^{-7/8}$ for $K_t$, give the same time bounds for up to three derivatives, each with the additional factor $R^{-1}$. These estimates apply to ordinary operator norms even though a single pullback need not be norm-continuous. At $t=0$ the conjugated heat map is the identity. Strong continuity there for the parameter derivatives follows by the uniform difference-quotient bounds and strong continuity for each fixed pullback. The short-interval contractions of §3, differentiated or solved by the implicit function theorem, give (6) with the stated regularity. Indeed the conjugated kernels differ by $O(|d|/R)$ in the same bounds, and the initial value is unchanged on restart in the pulled coordinates.

Let $p=(Y_i)_i$ now denote the input poses for the block sequence, in local coordinates, and set
$$
 U_k(p)=\sum_i\tau_{a_{ik}}F_{kL}Y_i,\qquad
 b_k(d,p)=G_{d,k}U_k(p)-U_{k+1}(p).
$$
Here $p$ denotes the tuple of poses. We write $p_*$ below for the dimension in Theorem 1. Comparing $U_k$ with the pullback of the sum at the moved centers costs at most $C(Re^{kL})^{-1/4}$ in $E$. The maps are the required rigid translations on the inner balls, and outside each such ball the tail estimate applies to that summand. Thus by (3)
$$
 \|b_k\|\le C_L(Re^{kL})^{-1/4},\qquad
 \|\partial_{d,p}b_k\|\le C_L(Re^{kL})^{-1/8}.
 \tag{7}
$$
The derivative bound follows by taking differences of step $(Re^{kL})^{-1/8}$ and using a uniform second derivative bound on slightly larger coordinate boxes. It does not require a uniform estimate on a spatial moment of the pressure.

## 5. The finite set of conditions at an initial scale

The local graph and uniform fitting arguments follow Paper V, Lemmas 7.5 and 7.6. Passing to multiple sites requires control of one shared free propagator in (4), movement of the centers and correction of the finite-rank projections for overlaps. Independent copies of the one-site graph would impose no synchronization.

We construct a graph at fixed reference poses $p^0$ and allow both the poses and sites to move. Take $0<\gamma<\min(\alpha,1/8)$, where $\alpha$ is from (5), and let $L$ be sufficiently large depending on $\gamma$. All smallness thresholds below are taken after $L$ is fixed. Give sequences the norm
$$
 \|x\|_\gamma=\sup_{k\ge0} e^{\gamma kL}\|x_k\|_E .
$$
Write $A_k=DG(U_k(p^0))$. We first prove that a linear map with $N_*$ conditions left free is invertible, uniformly for large $R$.

For each of the $m$ states at step $k$ choose coordinates on its finite-dimensional $Z$ with uniformly bounded isomorphisms and inverses. Let $V_k$ insert these vectors into $E$ at the translated centers and sum them. Let $B_k$ read the individual coordinates by translating back, projecting along $S$ and applying those isomorphisms. The product $B_k V_k=I+o(1)$ uniformly in $k$ as $R\to\infty$. Indeed all the untranslated columns and rows are in compact families in $E$ and its dual, and translations separating their supports bring all off-diagonal pairings to zero by approximation. Set
$$
 C_k=(B_kV_k)^{-1}B_k,\qquad Q_k=I-V_k C_k .
$$
Thus $Q_k$ projects onto $\ker B_k$ and $C_k V_k=I$. All these maps have uniform bounds independent also of $L$.

**Linear claim.** The map
$$
 x\longmapsto (Q_0 x_0,\ (x_{k+1}-A_kx_k)_{k\ge0})
 \tag{8}
$$
is an isomorphism onto $\ker B_0$ times the weighted sequence space.

Write $x_k=y_k+V_k w_k$ where $y_k=Q_kx_k$ and $w_k=C_kx_k$. For $y_k$ in the kernel, the translate at each center lies in the corresponding single-site $S$. Hence (4)–(5) imply
$$
 \|A_k y_k\|\le
 \big(mC e^{-\alpha L}+(m-1)e^{-L/4}+o(1)\big)\|y_k\| .
 \tag{9}
$$
Let $D_k$ be the block diagonal action of the individual derivatives on $Z$, in the chosen coordinates. Then
$$
 A_k V_k=V_{k+1}D_k+o(1),\qquad \|D_k^{-1}\|\le C_\xi e^{\xi L}.
 \tag{10}
$$
For (10) the free response to a single translated column combines with its own summand in (4). Every other compact operator acts on a weakly vanishing translate. This convergence is uniform since the compact operators form a norm-precompact family for fixed $L$ by (4)'s single-site proof and continuity in the pose. Errors in (9)–(10) tend uniformly to zero as $R\to\infty$ with $L$ fixed.

Use the lower triangular approximation in these coordinates,
$$
 \begin{aligned}
 y_{k+1}&=Q_{k+1} A_k y_k +g^s_k,\\
 w_{k+1}&=D_k w_k+C_{k+1} A_k y_k+g^z_k .
 \end{aligned}
$$
The first equation with $y_0$ prescribed is solved forwards. Its coefficient times $e^{\gamma L}$ is less than $1/2$ by (9) for large $L$ and then large $R$. With $\xi<\gamma$ the second is solved backwards by summation from infinity, since $\|D_k^{-1}\| e^{-\gamma L}<1/2$. Both inverses are bounded in these weighted norms with constants allowed to depend on $L$. The omitted coefficients acting on $w_k$ have norm $o(1)$ by (10). The shift of the output index costs at most a fixed factor $e^{\gamma L}$. A Neumann series proves (8).

### The tracking graph

Set $x_k$ equal to the deviation of the pulled field from $U_k(p)$. The recurrence is
$$
 x_{k+1}=G_{d,k}(U_k(p)+x_k)-U_{k+1}(p).
 \tag{11}
$$
For $y=Q_0x_0$ in a small ball of $\ker B_0$, (11) has exactly one small solution in the weighted sequence space. Its initial nondecaying coordinates have the form
$$
 C_0x_0=\Psi(y,d,p).
 \tag{12}
$$
The function is $C^1$, and its value and full differential become uniformly small as $R\to\infty$ and the neighborhood of $(0,0,p^0)$ shrinks.

To justify these assertions, subtract $A_kx_k$ on the right side of (11). The residual at zero and its parameter derivative tend to zero in sequence norm by (7). Its derivative in the sequence at the base point vanishes, and on a small ball has norm at most $C_L(|d|+|p-p^0|+\|x\|_\gamma)$. Apply (8) and contraction, keeping the initial stable coordinate $y$ fixed. Differentiability with respect to parameters of the residual **difference** between $x$ and zero uses the factor $\|x_k\|$, by integrating the mixed derivatives in the state. These mixed derivatives are uniformly continuous in the small parameters needed here. For (6) this follows from the third kernel estimates and differentiation of the finite-block contractions, and for $U_k$ from the uniform second derivative bound. At $x=0$ continuity in the weighted norm follows separately from (7) by cutting off the tail. The implicit function theorem gives the asserted $C^1$ dependence. Finally, in the triangular inverse the response of $w_0$ to $y$ at zero forcing is bounded by a constant times
$$
 \frac{\sup_k\|D_k^{-1}\|\ \sup_k\|C_{k+1}A_k|_{\ker B_k}\|}
 {1-e^{-\gamma L}\sup_k\|D_k^{-1}\|}.
$$
This is small at large $L$ by (9), but for the stated vanishing at fixed $L$ we use a stronger fact. In the triangular coordinates the single-site stable terms in $B_{k+1}A_k y$ vanish exactly. The free part and each remote term cancel after using (4) in the form $H_L+\sum_i K_{i,k}$. For the row at site $i$, $H_L+K_{i,k}$ gives its own stable response. The other $K_{j,k}$ have relatively compact ranges in their own translated coordinates, so the row at $i$ acts on them with norm $o(1)$. Thus $C_{k+1}A_k|_{\ker B_k}=o(1)$. The inverse perturbation and the nonlinear derivative errors also vanish. This proves the differential assertion for (12).

## 6. The actual initial data and the dimension count

Fix a solution satisfying (2). Choose $\gamma$ as in §5, strictly below its convergence exponent, then $L$ and a sufficiently small fixed observation scale $r$ with $t_0=T-r^2/2>0$. Normalize at this scale. The reference centers and poses are $a_i=z_i/r$ and $F_{-\log r}Y_i$. Their separation tends to infinity as $r\downarrow0$. The deviation sequence of this solution is small in the weighted norm, bounded by $Cr^\omega$.

Vary the time, sites and poses by using new time $T+r^2 t$, new sites $z_i+r d_i$ and varied poses $p_i$ at the observation scale. Recover the poses in (2) by the inverse fixed clock shift. In a neighborhood of the reference solution the following $N_*$ equations on initial data and settings are well defined.
$$
 X=J_{d,0}D_r S_{t_0+r^2t}f-U_0(p),\qquad
 \mathcal F(f,t,d,p)= C_0 X-\Psi(Q_0 X,d,p)=0 .
 \tag{13}
$$
Here $Q_0,C_0$ stay fixed at the reference projections. The positive observation time makes $X$ continuously differentiable in these variables. In particular the pullback is applied to a smooth field with $L^4$ spatial derivatives. We never differentiate an unrestricted dilation parameter on $H$.

Equation (13) implies (2). Indeed (11) with small solution provides a regular continuation on consecutive blocks with the specified settings. Inverting the pullbacks costs a bounded factor, and moving the reference profiles back costs $O((Re^{kL})^{-1/4})$. Between block endpoints apply the proof of (3) with any shorter step and the uniform regular stability bound. This gives (2) with exponent $\gamma$. Conversely any solution whose pulled deviations are small in that weighted norm lies on (13), by uniqueness in §5. We use this latter condition only on groups with uniform late estimates, as explained below.

### Two ranks

The derivative of $\mathcal F$ in $f$ is onto. Indeed $C_0-D_y\Psi Q_0$ is onto, since its product with $V_0$ equals the identity. The preceding map into $E$ has dense range by §2 and the isomorphisms at a fixed scale. This gives surjectivity onto the finite-dimensional target.

At the reference solution the derivative in all settings together is injective for sufficiently small $r$. The columns of $X$ in $t,d,p$ are, up to errors tending to zero in $E$, respectively
$$
 \sum_i \tau_{a_i}A(p_i),\qquad
 \tau_{a_i}\partial_j p_i\quad (1\le j\le3),\qquad
 -\tau_{a_i}\dot p_i ,
 \tag{14}
$$
where the last columns range over a basis of each pose tangent space. For the first assertion, the normalized physical time derivative is $A(D_r S_{t_0}f)$. The field at this time is close to $U_0(p)$ in $W^{2,4}$. In fact start one clock unit earlier, use (2), the separated-block estimates and positive-time smoothing to bound arbitrarily high derivatives in $L^4$, then interpolate the $L^4$ difference. Products of translated smooth states and their first derivatives from different sites tend to zero in $L^4$ by compact tails and boundedness in $L^\infty$. Boundedness of $\mathbb P$ on $L^4$ gives the first column. For the second, the derivative of the Piola matrix is $O(R^{-1})$ while the derivative of composition acts by $\chi_i\partial_j$. The tails of spatial derivatives vanish uniformly by the same smoothing and compactness. The last columns are exact. Uniform bounds on pose tangent maps and their inverses in local frames follow from compactness and the shift action described in §1.

By the individual inputs these columns lie to leading order in $\operatorname{ran} V_0$, and their coordinates have least singular value bounded below uniformly in the reference poses. Indeed each site has independent time, translation and pose columns and the time coefficient is shared. The $o(1)$ errors and the small differential of (12) preserve injectivity. This proves the second rank assertion.

### From equations to patches

Let the number of setting variables be $p_*=1+\sum_i(3+b_i)$. Use a linear combination of $p_*$ rows of (13) with invertible setting derivative. They solve for the settings as $C^1$ functions of $f$. The remaining $N_*-p_*$ conditions have onto derivative by elimination and the first rank assertion. This gives an embedded patch of the claimed codimension. Its settings map is a submersion since every prescribed infinitesimal change of settings can be canceled in (13) by a change of $f$. Fixing any independent coordinates adds exactly their number to the codimension. More quantitatively, on a sufficiently small chart, the distance in $H$ to its solution patch is comparable to the norm of the remaining conditions after eliminating the settings, when restricted to a smaller neighborhood of the center. This follows by straightening the submersion in a bounded splitting of $H$ and using bounded derivatives of the chart and inverse there. This local residual need not measure distance to other branches of the set.

Here is why tracking with arbitrarily small positive exponents still gives a **countable** cover. In the product of initial data and settings, group the solutions by integer bounds on the constant, by a positive rational lower bound on the exponent and by a reciprocal integer up to which (2) holds. Also bound from below the time and minimum site separation by reciprocal integers. In a group take $\gamma$ below the chosen exponent. At each point choose $r$ small enough for the graph argument with ample room using the group bounds. Every sufficiently close member of the group then has small pulled deviations for **that** chart. In fact the physical bound at $r e^{-kL}$ and the change of centers give
$$
 \|x_k\|_4\le C' (r e^{-kL})^{\omega_0}
                 +C'(R e^{kL})^{-1/4}
$$
with the group exponent $\omega_0$ and bounded pullback constants. Thus all these members lie on the same projected patch. The neighborhoods cover the group in a second-countable product, so a countable subcover suffices. Conversely every full patch so obtained consists of tracking data by the forward implication of (13). This reasoning avoids a claim that arbitrary late tracking defines an open condition in the unweighted data topology.

For positive codimension each local submanifold is locally closed and nowhere dense after restriction to small neighborhoods. To see the Gaussian assertion, let the Gaussian covariance be $K$. Its range is dense by nondegeneracy. At a point choose $c$ transverse directions $Kh_i$ with $h_i\in H$, and shrink the patch to a graph over a closed complement along their span. For a Gaussian random variable $X$ with the given law, the centered coordinates $\langle X-\mathbb EX,h_i\rangle$ have positive definite covariance $B$. Subtracting from $X$ their linear regression, with columns $Kh_i$ times $B^{-1}$, leaves an independent Gaussian remainder. Conditional on the remainder the law has a density along the transverse directions. A graph intersects such a fiber at most once. A countable refinement proves the measure assertion, and the same charts show meagreness. A nonempty patch of codimension $c$ cannot be covered by countably many patches of higher codimension. Restrict to locally closed pieces, apply Baire in the first patch, and use tangent-space inclusion on a relative open set. This is the sense in which the count is exact.

### Smoothness with smooth pose bounds

If the locally parametrized shifts in input 1 have uniform derivative bounds of **every** order, the patches and their settings maps can all be taken smooth. To see this, the kernel proof of (6) applies at any finite order, since every further derivative of the Gaussian supplies the corresponding inverse length factor. Short-step inverses for these differentiated equations use the same first derivative. In particular $b_k$ has bounded derivatives of each order, uniformly in $k$. For any $j\ge1$ approximate a directional derivative of order $j$ by differentiating the polynomial interpolation through $2j$ equispaced parameter values at distances $0,h,\ldots,(2j-1)h$. Taylor's formula gives an error $O_j(h^j)$ using the order $2j$ bound. The interpolant contributes at most $C_j h^{-j}(Re^{kL})^{-1/4}$. Taking $h=(Re^{kL})^{-1/(8j)}$ and using polarization recovers the second estimate of (7) at every order with the same exponent. Where this step exceeds the local coordinate margin divided by $2j$, enlarge the constant using the uniform bound. The estimates apply on one fixed smaller coordinate box for all $j$.

In (11) the difference at $x$ and zero still gains a factor $\|x_k\|$ after pure parameter derivatives of any order, and each sequence derivative comes with its own decaying input. Continuity follows by one extra derivative for the differences and the uniform tail bound for derivatives at zero. The same weighted space and the same invertible linearization thus give a smooth graph. The smoothness of (13) at positive observation time follows from spatial smoothing at every order, the evolution equation for time derivatives and smooth dependence on the datum in those norms. Elimination preserves smoothness. This refinement uses no uniform choice of constants over all derivative orders.

## 7. Constructing patches at prescribed settings

Take a desired $T$ and put $r=\sqrt{2T}$. Use $a_i=z_i/r$, $p_i^0=F_{-\log r}Y_i$ as before, now with initial observation time zero. No time or center derivatives of the initial field are needed. At sufficiently large separation apply (12) with $y=d=0$ and $p=p^0$. The normalized initial field
$$
 h=U_0(p^0)+V_0\Psi(0,0,p^0)
$$
satisfies (11) and yields a solution tracking the prescribed motions. At this point the initial condition (13), considered in $E$ at fixed settings with $X=h-U_0(p^0)$, has derivative onto with right inverse $V_0$.

To obtain smooth compactly supported data, approximate both $h$ and the finitely many columns of $V_0$ by such solenoidal fields in $E$. The density follows, for example, by approximating first with smooth annular Fourier cutoffs of projected Schwartz data, then cutting off their Schwartz vector potentials and taking curls. For sufficiently good approximations the finite matrix obtained by differentiating the constraint along the approximating columns is invertible. Vary the approximated datum along those columns to remove its small residual. This follows from the finite-dimensional inverse function theorem with the approximations as parameters at the exact solution. Scaling back yields the stated compact smooth $f$. Now apply §6 at a later time to get the settings submersion. All bounds used for existence are uniform over compact pose spaces after finite covers. This completes Theorem 1.

## 8. Several amplitudes of one velocity

We use the prescription method of Paper V, Theorem 1.6 and Proposition 16.4, including the finite-dimensional zero argument of its §6.1. The difference is what we prescribe at **each** amplitude. A synchronized configuration replaces the source's one time, point and pose.

We give a second, explicitly conditional consequence. In addition to the profile inputs assume the parametric preparation statement of **Paper V, Theorem 1.1**. In inverse viscosity $c$, a continuous $H^4_\sigma$-valued target on a compact interval $[0,C]$ times a compact metric parameter space, zero at $c=0$, can be approximated uniformly in $H^4$ by the unforced solutions at a common sufficiently small time $\delta>0$ from compact smooth data continuous in the parameter and independent of $c$. This is a strong additional input. We do not infer it from the profile assumptions.

**Theorem 2.** Fix finitely many distinct positive amplitudes $\alpha_j$. At each choose either global regularity or a configuration as in Theorem 1 satisfying its separation condition. Subject to the preceding assumptions, one smooth compactly supported solenoidal $f$ realizes all the choices at viscosity one, with initial data $\alpha_j f$. Every time, site and pose in the chosen configurations is exact. This statement does not assert persistence of synchrony throughout an open ball.

For a singular choice take the smooth compact datum $h_j$ of §7. On an initial-data neighborhood of $h_j$ there is, by (13) at a positive observation time, a local defining map for the prescribed settings with onto derivative in the datum. Choose compact smooth solenoidal directions spanning a right inverse up to an invertible change of coordinates, by density in $H$. Restriction to that affine slice and the inverse function theorem give a continuous family $h_j(b_j)$ on a small closed ball with residual exactly $b_j$ and $h_j(0)=h_j$. This family is continuous in $H^4$. For a regular choice put $h_j=0$ with no parameter. Use the product of the balls as preparation parameter.

At $c=\alpha_j$ set the physical target to $h_j(b_j)/\alpha_j$. Interpolate linearly between those targets and zero at $c=0$. Use Theorem 1.1 of Paper V to approximate this family with a common input $f_b$ for all $c$. By a direct change of variables,
$$
 S_{\delta/\alpha_j}(\alpha_j f_b)=\alpha_j u_{1/\alpha_j}(\delta; f_b),
$$
where $u_\nu$ denotes the viscosity-$\nu$ solution. Therefore all the new fields at the indicated times are uniformly close to the respective $h_j(b_j)$ in $H$. Regular choices are global by small-data theory. For each singular choice the required remaining time has changed by $-\delta/\alpha_j$. The sites and poses in the residual-time convention of (2) stay the same. Use (13) with precisely this changed remaining time, starting at the new field. By continuity on the compact family, the joint residual $\mathcal R(b)$ is uniformly as close as desired to $b$ when the preparation accuracy is good and then $\delta$ small. Thus $b\mapsto b-\mathcal R(b)$ maps the product of balls into itself. A Brouwer fixed point makes all the residuals zero. This proves Theorem 2.

## 9. Checks and limits

The argument is analytic. Two accompanying calculations test separate points where the proof could give a wrong rank or an invalid uniform estimate.

* Run `python3 check.py` for 45 exact finite sections of (8) with rational, nonorthogonal bases. They have one through four sites, neutral shears, small coupling in both directions and horizons of one, four and eight steps. With final nondecaying component set to zero, backward elimination of the graph at each step agrees exactly with the initial constraint from the full transfer matrix. Gaussian elimination after the overlap correction recovers the predicted ranks with no settings fixed, about half fixed and all fixed. Deliberately identifying two time columns destroys invertibility.
* Run `python3 challenge.py` for 240 exact checks on derivatives of the Piola and kernel changes, and 216 Gaussian probes of the failure of operator-norm continuity in the free rescaled evolution. This last issue is why the spectral argument of §3 works with finitely many fixed vectors and functionals.

The accompanying Lean file checks the algebra of the corrected projection, a two-component estimate with perturbations and its zero-forcing consequence, the setting column estimate, elimination after using the leading setting rows as coordinates, and the dimension count for arbitrary finite lists. These checks leave the analytic estimates, infinite sequence argument and all fluid existence questions to the written proofs and their stated inputs.

The result concerns exactly the global exponential tracking class (2). Local convergence alone, first singular sets with accumulating sites and singularities without a recurring profile are outside it. It does not give the statistics of nearly synchronous collapse or an evolution beyond the first singular time.
