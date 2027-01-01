## Abstract

Can two gravitating particles retain a growing amount of quantum entanglement when every other particle is discarded? In three spatial dimensions we exhibit a single preparation rule with a sharp change between three and four bodies. Start with a product of pure states with independent Gaussian classical limits. For two, three and four bodies the distillable entanglement of **each remaining pair**, divided by $\log_2(1/h)$, tends respectively to $1$, $1/3$ and $0$ for our construction. These limits hold uniformly on compact time intervals away from zero. The positive rates can already be extracted as nearly perfect entangled bits from one copy. With four bodies every pair approaches the set of separable states.

The change at four depends on preparation. We give another construction for any number of particles of arbitrary positive masses, including six. For each of a prescribed countable set of nonzero times, every pair has distillable entanglement growing faster than any **one prescribed** sublogarithmic rate. This construction uses small branches of the initial superposition. We distinguish that effect from high-fidelity recovery on a regular orbit. The proofs use only regular classical trajectories for propagation. They require no result on explosive solutions.

## 1. Question and claims

[OpenAI, Newtonian explosions and superlinear escape in the semiclassical limit, §12.5, Theorem 12.3, pp. 84–86](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf) obtains divergent entanglement entropy across every full particle cut for six or more gravitating particles under hypotheses on the initial classical density. The authors emphasize on p. 85 that their assertion does not address a **two-particle reduced state** or the necessity of six particles. We also ask for growth rates in $1/h$. Classical correlations in two readings need not certify quantum entanglement after the rest of the state is lost. We address reduced entanglement and rates for explicit families. Our results do not decide the minimum number for the paper's universal assertion over preparations.

Take $N$ labeled particles in $\mathbb R^3$, in the laboratory frame. Fix positive masses $m_i$, choose units with gravitational constant one, and write $h$ for dimensionless reduced Planck constant. The Hamiltonian on the tensor product of $L^2(\mathbb R^3)$ spaces is
$$
H_h=\sum_i\frac{-h^2\Delta_i}{2m_i}
-\sum_{i<j}\frac{m_im_j}{|q_i-q_j|},
\qquad \psi_h(t)=e^{-itH_h/h}\psi_h(0).
\tag{1}
$$
We use its usual self-adjoint realization. Write $\rho_{ij,h}(t)$ for the state on particles $i,j$ after tracing out the rest, $D_{ij}$ for the distillable entanglement of that state in ebits per copy, and $L_h=\log_2(1/h)$. The two parties can perform local quantum operations and communicate classically. No operation on a lost particle is permitted. Different pairs can be tested on separate copies. We use the usual asymptotic rate with error tending to zero, finite output registers and arbitrary finite protocols of local operations and two-way classical communication. All Bell fidelities below are overlap probabilities.

By a classical law we mean a weak limit of Husimi probabilities in position and canonical momentum. We allow any product of absolutely continuous one-particle laws with finite second moments. In particular one can take independent standard Gaussian positions and velocities as in the six-body example above. All our initial states are pure products **between particles**. Their initial position and momentum second moments stay bounded.

**Theorem 1 (adding spectators).** Fix the masses and laws of four particles, and $0<\gamma\le1/3$. There are four one-particle families such that, evolving the product of the first $N$ under (1), for every pair in that system
$$
\frac{D_{ij}}{L_h}\longrightarrow
\begin{cases}
3\gamma & N=2,\\
\gamma & N=3,\\
0 & N=4 .
\end{cases}
\tag{2}
$$
The convergence is uniform on every compact $J\subset\mathbb R\setminus\{0\}$. When the limit is positive, channels using just the pair convert one copy to a state of fidelity tending to one with a maximally entangled state of the indicated rate. For $N=4$ the trace distance to the separable states tends uniformly to zero on $J$. On any prescribed countable set of nonzero times we can further arrange $D_{ij}\to0$ pointwise for $N=4$.

The rule is a sparse superposition of Gaussian packets, all squeezed in momentum. The value $\gamma=1/3$ gives the abstract's numbers. The exact rates in (2) concern this family. They are not universal bounds for other ways of realizing the same classical laws.

**Theorem 2 (tuning the input).**

1. At a prescribed nonzero time, for $2\le N\le10$ and any masses, almost every regular launch admits a product of squeezed packets centered there giving any specified pair a near-perfect entangled register at rate arbitrarily close to $1/3$ from below. Here regular means that the whole segment from time zero to observation is finite and collision free.
2. For any finite $N\ge2$ with arbitrary positive masses there are regular collinear launches giving a specified pair any positive rate below $1$ by this method.
3. Fix any countable family of nonzero observation times and any positive $r(h)=o(L_h)$. Use any finite $N\ge2$ with arbitrary positive masses and the prescribed product classical laws. There are product families giving **all** pairs $D_{ij}/r(h)\to\infty$ at each of these times. The logarithmic negativity divided by $L_h$ has limit inferior at least $1$. The families may depend on $r$ and the time list.

Part 3 is a rate statement for distillation from many copies. Its specially prepared components can have probability tending to zero. The first two parts and the positive rows of (2) instead give near-unit fidelity in one copy. None of these designs asserts typical behavior of randomly prepared quantum states.

### Context

