## Abstract

For a prescribed planar pattern with at least two distinct sites, we give a finite test for the least number of distinct robot programs that guarantees formation from every initial configuration. The assignment is unknown and arbitrary, subject to using every program. Our test combines a partition condition for robots that can never split with a divisibility condition for rotations that can never break. We prove sufficiency by a deterministic, self-stabilizing construction under fair semi-synchronous activations. In one example with 16 robots and site populations $12,2,2$, the minimum changes from eight to nine when a satellite is moved away from its symmetric position. This addresses the fixed-pattern question in Asahiro and Yamashita [1, §8, Problem 3]. For robots that start and finish at distinct positions, the divisibility condition is due to Bouzid and Lamani [3]. What we add is the simultaneous treatment of stacked robots, repeated target sites and arbitrary starts. The all-coincident target is their separate gathering problem.

## Model and answer

We use the model of [1, §2]. There are $n$ anonymous point robots. Each sees all positions and their multiplicities. Positions are expressed in private right-handed coordinates centered at the observer, without shared scale or compass direction. A robot has one fixed program, a function from the current snapshot to a destination. It has no other memory. Each round any subset of the robots can be activated. They observe the same configuration and make rigid moves by the next round. Every robot is activated infinitely often. Coincidences are allowed. We consider configurations at round boundaries. Exact geometric tests and the prescribed target coordinates are available.

An algorithm of size $m$ uses $m$ programs. It must work for every surjective assignment of these programs to the robots, every allowed frame choice, every starting multiset and every fair schedule. We require eventual formation of a positive-scale translated and rotated copy of a fixed multiset $G$, with no reflection. Our algorithm then stops. The minimum algorithm size for a given $G$ is denoted by $M(G)$.

Asahiro and Yamashita [1, §5] show that the worst target requires $n$ programs and give a construction using that many. They ask for the minimum for each fixed pattern. We retain their scattering idea, and the idea of moving a robot far away as a geometric reference. In our construction an entire rotational orbit of occupied sites can play this role, with any number of robots per site. Flocchini et al. [2] consider forming exactly a prescribed number of groups at freely chosen locations, which leaves both the site populations and the final geometry open.

Bouzid and Lamani [3] study $n$ robots that share $h$ labels and form a series of patterns, with all robots at distinct positions. Let $s$ and $s'$ be the rotational symmetry numbers of the current and the next pattern, taken as one if a robot sits at the center. They prove that the next pattern can be guaranteed exactly when $h>n/d$, where $d$ is the smallest divisor of $s$ that does not divide $s'$, and always if there is no such $d$ [3, Lemma 17, Theorems 7 and 8]. Taking the worst start with distinct positions gives the second term of (1) below for a target with $n$ distinct sites. To see this, a start with symmetry $d$ exists for every divisor $d\ge2$ of $n$. If the target has an occupied center, then $k_G$ divides $n-1$ and has no common divisor $d\ge2$ with $n$, so the conditions still agree. Their §7 allows several robots at one point only when all labels are distinct. We claim as new only the simultaneous treatment of stacked robots, multiplicities in the target and arbitrary starts. For $n$ distinct target sites and arbitrary starts the partition term is already $n$, in line with the worst case in [1].

Let $\lambda$ be the list of positive multiplicities of $G$, one per distinct site, and $k_G$ the number of rotations preserving $G$, including the identity. We assume $G$ has at least two sites. Its rotation center for this purpose is the centroid, counted with multiplicity. Any nontrivial rotation preserving a finite multiset must fix its centroid. The group is cyclic.

A partition of $n$ **fits** $\lambda$ if its parts can be assigned whole to the sites, filling every multiplicity exactly. Write $P(\lambda)$ for the smallest $m$ such that every partition into $m$ positive parts fits. Every partition with more parts then fits, by first merging parts.

**Theorem.** With $\max\varnothing=0$,
$$
 M(G)=\max\left\{P(\lambda),\
 1+\max_{\substack{d\mid n,\ d\ge2\\d\nmid k_G}}\frac nd\right\}. \tag{1}
