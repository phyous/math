## Abstract

How many points can a family of disjointly paired endpoints leave unmatched if adding any new segment between those points would create three mutually crossing segments? For $m$ existing segments with no such triple, we prove that the number of points is at most $2m$. This reduces a quadratic bound to linear and gives every greedy online algorithm for triangle-free-crossing geometric matching a competitive ratio of at least one half. The known lower construction has $m-O(\sqrt m)$ points. Our proof temporarily removes parts of the segments crossing one chosen segment. Restoring convex cells creates a cost at exposed endpoints. We count those endpoints over all choices and show that an occupied triangular cell either disallows a possible charge or contributes an extra point to a local count.

## Model and result

Li and Lin [1, §1.1] consider online planar matching. Points arrive one by one. A match joins the new point to one currently unmatched earlier point by a straight segment, irrevocably. No three matched segments may cross pairwise. Crossings here are proper interior intersections. A greedy algorithm makes a match whenever one is possible. Its choice among legal matches is unrestricted.

Take a fixed collection $L$ of $m$ segments with distinct endpoints and no three mutually crossing. Say $L$ **blocks** a point set $P$ if each chord joining two distinct points in $P$ crosses two segments of $L$ which also cross each other. All endpoints and points are in general position as in [1]. In particular no point of $P$ is on a supporting line, and no degeneracy of the segment arrangement is used. The maximum possible $|P|$ is denoted by $\beta_\triangle(m)$.

**Theorem.** For $m\ge1$,
$$
                       \beta_\triangle(m)\le 2m.
$$

The bounds in [1, Proposition 3.1] are $m-O(\sqrt m)$ and $(m^2+m+2)/2$. The theorem establishes the order of growth. The proposed stronger bound $\beta_\triangle(m)\le m$ in [1, Conjecture 5.1] remains open.

**Consequence.** Every greedy algorithm matches at least half the points of every input of size $n\ge2$. Indeed if $m$ matches have been made, the remaining $p$ points are blocked. Each pair was ineligible when its later member arrived, and the two witnessing segments are still present. Hence $n=2m+p\le4m$. The offline optimum for even $n$ is $n$ matched points since a shortest perfect matching is noncrossing by uncrossing. With the upper construction in [1, Theorem 3.2] this places the worst-case asymptotic competitive ratio of greedy between $1/2$ and $2/3$. Li and Lin's algorithm with two separately maintained noncrossing layers guarantees $4/5$ [1, Theorem 3.3]. Our conclusion concerns algorithms that must accept any opportunity to match legally under the original constraint.

## The initial subdivision

Discard segments with no crossing, since they cannot witness blocking. If none remain, $p\le1$ and we are done. From now on write $m$ for the remaining count. Every retained segment crosses at least one other.

Enclose the arrangement and $P$ in a large generic triangle. As in the extension argument of [1, Lemma 2.1], extend each end of every segment, one at a time, until it first meets an existing piece or the enclosing boundary. The enclosing triangle is convenient for the final additive constant. Refer to the extended segments as walls. There are two types of junction apart from the three enclosing corners.

* At an X two walls cross properly. These are exactly the original crossings.
* At a T one wall ends on another wall or on the enclosing boundary. Call the ending part the stem and count its end as a tip.

We may assume generic supporting lines throughout. The finite proper crossing and nonintersection conditions used for the originals and the blocked chords survive a sufficiently small generic perturbation. There are $2m$ tips. Write $b$ for the number on the enclosing boundary. In fact $b\ge3$. The convex hull of the extended walls has positive area because there is a crossing. Each extreme vertex must be on the enclosing boundary since an interior tip lies in the relative interior of another wall.

All cells are convex. We recall one justification that will also apply when a wall has been split into separate pieces. Choose a generic horizontal coordinate with distinct values at all vertices. At every interior vertex at least one segment continues straight through, so paths can be followed both to increasing and to decreasing coordinates until they reach the enclosing boundary. Even after removing any one vertex, all other interior vertices can reach that boundary, by following the direction away from the removed vertex. The remaining boundary is connected. Thus the planar graph has no cut vertex and its faces have simple polygonal boundaries. All interior angles of bounded faces are at most $\pi$, proving convexity. In particular each cell contains at most one point of $P$.

Count a maximal straight portion of a cell boundary as one side, even if there are T vertices in its relative interior. For a wall, consider each of its two sides separately, and for each enclosing edge only its inward side. Call each such choice a base. There are $2m+3$ bases. Every side of every cell belongs to one base.