Gravitational generation of continuous-variable entanglement between two masses has extensive precedents, including [Kumar et al., §§2–4](https://arxiv.org/abs/2206.12897). [Ghosal, Ghosal and Bandyopadhyay, subsection “Pairwise entanglement and three-body correlations”](https://arxiv.org/abs/2311.08291) compute concurrence of reduced pairs for a three-qubit model. [Li, Ling and Yu](https://arxiv.org/abs/2412.20462) study multiple masses with large spin, including three and four particles. [Carmona Rufo, Mazumdar and Sabín](https://arxiv.org/abs/2507.01007) study three-qubit protocols with decoherence. We work with the continuous motion under the unsmoothed potential (1), without a prescribed finite set of paths after launch. The claims concern the mathematics of this direct interaction. They do not establish the nature of a physical gravitational mediator.

## 2. Turning narrow joint observables into bits

Use dimensionless canonical pairs with $[Q,P]=i$. For a pure joint state, possibly with inaccessible systems, suppose
$$
\|(Q_A-Q_B)\psi\|\le e_q,\qquad
\|(P_A+P_B)\psi\|\le e_p .
$$
We use the position-bin subsystem decomposition of [Pantaleoni, Baragiola and Menicucci](https://arxiv.org/abs/1907.08210), specifically their extension to a qudit by taking the bin index modulo $d$. Here is a quantitative fidelity estimate allowing the state to be mixed on $A,B$.

**Register lemma.** For bin width $\ell$ and integer $d\ge2$, two local channels give a $d\times d$ register with overlap probability at least
$$
1-\frac{e_q}{\ell}
-\frac{(d-1)(2d-1)}6\,\ell^2 e_p^2
\tag{3}
$$
with $\Phi_d=d^{-1/2}\sum_{j=0}^{d-1}|jj\rangle$.

Use the same offset on both sides and write each position as $\theta+\ell(dn+j)+u$ with $n\in\mathbb Z$, $0\le j<d$ and $0\le u<\ell$. Factor off $j$ coherently and discard the other coordinates. A uniform $\theta$ in $[0,\ell)$ gives an average probability of different bins at most $\mathbb E|Q_A-Q_B|/\ell\le e_q/\ell$. Fix an offset no worse than this average. Write $v_j$ for the residual vector in block $jj$, with the same residual coordinate conventions for each $j$. The equal-label probability minus Bell overlap is
$$
\sum_j\|v_j\|^2-\frac1d\left\|\sum_j v_j\right\|^2
=\frac1{2d}\sum_{i,j}\|v_i-v_j\|^2.
$$
For any $s=1,\ldots,d-1$, the sum of squared differences for $j=i+s$ is bounded by the squared norm change under simultaneous translation by $s\ell$, hence by $s^2\ell^2 e_p^2$. This is a single translation estimate over disjoint blocks, so there is no extra factor $d$. Sum over $s$ to get (3). The register is a local tensor factor. Measuring the bin index itself would lose the coherences we use.

For $e_q,e_p=O(R^{-1/2})$, $R\to\infty$, choose $\ell=R^{-1/2}\log R$ and let $d$ be a power of two just below $R/(\log R)^2$. Then the overlap tends to one and $\log_2 d\sim\log_2 R$. Several disjoint canonical pairs give the sum of the rates by applying this argument to each. The infidelities add as an upper bound on joint infidelity, since the Bell projectors act on disjoint registers.

In phase-space notation $\omega((x,p),(y,q))=x^Tq-p^Ty$. The observable attached to $w$ is $\omega(w,Z)$ for the canonical vector $Z$. Two low-noise observables on a pair of particles are suitable for (3) whenever
$$
\omega(w,z)=0,\qquad \omega_A(w,z)\ne0 ,
\tag{4}
$$
where subscripts mean the contribution of that particle. Indeed the two local brackets are opposite. Rescale and complete a symplectic basis on each side, so that the observables are a position difference and momentum sum. A local metaplectic unitary implements each basis change. More generally a commuting space on which $\omega_A$ has rank $2b$ supplies $b$ such pairs by the same basis construction.

## 3. Distillation and energy bounds

We use two elementary consequences of finite-register quantum information theory. Averaging a $d\times d$ pair under $U\otimes\overline U$ preserves Bell overlap $f$ and gives
$$
f|\Phi_d\rangle\langle\Phi_d|+
\frac{1-f}{d^2-1}(I-|\Phi_d\rangle\langle\Phi_d|).
\tag{5}
$$
This follows from the scalar and traceless subspaces of the matrix conjugation representation. The averaging is local with shared randomness. The [Devetak–Winter hashing inequality, Theorem 10](https://arxiv.org/abs/quant-ph/0306078) applied to (5) lower bounds distillable entanglement by
$$
\log_2 d-H_2(f)-(1-f)\log_2(d^2-1),
$$
where $H_2$ is binary entropy. Thus fidelity tending to one retains the register rate.

For an upper bound, any pure-state ensemble of a mixed pair bounds distillable entanglement by its average one-side entropy. Indeed take independent ensemble labels for each copy and refine local operations to pure branches. The average pure-state entropy cannot increase, by concavity on the unmeasured side. If the finite output has Bell overlap $1-\delta$, the average branch entropy is at least $(1-\sqrt\delta)\log_2 d-1$. Use the pure-state trace distance, [entropy continuity](https://doi.org/10.1088/1751-8113/40/28/S18) on the finite output, and Jensen's inequality. Taking the many-copy limit proves the bound. This reasoning allows inaccessible ensemble labels and local auxiliary systems.

### Why approximate rank suffices

Trace distance is half the trace norm. Suppose the actual pair state is at distance $\delta$ from the closed convex hull of pure states of Schmidt rank at most $M$. Let its first marginal have expectation $E$ of the three-dimensional oscillator number operator, in position and momentum units scaled by $\sqrt h$. Then for some $0\le r\le 2\delta+o(1)$,
$$
D_{ij}\le\log_2 M+H_2(r)+3r\log_2\!\big(e(1+E/r)\big).
\tag{6}
$$
Here the arbitrarily small slack allows a finite approximating ensemble. The last term is interpreted by continuity at zero.

To prove (6), purify that ensemble with orthogonal labels, extending with zero-weight labels if necessary. By [Uhlmann's theorem](https://doi.org/10.1016/0034-4877(76)90060-4) and the fidelity–trace-distance inequalities, the actual state has a purification at squared vector distance at most $2\delta$ plus arbitrarily small slack. Expanding it on the same labels gives a pure-state ensemble. In each unnormalized component, the sum of squared Schmidt coefficients after the largest $M$ is its squared distance to the rank-$M$ cone. Summing these tails therefore gives $r\le 2\delta+o(1)$. Equivalently $r$ is the mean normalized tail mass.

The first $M$ eigenvectors cost at most $\log_2 M$ bits beyond the binary split. The rest, of mass $r'$ in a branch of energy $E'$, have conditional mean energy at most $E'/r'$ by positivity. The standard oscillator entropy bound follows by comparison with geometric occupation numbers in each mode, giving at most $3\log_2(e(1+E'/r'))$. Multiply by $r'$ and average. Concavity of binary entropy and of the perspective of the logarithm gives (6).

For the product families below $E=O_J(h^{-3})$. Indeed the three-dimensional Hardy inequality in each relative coordinate bounds the absolute potential expectation by $C h^{-1}\sqrt{\langle T\rangle}$, where $T$ is kinetic energy. It also gives operator relative bound zero at each fixed $h$, so (1) is self-adjoint on $H^2$. The conserved total energy is bounded above by the initial kinetic energy. Solving the quadratic inequality gives $\langle T(t)\rangle=O(h^{-2})$. The root mean square position grows by at most a constant times the integral of $\sqrt{\langle T\rangle}$, by differentiating truncated position moments and passing to the limit. This proves the bound after division by $h$. Thus trace errors tending to zero cost $o(L_h)$ in (6). The initial moment assumption alone gives $D_{ij}=O_J(L_h)$ by the same oscillator bound applied to a single marginal.

## 4. Using regular classical launches

Let $S$ be the tangent matrix of the classical flow along a regular segment. It is symplectic. For an initial packet centered at the classical launch, expand the potential to second order at the moving reference orbit. Translation to the orbit, removal of the classical action and scaling by $\sqrt h$ give a quadratic evolution implementing $S$. This follows by inserting the displacement into the Schrödinger equation, where Hamilton's equations cancel the linear terms. The covariance matrix of a Gaussian transforms by $V\mapsto SVS^T$. A linear observable $\omega(w,Z)$ pulls back to $\omega(S^{-1}w,Z)$.

Use packet widths $h^\alpha$ and $h^{1-\alpha}$ in conjugate directions, with $1/3<\alpha<1/2$. In dimensionless units put
$$
R=h^{2\alpha-1}.
$$
A horizontal packet has wavefunction proportional to
$$
\exp\left(-|q-q_0|^2/(2h^{2\alpha})+i p_0^T(q-q_0)/h\right).
\tag{7}
$$
Its covariance in centered dimensionless coordinates is $\frac12\operatorname{diag}(R I,R^{-1} I)$. We also use local symplectic transforms of such packets, fixed for a given orbit and choice of time. Their broad directions span a Lagrangian, a maximal subspace on which $\omega$ vanishes. If $w$ lies in this subspace then $\omega(w,Z)$ has standard deviation $O(R^{-1/2})$.

**Approximation.** The exact evolution of a packet differs in norm from this moving quadratic solution by $O_J(h^{3\alpha-1})$, uniformly on a compact regular segment. In the classical tube the potential remainder is bounded by a constant times the cube of displacement. All centered position moments of the quadratic Gaussian have the corresponding bounds with length scale $O_J(h^\alpha)$ since $S$ stays bounded. Away from the tube, cut off the Gaussian smoothly. Its norm and first derivatives there are exponentially small up to powers of $h^{-1}$. Applying Hardy to this cutoff controls multiplication by each Coulomb singularity. Duhamel's inequality divides the integrated error by $h$, proving the assertion. This proof uses a fixed tube along a regular orbit, without a uniform estimate as the orbit approaches collision. We handle varying launch lists in §6.

## 5. One regular branch with horizontal packets

Write $C=S_{qq}$, $K=S_{pq}C^{-1}$ where defined. The broad subspace after propagation is the graph $(x,Kx)$, with $K$ symmetric. Index its blocks by particles and examine particles 1 and 2. The conditions verified below are generic at any fixed nonzero time on the regular domain.

**Two bodies.** For invertible $K_{12}$ the restriction of $\omega_1$ to this graph has rank six. Indeed in the two position blocks its matrix has off-diagonal blocks $K_{12},-K_{12}^T$ and zero diagonal. By (3)–(4) we can extract three registers, totaling $3\log_2 R+o(\log R)$ bits.

**Three bodies.** To use (4) after particle 3 is lost we need graph vectors supported on particles 1 and 2. They are parameterized by
$$
x_1=u,\qquad x_2=-K_{32}^{-1}K_{31}u,\qquad x_3=0.
$$
Set
$$
M=K_{13}^{-1}K_{12}K_{32}^{-1},\qquad W=M-M^T .
$$
On this subspace the local bracket has matrix $-K_{13}W K_{31}$. For $W\ne0$ it has rank two, giving one register at rate $\log_2 R+o(\log R)$. Crucially, the observables used for this recovery involve only the retained pair.

**At least four bodies.** If
$$
\begin{pmatrix}K_{13}&K_{14}\\ K_{23}&K_{24}\end{pmatrix}
\tag{8}
$$
is invertible then projection of the broad graph onto the pair's phase space is onto. First prescribe both positions, then obtain the two momenta by solving for $x_3,x_4$. The ideal pair covariance is bounded below by a positive constant times $R I$. Once this exceeds $I/2$ the pair state is separable. Indeed subtract the vacuum covariance $I/2$, sample displacements with the remaining positive covariance and average displaced product vacuum states. The Gaussian characteristic function gives exactly the required pair state.

### Why the three-body rate cannot be exceeded on this branch

Extracting one register gives a lower bound only. For an upper bound we construct a convex decomposition with little entanglement. We can analyze a hypothetical measurement on the lost particle because averaging over its outcomes leaves the pair unchanged. The parties neither perform that measurement nor learn its outcome.

Assume $W_{12}\ne0$ in spatial coordinate indices. Define
$$
a=W e_2,\qquad b=-W e_1/W_{12},\qquad U=M-ab^T .
$$
In three dimensions $ab^T-ba^T=W$ by entrywise multiplication. Thus $U$ is symmetric. Assume $U$ invertible, another generic condition. In dimensionless centered coordinates on particle 3 apply the phase
$$
\exp\{i x_3^T(U^{-1}-K_{33})x_3/2\},
$$
then Fourier transform there. Use the resulting momentum variable as the ensemble label.

For clarity, write the centered Gaussian before this operation in the form $\exp(i x^T Z x/2)$ up to normalization. Its complex symmetric matrix is
$$
Z=(S_{pq}+iR^{-1}S_{pp})(C+iR^{-1}S_{qp})^{-1}
 =K+iR^{-1}C^{-T}C^{-1}+O(R^{-2}).
\tag{9}
$$
Indeed the linear annihilator $p-iR^{-1}q$ of the initial packet transports by $S$, giving the first expression. For the second use symplecticity. Writing $A$ for the retained pair and completing the Gaussian integral, every conditional state has, up to local displacements, the matrix
$$
Z_{AA}-Z_{A3}(Z_{33}+U^{-1}-K_{33})^{-1}Z_{3A}.
$$
Its leading real part is $K_{AA}-K_{A3}U K_{3A}$, with **rank-one cross block**
$$
K_{12}-K_{13}U K_{32}=K_{13}ab^T K_{32}.
\tag{10}
$$
The first imaginary coefficient is $T^TC^{-T}C^{-1}T>0$ for $T=(I,-(U K_{3A})^T)^T$ in block notation, since differentiating the Schur complement restricts the perturbation to the stationary graph. The linear term from the measurement outcome changes only the position and momentum means.

For both three and two bodies we now bound the effective Schmidt rank. For two bodies simply use (9). Remove the local diagonal phases of the leading real matrix, rotate locally to singular directions of its cross block and set $x=\sqrt R\,y$ by local dilations. If the cross rank is $b_0$, there are $b_0$ rapid terms with coefficients of order $R$ in the cross phase. The remaining quadratic phase coefficients stay bounded. The Gaussian amplitude in $y$ has a uniformly positive definite and bounded precision matrix. Hence on particle 1 all coordinate variances are bounded and only $b_0$ momentum variances can be as large as $O(R^2)$. This follows by differentiating the wavefunction. On these $b_0$ modes stretch position by $\sqrt R$ and shrink momentum by $\sqrt R$ once more.

The three oscillator energies on particle 1 are now $O(R)$ in $b_0$ modes and $O(1)$ otherwise. Truncate oscillator indices at the respective scales times $(1+\log R)^2$. Markov's inequality shows that the squared norm lost tends to zero, uniformly over the displaced conditional states. Reversing local unitaries preserves Schmidt rank. Thus the ideal pair state is at vanishing trace distance from the closed convex hull of pure states of Schmidt rank at most
$$
O\big(R^{b_0}(1+\log R)^6\big),
\tag{11}
$$
with $b_0=3$ for two bodies and $b_0=1$ for three. This matches the leading rate of the extracted registers by (6).


### Genericity at a fixed time

Let $d=q_j-q_i$, $e=d/|d|$ and write
$$
T_{ij}=|d|^{-3}(I-3ee^T).
$$
In the formulas below this is evaluated at launch. For small signed time $s$ the off-diagonal tangent blocks and graph blocks satisfy
$$
C_{ij}=\tfrac12s^2m_j T_{ij}+O(s^3),\qquad
K_{ij}=s m_i m_j T_{ij}+O(s^2)\qquad(i\ne j),
\tag{12}
$$
while $C=I+O(s^2)$. This follows by differentiating the forces. In particular all individual blocks of $C$ and all off-diagonal blocks of $K$ are invertible at sufficiently small nonzero times for each fixed launch.

For three particles use positions $(0,0,0),(1,0,0),(0,1,0)$. Then
$$
\lim_{s\to0} 2^{-3/2}m_3^2 s M
=\begin{pmatrix}-1/2&-3/2&0\\-3/8&-1/8&0\\0&0&1\end{pmatrix}.
$$
For this scaled matrix $W_{12}=-9/8$ and $\det U=-5/64$. For (8) put the first four particles at positions $0,1,2,3$ on the first axis. After nonzero mass factors and a common invertible tensor, the leading block test reduces to the scalar determinant $1/64-1/27\ne0$. Other particles can be anywhere distinct. Relabeling gives witnesses for each pair separately.

All tests use nonvanishing of real analytic expressions, after clearing denominators and also testing the denominators. Each leading coefficient we need is analytic in the launch data on the connected collision-free configuration space times momentum space, and is nonzero somewhere by the preceding examples. We explain why this suffices even on possibly disconnected domains of survival to a fixed $t\ne0$.

Newtonian similarity multiplies positions by $\lambda$, momenta by $\lambda^{-1/2}$ and elapsed times by $\lambda^{3/2}$. It conjugates $S$ by the phase-space scaling, preserving $C$ and multiplying $K$ by a common factor. Thus if a test failed on an open set at $t$, then for every launch interior to that set it would fail on an interval of times near $t$. Indeed scale nearby launches back to that point. Real analyticity in time along the regular segment implies failure all the way to small signed times, forcing a leading coefficient to vanish on an open set of launch data. This is impossible by analyticity and the witnesses. One can apply the argument successively to the tests with denominators restricted to the open set where previous tests passed. The resulting exceptional sets have Lebesgue measure zero by the real analytic zero-set theorem. This proves genericity for every fixed $t\ne0$ in the regular domain.

## 6. A common preparation over a continuum of times

For $N\le4$ the classical orbit is complete in both directions for almost every launch. Here we use the classical three-body singularity criterion of Painlevé, [Saari's collision nullity theorem](https://doi.org/10.1090/S0002-9947-1973-0321386-0) and [Saari's four-body global existence theorem](https://doi.org/10.1016/0022-0396(77)90100-0). For two bodies nonzero relative angular momentum already suffices. The four-body assertion is in ambient phase volume and suffices for our absolutely continuous laws.

Draw an infinite list of centers independently for each particle from its prescribed law, with independence also between particles. Use the first $k$ centers on each list. A branch is a tuple of one label $(i,j)$ per particle, with $j\le k$. All these tuples have complete orbits almost surely, by countability. We show there is a choice of lists with two properties.

* On each prescribed countable set of nonzero times, all tuples pass the tests of §5 and all distinct tuples have mutually distinct output positions on **each** particle.
* At any nonzero time, at most $O_N(k^{N-1})$ tuples either fail a test or share some particle's output position with another tuple. The bound is uniform in time.

Here and below the first property means that the set of times is prescribed before choosing the lists. Consider elementary events given by one tuple failing a test, or two tuples having coincident positions on one output particle. At a fixed nonzero time the former events are null by §5. For the latter vary one initial label belonging to only one tuple. The derivative in its position of the output position on any particle is a block of $C$, invertible almost everywhere. Local invertibility in that variable and absolute continuity give probability zero, by conditioning on all other data including that label's momentum.

On any compact interval away from zero, each elementary event can occur only finitely often almost surely. Use analyticity in time, cleared numerators and denominators and nonvanishing at a fixed nonzero time. Almost surely no two events involving disjoint sets of labels occur at the same nonzero time. Indeed condition on the labels of the first event and apply the fixed-time assertion at its finite list of exceptional times for the independent second event. Use a countable exhaustion of times and all label choices.

At a time with at least one event in the first $k$ labels per particle, take the labels of one such event. At most $2N k^{N-1}$ tuples use any of these labels. All other tuples pass their own tests and have distinct output positions among themselves on every particle. Thus each tuple in the first group can collide in position with at most $N$ tuples in the second. This proves the uniform count. Choose lists satisfying both properties for all three systems, as well as weak empirical convergence and convergence of empirical second moments by the strong law.

### Reading the branch and controlling the discarded amplitudes

At a fixed level take on each particle the normalized equal-amplitude sum of its $k$ packets (7), with exponent $\alpha$ fixed at that level. For fixed lists the overlaps of distinct initial packets vanish exponentially in a positive power of $1/h$. The same holds for cross terms in second moments by Gaussian integration. Their Husimi distributions concentrate at distinct centers, so their integrated absolute Husimi cross terms vanish by Cauchy–Schwarz on disjoint neighborhoods and their complements. Thus we obtain the intended empirical laws as $h$ tends to zero at a fixed level.

For any compact $J$ away from zero, allow the good subset of tuples to depend on observation time. For fixed lists we can take finitely many neighborhoods covering $J$ in which the chosen good subsets work with uniform positive separation and uniform bounds on all inverses used in §5. Indeed at each time keep only the good tuples there. The tests and separation persist on a neighborhood. For the local symplectic bases use a fixed choice of nonzero pivots near that time and symplectic elimination. Compactness then gives the required finite cover with margins, and there are only finitely many regular segments to control in §4. At any finite list of the prescribed times we also keep all tuples there.

Dropping the others and normalizing changes the vector by $O_N(k^{-1/2})+o_h(1)$ uniformly on $J$. This follows at launch by near-orthogonality and the uniform count, and persists by unitarity. For fixed lists replace each retained branch by its moving quadratic solution at cost $O_{k,J}(h^{3\alpha-1})$ in norm. The following operations use only separated positions on the chosen good subset.

* For a positive-rate lower bound, a party projects onto disjoint position balls about the possible centers on that particle, reporting the label to the other party. Gaussian tails outside a branch's correct ball vanish exponentially. The measurement therefore identifies the branch with asymptotically negligible disturbance on that branch. More explicitly, the isometry recording the ball index differs on each branch vector by at most twice the square root of its tail probability from appending its correct label. Sum the errors over the fixed finite list. The parties apply the branch-specific decoders of §5, with common register sizes, and forget the label.
* With a lost particle, the same recording operation on that particle before tracing it out leaves the reduced state unchanged. Thus the reduced state is within vanishing trace error of the mixture of the ideal branches. This is an upper-bound argument using partial trace only. No party receives help from the lost particle. For three bodies use (11) on this mixture. For four bodies it is separable when $R$ is large enough.
* For two bodies retain the coherent sum in the upper bound. Approximate each vector by its rank truncation in §5. For fixed $k$ the norm errors sum to $o_h(1)$, and the total Schmidt rank is at most $k^2$ times the bound (11).

All trace errors here tend to zero for fixed lists once the cost of dropping tuples has been separated out. Equation (6) applies to the original reduced state, with its own energy bound.

### Taking the limits

Use $k=k_n\to\infty$, $J_n=\{1/n\le|t|\le n\}$, the first $n$ prescribed times and $\alpha_n\in(1/3,1/2)$ tending to $(1-\gamma)/2$. On $h_{n+1}<h\le h_n$ use level $n$. Choose successively smaller thresholds $h_n$ so every fixed-level error tending to zero just discussed is at most $1/n$ for $h\le h_n$, and all additive logarithms of fixed-level constants in rank bounds are $o(L_h)$ along this choice. Include initial moments and weak convergence, for example using bounded Lipschitz distance. We can also ensure $\log R\to\infty$ and $\log_2 R/L_h\to\gamma$.

For the first $n$ prescribed times in the four-body case there is no discarded tuple cost and no rank truncation. Once $R$ is large, only exponentially small tails and $O_n(h^{3\alpha_n-1})$ norm errors remain. Make these errors times $L_h$ tend to zero by decreasing $h_n$ further. Then (6) with $M=1$ gives $D_{ij}\to0$ there. For uniform estimates the discarded tuple cost tends to zero, enough for (6) divided by $L_h$. The extraction lower bounds follow from (3) and (5). This completes Theorem 1.


## 7. Tuning a product at a regular launch

Now allow the squeezed directions at each particle to depend on the whole prescribed orbit and the pair we wish to recover. This still requires no initial entanglement. For target particles 1 and 2 choose phase vectors $w,z$ supported on their output. We seek
$$
\omega_i(S^{-1}w,S^{-1}z)=0\quad(1\le i\le N),
\qquad \omega_1(w,z)\ne0.
\tag{13}
$$
Then $\omega(w,z)=0$ by symplecticity. On each input particle the span of the two local projections of the pulled-back vectors is isotropic. Extend it to a Lagrangian by symplectic linear algebra, and take a locally transformed packet broad on that Lagrangian. By §4 both output observables have standard deviation $O(R^{-1/2})$. Sections 2–4 prove the desired one-copy statement at any rate $1-2\alpha<1/3$ with $\alpha\in(1/3,1/2)$.

### A rank test through ten bodies

Parametrize by the regular **output** phase point and propagate backwards for a signed time $s$ to the launch. For fixed $w$ use rows acting on $z$ in the 12-dimensional target space. Write $\omega_i(s)$ for the bracket contributions of the two transported variations. Independence of the $N$ rows $\omega_i(s)$ and the row $\omega_1(0)$ suffices for (13). Since $\sum_i\omega_i(s)=\omega_1(0)+\omega_2(0)$, equivalently test
$$
\omega_1(0),\quad \omega_2(0),\quad
\omega_1(s)-\omega_1(0),\quad
\omega_i(s)\ \ (3\le i\le N).
\tag{14}
$$
All rows kill $w$, so this particular independence test allows at most $N=10$.

Use coordinates $x=(\widehat q_1,\widehat q_2,\widehat p_1,\widehat p_2)$ for a variation at the output, where $\widehat q_j=m_j\delta q_j$ and $\widehat p_j=\delta p_j$. In the first two rows of (14) multiply by $m_j$ to get ordinary brackets in these coordinates. In the third row divide by $s$. Its limit is
$$
\widehat q_1(w)^T T_{12}\widehat q_2(z)
-\widehat q_1(z)^T T_{12}\widehat q_2(w).
$$
The kinetic terms and the symmetric derivative of the force in the first particle's own position cancel. Here all tidal tensors are evaluated at the output.

For $i\ge3$ put
$$
A_i x=\sum_{j=1,2}T_{ij}\widehat q_j(x),
\qquad B_i x=\sum_{j=1,2}\big(\dot T_{ij}\widehat q_j(x)+T_{ij}\widehat p_j(x)\big).
$$
These are the second and third time derivatives of the spectator position variation at zero. Its initial position and velocity variations vanish. Consequently
$$
\delta q_i(s)=s^2 A_i x/2+s^3 B_i x/6+O(s^4),
\qquad
\delta p_i(s)=m_i(s A_i x+s^2 B_i x/2)+O(s^3).
$$
The order-three term in the bracket cancels. On multiplying the spectator row by $12/(m_i s^4)$ its limit is
$$
(A_iw)^T B_i z-(A_i z)^T B_i w .
\tag{15}
$$
These rescalings remove all masses from the leading rows at fixed output positions and velocities.

Here is an exact witness. Use target positions $(-1,0,0),(1,0,0)$, velocities $(0,1,0),(0,0,1)$, and
$$
w=(1,2,0,\ 3,-1,1,\ -1,0,1,\ 0,1,2).
$$
Use the first $N-2$ spectators from this table, whose entries are positions and velocities.

| Particle | Position | Velocity |
|---|---|---|
| 3 | $(0,0,1)$ | $(1,1,1)$ |
| 4 | $(0,1,0)$ | $(2,1,3)$ |
| 5 | $(0,1,1)$ | $(0,1,2)$ |
| 6 | $(0,-1,0)$ | $(-1,3,0)$ |
| 7 | $(0,0,-1)$ | $(1,0,1)$ |
| 8 | $(0,2,1)$ | $(2,-1,1)$ |
| 9 | $(0,1,-1)$ | $(-2,3,-1)$ |
| 10 | $(0,-1,-1)$ | $(0,1,0)$ |

Multiply the third limiting row by $8$ and the spectator rows (15) by $r_i^6$, with $r_i$ the common distance of spectator $i$ from either target. Now all entries are rational. For replication, with $d=q_j-q_i$, $u=v_j-v_i$, $a=d^Td$, the two tensors after removing inverse-cube factors are
$$
|d|^3 T_{ij}=I-3dd^T/a,\qquad
|d|^3\dot T_{ij}=-3\big((d^Tu)I+ud^T+du^T\big)/a
+15(d^Tu)dd^T/a^2.
$$
The determinant of the first eleven columns at $N=10$ is $-270994095/4$ by rational elimination. Each shorter list is a prefix of this independent row list.

This proves the required rank at sufficiently small signed times for examples for each $N$. For genericity at a prescribed time, the failure condition is that all order-$(N+1)$ minors vanish identically as polynomials in $w$. Equating their coefficients to zero gives finitely many analytic tests. This joint condition is preserved by Newtonian similarity, since the variation variables can be scaled too and each local bracket gains the same nonzero factor. If failure contained an open set, continue in time exactly as in §5. All the leading minors above would vanish for every $w$ on that open set of output data. This contradicts the exact witness by analyticity on the connected collision-free data space. Thus failure is null, and the regular flow diffeomorphism transfers that conclusion to launch data. This proves part 1 of Theorem 2.

### Two transverse modes for any number of arbitrary masses

The dimension limit of (14) can be bypassed by solving for the orbit itself. Fix distinct output positions $a_i$ on the first axis. Use velocities $v_i$ along that axis, initially treated as parameters, with $v_1=v_2=0$. The orbit stays collinear on a small time interval. The two transverse tangent systems decouple from the longitudinal system and from each other. They are identical.

In one transverse system the off-diagonal tensors reduce to scalars $t_{ij}=|a_j-a_i|^{-3}$. Use **unscaled** position and momentum variations on the targets
$$
w=(1,1,\ 0,0),\qquad z=(0,1,\ s\beta,-s\beta).
$$
All spectator entries vanish at the output. These vectors have total bracket zero at every $s$. Vary $\beta$ and the $N-2$ spectator velocities. We impose the equations
$$
\frac{\omega_1(s)}s=0,\qquad
\frac{12\omega_i(s)}{m_i s^4}=0\quad(i\ge3).
\tag{16}
$$
The functions extend analytically to $s=0$. Indeed the Taylor cancellations in (14)–(15) hold before substituting $s$-dependent vectors. The extended left sides at zero are
$$
\beta+m_1m_2 t_{12},\qquad
m_1m_2 t_{i1}t_{i2}
\left(\frac{\dot t_{i2}}{t_{i2}}-\frac{\dot t_{i1}}{t_{i1}}\right).
$$
Here $\dot t_{ij}/t_{ij}=-3(v_j-v_i)/(a_j-a_i)$. Thus the system at zero is solved by $\beta=-m_1m_2 t_{12}$ and zero spectator velocities. Its Jacobian in the chosen parameters is diagonal with nonzero entries. In particular each spectator's factor after removing $m_1m_2 t_{i1}t_{i2}$ is
$$
3\left(\frac1{a_2-a_i}-\frac1{a_1-a_i}\right)\ne0.
$$

The implicit function theorem solves (16) for all sufficiently small signed $s$ near zero. The second target bracket vanishes automatically at the launch by conservation of the total bracket. For nonzero $s$ the output bracket on the first target is $s\beta\ne0$. Thus (13) holds. The same choices work simultaneously in the orthogonal transverse system, with no mixed brackets. Similarity gives the required regular orbit and the two pairs of observables for the prescribed observation time.

In each transverse phase plane at each particle, the two pulled-back variations span at most one line. Take the initial packet broad on that line, choosing an arbitrary line for a zero span. Use width $h^\alpha$ only in these broad transverse directions, now with $1/4<\alpha<1/2$. Keep the longitudinal modes at ordinary width $\sqrt h$. At a collinear orbit, rotation by $\pi$ about the axis changes the sign of every transverse displacement. Thus Taylor terms containing an odd total count of transverse derivatives vanish. The potential remainder on the quadratic Gaussian has norm
$$
O(h^{3/2}+h^{1/2+2\alpha}+h^{4\alpha}),
$$
by retaining the longitudinal cubic and mixed cubic terms and bounding all fourth order terms in the tube. The tail proof of §4 still applies. After division by $h$ the error vanishes. By (3) two independent registers are recovered at total rate $2(1-2\alpha)$, proving part 2 of Theorem 2.

## 8. Many pairs in the same state

To prove part 3, we add a small number of special packets at each level to a bulk preparation giving the required classical laws. We will not need to control the evolution of the bulk, or of any joint packet tuple formed by inconsistent choices. Quantum interference is the difficulty. We choose local phases so that none of the desired overlaps is canceled.

Fix a level $n$. Take an ordinary normalized finite superposition of coherent packets on each particle approximating its prescribed law, as in §6 at launch only. Use increasingly accurate lists as $n\to\infty$. Denote the bulk by $u_i$. Form a list of $K$ tasks consisting of all pairs and the first $n$ prescribed nonzero times, or the whole time list if shorter. Assume it is nonempty. For each task $b$, obtain from §7 a product of normalized packets $g_{ib}$ using the collinear construction with $\alpha_n\downarrow1/4$. Take the product of the local vectors
$$
u_i+\eta_n\sum_{b=1}^K e^{i\theta_{ib}}g_{ib}
\tag{17}
$$
and normalize. Choose $\eta_n>0$ sufficiently small that on each particle the added term has norm, position norm and physical momentum norm at most $1/(2n)$ uniformly in the phases for sufficiently small $h$. This is possible since the list is finite with fixed packet centers and frames. The normalizing divisor for the whole product is at most $2^N$. These perturbations preserve the limiting laws and moment bounds.

### One phase choice for every task at that level

For a task, use its specified evolution and local register isometries, including all discarded coordinates in a reference Hilbert space. Take the Bell projection on the two extracted registers of the pair, regarded jointly as one Bell register of dimension $d$ per party. On the intended product branch this projection has norm tending to one. Take inner product against the unit vector along that projected branch. Applying the resulting linear functional to the unnormalized product in (17) yields a multiaffine polynomial $P_b$ in the unit complex phase variables. Its coefficient at $\prod_i e^{i\theta_{ib}}$ has magnitude at least $\eta_n^N/2$ for sufficiently small $h$. The monomial identifies exactly that tuple. All the polynomials have absolute value at most $2^N$ on the torus.

For a multiaffine polynomial $P$, any nonzero coefficient $c$ satisfies
$$
\int \log|P|\,d\theta\ \ge\ \log|c|
$$
for normalized uniform phase measure. Indeed the circle average of $\log|a+b e^{i\theta}|$ is $\log\max(|a|,|b|)$ by the one-variable Jensen formula. Successively keep either coefficient specified by the desired monomial. The upper bound on the log allows iterated integrals with possible value $-\infty$ before the final finite lower bound.

Apply this to the sum of the logarithms of $|P_b|/2^N$. At one joint phase choice their product is at least $(\eta_n^N/2^{N+1})^K$. Since each factor is at most one, every task on the normalized state has Bell overlap probability at least
$$
f_n=(\eta_n^N/2^{N+1})^{2K}.
\tag{18}
$$
This argument makes no assumption of distinguishable branches. It allows all unwanted tuples to contribute to the same outputs.

### From a small overlap to a distillation rate

Take $d$ a power of two by the choices in §2. With actual overlap $f\ge f_n$ use the averaging (5). Split both registers into matching blocks of equal size $k$, the largest power of two at most $d f_n^2$, and measure the block labels. Keep equal outcomes, an operation permitted by two-way classical communication. The Bell part passes with certainty and gives $\Phi_k$ after relabeling. The orthogonal part passes with probability $(dk-1)/(d^2-1)\le 2f_n^2$. Thus acceptance has probability at least $f_n$, and the accepted state has Bell overlap at least $1-2f_n$. Applying §3 after another averaging gives
$$
D_{ij}\ \ge\ f_n\big((1-4f_n)\log_2 k-1\big)
\tag{19}
$$
when the right side is positive. Indeed independent trials supply the requisite fraction of accepted copies with probability tending to one at every strictly smaller fraction.

The logarithmic negativity is $\log_2\|\rho_{ij,h}^{\Gamma}\|_1$, with partial transpose on the second party and possible value $+\infty$. It is at least $\log_2(d f_n)$. For a finite register, partial transpose of the Bell projector is the swap divided by $d$. Product local channels cannot increase the transposed trace norm, since conjugating the second channel by transposes gives another channel. This argument applies directly when the transposed input is trace class, and the extended bound is automatic otherwise.

As in §6 decrease the successive $h_n$ so that all estimates at level $n$ hold for $h\le h_n$, $f_n\to0$, $|\log f_n|/L_h\to0$ and $r(h)/(f_n L_h)\to0$. The first limit can be enforced by diminishing $\eta_n$ before choosing $h_n$. Our dimensions satisfy $\log_2 d/L_h\to1$ and therefore $\log_2 k/L_h\to1$. Every prescribed task is included at all sufficiently high levels. The bounds prove part 3.


## 9. Replication and limits

The Python check uses rational arithmetic for the triangle and collinear four-body determinant witnesses. For a different test it differentiates a symplectic time-stepping map on regular launches, forms the ideal reduced covariance and evaluates Gaussian logarithmic negativity from its partially transposed symplectic eigenvalues, following [Vidal and Werner, Eq. (57)](https://arxiv.org/abs/quant-ph/0102117). This gives a diagnostic independent of the Schur ensemble.

With 512 steps to time $0.21$ the following values are in bits. The test uses the first two or three positions of the triangle for the smaller systems and the collinear witness for four bodies, with unequal masses and perturbed velocities. It tests a single branch in each system.

| Particles | $\log_2 R=10$ | $14$ | $18$ | $20$ |
|---|---:|---:|---:|---:|
| 2 | 27.232 | 39.232 | 51.232 | 57.232 |
| 3 | 8.704 | 12.704 | 16.704 | 18.704 |
| 4 | 0 | 0 | 0 | 0 |

The calculation is repeated at negative time. Direct numerical solutions of the unexpanded equations (16) for 3, 6 and 12 unequal masses at signed times $0.20,-0.16,0.19$ give target bracket magnitudes near $0.118,0.092,0.110$. At 48 steps the scaled residual is below $10^{-9}$ in each case. Replaying the settings at 512 steps raises the residual to about $10^{-5}$. These are discrete-map diagnostics. The existence proof relies on the local analytic system at zero and similarity. The check also tests the Schur expansion, and a discrete version of (3) with an inaccessible auxiliary system, tracing out the integer blocks and remainders explicitly.

The Lean proofs verify rational identities and inequalities for arbitrary finite register lists, the three-dimensional skew correction, the spectator expansion and velocity equation, and the postselection bound. They do not formalize the dynamics, analytic limits or quantum information theorems.

The two results differ in what the observer can count on. Theorem 1 gives a uniform leading rate across compact time windows, with decoders allowed to depend on the measurement time and pair. Theorem 2 gives rapid growth at prescribed times, with no lower bound of order $L_h$ for distillation in its small-branch construction. In particular at four bodies and at the same Gaussian classical law, one can get either vanishing or diverging distillable entanglement at every time in a prescribed countable list. The classical law does not determine the answer. These are ideal closed-system limits with no estimate of the required laboratory scales, control precisions or environmental noise.
