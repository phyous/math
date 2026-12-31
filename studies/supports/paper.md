## Abstract

A horizontal platform is supported at $N$ points on a circle. Each contact has a vertical force limit and an angular placement tolerance. Up to $f$ contacts may fail before the remaining forces are redistributed. We ask which layout maximizes the disk of load positions that can always be supported when forces can be adjusted after the failures and errors are known. For a cap of half the total load we find the optimum for every $N,f$ and tolerance. Equal spacing uniquely maximizes every positive guarantee, and a variance bound quantifies how much uneven spacing costs. For general caps we obtain a sharp two-direction formula under a density condition. It predicts a change in which load direction limits the design.

## Equilibrium and comparisons

Take the radius and total weight as units. The chosen nominal angles are arbitrary, possibly repeated. Each may move independently by up to $\delta\in[0,\pi]$. Remove up to $f$ of the resulting points. Given the realized contacts $p_i$ and the horizontal position $x$ of the weight, force and torque balance require
$$
  x=\sum_i a_i p_i,\qquad \sum_i a_i=1,\qquad 0\le a_i\le\beta .
$$
We seek a radius $R>0$ for which every $|x|\le R$ is feasible for **every** allowed error and failure. Loads can be redistributed after both are known. If the center itself is infeasible we say there is no positive guarantee. No radial error, lateral force, compliance, dynamic motion or coupled actuator limit is included.

