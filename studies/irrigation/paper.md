## Abstract

Do optimal branched transport plans on a compact set have essentially bounded trajectory lengths? For every $0<\alpha<1$ and $d\ge2$ we construct a single source and a compactly supported atomic target in $\mathbb R^d$ with disjoint supports for which **every** optimum has unbounded trajectory lengths. The network follows a simple polygonal path of infinite length. A uniform estimate over all finite tree topologies lets us certify the optimum against arbitrary traffic plans.

We also prove a sharp replacement. With one source, trajectory length has an exponential moment after raising it to the power $d/(d-1)$. Every larger power fails on the same example. For arbitrary mutually singular compact marginals we obtain a moment of order $1+1/\alpha$ by using signed changes of flow at a range of scales.

## 1. The length question

[Prouff, in Teplitskaya, Open problems from the Length Optimization event at MDS 2026](https://arxiv.org/abs/2611.03403v1), Section 2.1, pp. 2–3, revisits Problem 15.13 of Bernot, Caselles and Morel. Finiteness of average length is immediate from the energy. The question asks for essential boundedness, with higher moments or better tail estimates as intermediate goals. It specifically singles out the case of disjoint supports with a point source.

Let $\mu^-,\mu^+$ be mutually singular compactly supported probability measures in $\mathbb R^d$, with $D$ the diameter of their combined support. A traffic plan $P$ is a probability law on 1-Lipschitz curves from the first measure to the second. Write $\gamma$ also for the image of a curve, $L$ for its length and $ds$ for arclength. The multiplicity and energy are

$$
\theta(x)=P\{x\in\gamma\},\qquad
E(P)=\int X(\gamma)\,dP(\gamma),\qquad
X(\gamma)=\int_\gamma \theta^{\alpha-1}\,ds. \tag{1}
$$

Use $0<\alpha<1$ and $0^{\alpha-1}=+\infty$. The line integral counts repeated traversals. We use curves parametrized by arclength and then stopped. One can also start with curves on $[0,\infty)$ that converge to their endpoint only at infinite time. Finite energy implies finite length almost surely, so these too can be stopped after arclength reparametrization. Including each endpoint can change visitation probabilities only at atoms of the terminal distribution, a countable set of zero arclength. We call a plan optimal when it minimizes the energy among all plans with those marginals and has finite energy. The start and end distributions are specified separately. Reassignment of destinations is allowed.

**Theorem 1.** For any optimal plan of energy $E$,

$$
\mathbb E L^{1+1/\alpha}\ \le\ C_\alpha D E^{1/\alpha}. \tag{2}
$$

**Theorem 2.** Suppose $\mu^-$ is a point mass and $d\ge2$. Put $p_d=d/(d-1)$. For every optimal plan,

$$
P(L>t)\le C_{\alpha,d}\frac{E}{t}
\exp\big[-c_{\alpha,d}(t/D)^{p_d}\big]\qquad (t>0). \tag{3}
$$

In particular $\mathbb E\exp(c(L/D)^{p_d})<\infty$ for some $c>0$. Time reversal gives the same result with a point target. In one dimension optimal paths have length at most $D$.

**Theorem 3.** For every $d\ge2$ and $0<\alpha<1$ one can choose $\mu^-=\delta_{x_0}$ and an atomic probability $\mu^+$ of compact support separated from $x_0$, with finite optimal energy, such that for **all** optimal plans

$$
\mathbb E\exp(c L^p)=+\infty\qquad(c>0,\ p>p_d). \tag{4}
$$

Thus (3) has the largest possible power even if constants may depend on the individual plan. We do not determine the largest moment order for mixed sources. The example uses rapidly decreasing masses and imposes no regular lower density on the target. Such regularity can instead give bounds on the weighted length $X$ through landscape estimates. See [Pegon, Santambrogio and Xia](https://arxiv.org/abs/1709.01415), Section 3.

## 2. Energy and comparisons

We recall the standard facts used below. We may work in a closed ball containing the marginals. Projecting onto it cannot raise energy, since multiplicity at a projected point is at least that at the original point, and speed does not increase. On excursions outside the ball the speed bound even gains the factor radius divided by distance to the center, strictly less than one. Positive probability of such excursions would strictly reduce finite energy. Intersecting a countable collection of closed balls gives confinement to the convex hull. Indeed any point outside a compact convex set is strictly separated by a hyperplane and lies outside some ball containing the set, obtained by moving the center sufficiently far into the other half-space. The open complements admit a countable subcover.

We write $\lambda=\mathcal H^1$ for length measure. On the set $S=\{\theta>0\}$ this measure is sigma-finite. A finite-energy plan spends almost every bit of arclength there. For a simple plan, meaning almost every trajectory is injective before stopping, one has

$$
E(P)=\int_S \theta^\alpha\,d\lambda,\qquad
\mathbb E\int_\gamma b(x)\,ds=\int_S b(x)\theta(x)\,d\lambda \tag{5}
$$

for nonnegative Borel $b$. For a general finite-energy plan the right sides are lower bounds. Every optimum is simple. These are the rectifiability, area and simplicity results of [Pegon](https://arxiv.org/abs/1709.01414), Theorems 2.7–2.8 and Proposition 2.10. The second identity is the arclength area formula followed by Tonelli. The statements hold for the whole range $0<\alpha<1$. In particular simplicity proves the one-dimensional assertion.

We will use a comparison with flows. Integrating oriented unit tangents over trajectories gives a vector measure $T$ whose divergence is $\mu^--\mu^+$. It is a rectifiable flow with density of norm at most $\theta$ for a simple plan. For such a flow $V$ let $M_\alpha(V)$ be the length integral of its density norm to power $\alpha$.

If $V$ is a compactly supported rectifiable flow of finite mass with the same divergence, then the optimal energy is at most $M_\alpha(V)$. The external input is the decomposition theorem for one-dimensional flows, in the form of [Pegon, Theorem 4.3](https://arxiv.org/abs/1709.01414) or [Colombo, De Rosa, Marchese, Pegon and Prouff, Section 2.2](https://arxiv.org/abs/2003.11793v1). After removing cycles we can use a simple plan with arclength intensity bounded as a measure by $|V|$. In detail, the dominated-intensity conclusion alone of Theorem 4.3 suffices. On the rectifiable carrier the reduced intensity counting each visited point once is also dominated by $|V|$. A simple replacement by Pegon's Lemma 2.9 decreases that reduced intensity and (5) gives the comparison. This use of decomposition is independent of $\alpha$. It requires an actual finite-mass competitor, without assuming finite optimal costs for all pairs of measures.

For an optimum the comparison implies $M_\alpha(T)=E(P)$. Thus the density of $T$ has norm $\theta$ almost everywhere on $S$, and almost every trajectory follows its orientation almost everywhere. Indeed the average of unit tangent vectors at a point has full norm only on agreement, and (5) transfers this equality to paths. It follows that for almost every trajectory, simultaneously for all its subarcs $A$ from $y$ to $x$ and all $\delta>0$,

$$
\int_A \big(\theta^\alpha-|\theta-\delta|^\alpha\big)\,ds
\le \delta^\alpha |x-y|. \tag{6}
$$

Subtract flow $\delta$ along $A$ and add the same flow on the oriented chord from $y$ to $x$. The divergence is unchanged. The integral on the left is exactly the saving in the subtraction, and adding the chord costs at most the right side by subadditivity, including where the chord overlaps old transport. This is a flow comparison even when some pieces reverse direction.

## 3. A moment estimate without a common source

An elementary starting point is $\|L\|_{1/\alpha}\le E$. Apply the integral triangle inequality in $L^{1/\alpha}(P)$ to the indicators $1_{\{x\in\gamma\}}$ integrated in length measure. We obtain a higher order by controlling the possible cancellations in (6).

Set $s_*=(1-\alpha)/2$ and $f(u)=u^\alpha-|u-1|^\alpha$ for $u>0$. Then

$$
|f(u)|\le u^{\alpha-1},\qquad
\int_0^\infty u^{s_*-1}f(u)\,du=0. \tag{7}
$$

For $u\le1$ the absolute value is at most one. For $u>1$ use $(1-1/u)^\alpha\ge1-1/u$. These bounds imply absolute convergence, using the bound one at zero. For the identity, put $s=s_*$. The part below one is $1/(s+\alpha)-\mathrm B(s,1+\alpha)$, with $\mathrm B$ the beta integral. The part above one, by inversion followed by integration by parts, is

$$
\int_0^1 v^{-s-\alpha-1}(1-(1-v)^\alpha)\,dv
=-\frac1{s+\alpha}+\frac{\alpha}{s+\alpha}\mathrm B(1-s-\alpha,\alpha).
$$

Now $1-s-\alpha=s$, giving (7) by the beta recurrence. Since $f$ changes sign just once, from negative to positive at $1/2$, the cancellation implies

$$
K(v)=\int_v^\infty u^{s_*-1} f(u)\,du>0\qquad(v>0). \tag{8}
$$

In particular $K$ has a strictly positive minimum on $[1,2]$.

Use the entire trajectory in (6), divide by $\delta^\alpha$ and apply (7). For almost every trajectory,

$$
Y(\delta)=\int_\gamma f(\theta/\delta)\,ds
\le\min(D,\delta^{2s_*}X).
$$

For any $t>0$ integrate against $\delta^{-1-s_*}$ to obtain

$$
\begin{aligned}
\int_\gamma \theta^{-s_*} K(\theta/t)\,ds
&=\int_0^t \delta^{-1-s_*}Y(\delta)\,d\delta\\
&\le \int_0^\infty \delta^{-1-s_*}\min(D,\delta^{2s_*}X)\,d\delta
=\frac{2}{s_*}\sqrt{DX}.
\end{aligned} \tag{9}
$$

The first equality uses $u=\theta/\delta$. Interchange on $(0,t)$ is justified by $\int_\gamma |f(\theta/\delta)|\,ds\le\delta^{2s_*}X$ and finiteness of $X$. Positivity in (8) now lets us isolate a single multiplicity band $t\le\theta\le2t$. Its length is at most $C_\alpha t^{s_*}\sqrt{DX}$. Summing the geometric bounds on successively lower bands bounds the length below $t$ by the same expression up to a constant. The length with $\theta\ge t$ is at most $E/t^\alpha$ by simplicity and (5). Therefore

$$
L\le C_\alpha t^{s_*}\sqrt{DX}+E/t^\alpha.
$$

Taking $t^{s_*+\alpha}=E/\sqrt{DX}$ and raising to power $2(s_*+\alpha)/\alpha$ yields

$$
L^{1+1/\alpha}\le C_\alpha D E^{(1-\alpha)/\alpha}X.
$$

Zero lengths need no estimate. Averaging proves Theorem 1.

## 4. The point-source estimate

Assume all paths start at $o$. Multiplicity is nonincreasing along almost every trajectory in the arclength sense. This is the common prefix property used in [Pegon, Santambrogio and Xia](https://arxiv.org/abs/1709.01415), Section 1 on landscape functions. Here is the argument we need.

Fix a point $x$ of multiplicity $m>0$. Condition on hitting $x$. For a random initial portion $A$ from $o$ to $x$, put $b(y)=P(y\in A\mid x\in\gamma)$, using the conditional distribution of the initial portion. Replace the flow on all such initial portions by the mass $m$ on one sample $A$. This keeps divergence unchanged. For almost every choice its new density norm is at most

$$
\theta(y)-m b(y)+m1_{\{y\in A\}}
$$

almost everywhere. Indeed remove the old initial portions first and bound the remaining density by the remaining arclength intensity. A conditional sample has finite length and lies in $S$ up to length zero, so the comparison of Section 2 applies. The expected upper bound on the cost is at most $\int_S\theta^\alpha\,d\lambda=E$ by concavity. As every change has cost at least $E$, strict concavity requires $b(y)\in\{0,1\}$ almost everywhere. Two independent sampled initial arcs therefore have images agreeing up to length zero, hence identical by compactness and continuity. In particular, for almost every path through this $x$ its preceding arc has $\theta\ge m$ almost everywhere in arclength.

By Tonelli in $x$ on $S$ this conclusion holds on almost every path for almost every $x$ along it. The relations are measurable, for instance by using the first hitting time and integrating the indicator of a smaller multiplicity on the preceding interval. The paths are simple and parametrized by arclength, so a visit set of zero length on a path also has zero time before stopping. Thus up to null sets the successive bands

$$
2^{-k-1}<\theta\le2^{-k},\qquad k=0,1,\ldots
$$

occur in order.

Let $l_k$ be the length in band $k$. For each positive $l_k$ select an $x_k$ in that band after at least half its length has been traversed, with the preceding multiplicity property. We may take the points so that for each $j<k$ with $l_j>0$, the portion from $x_j$ to $x_k$ contains at least $l_k/2$ of band $k$. Indeed the order of pairs of band times holds almost everywhere by the preceding argument. Take each selected time in the full-measure set where that order holds against almost all other times. In (6) on this portion set $\delta=\theta(x_k)$. Since $\theta\ge\delta$ there, the integrand is at least $\alpha\delta\theta^{\alpha-1}$. On the portion in band $k$ this gives

$$
|x_k-x_j|\ge c_\alpha l_k,\qquad c_\alpha=\alpha 2^{\alpha-2}.
$$

The same bound applies from $o$. Consequently all selected points with $l_k\ge u$ are separated by $c_\alpha u$ in a region of diameter $D$. Comparing volumes of disjoint balls of radius $c_\alpha u/2$ bounds their number by $C_{\alpha,d}(D/u)^d$, using also $l_k\le D/c_\alpha$. In decreasing order the $j$th largest length is at most $C_{\alpha,d}D j^{-1/d}$. In particular, for $d\ge2$,

$$
\sum_{k<K} l_k\le C_{\alpha,d}D K^{1-1/d}.
$$

The remaining length has expectation at most $2^{-K(1-\alpha)}E$ by (1). Choose $K$ to be the integer part of $(t/(2C_{\alpha,d}D))^{p_d}$. Markov's inequality on that remaining length at $t/2$ proves (3), allowing $K=0$. Integrating the bound proves the exponential moment in Theorem 2.

## 5. A path through shrinking boxes

For Theorem 3 we begin a new construction. We need an infinite sequence $x_0,x_1,\ldots$ of points and scales $H_i>0$ for $i\ge1$. Put $h_i=|x_i-x_{i-1}|$, $u_i=(x_i-x_{i-1})/h_i$ and $S_n=\bigcup_{i=1}^n [x_{i-1},x_i]$. We will arrange

$$
\begin{aligned}
&H_i/2\le H_{i+1}\le H_i,\qquad H_i\longrightarrow0,\qquad
 H_i\le h_i\le\sqrt2 H_i,\\
&u_i\cdot u_{i+1}\ge 1/\sqrt 2,\\
&\operatorname{dist}(x_{n+1},S_{n-1})\ge h_{n+1}+H_{n+1}/4\qquad(n\ge2).
\end{aligned}\tag{10}
$$

The path will be simple in a compact set, and its closure an arc, meaning a homeomorphic image of $[0,1]$. Its unfolded length will be infinite. In particular the new tip is closest to the old tip on the preceding path with a quantitative gap away from the last edge.

### 5.1. Geometry

Work in dimension $d\ge2$. In box $k\ge1$ take a cube of side $2^{-k}$ subdivided with grid pitch $g_k=2^{-k-k^2}$ into $2^{k^2}$ intervals per axis. Visit all grid vertices once by unit grid steps, starting in the low corner and ending at the opposite corner with first and last directions $e_1$. In dimension one use the straight order. Recursively run the previous dimension's path through parallel layers in the last coordinate, alternating forward and backward, connecting consecutive layers at the common horizontal position. The number of layers is odd.

Start the first box at $x_0=0$. After each box add a straight connector in direction $e_1$, comprising consecutive segments of lengths $g_k,g_k/2,g_k/4,\ldots,g_{k+1}$. Start the next box at the endpoint. Call the original grid steps and connector segments the raw edges. Subdivide each raw edge into eight equal steps. At every right turn replace the last step before it and the first one after it by their diagonal. The turns occur within boxes, with equal incoming and outgoing pitches. Enumerate the new vertices as $x_i$. Use the subdivision size as $H_i$, also for a diagonal, which has length $\sqrt2 H_i$. This gives the scale and direction conditions of (10).

We detail the separation check. Consider an endpoint $x=x_{n+1}$ on a raw edge $e$ of length $8H$ where $H=H_{n+1}$. Take the edge just traversed at a straight joint, and the outgoing raw edge at the end of a diagonal. For an earlier point $y\in S_{n-1}$ we claim that either $|x-y|\ge 7H$ or the path from $y$ to $x$ lies on $e$ and its immediate predecessor with at most the diagonal between them.

* Within the box, nonincident grid edges are separated by at least the pitch, since they are unit edges of a rectangular lattice. Earlier diagonals around a vertex other than an endpoint of $e$ stay within one subdivision size of that vertex, itself at least one pitch from $e$. This leaves only the immediate predecessor and their connecting diagonal in the close case.
* Distinct boxes are separated in the first coordinate by at least the pitch of the later box. The previous connector enters the box in direction $e_1$. Any grid edge after the first is at least a pitch from the entry corner, hence at least as far from that incoming ray, since the whole box is ahead of the corner. For the first edge only the last connector segment can be close, as all connector pitches are at least $8H$.
* On a connector the earlier parts of the line beyond the preceding raw segment are separated by at least the length of that segment. For the first connector segment, only the last grid edge at the exit corner can be close. The other grid edges are at least $g_k$ from the exit and their diagonals at least $7g_k/8$. Moving out along $e_1$ cannot decrease those distances. Earlier boxes and connectors are farther back in the first coordinate.

In the close case all directions from $y$ to $x$ have pairwise nonnegative dot products. The displacement includes the last two full steps. Hence $|x-y|^2\ge h_{n+1}^2+h_n^2\ge h_{n+1}^2+H^2$. Since $\sqrt3-\sqrt2>1/4$ this proves (10).

The modifications near distinct corners are disjoint and introduce no intersections. The boxes and gaps have summable diameters, and the sequence tends to a single limit point strictly beyond each finite piece in the first coordinate. Parametrizing the steps on successive intervals of lengths $2^{-i}$ and adjoining that endpoint gives the asserted compact arc. All vertices except the source stay a positive distance from it, since the first box has just finitely many and all later points are separated in the first coordinate.

### 5.2. Length and count

Let $n_k$ index the exit from box $k$. There are $(2^{k^2}+1)^d-1$ grid steps in that box before subdivision, and at most $O(k+1)$ connector segments to the next. At least six subdivision steps survive on each grid edge. Consequently

$$
n_k\le C_d\,2^{dk^2},\qquad
\sum_{i=1}^{n_k} h_i\ge c_d\,2^{(d-1)k^2-k}. \tag{11}
$$

The upper estimate uses the geometric summability of previous grid counts relative to the last one. The lower gives infinite length in the compact arc.

## 6. Certifying the finite trees

Give $x_i$ mass $m_i=(1-r)r^{i-1}$ for $i\ge1$, where $0<r<1$ is small enough that

$$
r^\alpha\le 2^{-16},\qquad r^{1-\alpha}\le 2^{-16}. \tag{12}
$$

Define $M_i^{(n)}=\sum_{j=i}^n m_j$ and

$$
C_n=\sum_{i=1}^n (M_i^{(n)})^\alpha h_i,\qquad
C_\infty=\sum_{i\ge1}r^{\alpha(i-1)}h_i.
$$

Thus $C_n$ is the cost of running along the path to the first $n$ sinks with their actual masses, without renormalizing, and $C_n\uparrow C_\infty<\infty$. The infinite plan follows each prefix with the prescribed terminal mass and has energy $C_\infty$ by (5).

For later estimates concavity gives

$$
0\le C_{n+1}-C_n-m_{n+1}^\alpha h_{n+1}
\le \eta_r m_{n+1}^\alpha H_{n+1},\qquad
\eta_r=2\alpha\sum_{l\ge1}(2r^{1-\alpha})^l.
$$

Indeed, on edge $i\le n$ the extra coefficient is at most $\alpha m_i^{\alpha-1}m_{n+1}$ and $h_i\le2\cdot 2^{n+1-i} H_{n+1}$. Summing future increments and using monotone scales yields

$$
\begin{aligned}
C_\infty-C_n&\le\tau_r m_n^\alpha H_n,\qquad
\tau_r=\frac{(2+\eta_r)r^\alpha}{1-r^\alpha},\\
C_\infty-C_n&\le m_{n+1}^\alpha\big[h_{n+1}+(\eta_r+\tau_r)H_{n+1}\big].
\end{aligned} \tag{13}
$$

In particular $\eta_r+\tau_r<1/128$.

A finite tree has a stem from $x_0$, then binary splits and one leaf for each of $x_1,\ldots,x_n$. Its vertices may coincide, its edges may be rectifiable arcs, and its cost is the sum of edge lengths times the $\alpha$ power of the total descendant mass. Higher splits can be made binary by zero-length edges. A terminal on the way to others gets its own zero-length leaf edge. A split at the source uses a zero-length stem. Edges are counted separately in this abstract tree. The trees obtained from traffic plans in Section 7 will have disjoint edge interiors apart from zero-length additions.

Call a tree a comb if it successively splits off the single leaves $1,2,\ldots,n-1$ and continues to $n$. In a comb let $b_i$ be the vertex splitting off $i$, with $b_0=x_0,b_n=x_n$. The reference positions are $b_i=x_i$.

**Finite tree estimate.** Every comb costs at least

$$
C_n+\tfrac14\sum_{i<n} m_{i+1}^\alpha |b_i-x_i|
+\sum_e m(e)^\alpha \operatorname{exc}(e), \tag{14}
$$

where $m(e)$ is its load and $\operatorname{exc}(e)$ its length minus endpoint distance. Every noncomb costs at least

$$
C_\infty+\tfrac1{16}m_n^\alpha H_n. \tag{15}
$$

### 6.1. The comb bound

Subtract the excesses, and write $M_i=M_i^{(n)}$. Bound $|b_i-b_{i-1}|$ from below by the dot product with $u_i$. Combine the resulting linear terms at each split with the private leaf length. This gives coefficient at least

$$
m_i^\alpha-\big|M_i^\alpha u_i-M_{i+1}^\alpha u_{i+1}\big|
$$

on $|b_i-x_i|$, relative to $C_n$.

Put $z=M_{i+1}/m_i\le r/(1-r)\le2r$. By (10),

$$
\big|(1+z)^\alpha u_i-z^\alpha u_{i+1}\big|^2
\le 1+3z+z^{2\alpha}-\sqrt2 z^\alpha\le1-z^\alpha .
$$

The first inequality uses $(1+z)^{2\alpha}\le(1+z)^2$. The second follows from $3z^{1-\alpha}+z^\alpha<1/3$ by (12). Taking square roots even gives a coefficient at least $M_{i+1}^\alpha/2$. This proves (14).

### 6.2. A wrong split costs more than the remaining tail

Restrict a finite tree to fewer leaves by deleting the others and suppressing the resulting single-child splits, concatenating their two arcs. This cannot increase cost. For a noncomb take the first prefix of labels whose restricted topology is a noncomb, say $1,\ldots,j$ with $j\ge3$. Deleting just $j$ leaves a comb on $1,\ldots,j-1$. Reconstruct the restricted tree by inserting a split $q$ on one old arc and adding the new leaf there. Inserting it on the last arc to $x_{j-1}$ would give a comb. Therefore the **reference segment** of the chosen arc lies in $S_{j-2}$, including the case of a reference point for a private leaf.

Put $H=H_j$. The cost is at least that of the old comb on its actual arcs plus $m_j^\alpha |q-x_j|$, since old loads only increase. If $|q-x_j|\ge h_j+H/8$, (13) and (14) already give the claimed gap with $j$ in place of $n$. Otherwise $q$ is at distance at least $H/8$ from the reference segment by (10). If any old split is displaced at least $H/16$, (14) gives an excess above $C_{j-1}$ of at least $m_{j-1}^\alpha H/64$, greater than $3m_j^\alpha H$ by (12).

In the remaining case the straight segment joining the actual endpoints is within $H/16$ of the reference segment. The arc through $q$ deviates from its chord by at least $H/16$. Index the arc by $i$ if it ran to $b_i$ or was the private arc to $x_i$. Its load was at least $m_i$, and its chord length $l$ is at most $3H_i$.

An arc passing at distance at least $a$ from its chord segment has excess at least $2a^2/(l+2a)$. For a perpendicular foot within the segment the length is at least $\sqrt{l^2+4a^2}$ by the triangle inequality after reflection. For a foot outside, the excess is at least $a$ by splitting the path at the distant point. The same bound holds if the chord is a point. Taking $a=H/16$, the contribution to (14) is at least

$$
m_i^\alpha\,\frac{H^2}{512 H_i}
\ge \frac{m_j^\alpha H}{512(2r^\alpha)^{j-i}}
>3m_j^\alpha H. \tag{16}
$$

Thus in both displacement cases (13) gives the desired gap as well. Since the original tree costs at least as much as this restriction and $m_j^\alpha H_j\ge m_n^\alpha H_n$, we have proved (15).

## 7. Comparing with arbitrary traffic plans

Finite optimality alone need not describe **every** infinite minimizer. We give the comparison with enough accuracy to control their support.

Let $P$ now be any competitor of finite energy for our infinite distribution. By projection we may take it in a containing closed ball. Set $w=\theta^{\alpha-1}$ for its own multiplicity, with the convention in (1). Define $d_w(x)$ as the infimum of $\int w\,ds$ over rectifiable paths from the root to $x$. Each $d_w(x_i)$ is finite, since $P$ sends positive mass to that point. In particular,

$$
\sum_{i=1}^n m_i d_w(x_i)\le E(P). \tag{17}
$$

Fix $\varepsilon>0$. For each of the first $n$ points take a simple path within $\varepsilon$ of this infimum. Such a path can be obtained by taking a shortest ordinary length path in the compact image of an approximate weighted minimizer. Existence follows by compactness of bounded-length paths parametrized at constant speed on $[0,1]$ and lower semicontinuity of length. A length minimizer is simple up to pauses, and the image inclusion and arclength area formula ensure its weighted length does not increase. Every prefix of an $\varepsilon$-optimal path is itself within $\varepsilon$ of the weighted infimum to its endpoint, since it could otherwise be replaced.

Build a tree by successively adjoining each new path only **after its last meeting** with the tree so far, starting with the root. There is a last meeting by compactness. The new portion is disjoint from the tree except at the point of attachment. At step $j$ every root-to-point path in the tree has weighted cost at most $d_w(x)+j\varepsilon$ to its endpoint $x$. Indeed, replacing the discarded prefix by the existing tree route to the attachment increases the cost by at most $(j-1)\varepsilon$, while the new path's original prefixes had excess at most $\varepsilon$. This also covers a terminal already on the tree. Subdivide at the attachment points and add zero-length edges to obtain a finite tree of Section 6.

Let $s(x)$ denote its load on edge interiors, extended by zero outside, and let $B_n$ be its image. Every positive-load edge lies in $S$ up to length zero because its weighted length is finite. By (17),

$$
\int_S sw\,d\lambda\le E(P)+n\varepsilon .
$$

Use $s^\alpha\le\alpha s\theta^{\alpha-1}+(1-\alpha)\theta^\alpha$ on $S$, integrating only on $B_n$. The tree's cost $A_n$ then satisfies

$$
C_n\le A_n=\int_S s^\alpha\,d\lambda
\le E(P)+\alpha n\varepsilon
 -(1-\alpha)\int_{S\setminus B_n}\theta^\alpha\,d\lambda . \tag{18}
$$

Here the first inequality follows from (14)–(15) and the last uses $\int_S\theta^\alpha\,d\lambda\le E(P)$. Taking $\varepsilon$ to zero and $n$ to infinity proves that the plan along our arc is optimal.

Suppose $P$ is any optimum. Choose $\varepsilon=\varepsilon_n$ with $n\varepsilon_n=o(m_n^\alpha H_n)$. By (15) and (18) the resulting trees are combs for all large $n$. By (13) their cost is at most $C_n+O(m_n^\alpha H_n)$. Every split is therefore within $O(H_n)$ of its reference point and each arc has excess $O(H_n)$ by (14), because all relevant masses are at least $m_n$.

The chord lengths stay bounded, so the deviation inequality used for (16) shows that the maximum distance of a tree point to its corresponding chord tends to zero. Those chords are uniformly close to the reference segments. Consequently $B_n$ is contained in a neighborhood of the compact arc whose radius tends to zero. But (18) also gives

$$
\int_{S\setminus B_n}\theta^\alpha\,d\lambda\longrightarrow0.
$$

Apply this to the region at distance at least any fixed positive number from the arc, then take a countable union. The optimum has zero energy away from the arc. By (5), almost every trajectory spends zero length outside it. Continuity and the closedness of the arc therefore confine the trajectories themselves to the arc.

A simple path inside an arc from one endpoint $x_0$ to $x_i$ is exactly the intervening subarc. Hence **all** optima have the same length law. In particular with probability at least $m_{n_k}$ the length is at least $\sum_{i\le n_k} h_i$. For $p>d/(d-1)$, (11) implies

$$
\frac{(\sum_{i\le n_k} h_i)^p}{n_k}
\ge c\,2^{((d-1)p-d)k^2-pk}\longrightarrow\infty .
$$

Since $-\log m_{n_k}=O(n_k)$ this proves (4). Every length drawn from the constructed plan is finite, and the unboundedness concerns positive masses, however small.

## 8. Finite checks

Run `python3 check.py` with the standard library. In the planar construction, the first two boxes and their connector have 2,372 steps. Their total length is $(3384+96\sqrt2)/512$, about $6.875$, while the endpoint displacement is about $1.444$. The script checks (10) by exact point-to-segment comparisons for this prefix and for one box in each of dimensions three and four. Together these require 2,999,771 comparisons against older segments.

In a separate test, place seven sinks at successive stops on a walk from the origin with steps
$$
 (5,0),(4,3),(3,4),(0,5),(-3,4),(-4,3),(-5,0).
$$ Use $\alpha=1/2$ and unnormalized tail masses $16^{2(7-i)}$ at indices $i=1,\ldots,7$. Restrict split points to the integer grid in the bounding rectangle. A dynamic program minimizes over all binary topologies and split positions, rounding each edge cost **down** to a multiple of $10^{-5}$. A state specifies a subset of sinks and an incoming location. For each possible first split location, it adds the incoming edge cost and minimizes the sum of two nonempty complementary subtree costs. Tracking the first wrong split separately certifies a lower bound of $89{,}478{,}489.33042$ for noncombs. The unrestricted grid minimum is the exact comb cost $89{,}478{,}485$. The script also tests 1,568 signed shortcuts on this chain, including 427 reversing only part of the selected flow. This finite instance uses a less extreme mass ratio than (12). Its calculation is separate from the continuum proof.

A second check removes the grid restriction in this example. Run `python3 challenge.py`. Assign a vector $f_i$ to each sink. If every descendant set $A$ of an edge satisfies
$$
 \left|\sum_{i\in A} f_i\right|^2\le\sum_{i\in A}m_i ,
$$
then $\sum_i f_i\cdot x_i$ is a lower bound for that topology with arbitrary split positions. Indeed expand $x_i$ as a sum of edge displacements from the origin, interchange sums and apply Cauchy–Schwarz on each edge. The script uses integer numerators over a common denominator. One vector list gives equality for the comb, taking differences of the tail square roots times the successive directions. Fifteen alternatives suffice to cover every other topology. They divert a small vector from an earlier terminal to a later one. The script checks the norm constraints and the objective directly for every applicable tree. Among all 10,394 noncombs this gives a lower bound of $89{,}478{,}489.1375$. Enumeration starts with the stem and recursively splits each nontrivial label set into two nonempty parts, putting the smallest label on the left to avoid double counting. Coincident branch points are allowed.

`formal/Irrigation.lean` checks eight statements in the standard library of Lean. With integer data in common units it verifies the detour and scale estimates in (16) and the cost comparison at a wrong split after clearing denominators. It assumes the geometric or cost inequalities input to those steps. The full geometry, the general real-exponent estimates and the transport arguments are proved on paper.
