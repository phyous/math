## Abstract

Can a falling observer receive the result of a computation that takes infinite time on the computer's own clock? We prove a geometric obstruction and an extension theorem. The application assumes the spacetime constructed in OpenAI's *Vacuum gravitational collapse I*. At each physical horizon crossing there is an endpointless timelike history in causal contact with the observer. Yet the proper times of **all** histories from a fixed start to the crossing have a common finite bound, including arbitrarily accelerated histories. The causal past of the crossing cannot be enlarged by continuing the regular passage even with a continuous metric.

We construct a maximal continuous extension of the same development with no Malament–Hogarth event anywhere. In it the supremum of travel times from a fixed emission jumps from finite on the horizon to infinite at every event beyond it. No single computer can realize the infinite supremum. This gives a conditional counterexample to both computability conjectures in §3 of Etesi's 2021 revision, with the extension convention of its §2. The added region in our maximal example need not solve Einstein's equations. The bound at the original crossings applies in vacuum.

## 1. The quantifiers

Use signature $(-,+,+,+)$ and connected, Hausdorff, second countable, time-oriented spacetimes. A continuous extension means a continuous nondegenerate Lorentz metric with a classical time-orientation-preserving isometric embedding onto a proper open subset. We take embeddings at least $C^2$ as in the collapse paper, Appendix Gb2. Timelike comparisons in continuous charts below use strictly timelike smooth pieces. Causal curves may be locally Lipschitz. Write $d(p,q)$ for the supremum of future causal lengths between the two events, zero for unrelated events.