This feasible set belongs to the established class of [zonoid trimmed regions](https://doi.org/10.1007/978-3-642-57678-2_36). In robotics [Orsolino et al.](https://arxiv.org/abs/1903.07999) develop an actuation-aware support region and [Vallinas Prieto et al.](https://doi.org/10.1109/LRA.2022.3184806) analyze feasible wrenches with contact changes. These more general physical models motivate the question. We specialize to independent force caps in order to optimize the contact locations themselves under worst-case failures and placement errors. The force polytope and projection test are standard ingredients.

For a given direction, list the nominal unsigned angular distances $0\le d_1\le\cdots\le d_N\le\pi$. Write
$$
 C(x)=\cos(\min(\pi,|x|+\delta)).
$$
A disk lies in a convex set precisely when its support in each direction does. Thus in each direction we may separately minimize over errors and failures. Every projected position is minimized by moving the contact toward the opposite direction as far as allowed. This gives $C(d_j)$ in decreasing order. Deleting the largest $f$ projections is worst by monotonicity. Moving any load from a smaller projection to a larger one while respecting the cap never decreases the achieved projection.

In particular suppose $1/k\le\beta\le1/(k-1)$, $k\ge2$, $N\ge f+k$. Then the signed support margin is the minimum over directions of
$$
 \beta\sum_{j=f+1}^{f+k-1} C(d_j)
   +(1-(k-1)\beta)C(d_{f+k}). \tag{1}
$$
When positive this is the guaranteed radius. Formula (1) uses forces that depend on the direction to find each supporting line. Convexity, not a separate choice of forces for each torque component, then guarantees simultaneous feasibility for the entire disk.

## The half-load theorem

Set $H=\pi/N$ and $\beta=1/2$. Under the contact count condition $N\ge f+2$, a positive guarantee is possible exactly when
$$
   (f+1)H+\delta<\pi/2.
$$
In this case the optimum over all layouts is
$$
 R_*=\cos H\,\cos((f+1)H+\delta). \tag{2}
$$
For any layout achieving $R>0$, let $g_i$ be its cyclic gaps in radians and $G_i=\sum_{j=0}^f g_{i+j}$. With population variances over the $N$ indices we have
$$
  \log(R_*/R)\ \ge
  \tfrac18\big(\operatorname{Var}(g_i)+\operatorname{Var}(G_i)\big). \tag{3}
$$
Consequently the only optimal layout up to rotation and relabeling has equal gaps.

**Upper bound.** At the midpoint of an arc of $f+1$ consecutive gaps, delete its $f$ interior contacts. All survivors are at angular distance at least half the arc length before errors. Positivity requires $G_i/2+\delta<\pi/2$ for every $i$, proving necessity by averaging.

Now take the midpoint of an arc of $f+2$ consecutive gaps starting with $g_i$. Put $A=g_i/2$ and $B=G_{i+1}/2$. Keep only the first of its interior contacts and remove the other $f$. The kept contact has distance $|B-A|$. The endpoints have distance $A+B$, as $A,B<\pi/2-\delta$. All outside contacts are at least as far as these endpoints. After errors, the two best survivors therefore give
$$
 R\le \tfrac12\left[\cos(|B-A|+\delta)+\cos(A+B+\delta)\right]
 \le \cos A\,\cos(B+\delta).
$$
The second inequality follows from $|B-A+\delta|\le |B-A|+\delta$ and the cosine addition rule. Take logarithms and average. The means of $A,B$ are $H,(f+1)H$. Since $(\log\cos x)''=-\sec^2 x\le-1$ on this interval, the tangent-line bound subtracts half the variance of each argument. This gives (3).

**Attainment.** For equal gaps let $t\in[0,H]$ be the distance to the nearest support. The ordered distances start at
$$
 t,\ 2H-t,\ 2H+t,\ 4H-t,\ 4H+t,\ \ldots
$$
and stop at rank $N$. Ranks $f+1,f+2$ have sum $2(f+1)H$ and difference at most $2H$. Neither clips after adding $\delta$, since $(f+2)H+\delta<\pi/2+H\le\pi$. Their mean projection is $\cos((f+1)H+\delta)$ times the cosine of half their difference. The largest difference $2H$ occurs at the midpoint of $f+2$ gaps. This proves (2), including sufficiency.

For example, eight equally spaced supports with two failures give $R_*=\sqrt2/4$. A tolerance of $5^\circ$ reduces this to $0.277816$ of the rim radius. With six supports and two failures even perfect placement cannot guarantee a disk of positive radius.

## Other force caps

Retain the general cap and count assumptions of (1). Put $h=(f+k)H$ and suppose
$$
 h+\delta<\pi/2,\qquad
 \cos(h+\delta)-(\pi-h)\sin(h+\delta)\ge -1. \tag{4}
$$
For example $\delta=0$, $N\ge4(f+k)$ suffice. For $s=f+k-1$ and $s=f+k$ let $m=s-1-f$ and calculate
$$
 M_s=\beta\sum_{j=1}^{m} C\big((s-2\lceil j/2\rceil)H\big)
       +(1-m\beta)C(sH).
$$
**Theorem.** The maximum guaranteed radius is $\min(M_{f+k-1},M_{f+k})$. Equal spacing attains it.

**Proof.** For each $0\le\mu\le h$ the line
$$
 L_\mu(x)=\cos(\mu+\delta)-\sin(\mu+\delta)(x-\mu)
$$
dominates $C(x)$ on $[-\pi,\pi]$. On $[0,\pi/2-\delta]$ this is concavity. On $[\pi/2-\delta,\pi]$ the clipped cosine is convex, including its constant part. The endpoint test at $\pi$ follows from (4) because $L_\mu(\pi)$ is nonincreasing in $\mu$. Negative arguments follow by reflection.

In an arbitrary layout take an arc of $s$ consecutive gaps and use its midpoint as the test direction. Retain $m$ interior contacts by taking the first from the left, first from the right, second from the left, and so on, deleting the other $f$ interiors. Before placement error all retained interior contacts are at least as good in projection as the endpoints, and both endpoints are at least as good as any outside contact. The same weak ordering persists under the chosen worst errors. Thus each retained interior gets weight $\beta$ in (1) and the two endpoints together get $1-m\beta$, at most $2\beta$.

For the $j$th retained contact let $D_{i,j}$ be the half-arc length minus the distance along the arc from its chosen end. This is a signed angle, with $i$ indexing the initial gap. Its mean over all $i$ is $(s-2\lceil j/2\rceil)H$, because each single gap position averages $2H$. The endpoint half-length has mean $sH$. These means are in $[0,h]$. Even when a retained contact lies on the unexpected side of the midpoint, its projection is $C(D_{i,j})$. Apply the global majorant $L_\mu$ at each corresponding mean and average. This gives the upper bound $M_s$ for both choices of $s$.

For equal gaps every ordered distance in (1) is affine in $t\in[0,H]$ from the list above and bounded by $h$. Hence (1) is concave there. Its minimum occurs at an endpoint. These endpoints correspond to the midpoints of $f+k-1$ and $f+k$ gaps in some order. At each midpoint the $f$ central contacts deleted above are exactly a possible selection of the closest $f$ contacts, including ties. The two values are the stated $M_s$, proving sharpness.

For $N=16$, $f=1$, $\delta=0$ and $k=3$ the worst position switches from a direction through a support at $\beta=0.40$ to one between supports at $\beta=0.48$. The optimum radii are $0.880525$ and $0.903141$. Checking only one direction would overestimate the guarantee for one of the two designs. Condition (4) is sufficient. We leave the general cap problem outside it open here.

## Independent checks and limits

We built the convex hulls of all possible saturated force allocations after each failure set. At a vertex of the force polytope at most one variable is strictly between zero and the cap, since otherwise an opposite perturbation of two free loads is possible. This characterizes the finite list required for the check. Supporting lines of the hulls give distances without using (1).

In exact coordinates on a regular hexagon, the squared minimum distances for one and two unavailable contacts under half-load caps are $3/16$ and zero. For larger examples we used floating-point hulls, explicit worst errors, random admissible errors, and 128 uneven placements with the variance test whenever the computed upper bound remained positive. Two distinct limiting directions were checked with fractional caps. Lean establishes the rational projection inequality for an arbitrary list under equal caps with reciprocal integer total ratio, and the algebraic square identity for the eight-contact example. The trigonometric and layout theorems use the written proofs. These checks do not qualify a physical platform or test a load-sharing controller.