$$

For example, take 16 robots, 12 at the origin and two at each end of a segment through it. Seven programs cannot suffice. The parts $4,3,3,3,1,1,1$ cannot make two separate groups of size two. Among eight parts let $u,v$ count ones and twos. Then $16\ge u+2v+3(8-u-v)$, hence $v+\lfloor u/2\rfloor\ge2$. Thus $P=8$. With the ends equally far from the origin, $k_G=2$ and (1) gives eight. With unequal distances, $k_G=1$ and it gives nine.

For a site of size $n-s$ and $s\ge1$ singletons, the answer is $\lceil(n+s)/2\rceil$. Indeed $m$ parts guarantee at least $\max(0,2m-n)$ ones, attained by using as few ones as possible and distributing any excess over twos. The singletons require exactly this supply and the remaining parts all fit in one site. Here the partition bound exceeds $n/2$, making the rotation test automatic.

## Two necessary conditions

Use the stacked start of Asahiro and Yamashita [1, Theorem 1, proof (I)]. Start all robots at one position with identical coordinate axes and units and activate everybody every round. Robots with the same program cannot separate. Their class sizes can be any positive $m$-part partition. This proves $m\ge P(\lambda)$.

The one-program symmetry criterion of Yamashita and Suzuki [4], stated with its gathering exception in [1, Theorem 5], already relates feasibility to divisibility of rotational orders. For the many-program obstruction, the second condition uses the argument of Bouzid and Lamani [3, Lemma 16], applied here to targets that may have stacks. Let $d\mid n$, $d\ge2$, with $m\le n/d$. Put $n/d$ robots at each vertex of a regular $d$-gon, using opposite points for $d=2$. Repeat the same program assignment around the polygon, rotating each corresponding private frame along with its vertex. Full activation preserves this rotation forever, including through collisions. Thus $d\mid k_G$. This gives the second bound.

## What can be assigned in a symmetric configuration?

For sufficiency take $m$ equal to (1). Call a group of robots at a single site a stack. At any multisite snapshot write $c$ for the centroid and $k$ for its rotation order. An off-center orbit has $k$ sites with equal populations. For $k=1$ take every site as a separate orbit, including any central site.

**Allocation lemma.** If $k=1$ and there are at least $m$ sites, their stacks can be assigned whole to $G$. If $k\ge2$, the center is empty and there are at least $m$ site orbits, their stacks can be assigned whole to a copy of $G$ centered at $c$, equivariantly under rotations of order $k$.

Only the second statement needs proof. Write $N=n/k$. Taking one stack per orbit gives a list of parts summing to $N\ge m$, so $k\mid k_G$. Enlarge one of those parts by $(k-1)N$. The resulting partition of $n$ fits by assumption. Its enlarged part exceeds $n/2$. The target site holding it is unique with such a large population and is therefore central. For each off-center target orbit take the original parts that fill just one representative of it. These parts are disjoint between representatives and avoid the enlarged part. Use the corresponding source orbits to fill those target orbits by rotating the representative assignments. Send every remaining orbit to the center. Total mass supplies exactly the required center population. No robot needs to know anyone else's program.

## A reference that survives partial moves

We describe the tests a snapshot can pass. A **marker** is one isolated site if $k=1$ or one entire far orbit if $k>1$. The other occupied sites are the cloud $C$. A proposed placement consists of a copy $Y$ of the target and an assignment of the current whole stacks, marker included, filling the target capacities. We use $Y$ also for its set of sites. Require that every cloud site already in $Y$ is assigned to itself. In particular it may accept additional robots but none of its own will leave. Impose these further tests.

* If $k=1$, the marker $x$ must leave at least two distinct cloud sites. Require
$$
 \min_{y\in C\cup Y}|x-y|>10\operatorname{diam}(C\cup Y).
