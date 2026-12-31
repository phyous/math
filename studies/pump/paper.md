## Abstract

A periodically driven Markov chain can sustain circulating probability currents even when each part of the drive satisfies detailed balance. How many distinct, preprogrammed barrier settings suffice to control every allowed current direction by changing only the site energies? The span is due to Goel and the unrestricted dimension to Chernyak and Sinitsyn. When all barriers can move, Whiteley’s general frame theorem gives the minimum as the graph's arboricity, the number of forests needed to cover its edges. With frozen barriers we give a sharp rank formula at every budget. A single on/off change per selected edge attains the bound. We also characterize the finite current region with unrestricted well energies and give the optimal number of settings to withstand known stage losses. The construction differs from choosing new barrier values separately for each target current.

## Physical setting

Take a finite connected simple graph with $N\ge2$ states and oriented edge set $E$. Let $B$ be its incidence matrix with $+1$ at a tail and $-1$ at a head. At any instant both directions of an edge have rates

$$
k_{i\to j}=g_{\{i,j\}}v_i,\qquad k_{j\to i}=g_{\{i,j\}}v_j,
$$

where all factors are positive. In Arrhenius notation, $g$ contains the barrier dependence and $v_i=\exp(E_i)$ for well energies in thermal units. With $G=\mathrm{diag}(g)$ and $V=\mathrm{diag}(v)$,

$$
j=G B^\mathsf{T} V p,\qquad \dot p=-B j.
$$

Every fixed setting satisfies detailed balance with equilibrium proportional to $1/v_i$. A cycle of driving has $m$ stages of prescribed strictly positive durations. Matrices $G_1,\ldots,G_m$ are programmed before choosing a target and are constant within each stage. A subset $F\subset E$ has the same conductance in all stages. Write $A=E\setminus F$ for the edges allowed to change. The site factors $V_\ell$ can be chosen separately for each target. It suffices to hold these fixed within each stage.

The observable $J$ is the vector of net expected edge traversals integrated over one period of the periodic state. Thus $BJ=0$. A strictly positive transition kernel over each stage on a connected graph gives a unique positive periodic state. We call a direction controllable when all sufficiently small multiples of it can be produced. The distinction between a fixed set of barriers and a set designed after seeing the current is essential.

## The exact current region for a fixed program

Write $L_\ell=B G_\ell B^\mathsf{T}$ and $D_\ell=G_\ell B^\mathsf{T}L_\ell^\dagger$, using the inverse on zero-sum vectors and zero on constants. Let $\Delta^\circ$ be the open probability simplex. For arbitrary positive, finite site multipliers with no prescribed upper bound, the attainable current region is

$$
\mathcal C=
\left\{\sum_{\ell=1}^{m} D_\ell(p_{\ell-1}-p_\ell)
\ \middle|\ p_\ell\in\Delta^\circ,\ p_m=p_0\right\}.
$$

It is a relatively open convex region. Its closure is the linear image of the product of closed simplices. For example, with $D_{m+1}=D_1$, its support in direction $u$ is

$$\sup_{J\in\mathcal C} u^\mathsf{T}J
=\sum_{\ell=1}^m \max_i\big((D_{\ell+1}-D_\ell)^\mathsf{T}u\big)_i.$$

**Proof.** During stage $\ell$ the integrated current lies in $G_\ell\operatorname{im}B^\mathsf{T}$. Its divergence is the prescribed probability drop $p_{\ell-1}-p_\ell$. This determines it uniquely since the only vector $G_\ell B^\mathsf{T}a$ with zero divergence has $a^\mathsf{T}L_\ell a=0$. Thus the displayed formula is necessary even with time-dependent site energies.

For sufficiency, fix one stage of length $\tau$, input distribution $p$, and desired positive endpoint $q$. Vary $\pi$ over a small closed ball about $q$ inside the simplex. For $V=K\,\mathrm{diag}(1/\pi_i)$ the endpoint map is

$$
f_K(\pi)=\pi+\exp\!\left[-K\tau L\mathrm{diag}(1/\pi_i)\right](p-\pi).
$$

The correction tends uniformly to zero on the ball. Indeed with $P=\mathrm{diag}(1/\pi_i)$, $LP$ is similar to the positive semidefinite $P^{1/2}LP^{1/2}$. The similarity and its inverse are bounded there, its nonzero spectrum has a uniform positive lower bound, and the zero mode is absent on the zero-sum subspace. For large finite $K$, $\pi\mapsto\pi+q-f_K(\pi)$ maps the ball into itself. Brouwer's theorem gives a fixed point, hence an exact endpoint. Apply this separately in each stage to realize the cycle. The support formula follows by collecting the coefficient of each $p_\ell$.

**Bounded perturbations suffice for local control.** About the common equilibrium $p_*=\mathbf1/N$ take $V=I$ and vary the logarithms of the site multipliers by a zero-sum vector $h$. The endpoint derivative at input $p_*$ is