By [Etesi, Definition 3.1](https://arxiv.org/pdf/1205.4550v4#page=10), the causal past $J^-(q)$ of a Malament–Hogarth event contains a future-directed timelike half-curve of **infinite proper length**. Call this MH. For a generalized event the curve need only have no future endpoint. It suffices to test future tails. In particular a device starting at a fixed event and taking at least a fixed positive proper time per step needs an MH curve to execute infinitely many consecutive steps while retaining the ability to report to $q$.

There are three distinct tests.

1. Does one endpointless timelike history stay in causal contact?
2. Can travel time between two fixed events be arbitrarily large?
3. Can one future-directed history accumulate infinite time while remaining in contact?

The third implies both others for suitable fixed starts. We will separate the first two from the third in the same example.

Our geometric input is [OpenAI, Vacuum gravitational collapse I, Theorem A, §§3.1–3.4 and Appendices Gb–Gf, Am–An](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf#page=17), henceforth I. The long construction and its companion papers are **hypotheses** of the application. We do not independently verify that construction. The following lists the exact properties used so the implication can be tested on other examples.

## 2. Input geometry and conclusion

Let $M$ be a smooth globally hyperbolic spacetime with Cauchy surface $\Sigma$, past timelike geodesically complete. In a regular passage $P$ it is a causal past set with boundary a one-way future null cylinder $H$ with compact spherical cuts. Assume the generators run to the last cut, as in I, and $P$ is strongly causal. The finite-order passage in I has more than the $C^4$ regularity needed here. Use $s\in\mathbb R$ increasing on the generators, with each level a cut and the same angular label along each generator. This parameter need not be affine. One may flow from a section by a complete positive generator field, obtained by slowing the field in a complete auxiliary metric. Put $H_{\le S}=\{h\in H:s(h)\le S\}$.

We use the following hypotheses.

* Every future-inextendible causal curve of $M$ goes to a physical point of $H$, a shrinking end called the tip, or the asymptotic end including the last cut of null infinity. No timelike geodesic ends at the asymptotic end. No tip curve acquires an endpoint under a continuous extension. See I, Gb4, Theorem 3.1, Lemma 3.2 and Gd2. The prohibition on a tip endpoint is a genuine input, stronger than curvature divergence.
* No curve approaching the asymptotic end can stay in $J^-_P(H_{\le S})$ for fixed $S$. In I, §3.1 and Ge4, a path near that end lies beyond a spacelike interface in an optical collar. The positive coordinate $y$ decreases weakly toward the future and tends to zero at infinity. The path cannot return across the interface. A signal reaching $H_{\le S}$ could continue on the generator to the compact cut $H_S$. That cut stays away from $y=0$. Equivalently, near the last cut take a later common section in the far collar and use its strictly positive minimum of $y$. This excludes the entire end, including the corner.
* From each fixed $p\in M$ the lengths of segments in $M$ starting at $p$ and ending in $J^-_P(H_{\le S})$ are bounded by a finite $B(p,S)$. Section 3 derives this property from the two chamber estimates and upper exits of I. The qualitative exclusion of MH needs only finite length for each tip tail.
* A future-directed timelike emitter $e$ from $\Sigma$ tends to the tip. For every $h\in H$, arbitrarily late events on $e$ are chronologically before $h$ in $P$. This is I, (3.1) and (3.3). Thus **every** earlier point of $e$ is before each $h$, with no assertion of one common late index valid for all $h$.

**Theorem.** Under these hypotheses the following statements hold.

1. In every continuous extension $X$ containing $P$, each $h\in H$ has $J^-_X(h)=J^-_P(h)$. It is a generalized MH event, never an MH event. For $p\in M$ and $s(h)\le S$ one has $d_X(p,h)\le B(p,S)$. The same conclusions hold for the retained generators of the smooth passage of I with one generator removed, as specified in §4.
2. There is a locally Lipschitz extension $Y$ of $M$, maximal even among continuous extensions, with $H^+(\Sigma)=H$ and **no MH event anywhere**. It keeps the original geometry up to and including $H$.
3. For every $p$ on $e$ and every $q$ in the open added region $Q=Y\setminus(M\cup H)$,
$$
d_Y(p,q)=+\infty,\qquad
\sup_{h\in H_{\le S}}d_Y(p,h)<\infty \quad(S\in\mathbb R).
$$
The statement about $Q$ uses the specific choice of metric in §5. The bound at $H$ does not.

## 3. A common budget even for accelerated trips

Here we use more of I than the geodesic conclusions of its Theorem A. Timelike geodesic incompleteness alone does not bound the lengths of accelerated curves.

For a lower cut $\Sigma$ and the upper fold of I, any initial portion before $\Sigma$ that can reach a given crossing is controlled from fixed $p$. Indeed $J^+_M(p)\cap\Sigma$ is compact for a Cauchy surface, and a globally hyperbolic metric has bounded distance between compact sets. Portions ending even earlier can be extended to $\Sigma$. Omit this step if $p$ is already to its future.

In the slab the overlap permits at most one switch from the contracting chamber to the expanding one (I, Gf1.1). Use $a=\tau$ in the first and $a=-t$ in the second. In the application the pre side continues regularly up to the face, as in Am2.1. By Gc3.1 the length scale and its drift satisfy
$$
L(a)=\exp(-a+c(a)),\qquad |c'(a)|<10^{-3}.
$$
In the metric divided by $L(a)^2$ the chamber clock is uniformly temporal. The reverse Lorentzian Schwarz inequality bounds proper time along any causal displacement by $C L(a)|da|$. Thus both deep pieces together, regardless of the switch depth, cost at most
$$
2C\int_A^\infty L(a)\,da\le \frac{2C}{0.999}L(A).
\tag{1}
$$
The same estimate with one factor applies to a single deep tail. Bounded chamber ranges and the rounding where the cuts join cost a bounded amount by the temporal coordinates and compact margins (I, Za5, Am2.1). The cuts coincide outside a compact region. Consequently possible fold entries from $p$ have compact closure in the passage. In the interior use the retained closed pre side of the fold with its crossing collar. On the common exterior leg use the compact shadow on $\Sigma$. Include $p$ itself as an entry if it starts in the upper region.

For clarity, suppose that upper portions from this compact set toward $H_{\le S}$ had unbounded length. Prolong them up to the horizon and along it to $H_S$, if necessary. All lie in the closed earlier side including $H$. Their arclengths in a complete auxiliary Riemannian metric on $P$ are unbounded too. Otherwise the curves stay in a compact metric neighborhood and the physical metric is bounded there. Passing to a subsequence on successive finite arclength intervals gives a future-inextendible causal limit in the closed upper portion. This is the usual limit-curve argument. Locally the auxiliary unit future cones have a positive lower bound on a temporal coordinate speed, so the limit cannot stall or terminate after infinite arclength in one chart.

By Gf1.1 and An1.1 the only exits of the upper portion on the open earlier side are the physical horizon and the asymptotic boundary. A path reaching $H$ while confined to the closed earlier side must then follow a generator. Every such generator runs to the last cut. Both possibilities force $y$ arbitrarily close to zero in the far collar. The separation in §2 excludes this already on the approximating paths. This contradiction proves the common bound. Notice that (1) handled the tip separately. A limit taken indiscriminately over both chambers could stay at the shrinking end forever in chamber time.

## 4. Why a more extensive future cannot send information back

We use [Galloway, Ling and Sbierski, Lemma 3.2 and Theorems 3.3, 3.6](https://arxiv.org/pdf/1704.00353v4#page=9), abbreviated GLS. A proper continuous extension of a globally hyperbolic $C^2$ spacetime produces a timelike geodesic with an endpoint on its boundary. Past timelike completeness rules out past exits by smooth timelike paths, and likewise to the future. The arguments apply to the classical embeddings used here. In the boundary chart one uses the timelike cone comparisons for the continuous target and the geodesic equation only in the $C^2$ interior.

**Past-set lemma.** $M$ remains a causal past set in every such extension. In fact, if $b$ lies in the closure of $M$, a short straight segment strictly timelike below $b$ in a coordinate box lies in $M$ up to $b$. For any point $z$ on the segment, connect it by straight future timelike segments to nearby interior points tending to $b$. If such a segment entered $M$ from outside, the component ending in $M$ would exhibit a past timelike boundary point, contrary to GLS. Now a past causal path out of $M$ from $x\in M$ with first exit $b$ would have interior points tending to $b$ in
$$
J^+_M(z)\cap J^-_M(x).
$$
This is compact in $M$, an impossibility in the Hausdorff extension. Thus we have the assertion even for causal curves. We have not used timelike push-up in an unknown continuous metric.

**No new endpoints behind the horizon.** Fix $h$. A past path from $h$ initially enters $M$ or follows the null generator while it stays on $H$. These are the only possibilities by local one-way null geometry. Could it leave the old passage through a new past endpoint $b$ of the generator? Choose generator points $h_j\to b$ and a short timelike segment $z(t)\uparrow b$ as above. For each fixed $t$ it reaches an interior point just timelike below $h_j$ for $j$ sufficiently large. The connection lies in $M$ by the lemma. Hence $z(t)$ can signal to $h$ inside $P$. The curve $z$ cannot end at infinity by §2. It cannot end at the tip by I, Lemma 3.2. A physical limit on $H$ already belongs to $P$ and would coincide with $b$, also impossible. This proves the causal-past equality, and the proof keeps the entire connecting curves in the old region.

A future timelike half-curve in that past lies in $M$ apart from a possible final crossing. If it has an endpoint its remaining length is finite in a small temporal chart. Otherwise the bound from its first point applies to every initial portion. On the other hand $e$ has no endpoint and remains in this past. The horizon generator still misses $\Sigma$, and the points approaching $h$ from $M$ lie in the development. This also identifies $h$ as a future Cauchy horizon point.

**The smooth passage.** I also gives $P^\infty$ through $H$ with one generator omitted. Each retained generator is present for its entire past. Use the full $P$ for estimates. The one extra possibility above is that $z(t)$ tends in $P$ to a point $h'$ of the omitted generator. But paths from such a sequence to the fixed $h$ in the closed earlier side of $P$ cannot exist. With uniformly bounded auxiliary lengths a subsequence would give a causal connection in that side from $h'$ to $h$, impossible on different generators. With unbounded lengths a limit from $h'$ would follow its generator to $y=0$, excluded by the same collar argument as in §3. This uses the continuation of the generators up to the last cut and the strong causality of the full passage. All causal predecessors of a retained $h$ in the full passage were already in $M$ or on its own generator. This proves the claim for $P^\infty$ and its extensions.

**Even a single smooth crossing suffices for the duration bound.** An extension $X$ of $M$ may retain only a patch, as allowed by I, Theorem 7.2. Suppose $X$ is smooth and one timelike trajectory in $M$ tends both to $h$ in $P$ and to $x$ in $X$. Then
$$
 I^-_X(x)= I^-_P(h)\subset M.
$$
Indeed a point chronologically before either endpoint reaches a sufficiently late interior point on the trajectory. The whole connection lies in $M$ by the past-set lemma. Follow the trajectory to the other endpoint, using timelike push-up there. This proves both inclusions. Every point of a timelike half-curve in $J^-_X(x)$ lies in $I^-_X(x)$ by looking one step farther on it. Its prefixes therefore satisfy the same budget. The bound on $d_X(p,x)$ follows as well, since in smooth spacetimes the positive supremum of causal lengths equals the supremum over timelike paths, by piecewise approximation in convex neighborhoods. The emitter still has no endpoint. Thus these crossings in the maximal smooth vacuum continuations of I are generalized events and fail MH, without a claim about the entire causal past or global horizon in those continuations.

## 5. An explicit maximal continuous extension

We now choose the future metric ourselves. The maximality required by Etesi is substantial. Stopping a spacetime in a small open neighborhood of a crossing would leave that requirement unmet.

Let $h_s$ be the positive definite induced metric on a section of the cylinder in generator coordinates $\theta$. Choose a transverse future null normal with pairing $-1$ with $\partial_s$ and orthogonal to the angular section. Along the face use it as $\partial_u$. Replace the open later side by $Q=(0,\infty)_u\times\mathbb R_s\times S^2$ with
$$
g_Q=-2\,du\,ds+h_s(d\theta,d\theta).
\tag{2}
$$
The mixed notation means $g_{us}=g_{su}=-1$. At $u=0$ all components match by construction. This is a locally Lipschitz metric across the face, with no derivative matching asserted. For a concrete manifold use a thin exterior tubular collar in $P$ with the indicated initial transverse derivative. Take a positive sufficiently regular width $\delta(s,\theta)$ within that collar. Represent the point with coordinate $u$ at transverse parameter $\delta\tanh(u/\delta)$. This preserves the first derivative at zero. Put (2) in these new coordinates. The underlying open submanifold of $P$ keeps its differentiable structure and $M$ its metric. No uniform collar thickness at the ends is required.

Call the joined space $Y$. On $Q$ both $u$ and $s$ are nondecreasing along future causal curves. Null one-way geometry on the pre side and continuity across the face prohibit return from $Q$ or $H$ to $M$. Indeed a path in $Q$ cannot reach $u=0$ to the future. A path in $M$ with a past endpoint on $H$ would already contradict the past-set property in $P$. A causal path confined to $H$ follows one generator. Every point of $Q$ has a past path to $H$ at fixed angle. Every horizon generator misses $\Sigma$ and has no past endpoint in $Y$. Thus the development of $\Sigma$ in $Y$ is precisely $M$, with future Cauchy horizon $H$.

**The post region in isolation.** $Q$ is globally hyperbolic. The function $u+s$ is temporal and a diamond lies in a compact rectangle of its two null coordinates times the sphere. Closedness there follows by parametrizing by $u+s$, with uniform auxiliary speed bounds on the rectangle, and taking causal limits. The coordinate $u$ is cyclic in the geodesic Lagrangian. For a future unit timelike geodesic,
$$
\dot s=k>0,\qquad 2k\dot u=1+E,\qquad
E=h_s(\dot\theta,\dot\theta).
$$
The angular equation is $D^{h_s}_\lambda\dot\theta=-k h_s^{-1}(\partial_s h_s)\dot\theta$, where the connection term uses the current spatial metric. Hence $\dot E=-k(\partial_s h_s)(\dot\theta,\dot\theta)$. On any finite proper-time interval $s$ ranges over a compact interval. There $|\dot E|\le C k E$ controls all velocities, and the ordinary continuation theorem applies up to $u=0$. Thus $Q$ is future timelike geodesically complete and every finite past geodesic exit of a timelike observer is on the existing $H$. Growth of the angular metric as $s$ tends to either infinity is harmless here.

**Closedness of the seam under arbitrary extensions.** Suppose $Y$ embeds in a continuous extension $X$. By GLS and its time reverse, $M$ has no past timelike boundary and $Q$ has no future timelike boundary in $X$. Suppose $h_j\in H$ tends to a new point $b$. It is in both closures. In a small coordinate box take a point $w$ strictly timelike above $b$. It belongs to $Q$, using the future version of the short-segment argument of §4. For large $j$ the straight connection from $h_j$ to $w$ immediately enters $Q$ and cannot leave it. Consequently
$$
s(h_j)\le s(w).
$$
Now take a short timelike segment $z(t)\uparrow b$ from below. It lies in $M$, and each fixed point of the segment reaches some $h_j$ by way of a nearby interior point as in §4. Thus $z(t)\in J^-_P(H_{\le s(w)})$. Again the tip is forbidden, the asymptotic end is excluded uniformly, and a physical limit already lies in $Y$. There is no new $b$. In particular $H$ is closed in $X$.

**Maximality.** In $X\setminus H$ the connected component containing $M$ cannot properly extend it. Otherwise GLS gives a timelike geodesic of $M$ ending on a boundary point in that component. A geodesic with a regular endpoint in a continuous metric has finite remaining proper length by a temporal chart. Past completeness, exclusion of the tip and impossibility of a future timelike geodesic reaching infinity leave only $H$. That limit already exists in $X$, and Hausdorffness forbids a second one. The identical component argument for $Q$ uses its geodesic calculation above. Thus $M$ and $Q$ are closed relative to $X\setminus H$, and $Y$ is closed in $X$. It is open by dimension and nonempty. Connectedness forces equality. This proof does not assume that geodesics are unique or even defined on the continuous extension.

## 6. Infinite distance without an infinite computation

A causal path from the pre side to $q\in Q$ must cross $H$ at $s\le s(q)$. Thus any timelike history in $J^-_Y(q)$ remaining in $M$ has a finite budget from its starting point by §3. A history passing into $Q$ has only a finite initial portion before any fixed point $x$ of that history in $Q$. Afterwards its additional length is at most
$$
\sqrt{2\,(u(q)-u(x))\,(s(q)-s(x))}.
\tag{3}
$$
Indeed the speed is bounded by $\sqrt{2\dot u\dot s}$, and Cauchy–Schwarz gives (3). For $q\in M$ use global hyperbolicity there. For $q\in H$ use §4 on the unchanged earlier side. This proves absence of MH throughout $Y$.

On the other hand, fix $p$ on the emitter, $q=(u_1,s_1,\theta_1)\in Q$ and any $D>0$. Reach
$$
h_D=(0,s_1-D,\theta_1)
$$
from $p$, which is possible by the whole-cut signal hypothesis. Then follow the straight constant-angle segment from $h_D$ to $q$. Its proper time is **exactly** $\sqrt{2u_1D}$. Taking $D$ arbitrarily large proves the infinite-distance assertion. A desired additional duration $T$ is obtained by crossing $T^2/(2u_1)$ units earlier in $s$. Choosing a longer trip changes where the path crosses. Once a history has crossed, (3) applies to that very history.

### The angular cost

For completeness the sharp price of any prescribed change of direction in (2) has a variational form. Take $\Delta s=s_1-s_0>0$, $\Delta u=u_1-u_0\ge0$. For an absolutely continuous angular path on that interval put
$$
A(\theta)=\int_{s_0}^{s_1} h_s(\theta',\theta')\,ds.
$$
It can occur on a causal path exactly when $A\le2\Delta u$. The maximum length for this angular path is
$$
\sqrt{\Delta s\,(2\Delta u-A)}.
\tag{4}
$$
Parametrizing by $s$, the speed is $\sqrt{2u'-h_s(\theta',\theta')}$. Integrate and apply Cauchy–Schwarz. Set $2u'=h_s(\theta',\theta')+(2\Delta u-A)/\Delta s$ for equality.

To include paths on which $s$ stalls, first use an auxiliary Lipschitz parameter. On $\{\dot s=0\}$ angular velocity and proper speed vanish almost everywhere. On the compact rectangle the angular metric dominates a fixed round metric times a positive constant. For disjoint $s$ intervals, the sum of angular displacements is therefore bounded by a constant times the square root of their total width times $\sqrt{\Delta u}$, by Cauchy–Schwarz on their preimages. This gives an absolutely continuous angular path in $s$. Substitution on $\{\dot s>0\}$ gives $A$ and the same upper bound, possibly losing some $u$ budget to singular variation. The equality construction loses none. Its absolutely continuous coordinates become locally Lipschitz after reparametrizing by $u+s$, by the cone bound on the compact rectangle. If $\Delta s=0$ the only possible motion is null at constant angle.

For free angular paths with prescribed endpoints, minimize $A$ first. Compactness of the sphere, the uniform speed-square integral bound on a minimizing sequence and weak lower semicontinuity give a minimizer. For example embed the sphere in Euclidean space, extract a uniformly convergent subsequence with weakly convergent derivatives and take continuous matrix square roots of the metrics extended positively in the normal direction. The coefficients then converge uniformly. For $h_s=a(s)^2 h_{\rm round}$ the minimum is the squared round separation divided by $\int a^{-2}ds$, by weighted Cauchy–Schwarz and a shortest great-circle arc traversed at speed proportional to $a^{-2}$.

## 7. Scope of the counterexample

[Etesi, arXiv:1205.4550v4, §§2–3](https://arxiv.org/pdf/1205.4550v4#page=5) requires the maximal Cauchy development to obey the field equations with suitable matter. He requires a maximal continuous extension and explicitly leaves open whether that extension solves an extended Einstein equation (p. 6). On this reading [Conjecture 3.1](https://arxiv.org/pdf/1205.4550v4#page=13) asserts existence of MH events on or beyond the future horizon in such an extension. Conjecture 3.2 asserts an infinite timelike length history in $J^+(\Sigma)\cap J^-(h)$ for each horizon point in any such extension. Even if the curve in Conjecture 3.2 is given on an open interval, infinite length cannot hide at its past end. From any interior point trace the curve to the past in $M$. A past endpoint gives finite length locally. A past-inextendible tail must reach the Cauchy surface, by continuing it to a future-inextendible causal curve in $M$. Continuing any farther back would leave $J^+(\Sigma)$ by acausality and the past-set property. Thus the duration bound for a fixed start suffices. We treat the two quantifiers separately. The example $Y$ refutes both under the stated input. Its maximality is essential. A proper restriction of the original passage would not suffice.

Theorem A of I supplies asymptotically Euclidean data on $\mathbb R^3$ in the weighted class given there. The rescaled dyadic Sobolev bounds with sufficiently many derivatives imply uniform decay of the spatial perturbation and its scaled derivatives, and faster decay for the extrinsic curvature. The induced metric is complete since it is uniformly comparable with Euclidean space outside a compact set and smooth positive definite inside. Vacuum has zero stress tensor and satisfies the dominant energy condition. The application uses asymptotic flatness in this Cauchy-data sense. It needs neither a cosmological constant nor a compact initial surface.

There are two substantive qualifications.

* The construction (2) imposes no Einstein equation, energy inequality or junction condition on the added side. It settles neither a version requiring the entire maximal extension to be vacuum nor one imposing energy conditions there. If existence in **some** favorable extension is sought instead, absence in $Y$ does not exclude it. The duration bound nevertheless applies at the indicated crossings in the smooth vacuum extensions of I, Theorem A, by the last argument of §4.
* At the tip the proper time intervals can be summable. This rules out a uniform positive cost per step for a computer executing infinitely many steps there. It does not rule out an accelerating machine. The universal interpreter in [I, Vh2.1–2.2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf#page=578) prepares commands using a stage number, a program and finite advice. The construction clears its state and prepares the next initialization. Infinite scheduling, computable encoding of an arbitrary problem and a finite, trustworthy readout of its answer are different requirements. No conclusion here decides the halting problem.

Etesi himself discusses incomplete histories in other geometries, including compact cosmological examples. [Lesourd and Minguzzi, §1](https://arxiv.org/pdf/2110.07388#page=2) explain a problem with an earlier argument about compact causal shadows and give a positive cosmological constant example. [Fenoll and Bargueño](https://doi.org/10.1016/j.physletb.2026.140887) analyze the shadow condition in regular black holes with de Sitter-like cores. The present argument concerns proper length, accelerated motion and maximal continuous extension under the collapsing vacuum hypotheses. It does not assume any implication from noncompact diamonds to infinite length. For the original proposal involving a computer with unbounded proper time see [Etesi and Németi](https://arxiv.org/abs/gr-qc/0104023).

## 8. Reproduction and proof boundary

Run `python3 check.py` and `python3 challenge.py`. The first uses rational weighted paths on a sphere with a changing radius. It computes the optimum in (4) in two ways, checks the required transverse budget and probes the jump in distance. The second uses an anisotropic angular metric with a mixed term, integrates broken paths exactly and optimizes using the inverse metric. These are tests of the formulas, not simulations of vacuum collapse.

From the repository root run `lean formal/Horizon.lean`. The Lean file verifies the finite partition bound, its equality case and consequences for the length budget over rational data. It does not formalize the spacetime, the extension theorems or the passage to continuous curves.