$$
The marker is unique already from this isolation inequality on $C$ alone. Every cloud site has another cloud site close by.
* If $k>1$, the marker must be a regular orbit of radius $L>0$ about $c$. The cloud must be nonempty. All of $C\cup Y$ must lie within radius $L/(100n)$ of $c$. Require that $Y$ has centroid $c$ and that the assignment respects the rotations of order $k$. In particular any central stack must be assigned to the center. The farthest sites identify the marker uniquely.

A valid marker requires **some** placement satisfying the tests. Among them maximize the number of robots already assigned to their current sites, the *score*. This is an integer. We explain below how to select a maximizing placement and one move from the snapshot alone.

If there is a misplaced cloud site, select one orbit of such sites and tell all its robots to move to their assigned destinations. Otherwise tell the marker robots to go to theirs. All other robots stay put. In either case a nonempty subset of the instructed robots may actually move.

### Why the reference works

First suppose $k=1$. During a cloud move the union with the old target sites can only shrink. The same holds on a partial marker move while the marker still exists. As long as there are two distinct cloud sites, isolation persists and there is no rotational symmetry. In fact a rotation must fix the isolated site, but the cloud centroid cannot be there. If the cloud collapses to one site during its moves, the old placement has only two stacks left, each serving one target site. The two-site target is already attained. If the marker empties completely when the cloud is correct, the goal is attained as well.

Suppose $k>1$. A full marker polygon remains identifiable throughout cloud moves. For $k\ge3$ it forms the convex hull and for $k=2$ its ends form the unique diameter. Any rotation of the new configuration therefore preserves the polygon. Its order divides $k$.

The following observation also handles partial marker moves. Suppose a nonempty subset of those polygon vertices survives, and the rest of the configuration consists of at least two distinct sites inside the small cloud disk. Every surviving vertex is isolated from the cloud and from all other surviving vertices by far more than the cloud diameter, since the vertex spacing is at least $2L\sin(\pi/k)$. A symmetry preserves the survivors as a set.

* One survivor precludes nontrivial symmetry.
* For two survivors a half-turn is the only possibility. Their midpoint must also be the centroid of the cloud, so the vertices must be opposite. A nonopposite pair has midpoint at distance at least $L\sin(\pi/(2k))\ge L/k$ from $c$.
* Three or more survivors determine the old circumcenter. A rotation taking even one vertex to another about that center belongs to the old group.

Thus the new rotation order divides $k$, and equality requires all vertices to remain, with equal residual populations. When a marker move is called, the cloud has at least two sites unless the goal already holds. Indeed a lone cloud site would be central, and if it is already correct then the marker can fill only the center or one whole off-center orbit. With a multisite target the latter is necessary, and the old configuration is already similar to the target. No cloud site is lost during a marker move.

Consequently, unless the goal is reached or the order drops, the old placement remains admissible after a nonempty move. For $k>1$ the surviving symmetry is the old one. The moved numbers at sites of the selected orbit agree, since no other stack moves into those source positions. The unmoved portion of each source keeps its assignment and the moved portion joins its destination. Rotational consistency persists. For either value of $k$, the score for this placement increases by the number moved. Maximizing afresh can only help. Fairness prevents indefinite stalling at an unchanged snapshot. At constant order there can be at most $n$ score increases.

### Computing the placement

Canonical choices use only direct similarities. At an asymmetric snapshot, normalize each ordered pair of distinct sites to $0,1$ in the complex plane, sort the normalized multiset lexicographically and choose the least list. A tie between distinct pairs would give a nonidentity similarity of a finite multisite set, necessarily a rotation. At $k>1$ with a marker, normalize $c$ to zero and any marker vertex to one. All these frames give the same normalized input. Restricting to equivariant placements and choosing whole source orbits makes the moves independent of the marker vertex used.

