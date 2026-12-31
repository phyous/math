## Abstract

A common rule for designing branching supports in 3D printing joins two struts as high as their angle limits permit. Does that rule minimize the total length of a tree? We prove a sharp threshold for an unobstructed row of overhang contacts in one vertical plane. Up to $45^\circ$ from vertical the highest possible joins are optimal for a given ordered merge pattern. Above that angle even three contacts can prefer a later join. The single row is essential. If one of three contacts moves out of the plane by an arbitrarily small amount, a later join can be shorter at every angle up to $45^\circ$. The pairing order still matters below the threshold. We give a quadratic-time algorithm choosing the pattern and number of plate attachments, and a four-contact example on which the nearest-pair sweep is suboptimal. The fixed-axis cone model and the ordered interval recurrence behind the algorithm are due to Buchin, Speckmann and Verbeek (2015). We found no earlier statement of the angle threshold for straight struts.

## Model and precedents

[Vanek, García Galicia and Beneš, *Clever Support*, pp. 121–122](https://www.cs.purdue.edu/homes/bbenes/papers/Vanek14SGP.pdf) place the join at the highest intersection of two support cones and build a tree by a greedy sweep. They minimize total strut length while handling the surrounding mesh. [Cacace, Cristiani and Rocchi](https://arxiv.org/abs/1409.1714) consider the broader overhang problem and a level-set construction. In computational geometry [Buchin, Speckmann and Verbeek, pp. 658–659 and §3](https://pure.tue.nl/ws/files/3460233/707263322215746.pdf) discuss Euclidean Steiner arborescences and flux trees. The former have a right-angle cone after rotation, the latter orient each cone towards a fixed root. In §4.1 the same [journal article](https://doi.org/10.1007/s00453-013-9867-z) also defines arborescences whose edges stay in a cone of half-angle $\pi/4-\beta$ about a fixed axis, for any $|\beta|<\pi/4$, with a fixed root. So the cone model is not new. Their §4.2 orders the terminals and finds an optimal spiral tree by a recurrence over splits of each interval, when no terminal can reach another (Eq. (5) and Theorem 5, in $O(n^3)$ time). The recurrence for $F$ below has the same form. Each branch of a spiral tree has a length fixed by its progress towards the root [their Eq. (1)], so the first possible join is always best there (Lemma 7). A straight strut can be steeper than the limit, and this comparison is no longer automatic. Here we have a constant vertical axis, a free set of roots anywhere on the plate, straight struts and a variable cone angle. Our contribution is the proof of the placement rule up to $45^\circ$ for one row, counterexamples beyond that range and outside one row, and an $O(n^2)$ optimization over orders and feet.

Let $t$ denote depth measured down from a horizontal reference. The plate is at $t=H$. Contacts $(x_i,t_i)$ lie in one vertical plane, with $0\le t_i<H$, $x_1<\cdots<x_n$. Write $v=\tan\alpha>0$ for the largest horizontal distance permitted per unit drop. Assume
$$
 x_{i+1}-x_i>v|t_{i+1}-t_i|.
 \tag{1}
$$
Thus no contact can be reached from another by a descending strut. Equal-height contacts always qualify. We minimize the total Euclidean length of a finite network of straight struts that gives every contact a descending path to the plate. Each strut respects the angle bound, and shared pieces count once. There are no obstacles, prescribed feet, load constraints or minimum thicknesses.

**Theorem.** For $0<v\le1$, this problem has an exact algorithm taking $O(n^2)$ arithmetic operations. For every $v>1$ there are three equal-height contacts where joining at the highest possible point throughout fails to give a shortest network.

## A geometric lower bound

Orthogonal projection into the contacts' plane preserves the angle limit and cannot increase union length. Split at intersections, retain just one onward descending edge at every vertex with a choice, and remove unused edges. This yields a planar forest directed towards the plate. Its leaves are contacts by (1). Along a path between junctions we may use chord length as a lower bound. A multiple merger may be refined into binary mergers with zero-length connecting edges.

Every subtree contains an interval of the contact order. Extend the contact paths vertically upward to the reference level only for this argument. By (1) an extension cannot meet another path before reaching its own contact. Paths that meet in the forest cannot separate below that meeting. Thus an intermediate path trapped between two paths that meet must have joined them by their meeting depth. The same argument gives consecutive groups of contacts for the different feet.

For a subtree containing $[i,j]$, put
$$
 y_i=x_i-vt_i,\qquad z_j=x_j+vt_j,\qquad
 \tau_{ij}=\frac{z_j-y_i}{2v},\qquad
 m_{ij}=\frac{z_j+y_i}{2}.
$$
Both sequences $y,z$ increase strictly. At depth $t$ a common descendant is confined to $[z_j-vt,y_i+vt]$. Its earliest possible depth is $\tau_{ij}$, with position $m_{ij}$. For a single contact these equal $t_i,x_i$. For any ordered binary tree put every fork at these coordinates for its interval, and drop the last fork vertically to the plate. Each left-child edge has horizontal displacement $+v$ times its drop, and each right-child edge has displacement $-v$ times its drop, by the shared interval endpoint. The tree fits if $\tau_{ij}\le H$ for its full span. If segments meet incidentally we may take their union.

Let $s=\sqrt{1+v^2}$. To see why delaying a fork cannot help when $v\le1$, fix an arbitrary competing forest and one of its trees. Let $A$ range over forks, and write its actual depth and position as $\tau_A+d_A,m_A+e_A$. Then
$$
 d_A\ge0,\qquad |e_A|\le v d_A .
$$
Leaves have zero shifts. Write $\Delta=\sum_A d_A$ and $r$ for the topological root fork, the last join before the stem.

For each child edge let $t$ be its actual drop and $x$ its horizontal displacement signed towards the prescribed side, positive for rightward movement of a left child. Cauchy–Schwarz gives
$$
 \ell\ge (t+vx)/s=st-\frac{v}{s}(vt-x).
$$
At fork $A$ with left child $L$ the slack $vt-x$ is $v(d_A-d_L)-e_A+e_L\le vd_A-e_A$. For the right child $R$ it is $v(d_A-d_R)+e_A-e_R\le vd_A+e_A$. Together the two slacks cost at most $2vd_A$ before multiplication by $v/s$.

The sum of child-edge drops increases by $\Delta+d_r$, since each fork receives two edges and all but the root feed one onward. The final stem costs at least $H-\tau_r-d_r$. Subtracting the length of the earliest-join construction therefore gives a lower bound on excess length of
$$
 s(\Delta+d_r)-d_r-\frac{2v^2}{s}\Delta
 =\frac{1-v^2}{s}\Delta+(s-1)d_r\ge0 .
 \tag{2}
$$
This also holds for zero-length binary refinements. A one-contact tree just needs the vertical drop. Thus every candidate has a no-longer earliest-join realization for the resulting ordered forest, and each such realization is feasible.

## Choosing the merges and the feet

The sum of the earliest fork depths for an interval has minimum
$$
 F(i,i)=0,\qquad
 F(i,j)=\tau_{ij}+\min_{i\le k<j}\{F(i,k)+F(k+1,j)\}.
$$
We compute these values even for intervals whose root would be below the plate. When $\tau_{ij}\le H$ all subintervals fit and the optimal one-tree expression is
$$
 W(i,j)=H-\tau_{ij}
   +s\left(\tau_{ij}+F(i,j)-\sum_{h=i}^j t_h\right).
$$
This follows by summing the drops as in (2). It also gives $H-t_i$ for a singleton. Set $W$ to infinity for roots below the plate. A prefix recurrence $G(0)=0$, $G(j)=\min_{i\le j}\{G(i-1)+W(i,j)\}$ over $1\le i\le j$ optimizes the forest. Every network has length at least $G(n)$ by the lower bound, and assembling minimizing intervals produces a feasible union of length at most $G(n)$.

We include the usual quadrangle optimization argument to justify the running time. For $a\le b\le c\le d$,
$$
 F(a,c)+F(b,d)\le F(a,d)+F(b,c).
 \tag{3}
$$
For $b=c$, restrict a minimizing tree on $[a,d]$ to each side including the common contact. Each internal split survives on exactly one side and its interval shrinks, proving (3). For $b<c$, use induction on $d-a$, the cases $a=b$ or $c=d$ being equalities. Let $k,l$ minimize the right-hand recurrences for $[a,d]$ and $[b,c]$. If $k\le l$, try splits $k,l$ on the left-hand intervals. After canceling common children and using $\tau_{ac}+\tau_{bd}=\tau_{ad}+\tau_{bc}$, the claim follows from (3) on $k+1,l+1,c,d$. If $k>l$, try $l,k$ and apply (3) on $a,b,l,k$.

Let $K(i,j)$ denote the smallest minimizing split. We have
$$
 K(i,j-1)\le K(i,j)\le K(i+1,j)
$$
for $j\ge i+2$. Indeed for splits $k<l$ the cost of $k$ minus that of $l$ is a sum of $F(i,k)-F(i,l)$ and $F(k+1,j)-F(l+1,j)$. Each is nondecreasing as the corresponding endpoint increases by (3). The only disappearing split as $i$ increases is the smallest and the only new split as $j$ increases is the largest. This proves the inequalities, including ties. Searching the indicated ranges on each diagonal takes linear time in total by telescoping. Stored split indices recover a drawing. Rational inputs require only rational arithmetic and comparisons of numbers of the form $a+bs$, which can be made exactly by checking signs and squares.

## Two different ways a local rule can fail

**Wrong pair.** At $v=3/4$ and $H=32$ take contacts
$$
 (0,2),\quad (6,0),\quad (10.5,0),\quad (16.5,2).
$$
Either highest contact in the sweep sees the other highest contact first. Their join depth is 3. This forces the next merge at depth 8 and the last at 13. Total length is 60.25. Instead, merge the outside pairs $(1,2)$ and $(3,4)$ at depth 5 each and join at 13. The exact forest optimum is 59. The greedy comparison uses the cone-intersection rule of *Clever Support* without mesh interference. This distinguishes *where to join* from *which branches to join*.

**Wrong depth.** Take contacts at $0,4,8$ with depth zero. For a sufficiently distant plate, any two-foot design costs at least $2H$, exceeding a single tree. Both highest-join binary orders have equal cost. In the left-pair order the first join is $(2,2/v)$ and the next $(4,4/v)$. Move the first join to $(2+h,(2+h)/v)$ for small positive $h$. The two collinear segments keep their combined length. The squared length to the middle contact becomes
$$
 (2-h)^2+(2+h)^2/v^2,
$$
with derivative $4(v^{-2}-1)$ at zero. It decreases for every $v>1$ while the angle remains feasible. This proves sharpness.

## The single row is essential

The theorem needs all contacts in one vertical plane. The following example was added in this revision. Let $0<v\le1$, $s=\sqrt{1+v^2}$ and $H=20/v$. Put three contacts at depth zero with horizontal positions $(0,0)$, $(2,0)$ and $(4,\epsilon)$. We show that for every sufficiently small $\epsilon>0$ no network with all joins as high as possible is shortest.

First let $\epsilon=0$. A forest with two or more feet costs at least $2H=40/v$. Joining two neighbors first and then the third contact, each as early as possible, costs $H+(5s-2)/v$. Joining the outer pair first, or all three at once, costs $H+4s/v$. This is larger because $s<2$. Both are below $2H$. The strict inequalities persist for small $\epsilon$, so the best earliest-join network starts with one of the two neighboring pairs.

Take either pair. Let $r$ be half its separation, $m$ its midpoint, $c$ the horizontal position of the third contact, and $u$ the horizontal unit vector normal to the line of the pair and pointing towards $c$. Move the first join to horizontal position $m+hu$ with small $h\ge0$, at depth $t(h)=\sqrt{r^2+h^2}/v$. Its two struts stay at the limiting slope. Write $D(h)=|c-m-hu|$. Since $D(0)>r$, the next join has depth $z(h)=(t(h)+D(h)/v)/2$, again with both struts at the limiting slope, and the last stem is vertical. The total length is
$$
 H+s\,t(h)+(2s-1)z(h).
$$
Since $t'(0)=0$, its derivative at $h=0$ is
$$
 -\frac{(2s-1)\,(c-m)\cdot u}{2vD(0)}<0 .
$$
A slightly later first join is therefore shorter, for both pairs and at every angle up to $45^\circ$. The saving tends to zero with $\epsilon$. At $v=3/4$ and $\epsilon=0.1$ this move saves about $0.0002$ out of $32.335$. The example shows that the rule is not exact off a row. It does not show that the loss is ever large.

## Checks and scope

The replay solves 220 additional lattice instances by a directed Steiner calculation allowing arbitrary subsets to meet at arbitrary lattice nodes and multiple plate attachments. At $v=3/4$, a vertical layer costs four quarter-units and a diagonal step five. Contact parity ensures that all earliest joins land on this lattice. All optima match. Eight equal-height contacts spaced 1.5 apart and 24 above the plate give length 47 versus 192 for eight straight posts. Those are geometric lengths, with no allowance for thicker trunks or joint radii.

Lean verifies the signed tangent bound, the two-child slack cancellation and the arithmetic of (2) for rational inputs satisfying the square relations. The real geometric and ordering arguments are written proofs. We assume an unobstructed volume and permit point contacts and arbitrary plate locations. Stability, print time, removability and material consumption on actual machines require separate models and tests.
