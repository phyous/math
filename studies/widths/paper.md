## Abstract

A positive probability of Newtonian explosion would not mean that explosion is stable under small changes of launch data. We prove that **no open set** consists of forward finite-time escapes, for any number of positive masses in the plane or in space. For ordinary motion on full phase space the new range begins at five bodies. This remains true on regular energy and angular momentum levels, and even if isolated binary collisions are continued.

The estimate behind the result is quantitative. On bounded launch patches of bounded energy the Gromov width of the data reaching radius $R$ by time $T$ is $O(T/R)$ when $R/T$ is large and $R$ is sufficiently large. Thus a canonical ball in that set has radius at most $O(\sqrt{T/R})$. The estimate does not bound phase volume. We first prove it directly for ordinary motion. To handle binary collisions, including a collision exactly at the observation section, we lift all pair separations and use a Lagrangian displacement bound.

A different question asks if there is an open set on which **some** finite-time singularity always occurs. We show that such a set would require dense multiple collision ends even after continuing through isolated binary impacts. We leave that possibility open.

## 1. What positive volume leaves undecided

[OpenAI, Sharp phase-volume thresholds for Newtonian explosion and superhyperbolic escape, Theorem 1.1 and p. 2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/paper.pdf) announces positive phase volume of noncollision singularities from six bodies onward. Its introduction distinguishes an open-set question attributed to Barry Simon, *Fifteen problems in mathematical physics*, Problem 1A, pp. 425–427. Can initial conditions failing to give global motion contain an open set? We cite this historical question through that introduction.