For $k=1$, if two distinct occupied cloud sites match two target sites, the two pairs determine the copy. Enumerate all these possibilities and all whole-stack assignments. For one matching site, align it to its proposed slot and shrink the copy about it until it avoids all other occupied sites and the strict separation holds. A fixed orientation in the normalized frame and successive halvings suffice, since the original cloud alone has strict separation. This covers the optimum even if initially no sites match, since any cloud stack can be placed at its assigned slot in this way. For $k>1$, one matching noncentral site and the fixed centroid determine a copy. Without such a match, try a sufficiently small copy around $c$, avoiding noncentral sites. Any existing central stack must still match. All the searches are finite, testing elementary inequalities and finite assignments. Resolve any remaining ties and choose one misplaced orbit by ordered normalized coordinates. The algorithm may be expensive. We minimize the number of programs, with no efficiency requirement.

## Getting the reference from an arbitrary start

The complete rule gives priority first to a completed target, then to a valid marker. No memory of how a marker arose is needed. In all other cases proceed as follows.

**One occupied site.** Program one stays. The others move by one private unit along their positive horizontal axes. The first such activation creates at least two sites. Here $m\ge2$ because $G$ has at least two sites.

**Launching a marker.** If the hypotheses of the allocation lemma hold, pick one orbit. For $k=1$ use the canonical frame. For $k>1$ the site orbits can also be totally ordered, by the least normalized list obtained by sending $c$ to zero and one member to one. Two orbits with the same list would be related by a rotation and hence coincide.

At $k=1$, move the chosen stack to one point far enough away that the old sites satisfy the isolation inequality with respect to it. For example go 100 old diameters from a fixed old site along the canonical first axis. There are at least three old sites unless already at the goal. Indeed $m=2$ for a multisite target requires $n\le3$, since for $n\ge4$ the two-part partitions $(1,n-1)$ and $(2,n-2)$ cannot both fill a fixed multisite target. With $n\le3$ an asymmetric two-site configuration meeting the partition test is already a goal.

At $k>1$ move each chosen stack radially to radius $L=200n$ times the maximum old radius. Other orbits remain, so the unmoved cloud includes at least two sites. The survivor observation applies also to partial launches. Unless the order drops, a nonempty launch creates the full marker, with equal numbers moved at its sites. Its center remains $c$.

For either launch at unchanged order, the allocation lemma supplies an admissible assignment. A split stack sends both pieces to the same slot. For $k>1$ place a tiny target copy at $c$, which was empty. For $k=1$ use a tiny copy inside the strict isolation margin near a cloud site. Avoid unwanted coincidences. Thus, after a successful launch the preceding marker rule applies.

### Creating enough orbits

It remains to reach the allocation lemma when no marker is available. For multisite configurations use very small moves. Here are explicit safeguards. Let $\epsilon>0$ be less than a tenth of the minimum intersite distance and a tenth of every positive distance from the centroid. Also require $4\epsilon$ to be smaller than every positive number
$$
 \max_i |(p_{\pi(i)}-c)-R(p_i-c)|, \tag{2}
$$
over permutations $\pi$ of the $n$ robots and rotations $R$ about zero by nonzero multiples of $2\pi/j$, $2\le j\le n$, excluding the identity. These are finite lists computable without identities by temporarily indexing the entries. The minimum bounds are invariant up to scale. Use a fixed smaller fraction of their minimum.

Moves of length at most $\epsilon$ cannot merge old sites. Any new nonidentity rotation has an angle in the list, since a noncentral point has orbit length at most $n$. The centroid moves by at most $\epsilon$. Thus (2) for a permutation realizing the new symmetry was at most $4\epsilon$, hence zero. Both the angle and the matching of old sites were symmetries before the move.

If $k>1$ and the center is occupied, only central robots move, each by $\epsilon$ along its private first axis. If any nontrivial symmetry remains, it preserves the stationary outer set by (2), hence has the old center. The center population strictly falls whenever one of the instructed robots moves. Tiny off-center moves cannot repopulate the center, by the distance safeguard.

Otherwise tell each activated robot with program $j$ to move a distance $j\epsilon/m$. At $k=1$ use the canonical first direction. At $k>1$ use the outward radial direction, with one exception. When all sites are collinear and there are at least three, use the radial direction rotated by a positive right angle at the innermost pair. The center is empty here. These directions transform under the old rotations. When there are at least three sites they span the plane.