## Removing parts of the crossing walls

Fix a base on a wall $s$. Let $a_s$ be the number of tips ending on $s$ from the chosen side. We keep the side implicit in this notation.

For each wall $t$ crossing $s$, follow $t$ from the crossing into the chosen side. Erase the portion up to the next X on $t$ or the end of $t$, whichever comes first. Pass through any T at which another wall ends on $t$. Erase all the indicated portions together. Leave the transverse walls in place at the two ends of a cut whenever present. In particular $s$ stays intact. A wall can be left in two pieces.

All walls we cut cross $s$ originally. No two of them cross one another. Thus at the far X of a cut the transverse wall is retained. Each new end made at an X is supported there. The only unsupported ends are old tips whose supporting portions have disappeared and whose stems still reach the old tip. Let their number be $e_s$. Extend each of them straight ahead in turn to its first new contact, just as in the initial subdivision. This restores convexity by the same argument. For a base on an enclosing edge do nothing and set $e_s=0$.

Two points of $P$ cannot occupy the same restored cell. If they did, their chord could meet original segments only in the erased portions. All segments having such portions are pairwise noncrossing.

Let $c_s$ count occupied **original** cells having a side on the base. Let $r_s$ count further occupied original cells that have a side overlapping a cut in a positive length, but no side on this base. We claim
$$
                          c_s+r_s\le 1+a_s+e_s. \tag{1}
$$
Before re-extending the free tips, the original cells along a base have merged into at most $1+a_s$ regions. In moving along the base, a transition at an X has disappeared because the separating portion immediately next to it has been removed. The only remaining breaks can come from stems ending on the base from the chosen side. A stem arriving from the opposite side makes no break. For an enclosing edge the same count holds directly.

The further cells counted in $r_s$ join these same regions. Follow an erased portion from the base to the cell in question. There is no intervening proper crossing. At a T on the way, a surviving stem is now free at its tip and one can detour around that tip in a small disc. There are finitely many contacts and no coincident tips. This gives a path in the opened region back to an original cell along the base.

Each subsequent extension can increase the number of regions by at most one, since the inserted arc meets the existing drawing only at its ends. In particular, among the original points being counted, at most one additional group can be separated per extension. Since the final regions are convex and each contains at most one such point, (1) follows. This argument allows a point to end up in a region no longer touching the base.

## Counting the exposed tips

A tip $v$ on an interior wall $t$ has two directions along $t$. There are $2(2m-b)$ such choices over all tips. Each occurrence of a free tip in the counts $e_s$ uses a distinct choice. Indeed if the tip at $v$ becomes unsupported, a cut along $t$ has arrived from some X on $t$. Record at $v$ the direction toward that X. The X must be the first one in the indicated direction, determining the crossing wall $s$ and the side on which $v$ lies. No tip on the enclosing boundary can become free.

There is a useful saving. Let $I$ be the number of **occupied** original triangular cells without any side on the enclosing boundary. We will assign each either a distinct unused direction or a distinct contribution to the further-cell counts, giving
$$
                  \sum_s e_s+I\le 2(2m-b)+\sum_s r_s. \tag{2}
$$

Consider the three actual corners of one such triangle, ignoring straight angles. At least one corner $v$ is a T, since three X corners would give a forbidden triple of original crossings. Let the stem $u$ end on $t$ there, and let $w$ be the next corner along $t$ in this triangle. Let the third corner be $z$.

* Suppose $w$ is a T. If $t$ ends there, the direction from $v$ to $w$ has no X and cannot be used. Otherwise the walls on the two other sides of the triangle both terminate on $t$, at $v$ and $w$. Look at the direction along $t$ from $v$ toward $w$. If unused, take it. If used, a cut from a crossing with some base wall $s$ beyond $w$ erases the whole side $wv$. Neither of the two terminating walls can be $s$, since neither crosses $t$ properly. Thus the occupied triangle contributes to $r_s$. Take that contribution.
* Suppose $w$ and $z$ are both X vertices. The wall $s$ along $wz$ crosses both $t$ and $u$. A cut from $w$ reaching $v$ would be accompanied by a cut from $z$ removing the stem $u$ all the way to $v$, since the side $zv$ contains no intervening X. The two cuts lie on the same side of $s$. There is no surviving free tip at $v$ in this operation. Hence the direction from $v$ to $w$ cannot be used.
* If $w$ is an X and $z$ a T, the wall $u$ must continue straight through $z$. Otherwise its entire length between its two endpoints $v,z$ would contain no X, contrary to the initial removal of isolated segments. At $z$ the direction along $u$ toward $v$ is therefore unused by the first case.