For ordinary trajectories the full-phase-space empty-interior conclusion through four bodies already follows from stronger classical results. See [Saari, A global existence theorem for the four-body problem of Newtonian mechanics](https://doi.org/10.1016/0022-0396%2877%2990100-0) and the historical discussion in [Quaschner, §1](https://arxiv.org/abs/2609.00876). A null set has empty interior. Ambient measure zero alone would give no corresponding statement on an individual level of the integrals, and the continuation convention at a binary collision requires its own argument. The estimate below concerns escape to unbounded distance by a finite time. A bounded collision is a different possible obstruction to ordinary continuation.

Two outcomes have to be distinguished. Escape sends the diameter to infinity in finite time. A collision can interrupt ordinary motion with finite limiting positions. We exclude an open set of escapes and constrain how collisions would have to intervene in an open set of failures of global motion. The arguments work independently of the positive-volume assertion and do not verify its construction.

Use units with gravitational constant one, $N\ge2$ particles of fixed masses $m_i>0$, positions $x_i\in\mathbb R^d$ with $d=2$ or $3$, and mass coordinates
$$
q_i=\sqrt{m_i}\,x_i,\quad p_i=\sqrt{m_i}\,\dot x_i,\quad
U(q)=\sum_{i<j}\frac{m_i m_j}{|x_i-x_j|},\quad
H=\frac{|p|^2}{2}-U(q)=E .
\tag{1}
$$
Use laboratory coordinates or their centered version, obtained by imposing zero center of mass and zero total momentum. In each case $q,p$ lie in the same Euclidean space $V$, of dimension $n$. We write $r=|q|$, $D=q\cdot p$ and $\rho=\min_{i<j}|x_i-x_j|$. A launch has no coincidences. The diameter and centered radius are comparable with constants depending only on the masses. The laboratory radius differs from the centered radius by at most the norm of the center-of-mass component, which grows at most linearly in time.

Ordinary motion stops at the first singularity. We also consider the continuation through an isolated collision of exactly one pair given by the Levi-Civita or Kustaanheimo–Stiefel change of variables in §4. We call this binary continuation. Only finitely many impacts are allowed on any compact segment strictly inside the continued lifetime. Coincidence of three or more bodies or simultaneous impacts of two or more pairs are called multiple collisions. They are outside this continuation rule.

For a set of launches in the full phase space, Gromov width means the supremum of $\pi b^2$ over symplectic embeddings of an open Euclidean ball of radius $b$ and dimension $2n$ into the set. The standard symplectic form is $\sum dq_i\wedge dp_i$, with the inner product over spatial components understood. A usual Euclidean ball in these coordinates is allowed. So are its images under canonical transformations.

**Theorem 1 (reaching a distant radius).** Fix bounds $r(0)\le A$, $|E|\le B$. For $T>0$ and $R\ge C(1+T)$ the launches reaching $r\ge R$ by time $T$ have width at most
$$
C\,T/R .
\tag{2}
$$
Here and below constants may depend on $A,B,N$ and the masses. The assertion holds both for ordinary motion and with binary continuation, including a crossing at the instant of impact. For the latter it suffices that the orbit reaches the indicated radius along a segment with finitely many isolated impacts. One may use diameter in place of radius with an adjustment of constants.

**Theorem 2 (relative interior).** In the entire launch space, on a fixed energy surface, and on the regular part of a fixed joint level of energy and angular momentum, the launches with unbounded $r$ in finite forward time have empty relative interior. This holds for either rule of motion and also in the backward direction. For joint levels we use full rank of the map $(H,J)$, with $J=\sum_i q_i\wedge p_i$ identified with a scalar in the plane and a vector in space.

In particular, even with binary continuation any open family of launches all having finite forward lifetime must contain a dense set whose continued motion has bounded positions with a multiple collision limit. In the ordinary version of the last assertion we exclude the centered planar binary at angular momentum zero, where a radial collision is forced. We give the details of this distinction in §8.

The ordinary proof in §§2–3 needs only one symplectic displacement estimate and the virial identity. The remainder handles the additional difficulties of continuation and constrained initial data.

## 2. A small displacement at large radius

Write $\lambda=p\cdot dq$ for the canonical one-form, using symplectic form $-d\lambda$. We use two standard results in the following form.

* A compactly supported Hamiltonian displacing a symplectically embedded ball of radius $b$ has Hofer cost at least $c b^2$, for a universal $c>0$, by the [Lalonde–McDuff energy-capacity inequality](https://doi.org/10.2307/2118524). The cost is the time integral of the oscillation in space.
* For a closed embedded Lagrangian in a cotangent bundle of a closed manifold, suppose the integrals of the canonical one-form along its loops lie in $a\mathbb Z$, $a>0$. A Hamiltonian displacing it costs at least $a$. This follows from [Chekanov's theorem](https://doi.org/10.1215/S0012-7094-98-09506-0), also stated in [Tonnelier, Theorem 0.1](https://arxiv.org/abs/0912.0439). The ambient symplectic manifold is geometrically bounded and exact. There are no nonconstant holomorphic spheres and every nonconstant holomorphic disk with boundary on the Lagrangian has positive area in $a\mathbb Z$ by Stokes' theorem.

We only displace compact tests. A compact region over an open base can be put in the cotangent bundle of a closed manifold by taking a smooth relatively compact neighborhood of the projected set and doubling a compact neighborhood with boundary. The Hamiltonians below are cut off before that boundary. The second result also suffices in our applications of the first. In a $2n$-ball place the product of circles of squared radius $b^2/(2n)$ in the canonical planes. The canonical periods are multiples of $\pi b^2/(2n)$, unchanged under a symplectic embedding since the ball is simply connected.

Consider ordinary motion first. On a regular segment
$$
(r^2)'=2D,\qquad D'=2E+U\ge-2B .
\tag{3}
$$
At a first exit $r=S=R/2$ by time $T$,
$$
D\ge \frac{S^2-A^2}{2T}-2BT,\qquad
|p|\ge c S/T,\qquad
\rho\le C_1(T/S)^2,\qquad |p|\le C_2/\sqrt\rho .
\tag{4}
$$
Indeed integrate the lower derivative bound backwards from exit to obtain the first inequality. Apply Cauchy–Schwarz and $U\le\sum m_i m_j/\rho$ to get the others, taking the lower threshold on $R$ large enough. The crossing is transverse. After it $D$ remains positive through the deadline for as long as motion exists.

Add the canonical pair $(t,e)$ and flow on $H+e=0$. From the launch section $t=0$ go to this radius section with elapsed time retained. Write $p_\top$ for momentum projected tangent to $|q|=S$. On the target the free coordinates are $(q,p_\top,t,e)$, with the positive radial momentum recovered by energy. The one-form there is $p_\top\cdot dq+e\,dt$. The transfer is a symplectic embedding into
$$
T^*(\{|q|=S\}\times\mathbb R_t).
$$
Indeed the two restrictions of the symplectic form agree under the flow. Differentiating the variable flight time adds a multiple of the characteristic vector, in the kernel on the energy surface. The elapsed time gives injectivity by uniqueness backwards, even when the original orbit had earlier returns. Omitting elapsed time would lose a conjugate pair.

Let $\delta=C_1(T/S)^2$. On this sphere we will translate the tangent covectors by the differential of a function of oscillation $O(\sqrt\delta)$. On any compact test image choose a smooth nondecreasing $\phi$ with $\phi'=u^{-1/2}$ from the minimum occurring separation up to $\delta$, with $0\le\phi'\le u^{-1/2}$ everywhere, constant near zero and beyond $2\delta$. Put
$$
F(q)=\sum_{i<j}\phi(|x_i-x_j|).
\tag{5}
$$
Then $|\nabla F|\ge c/\sqrt\rho$. To see this, take a closest pair $a,b$ and test the derivative on the physical position variations obtained by projecting $x_i-x_a$ onto the closed ball of radius $\rho$ centered at zero. The projection map is monotone, since the inner product of the projected difference with the original difference dominates its squared norm. All pair contributions are nonnegative. The chosen pair contributes $\sqrt\rho$. These variations have mass norm $O(\rho)$, also after subtracting their mass mean for the centered problem.


The radial derivative of $F$ has magnitude at most
$$
\frac1S\sum_{i<j}|x_i-x_j|\phi'(|x_i-x_j|)=O(\sqrt\delta/S).
$$
Hence the tangential gradient still has norm at least $c'/\sqrt\rho$. Multiply $F$ by a fixed sufficiently large constant. Its time-one Hamiltonian map subtracts its differential from $p_\top$ without changing $q,t,e$. The displacement exceeds twice the momentum bound at this $q$ in (4). The compact test is displaced. We cut off far outside the momentum and time ranges on the compact translation tracks, preserving the order of the cost. The oscillation bound is $O(\sqrt\delta)=O(T/R)$. The energy-capacity inequality on compact subballs proves (2) for ordinary motions.

## 3. What changes when constants of motion are fixed?

A positive-volume set can have very small Gromov width. The estimate in Theorem 1 suffices to rule out an ordinary open set of forward escapes. Indeed if every point in an open set has finite forward lifetime, that open set is covered by its relatively closed sublevels of lifetime bounded by positive integers. Survival through a given time is open. Baire's theorem gives an open subset with a common deadline. If all these motions escape, a fixed ball there would have width tending to zero.

On prescribed energy and angular momentum levels, the sublevels remain relatively closed. A transverse section is needed in place of a full phase ball. We record the reduction for use with both proofs.

Suppose we have an open subset of an energy surface, or of a regular joint level, all with $D$ unbounded above by some finite deadline $T$. Here and below this means that each orbit attains arbitrarily large $D$ within its individual lifetime and before the common deadline. Unbounded radius in finite time implies this property by $(r^2)'=2D$. Advance one orbit to a regular instant with $D>2BT+1$ and $r>0$. Nearby launches also reach that instant and their images give a relatively open set. Start anew there, allowing the full time $T$ again. Cut at the new initial radius $r=r_0$. The positive radial momentum is recovered from $E$, so this is an open patch in the cotangent bundle of a sphere, or in the prescribed angular momentum level in that bundle. The section is transverse since $D>0$. The angular momentum constraint keeps its rank, since the radial canonical pair makes no contribution to $J$ and the energy derivative in the radial momentum is nonzero.

By (3), $D$ stays positive through all subsequent motion up to $T$, so there is no return to the launch section. At fixed energy we can transfer data symplectically and injectively to a later transverse section with the same energy, now omitting time and its dual. The two canonical one-forms on the sections differ under transfer by an exact differential. Indeed, on the fixed energy surface the integral of $p\cdot dq$ over each orbit segment has differential equal to the difference of the endpoint one-forms, by the first variation formula. The same reasoning works for the smooth regularization in §4, where the Liouville forms agree on coordinate overlaps and the Hamiltonian surface has level zero.

For ordinary escape the exit can again be taken at large $S$. At fixed energy with no other constraint, a small standard product torus in a Darboux ball of the new section supplies the Lagrangian test in §2. We explain explicitly how to get such a test on regular angular momentum levels as well.

**Rotation lemma.** Saturate the relative launch patch by rotations preserving the specified angular momentum, or, for nonzero angular momentum in space, by all rotations. This preserves every dynamical property used here. There is a compact Lagrangian in the full fixed-energy section, contained in this saturation, whose canonical periods belong to $a\mathbb Z$ for some $a>0$.

In the plane reduce locally by the circle of rotations at scalar angular momentum $J_0$. In space with $J_0=0$ reduce by the rotation group at zero. In space with $J_0\ne0$, the saturation contains a relatively open subset of $|J|=|J_0|$. This follows by local smooth choices of rotations carrying $J_0$ to nearby directions. Reduce this last hypersurface by the periodic Hamiltonian flow of $|J|$, which rotates around the current constant axis $J/|J|$ with period $2\pi$. All these actions are free near the selected data. In the plane the configuration is nonzero. For rotation at zero in space, a nontrivial stabilizer would put every position and momentum on a common axis and violate regularity. For the nonzero case, an axial symmetry fixing each labeled vector would force zero angular momentum.

For clarity, on each indicated level the restricted symplectic form has kernel precisely the orbit directions, by the Hamiltonian formula for the momentum map and full rank. A local section for the compact free action therefore carries a symplectic form for the quotient, and its pullback gives the form on the saturation. Take a small product torus of equal circle areas $a$ in a Darboux ball of the quotient, or a point if the quotient is zero-dimensional. The full preimage over that local ball is a product with the group. The preimage of the torus is a compact Lagrangian by the kernel description and dimension count. On the local section the canonical periods of the torus are in $a\mathbb Z$ because the primitives in the Darboux ball differ by an exact form. The canonical one-form on the group directions vanishes at zero momentum. For the circle actions its periods are generated by $2\pi J_0$ in the plane or $2\pi|J_0|$ in space. When this additional period is nonzero choose $a$ to be a sufficiently small integer submultiple of its absolute value. This proves the lemma.

In particular for ordinary escape we have a compact Lagrangian at launch independent of the exit radius. Its canonical periods are preserved in the target cotangent bundle, in contradiction to the vanishing displacement cost of §2. The stronger claim for unbounded $D$ follows from the next sections.

## 4. A section that stays transverse during binary continuation

We supply the local geometry to specify precisely which singular passages are included. Near one isolated pair use orthonormal mass coordinates $(x,y)$ with $x$ the separation vector multiplied by the square root of the reduced mass. Then
$$
H=\tfrac12(|p_x|^2+|p_y|^2)-\kappa/|x|+W(x,y)
$$
for $\kappa>0$ and smooth $W$. In the plane and space respectively take the quadratic maps
$$
Q(z)=z^2\quad(z\in\mathbb C),\qquad
Q(u,v)=(2\operatorname{Re}(u\bar v),2\operatorname{Im}(u\bar v),|u|^2-|v|^2)
\quad ((u,v)\in\mathbb C^2).
\tag{6}
$$
Write $z$ for the lifted coordinate in either case. Then $|Q(z)|=|z|^2$ and $DQ\,DQ^T=4|z|^2 I$. Away from zero the fibers are the orbits of the sign group or of simultaneous circle multiplication. Set $x=Q(z)$, $\zeta=DQ^T p_x$, so that the canonical forms agree on momenta annihilating the fiber direction. The smooth Hamiltonian for a changed time parameter $s$ is
$$
K=\frac{|\zeta|^2}{8}-\kappa
+|z|^2(e+|p_y|^2/2+W(Q(z),y)).
\tag{7}
$$
On the zero level, with the circle momentum zero when applicable, this represents $|z|^2(H+e)$, hence the original equations with $dt/ds=|z|^2$. For fixed energy one can instead put $e=-E$ and omit time. The vertical momentum constraint is conserved by invariance. At $z=0$ the lifted covector has $|\zeta|^2=8\kappa$. The full cotangent group action there is free. In space the momentum constraint has nonzero differential there as well, since it reads $\zeta\cdot(iz)=0$ in real coordinates.

One can use the ordinary free quotient of the constrained phase points, including $z=0,\zeta\ne0$. The canonical one-form is invariant and annihilates the group directions, so descends. Its negative differential is symplectic by the same kernel argument as in §3. The Hamiltonian path crosses $z=0$ uniquely since $dz/ds=\zeta/4$. Physical time is strictly increasing across the instant with a cubic leading variation. In particular the collision positions vary continuously. Maps between ordinary transverse time sections bracketing the encounter are smooth local symplectic diffeomorphisms. Use a local choice of lift at entry, (7), and the ordinary exit time as a transverse condition, then project. In a sufficiently small neighborhood one component of $z$ has derivative of fixed nonzero sign close to the encounter. This allows at most one actual impact there, even for nearby orbits. Finite chains are covered by finitely many such tubes and ordinary regular arcs.

For an ordinary orbit approaching just one binary coincidence with a limiting configuration, the outer momenta have limits because their derivatives stay bounded. The lifted orbit reaches $z=0$ in finite $s$. Otherwise $z\to0$, $|\zeta|^2\to8\kappa$ and $d\zeta/ds\to0$ would contradict $dz/ds=\zeta/4$ on successive intervals of length one. These arguments specify the continuation from the original dynamics, including uniqueness modulo the lifted symmetries.

The dilation variable extends smoothly as
$$
D=\tfrac12 z\cdot\zeta+y\cdot p_y .
$$
At an isolated impact $dD/ds=\kappa>0$ by (7). Also $D(t_2)\ge D(t_1)-2B(t_2-t_1)$ persists by continuity across all encounters. This motivates using a section defined by $D$ in place of constant radius. A radius section through a collision need not be transverse in the new time.

### Estimates at large dilation

Choose $L\ge C(1+T+1/T)$. For Theorem 1 take $a_0=A+1$ and use the section
$$
r>a_0,\qquad g(r)D=L,\qquad g(r)=1-a_0/r .
$$
This extra factor matters since $D(0)$ can be arbitrarily large for a near-collision launch under the bounds $r(0)\le A$, $|E|\le B$. For the separate claim about unbounded $D$ on a patch with bounded initial momenta we can take $a_0=0$, $g=1$ and $L$ larger than the initial dilation there.

At **any** hit by time $T$ we have
$$
D\ge L,\qquad r\le C\sqrt{LT},\qquad
|p|\ge L/r
\tag{8}
$$
where the last inequality is for noncollision points. Indeed if $r<2a_0$ the radius bound is immediate. Otherwise $D\le2L$ at the hit. Earlier values are then at most $2L+2BT$ by (3), which gives $r^2\le A^2+2T(2L+2BT)$ there. A hit has positive $r$ even when $a_0=0$ because at a total binary collision at the origin $D=0$. Energy and (8) give $D'>0$ at a regular hit. Also $r'>0$ there. At an impact, $dr/ds=0$ and $dD/ds=\kappa>0$. Thus every hit is upward and transverse, precluding returns. The hitting map is smooth near each trajectory using (7) and the implicit function theorem, and injective when time is retained or the launch section is as in §3.

An orbit reaching $r\ge R$ by $T$ crosses the section with $a_0=A+1$ and $L=R^2/(8T)$ earlier for $R$ sufficiently large compared to $a_0$. Otherwise $D\le 2L$ from its last passage of $2a_0$ to its first passage of $R$, and integrating $(r^2)'=2D$ would give $R^2\le4a_0^2+4LT$. In all arguments the time bound can be increased to $2T$ for a neighborhood of any last-instant hit by increasing the lower threshold on $L$ accordingly. It suffices to prove width $O(\sqrt{T/L})$ at this section.

## 5. Simultaneous coordinates for all possible binary pairs

Use $q=r\theta$ with $|\theta|=1$ and let $\pi$ be the momentum conjugate to $\theta$. In the ordinary chart
$$
p\cdot dq=D\,d\log r+\pi\cdot d\theta,\qquad
D^2+|\pi|^2=2Er^2+2r\,U(\theta).
\tag{9}
$$
On the section the radial one-form is $L\,d\log(r-a_0)$, hence exact. In the energy relation put $D=L/g(r)$. Its left side is nonincreasing in $r$, and at a regular hit its right side has derivative $2r(2E+U(q))>0$. This determines $r$ smoothly. It also gives uniqueness among these hits because the right side is a quadratic increasing on the interval where that derivative is positive.

Index pairs by $j$, let $A_j\theta$ denote their physical separation vectors at unit mass radius, so $U(\theta)=\sum_j c_j/|A_j\theta|$ with $c_j$ the product of the two masses. At regular hits set
$$
d_*=\min_j |A_j\theta|,\qquad
M=(LT)^{1/4},\qquad \Delta=M^2/L^2.
$$
From (8)–(9), with constants independent of $L,T$ in the indicated range,
$$
d_*\le C_0\Delta,\qquad
|\pi|\le C_1 M/\sqrt{d_*}.
\tag{10}
$$
Indeed $2|E|r^2$ is at most $L^2/2$ for a sufficiently large lower threshold. All estimates will be used for sufficiently small $\Delta$, ensured by increasing the threshold if necessary.

To deal with exact binary hits, use the single base
$$
Y=\{(\theta,(u_j)_j):|\theta|=1,\ Q(u_j)=A_j\theta
\text{ for all }j,\ \text{at most one }u_j=0\}.
\tag{11}
$$
This is smooth. At a zero $A_j\theta=0$, the map $A_j$ on the sphere tangent space is onto. For other pairs the root maps are submersions. The product group $G$ of signs or circles acts separately on the roots. In $T^*Y$ take the zero vertical momenta, meaning covectors annihilating the group directions, and restrict to points with free cotangent action. Denote the quotient by $P$. Its symplectic form and canonical one-form are those of cotangent reduction as in §4. In ordinary charts it is the cotangent bundle of the collision-free sphere locally and globally, since the lifted roots over each point are one group orbit.

For a zero root we give some details of the extension. In mass-orthogonal coordinates adapted to this pair the sphere is parameterized by $(x_*,\eta)$, with position
$$
(x_*,\sqrt{1-|x_*|^2}\,\eta),\qquad x_*=\sqrt{\mu}\,Q(u_j).
$$
Here $\mu$ is the reduced mass and $\eta$ is a unit vector in the other coordinates. In this chart all other roots can be eliminated locally up to their group coordinates. Write $b,c$ for the covectors of $u_j,\eta$. On the zero vertical constraint, the ordinary kinetic term in the sphere metric satisfies
$$
|\pi|^2=
\frac{|b|^2}{4\mu |u_j|^2}
-\frac{(u_j\cdot b)^2}{4}
+\frac{|c|^2}{1-\mu|u_j|^4}.
\tag{12}
$$
Indeed the inverse metric in $x_*$ is $I-x_*x_*^T$, and $x_*\cdot p_{x_*}=u_j\cdot b/2$. Multiply (9) by $|u_j|^2$. The equation extends smoothly at zero and there gives
$$
|b|^2=8\mu c_j r .
\tag{13}
$$
The derivative in $r$ of the right side after multiplication at zero is $2c_j>0$. This fixes $r$ smoothly and puts the point on the free cotangent locus. In particular $|b|\le C_2 M$ at a binary hit.

These coordinates agree with the local regularization (7). With $x$ the physical mass-normal pair coordinate there, its root variable is $z=\mu^{1/4}\sqrt r\,u_j$. The remaining coordinates are $r\sqrt{1-\mu|u_j|^4}\,\eta$. This is an ordinary smooth base change of the regularized variables for $r>0$ near a collision, before taking the cotangent map. The other pair roots are regular group coordinates eliminated at zero momentum. Thus (9), including the one-form identity, extends to the cotangent reduction at a hit. The map from an unconstrained full launch patch to $P\times T^*\mathbb R_t$ is symplectic, with $e=-E$ retained. At fixed energy from the no-return section of §3 the corresponding map is into $P$. Both are embeddings on their domains. In particular they send compact Lagrangian tests to compact Lagrangians. For the fixed-energy map the periods are preserved by the first variation argument of §3 and the exact radial term in (9).

## 6. A small displacement that includes zero separation

At $d_*=0$ the ordinary function $\sqrt{|A_j\theta|}=|u_j|$ has a corner. A smooth radial replacement has vanishing derivative at zero. Instead we will displace **upstairs**, where it is possible to use a linear functional of the root. There is no need for this function to preserve the group action.

Number the $P_0=N(N-1)/2$ pairs in any fixed order. Choose linear functionals on their real root spaces with norms
$$
w_j=|\ell_j|=(8P_0)^{j-1}\qquad (1\le j\le P_0).
\tag{14}
$$
The directions are arbitrary. Take a smooth cutoff $\chi$ equal to one on $[0,1]$, vanishing beyond $2$. Use a larger scale $h_*=K_0\Delta$, where $K_0$ is a sufficiently large fixed constant. Put
$$
F_*(\theta,u)=\sum_j\ell_j(u_j)\chi(|u_j|^2/h_*).
\tag{15}
$$
Its absolute value is $O(\sqrt{h_*})$, with constants depending also on the weights. Their rapid growth is harmless for fixed $N$.

**Uniform differential claim.** At regular configurations with $d_*\le C_0\Delta$, if $dF_*$ annihilates the vertical directions then it descends at that point to a sphere covector of norm at least $c/\sqrt{d_*}$.

To prove this, set $d_j=|A_j\theta|$, $s_j=w_j/\sqrt{d_j}$ and $Z=\max_j s_j\ge 1/\sqrt{d_*}$. Form a graph on the bodies containing the edges with $s_j\ge Z/(4P_0)$. This graph is a forest. Indeed, on any cycle let $k$ have largest weight. Its length is at least $w_k^2/Z^2$. The sum of the other lengths on the cycle would be bounded by
$$
(4P_0)^2\sum_{j<k}w_j^2/Z^2
\ \le\ \frac{(4P_0)^2}{(8P_0)^2-1}\,\frac{w_k^2}{Z^2}
\ <\ \frac{w_k^2}{Z^2},
$$
violating the triangle inequality. Every edge of the forest satisfies $d_j\le(4P_0 w_{P_0})^2 C_0\Delta$ and so its cutoff is one for $K_0$ large.

First work in the ambient configuration space off the unit sphere. The root term at an uncut edge has horizontal derivative of norm $s_j/2$ in its physical difference variable. Indeed the fiber directions are independent for different edges, so each linear functional on an uncut edge annihilates its own fiber direction. Now use $DQ\,DQ^T=4d_j I$. For any term in the transition region the projected derivative has norm at most $C_\chi w_j/\sqrt{h_*}$ by the product rule. Increase $K_0$ so this is at most $Z/(8P_0)$, using $Z\ge 1/\sqrt{C_0\Delta}$.

Remove a maximizing edge from the forest. Translate the vertices of one of its two resulting components at unit speed in the direction giving positive maximal derivative from that edge, leaving the rest still. The chosen term contributes $Z/2$. Every other retained edge is internal to a translating or stationary set and contributes zero. All omitted terms together cost at most $P_0\cdot Z/(8P_0)$. This variation has bounded mass norm, also if we subtract its mass mean. Lift it through the roots, and correct its radial component to obtain a tangent variation to the sphere. The cost in derivative of this correction is $O(\sqrt{h_*})$, since radial scaling of positions scales every root by the square root and the cutoff derivatives are supported at $d_j\le 2h_*$. This is negligible compared with $Z$ for small enough $\Delta$. The derivative on the final tangent variation is at least $Z/4$. This proves the claim.

If instead $u_j=0$, the pure infinitesimal variation of $u_j$ with everything else fixed is tangent to (11), since $DQ(0)=0$. On it the derivative equals $\ell_j$. This supplies a uniform nonzero derivative in the missing case.

## 7. Displacing the lifted tests

Take any of the compact Lagrangians in the target of §5. Pull it back in full under the quotient from the zero vertical momenta in $T^*Y$, with the time cotangent factor kept when present. The preimage is compact since the group is compact. It is a smooth Lagrangian. Indeed the zero momentum locus has codimension $\dim G$, its quotient loses another $\dim G$ dimensions, and the preimage gains $\dim G$ dimensions from its half-dimensional base. The symplectic form vanishes there by the pullback identity. Every period upstairs is a period downstairs by the one-form identity. The sign group simply gives a finite cover in the planar case. If necessary choose one connected component.

On the lifted cotangent bundle use the Hamiltonian
$$
C_3 M F_*.
\tag{16}
$$
As before, cut it off outside a compact neighborhood of all translation tracks, including the time coordinate and its momentum when present. It displaces the entire compact test for a sufficiently large fixed $C_3$.

* At a regular configuration, a nonzero vertical differential moves the covector out of the zero momentum constraint. If the differential annihilates the vertical space, the descended shift exceeds $2 C_1 M/\sqrt{d_*}$ by §6 and a large enough $C_3$. This precludes both endpoints being in (10).
* At a zero root, the $b$ component of (12) shifts by a covector of norm $C_3M|\ell_j|$. This exceeds twice the bound in (13), regardless of the other components.

Its cost is
$$
O(M\sqrt{h_*})=O(M\sqrt\Delta)=O(\sqrt{T/L}).
\tag{17}
$$
Chekanov's bound now applies in the doubled compact base described in §2. For any full phase ball of radius $b$ take its product torus with $a=\pi b^2/(2n)$ as there. The section map preserves its periods since the two primitives pulled back to the ball differ by an exact form. The lift cannot introduce smaller positive periods. Thus $b^2\le C\sqrt{T/L}$. With $L=R^2/(8T)$ this proves Theorem 1 including binary continuation.

For an open patch on fixed levels with arbitrarily large $D$ achieved on every trajectory by $T$, use §3 to obtain a positive $a$ independent of $L$. Advance this same test to each large $L$, now taking $a_0=0$ since the fixed test has bounded initial momenta. The estimate $a\le C\sqrt{T/L}$ is impossible. In full phase space the same argument uses a relatively compact ball test for the $D$ section. These statements are stronger than an assertion for unbounded radius.

## 8. Topological consequences and the remaining problem

Consider either ordinary motion or motion continued through isolated binaries. Survival through any fixed finite time is open by the local flow constructions, including at binary instants for the continued rule. If all launches in an open patch had unbounded forward radius in finite time, Baire's theorem would give a common deadline on a smaller open patch. Sections 3 and 7 exclude this even for unbounded $D$. Time reversal gives the backward statement, reversing angular momentum as appropriate.

Suppose instead there were an open patch of **ordinary** launches whose forward lifetimes were all finite. Work first on a smaller relatively open patch with a common upper bound $T$ on the ordinary lifetimes. Every such launch also has continued lifetime at most $T$, subject to the radial binary exception in Theorem 2. Otherwise a continued segment lasting strictly past $T$ would have a neighborhood lasting past $T$ with at most finitely many simple binary passages. Some ordinary launch in this neighborhood avoids every impact on that segment, a contradiction. We justify this last avoidance locally, since a phase-volume null set need not stay null on fixed levels.

In the coordinates of (7), the impact data at fixed energy consist of the remaining positions and momenta, a direction on the sphere of $\zeta$ modulo the group, and the physical impact time. The direction has dimension $d-1$. From these parameters the launch is recovered smoothly locally by backwards transfer even through earlier isolated binary passages. With $2(n-d)$ remaining phase coordinates, the parameter count is at most $2n-d$ at fixed energy, as opposed to $2n-1$ for the launch. With variable energy both dimensions increase by one. Countably many local charts suffice by second countability and the finite number of tubes on each segment.

At joint levels the binary internal angular momentum is zero at impact. Indeed the angular momentum in that coordinate is $O(|x|^{1/2})$ near impact by the regularized momentum relation. The remaining coordinates must give all of $J$. If any of their position vectors is nonzero, varying the corresponding momentum gives rank at least $d-1$ for this constraint. This applies also in orthogonal Jacobi coordinates since rotations act diagonally. If all remaining positions vanish and at least one vector is available, that already removes at least $d$ dimensions. Thus the impact data on the joint have dimension at most $2n-d-(d-1)$, strictly less than $2n-1-\dim SO(d)$ both in the plane and in space. These upper bounds use local smooth parameterizations, solving independent linear momentum equations in the nonzero case. If no remaining vector is available we have the centered binary, for which nonzero angular momentum prevents collision. Its zero level is outside the regular joints in space, and in the plane the radial exception is necessary. This proves the local avoidance claim.

Finally, suppose the continued lifetime is finite and $D$ bounded above. By (3) it is also bounded below, and integrating $D'=2E+U$ gives finite $\int U\,dt$ up to the end. The integration holds through isolated binaries by (7), with any compact initial segment containing only finitely many of them. Therefore $\int |p|^2dt<\infty$ and $q$ has a finite limit by Cauchy–Schwarz. A collision-free limit gives continuation by the bounded forces. A single coincident pair in the limit also gives continuation. To include possible accumulation, all other forces are bounded near the end, the outer momenta converge, and $|\zeta|$ tends to a positive constant in (7). The lifted parameter cannot run to infinity by the argument in §4. At finite lifted time the smooth solution crosses zero with nonzero derivative, ruling out accumulation there. Hence a bounded-$D$ finite end must have a multiple collision limit.

Given any nonempty subpatch in an open set of finite ordinary lifetimes, repeat the Baire argument inside that subpatch and apply the preceding avoidance result. Section 7 forces a launch with bounded $D$ there. The same argument is immediate if the hypothesis already concerns finite continued lifetimes. This proves the density assertion. If failure of global motion is allowed in either time direction, take the countable union of both families of lifetime sublevels. On some smaller patch a single direction and deadline must apply.

This is where the distinction in §1 matters. The proof requires a symplectic transfer on the **whole** test family. Removing a null set of launches can disrupt such tests, even if the removed set is small in ordinary phase volume. No continuation through arbitrary multiple collisions is used. Thus the possibility of an open set of failures of global motion interlaced with these exceptional ends remains undecided.


### How large would the interlacing have to be?

In full phase space the same proof gives a necessary size condition. Suppose a ball of radius $b$ has a **common** upper bound $T$ for all forward continued lifetimes. Shrink it if necessary so its closure lies in a bounded launch patch of bounded energies. Let $F$ be the subset whose continued motions have a multiple collision limit with bounded $D$. Then
$$
\mathcal H^n_\infty(F)\ge c_n b^n ,
\tag{18}
$$
where the left side is Hausdorff content defined by infimizing sums of $n$th powers of covering diameters.

Take the product of $n$ circles each of radius $b/(4\sqrt n)$ centered at the ball center, and translate it by any vector of length less than $b/2$. Every such translate has periods in $a\mathbb Z$ for $a=\pi b^2/(16n)$. If one avoids $F$, all its trajectories have unbounded $D$ by the deadline. For every large $L$ the map to the $D=L$ section is defined near this compact torus, through as many qualifying binary encounters as necessary. The exact transfer argument applies directly to this torus. For variable energy the extended one-form is $p\cdot dq+e\,dt$, and its integral along the orbit segment again gives a primitive for the difference of section one-forms on $H+e=0$. Hence (17) contradicts the fixed period lower bound. Thus every translate meets $F$.

A ball of diameter $s\le b$ in a cover of $F$ accounts for translation vectors of volume at most $C_n b^n s^n$. Indeed the fixed torus is covered by at most $C_n(b/s)^n$ balls of diameter $s$, and the difference of two balls of diameter $s$ has volume $O_n(s^{2n})$. The translation vectors to be covered have volume $c'_n b^{2n}$. Taking the infimum proves (18), with larger covering sets or changes of diameter convention absorbed in the constants.

## 9. Comparisons and checks

[Xue, Theorem 1](https://arxiv.org/abs/1409.0048) constructs noncollision singularities in a planar four-body problem, with Cantor sets on transverse leaves for prescribed itineraries. [Quaschner](https://arxiv.org/abs/2609.00876) treats measure estimates for certain systems decomposing into subsystems. The open-set obstruction here is independent of a choice of mechanism or a measure-zero claim. The weighted root construction is specific to the square-root geometry of Newtonian binary impacts. We make no inference of smooth continuation through simultaneous events. For a warning about regularity even for disjoint simultaneous binaries see [Duignan and Dullin](https://arxiv.org/abs/1908.05576).

Removal of thin sets can seriously change symplectic size. [Haim-Kislev, Hind and Ostrover, Theorem 1.3](https://arxiv.org/abs/2301.01822) show this by removing symplectic hyperplanes. The related work of [Sackel, Song, Varolgunes and Zhu, §§1 and 6](https://arxiv.org/abs/2105.00586) concerns size of sets whose removal permits embedding into a cylinder. Our estimate (18) uses exact transfer of a whole translated Lagrangian followed by displacement in a covering space. It permits a measure-zero exceptional set and leaves open the mixed outcome raised in §1.

The accompanying Python check uses ten exact metrics with a tie among all edges of a spanning star, and 250 shuffled multiscale metrics. It checks the forest and the total crossing weight bound. There are 72 tests of the ordinary gradient and 192 tests of the lifted kinetic and zero-root formulas. Two negative controls exhibit cancellation for equal linear weights, and a purely radial ordinary gradient in a collapsing equilateral configuration where the large-radius hypothesis fails.

The most sensitive numerical check differentiates the full extended transfer to (8) on a planar two-body orbit with center-of-mass motion. For two masses of size two the reduced mass is one and $\kappa=4$. In (7) take total energy zero, initial pair vector $(1,0)$ at relative rest, and outer mass coordinates $(1,0)$ with momentum $(2,2)$. Thus $z=(\cos(\sqrt2 s),0)$, $D=2+4s$ and physical time is the integral of $|z|^2$. We place the section exactly at a binary impact after zero, one, four or ten earlier impacts. We also perturb the transverse momentum in both directions. For both choices of section factor, complex-step differentiation of the exact oscillator formulas and the section equation gives all 24 symplectic defects below $10^{-10}$ in the largest absolute matrix entry. This checks local formulas and elapsed-time bookkeeping. It does not simulate any explosion.

Eight Lean statements verify finite algebra, including the weighted cycle contradiction for arbitrary lists, section transversality and uniqueness inequalities, and binary virial and metric identities. Neither these tests nor the numerical experiment formalize the symplectic topology, regularization or limiting arguments.