Suppose $k>1$ stays constant through such a step with at least three sites. Write $R$ for a generator, $u_i$ for the prescribed unit direction at robot $i$, and $s_i$ for its displacement length, zero if inactive. A realizing permutation $\pi$ for the new symmetry also respects the old one. With new centroid $c'$ we obtain
$$
 (s_{\pi(i)}-s_i)R u_i=(I-R)(c'-c)
 \quad\text{for every }i.
$$
The common vector is parallel to two nonparallel directions, so it vanishes. Thus the matching preserves the displacement lengths, including inactivity. This is why the change of direction on a line matters.

At constant order, if preparation continued forever, site counts would eventually stabilize because no sites merge. On this tail all robots in one stack must share one program. Otherwise the next activation of a member either moves only part of the stack or moves members by distinct amounts. Both would split the stack. With at least three sites and $k>1$ the displacement identity and fairness also force this common program to agree across the entire orbit. The site matching persists from step to step by (2) and the absence of mergers and splits. Two sites with $k>1$ alone could not persist either. They would support at most two programs, requiring $n\le3$ as above, and the only equal two stacks then have $n=2$ and already form the target. At $k=1$ a stack alone is an orbit.

We would now have at least $m$ orbits, since every program occurs. This contradicts continued preparation. An occupied center at order greater than one cannot delay this indefinitely, by fairness and the strict decreases above.

### Termination

After the one-site start, each rule either finishes or keeps or lowers the finite rotation order. At an eventually constant order the preparation ends, a marker is obtained unless formation has already occurred, and the score argument finishes the construction. The programs differ only where their indices are used. This proves sufficiency in (1).

## Checks and boundaries

We compared two integer procedures through 16 robots. One assigns packets to remaining bin capacities, the other computes every obtainable grouping by repeated pair mergers. All 125,409 partition pairs agreed. A larger check tested the sector argument on 7,160 successful inflated placements. Separate exact planar tests used square and triangular lattice coordinates to recover all rotations about the centroid for 2,526 partial marker configurations. The 256 collinear perturbation tests include inactivity. With radial moves alone, moving the positive sites of $\{-3,-1,1,3\}$ by the same small positive amount preserves a translated half-turn despite unequal moves on opposite sides.

These experiments test lemmas. They do not simulate every fair execution. Lean checks the majority and sector arithmetic, the score and capacity changes on a partial transfer, the program-count argument, the two-direction obstruction and the integer example. The geometric choices and scheduler proof are on paper. The classification relies on shared handedness, full multiplicity information and completed moves at round boundaries. We make no claim for robots observing each other in mid-move, sensing noise or bounded memory arithmetic.

## References

1. Y. Asahiro and M. Yamashita, [Minimum algorithm sizes for the gathering and related problems of autonomous mobile robots](https://arxiv.org/abs/2304.02212v4), especially §§2–5 and §8, Problem 3. [Journal version](https://doi.org/10.1016/j.tcs.2025.115397), *Theoretical Computer Science*, 2025. Section and question numbering follow the preprint.
2. P. Flocchini, D. Pattanayak, N. Santoro and M. Yamashita, [The Minimum Algorithm Size of k-Grouping by Silent Oblivious Robots](https://doi.org/10.1007/978-3-031-63021-7_36), 2024. See the publisher abstract for the distinct grouping objective.
3. Z. Bouzid and A. Lamani, [Robot Networks with Homonyms: The Case of Patterns Formation](https://arxiv.org/abs/1105.5817), 2011, especially Lemmas 16 and 17, Theorems 7 and 8 and §7. [Conference version](https://doi.org/10.1007/978-3-642-24550-3_9), *Stabilization, Safety, and Security of Distributed Systems* (2011), 92–107. Numbering follows the preprint.
4. M. Yamashita and I. Suzuki, [Characterizing geometric patterns formable by oblivious anonymous mobile robots](https://doi.org/10.1016/j.tcs.2010.01.037), *Theoretical Computer Science* **411** (2010), 2433–2453. We use the statement in [1].