$$
-\frac1N\int_0^\tau e^{-sL}L h\,ds
=-\frac1N(I-e^{-\tau L})h.
$$

This is invertible on zero-sum vectors. By the implicit function theorem any two sufficiently nearby distributions can be connected in that stage with site factors arbitrarily close to one, as long as the endpoints are chosen close enough to $p_*$. This establishes the same local dimension with any open control range around the base values. The full current region above uses unrestricted rates.

## Counting independent directions

Form the vertical stack

$$
\mathcal B=\begin{pmatrix}B G_1\\ \vdots\\B G_m\end{pmatrix}.
$$

The span in [Goel, Theorem 2.2, Eq. (2.4)](https://doi.org/10.5281/zenodo.25169472) yields the following dimension count for the selected settings. We require each setting to be held once for its prescribed duration. The endpoint argument above supplies attainment under this timing constraint. The dimension is

$$\dim\mathcal C=\mathrm{rank}(\mathcal B)-(N-1).$$

Indeed the row space is $S=\sum_\ell G_\ell\operatorname{im} B^\mathsf{T}$, and $B$ maps $S$ onto the full zero-sum space. Each attainable current lies in $S\cap\ker B$. Conversely decompose any member into one such weighted gradient per stage. The divergences sum to zero. Subtracting their scaled partial sums from $p_*$ constructs positive intermediate distributions for sufficiently small common scaling, and the endpoint argument realizes exactly those currents. This also allows a prescribed starting distribution $p_*$ for the local claim.

For $Y\subseteq E$ let $r(Y)$ be the forest rank, $N$ minus the number of connected components of $(V_{\rm graph},Y)$ including isolated vertices. It is the incidence rank by the usual leaf elimination on a spanning forest.

**Theorem.** Among all choices of $m$ barrier settings the maximum dimension is

$$
d_m=\min_{X\subseteq A}
\Big\{|A\setminus X|+r(F\cup X)+(m-1)r(X)\Big\}-(N-1).
$$

The upper envelope as $m$ increases is $d_\infty=|A|+r(F)-(N-1)$. The minimum stage count attaining it is

$$
m_*=1+\max_{\varnothing\ne X\subseteq A}
\left\lceil \frac{|X|+r(F)-r(F\cup X)}{r(X)}\right\rceil,
$$

with empty maximum zero. Every allowed edge can stay at a positive baseline or be multiplied by a single common factor $1+\delta$ in just one stage, for any fixed $\delta>0$.

In particular frozen cycles permanently exclude some circulations. If $F$ is a forest, $d_\infty$ equals the full cycle-space dimension. If $F$ is empty, $m_*=\max_{X\ne\varnothing}\lceil |X|/r(X)\rceil$, the usual arboricity.

**Upper bound.** Subtract the first block of $\mathcal B$ from each other block. The latter blocks vanish on $F$. On columns $F\cup X$, the first has rank at most $r(F\cup X)$ and each difference block has rank at most $r(X)$. The remaining columns add at most $|A\setminus X|$. This proves the claimed bound even for arbitrary real adjustments of the allowed barriers.

**Attainment.** Consider edge-disjoint forests $T_1,\dots,T_m$ with $T_1\subseteq E$ and $T_\ell\subseteq A$ for $\ell>1$. The maximum total number of their edges is

$$
\min_{Y\subseteq E}\big\{|E\setminus Y|+r(Y)+(m-1)r(Y\cap A)\big\}.
$$

This is the graphic matroid union identity. We give the exchange argument below. Adding missing frozen edges to $Y$ cannot increase this expression, so it reduces to the theorem's minimum before subtracting $N-1$.

Take any common positive baseline on the edges. In stage $\ell>1$ boost just $T_\ell$ by $1+\delta$ and use the baseline elsewhere. Every difference block after the row subtraction has precisely its forest as support, with independent columns there. A dependence among the selected columns must therefore vanish on each $T_\ell$ for $\ell>1$, and then on $T_1$ by the first block. This attains the bound. The two remaining formulas follow by comparing every term with the one for $X=\varnothing$.

### Exchange argument

Write $E_1=E$, $E_i=A$ otherwise. The upper bound for the total size is immediate by counting inside and outside $Y$. For equality take a family of maximum total size and start a directed search at all unused edges. For $x\in E_i\setminus T_i$, call $x$ terminal if it can be added to $T_i$ independently. Otherwise draw arcs from $x$ to each edge $y$ on its unique path in $T_i$. These are precisely the nonzero coordinates when the incidence column of $x$ is expressed in the forest basis.

No terminal is reachable. Otherwise choose a shortest path $x_0,\ldots,x_k$ to one. In each affected forest replace the outgoing edge $x_{j+1}$ by $x_j$ for arcs using that forest. In the submatrix with exchanged columns and departing coordinates, each diagonal coefficient is nonzero, and a coordinate belonging to a later departing edge must vanish or it would give a shorter path. The submatrix is triangular, so the replacements preserve independence and the span of that forest. Finally insert $x_k$ into its terminal forest, increasing total size. The path has no repeated vertices and the resulting sets are disjoint, a contradiction.

Let $Y$ be the reachable set. All unused edges lie there, so all outside are covered. In each forest every eligible reachable edge lies in the span of $Y\cap T_i$, by the arc rule. Thus $|Y\cap T_i|=r(Y\cap E_i)$, proving equality.

## How many backup settings?

Suppose any $f$ stages can be unavailable, with the losses known before programming the site energies for the surviving stages. Assume at least one stage must remain. With continuously selectable conductances, $m_*+f$ stages are necessary and sufficient to retain dimension $d_\infty$. Necessity follows by counting survivors. For sufficiency choose the optimal forests above for $m_*$. Instead of the on/off design, assign each of the $m_*+f$ stages a distinct $t\in(0,1)$. Multiply the baseline conductance on an edge of $T_i$, $i\ge2$, by $1+\delta t^{i-1}$. Leave other edges at baseline.

The rows are vector-valued polynomials of degree at most $m_*-1$. Any $m_*$ evaluations recover all coefficient rows by interpolation. These consist of the baseline and the same forest blocks as before. The small-current theorem applies to the survivors in any order with positive durations. This is an exact rank result. Nearly equal settings can make the control problem poorly conditioned.

## Examples and independent checks

For a triangle oriented $0\to1\to2\to0$, start with unit conductances and then double just $01$. Put $d=p_0-p_1$ for the probability drop in the first stage, with components $d_i$. The first stage currents $a,b,c$ sum to zero and $a=(d_0-d_1)/3$. The second stage has currents $J-a,J-b,J-c$ for a common integrated loop current $J$. Weighted voltage drops around the triangle sum to zero, giving $(J-a)+2(J-b)+2(J-c)=0$. Thus

$$
J=(d_1-d_0)/15,\qquad |J|<2/15 .
$$

The interval is exact for a free periodic starting distribution by the endpoint result. It is bounded despite unlimited rates. In particular, spanning a direction says nothing about arbitrarily large current in a single cycle.

For four mutually connected states, all three independent loop currents can be programmed with two settings if all barriers can move. If the three links from one hub are frozen the other three form a triangle, so two settings give at most two independent currents. Three suffice. Boost two links of that triangle together and its last link separately. With six polynomially spaced settings any three can disappear if the surviving program is known in advance.

The replay exhaustively checks the dimension formula by integer row elimination on 65,712 binary designs across 2,584 connected graph, frozen-set and stage-count combinations through four vertices. It also checks all twenty three-setting subsets of the six-stage backup example. A separate forward simulation evolves both the Markov probabilities and integrated currents by uniformization with fixed site factors. It reproduces the triangle expression, including a loop current of about $-0.13042$, and detects two versus three independent currents on the four-state designs. Lean checks the triangle bound's underlying equality, the full-rank four-state certificate and three-point interpolation after clearing denominators. The general reachability and rank arguments are written proofs.

## Prior work

- [Goel, Theorem 2.2](https://doi.org/10.5281/zenodo.25169472) gives the current span for unrestricted schedules on the given settings.
- W. Whiteley, [The Union of Matroids and the Rigidity of Frameworks](https://doi.org/10.1137/0401025) (1988). His general frame criterion identifies the independent columns, when all edges are available, with unions of forests. The column blocks above are incidence columns scaled by the coordinates of the edge vector. Requiring positive scales preserves the generic maximum because a nonzero minor polynomial cannot vanish on the whole positive orthant. The proof here also handles coordinates fixed across settings on the frozen subset.

- V. Y. Chernyak and N. A. Sinitsyn, [Pumping-Restriction Theorem for Stochastic Networks](https://arxiv.org/abs/0808.0205), equations (6)–(9). Their dimension bound with unrestricted time variation is $d_\infty$ here, and the weighted-gradient decomposition is already in that work.
- O. Raz, Y. Subaşı and C. Jarzynski, [Mimicking Nonequilibrium Steady States with Stochastic Pumps](https://arxiv.org/abs/1509.06323), §5, particularly §5.4. Their two halves use barrier matrices adjusted to the desired currents and entropy production. Here the barrier settings are fixed before the target is known, and we ask about currents alone.
- J. Blikstad et al., [Fast Algorithms via Dynamic-Oracle Matroids](https://arxiv.org/abs/2302.09796), discussion of graphic matroids and matroid union. K. Quanrud, [Faster exact and approximation algorithms for packing and covering matroids via push-relabel](https://arxiv.org/abs/2303.01478), §7.4. We use the classical forest-packing machinery. The proposed contribution is the fixed-barrier control problem, its exact current region and the optimal finite setting counts.