Each recorded direction at a T belongs to only one corner of a cell. It specifies the sector between the stem and the indicated ray. The contributions taken from $r_s$ are also distinct, since they identify their original cell. This proves (2).

## Summing over the bases

Write $O$ for the number of occupied triangular cells with a side on the enclosing boundary. The boundary has $b+3$ pieces between successive corners and tips. Hence $O\le b+3$. Put $D=\sum_s c_s$, the total number of sides of occupied cells. This identity uses convexity, which makes a cell meet a base along at most one side. Every tip contributes once to the sum of $a_s$. Thus
$$
\begin{aligned}
4p&\le D+I+O\\
   &\le (2m+3)+2m+\sum_s (e_s-r_s)+I+O\\
   &\le 8m+6-b\le8m+3.
\end{aligned}
$$
The first inequality pays one additional unit for each occupied triangular cell. Integrality gives $p\le2m$, as required.

## Lower examples and limits

For comparison, one can give explicit coordinates for the waves of [1, Proposition 3.1, Figure 3]. Use the $k^2$ points $(2i,10j)$ for $0\le i,j<k$. Place vertical separators at odd coordinates between columns and horizontal separators halfway between rows. Extend each across the grid with room to spare. In row $j$, for each $-1\le i\le k-1$ add the segment on
$$
 y=10j+(-1)^i(1-(x-2i)),\qquad 2i-1/4\le x\le 2i+2+1/4 .
$$
Consecutive wave segments meet over a column, but cross different vertical separators when those separators exist. No three blockers cross pairwise. Two points in different rows and columns see a crossing pair of separators along their chord. Two in a common row see a wave and a vertical separator. For two in a common column the chord meets the two consecutive waves just above its lower endpoint or just below its upper endpoint, according to parity. All required intersections are proper and persist after a small generic perturbation. The count of segments is $k^2+3k-2$. This proves the order lower bound on the indicated sequence and, by padding with distant segments, for every size.

Dropping the condition on triples can make the number of points quadratic even when every chord must still hit a crossing pair. For even $m$ take the tangents $y=2ix-i^2$, $0\le i<m$, restricted to $-1\le x\le m+1$. All pairs cross. Use $(0,1)$ and, for every nonempty consecutive interval of $h$ indices with $h$ even, the point $(x,x^2-h^2/4)$ with $x$ the mean of its indices. The set of tangent lines above a point is exactly the corresponding interval, since $|x-i|<h/2$ is the criterion. The extra point has the empty set. Distinct even sets differ on at least two lines, so their chord meets at least two mutually crossing segments. There are $1+m^2/4$ points. Again perturbations preserve all strict comparisons.

## Checks and open ends

Run `python3 check.py`. The replay constructs subdivisions in rational coordinates, traces faces, performs the cuts and re-extensions, and tests the local counts using one sample in every original cell. It tests 1,032 oriented wall sides in 60 generated arrangements. A separate five-segment case makes the further-cell term essential to the direction assignment. Two crossing stems terminate on the same wall between consecutive X vertices. The triangular cell between them has no unused direction at its corners. It does occur among the further cells in (1). Additional checks reconstruct the wave examples through seven rows and the 12-tangent example with 37 points.

`formal/Crossbar.lean` verifies the finite injection count, summation of the local budgets, the integer bound and the matching consequence. It assumes the geometric charging and convexity arguments. The finite tests do not settle the conjectured coefficient one, or show any loss below $2/3$ in the actual greedy ratio.

## Reference

[1] Yaqiao Li and Junyi Lin. [Online geometric matching and segments block points](https://arxiv.org/abs/2610.23130v1), October 2026. See [§1.1 and Theorem 1.2](https://arxiv.org/pdf/2610.23130v1#page=3), [Lemma 2.1](https://arxiv.org/pdf/2610.23130v1#page=6), [Proposition 3.1 and Theorems 3.2–3.3](https://arxiv.org/pdf/2610.23130v1#page=7), and [§5, Conjecture 5.1](https://arxiv.org/pdf/2610.23130v1#page=19).
