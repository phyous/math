## Abstract

Take at least six Newtonian bodies with positive masses, in the plane or in space. Read one word before the launch and one after it by the magnitude bands of OpenAI's Newtonian Paper IV. What happens when both centered energy and angular momentum are fixed, or the energy is fixed at zero? These levels were excluded from its two-sided universal law. Subject to the encounter and measure results specified below, **each row and each column** of the two-sided probability table is exactly a universal prefix-free output law, with the cost of the prescribed opposite word included. It follows that every nonempty enumerable relation on the words, including agreement and disagreement, has Martin-Löf random raw probability. Our separate characterization requires no mechanics. A computable rule on the two words is forced to have a universal output law by the row and column property alone exactly when some finite union of rows and columns meets the preimage of every output.

On each fixed output pair, either end can carry arbitrarily large readings while the other stays in a fixed bounded window. Both orientations have the same order of probability as unrestricted extremes, even with arbitrarily fast computable increases in the high threshold and normal scattering in both directions. Conditioning on extremes in the past and in the future therefore gives separated laws of the launch. We do not resolve universality of the whole pair on a fixed joint, or of the word returned on agreement.

## 1. The observation and what was missing

We use the following December 31 release. The links pin the edition.

* [Paper I, Sharp phase-volume thresholds for Newtonian explosion and superhyperbolic escape](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/paper.pdf), especially §13.
* [Paper III, Tidal observation and steering in the Newtonian N-body problem](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Tidal-observation-and-steering-in-the-Newtonian-N-body-problem-December-29-2026/paper.pdf), Theorem 3.2, through Paper I.
* [Paper IV, Universal computation and algorithmic randomness in Newtonian gravity](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Universal-computation-and-algorithmic-randomness-in-Newtonian-gravity-December-29-2026/paper.pdf), §§2–8.
* [Paper V, Newtonian explosions and superlinear escape in the semiclassical limit](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf), §12.

The physical conclusions are **conditional** on the cited results, including the programmable scattering construction of Paper I, its dependence on [Paper II](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Symplectic-approximation-and-scattering-in-the-Newtonian-three-body-problem-December-29-2026/paper.pdf) and Paper III, and the finite tests in Paper IV. We have not verified the installation or the computer-assisted estimates behind it. Our argument modifies an acceptance integral and the observation step in IV §6, without changing the mechanical transfer. The table theorem in §5 is independent of the mechanics.

Work in the center of mass frame. Total mass and the gravitational constant are one. Stop the ordinary solution at the first singularity on each side. Write
$$
 H=\tfrac12\sum_i m_i |v_i|^2-\sum_{i<j}\frac{m_i m_j}{|q_i-q_j|},
 \qquad J=\sum_i m_i q_i\wedge v_i .
$$
We use regular coarea volume on a prescribed energy shell or on a regular joint level of $(H,J)$, as in I §1.1. Use oracle $B$ consisting of the binary mass data on a shell, and additionally $Z=H|J|^2$ on a joint, in the conventions of IV §§2 and 5. Computability, enumerability, universal machines and randomness below are relative to $B$. A computable probability assigns uniformly lower semicomputable mass to effectively open sets. We assume a computable launch probability with strictly positive continuous density relative to level volume. The density itself need not be computable.

Choose nonempty finite lists of readings, one at strictly negative and one at strictly positive times. Each is an individual position or velocity projected onto a nonzero vector. Require survival through a closed slab $[-h_-,h_+]$ enclosing all times and zero. Use computable horizons, times and directions unless otherwise specified. Number binary words in length and then lexicographic order starting at zero. Decode an absolute reading below four as the empty word, otherwise use word number $\nu_2(j)$ for the band
$$
 [2^{2^j},2^{2^{j+1}}),\qquad j\ge1,
$$
where $\nu_2$ is the exponent of two. Within each list demand agreement. Let $P(x,y)$ be the probability of past word $x$ and future word $y$ with both lists successful and the survival requirement met. Missing mass is failure.

An exact universal law has weights $\sum_{u:U(u)=y}2^{-|u|}$ for a prefix-free machine $U$ admitting a fixed simulation prefix for each other such machine. Failure on inputs with no halting prefix is included in the comparison. In particular the weights are **raw**. Dividing by their sum would already change the question.

Paper IV, Theorem 6.1 handles one sign of reading time, even with two-sided survival required. Its Theorem 8.1 already gives the universal **pair** law, the universal common word and randomness of agreement on laboratory joints, including simultaneous prescriptions of laboratory energy and angular momentum. It treats both lists using an interval in the conserved scalar $Z$. It does not cover a fixed centered joint or the centered zero-energy shell, where that scalar is constant. Paper V states the same gap after Corollary 12.1.

**Theorem 1.** Assume the physical inputs above and $N\ge6$. On each of the stated levels the following hold.

1. For every fixed $x$, the sequence $(P(x,y))_y$ is an exact universal law. The analogous statement holds for every fixed $y$.
2. For every nonempty enumerable relation $D$, the probability $\sum_{(x,y)\in D} P(x,y)$ is left-c.e. and Martin-Löf random. This includes single pairs, equality, inequality and agreement on a prescribed number of initial digits when the words have enough digits.
3. If we keep the future word only on an enumerable relation $D$ and some finite list of past words meets every fiber $D_y$, the resulting raw output law is universal. More generally the rule in Theorem 3 below applies.

The universal machine in part 1 may depend on the fixed word. As usual, randomness here means avoiding every uniformly effectively open sequence of tests of respective measures at most $2^{-n}$ in the sense of avoiding their intersection. In the proof we obtain all future outputs with the past readings inside **one particular band** for the chosen word. A different past word can require a much larger scale and a smaller volume constant.

## 2. A signal with a bounded opposite end

Here is the physical input we need to extract from the construction. A normal end refers to the scattering class in Paper I. In particular the finitely many sites have limiting velocities, counting a surviving bound binary by its center. Identify words with their numbers.

**Lemma 2.** Fix a past word $x$ and any prefix-free machine in $B$. Enumerate its halting inputs once, in finite stages $s\ge1$, recording the output $y$. The enumeration itself must be effective in $B$. There are a compact set of regular launches, $c>0$, a finite bound $K$ and disjoint Borel sets in the compact set, one for each halting input $u$, with the following properties.

* Each has level volume at least $c2^{-|u|}$.
* Both ends are normal. All specified past readings are in one common band for $x$, the same band for every $u$. On the entire past observation window the full positions and velocities are bounded by $K$. Here the window is any fixed compact interval of strictly negative times containing the past observations.
* The future readings all have magnitudes above $2^s$ and lie strictly inside one common band for $y$. Extra forward readings can be included.
* The time lists and directions in this volume statement may be arbitrary fixed real data. No uniformity over the prescribed word is claimed.

### Why the two time scales matter

Paper IV uses a high-frequency outgoing binary and averages its velocity over shifts of the launch of length $2^{-10n^2}$ at launch index $n$. This resolves the outgoing phase because the authorized stopping indices are huge. The past binary instead moves at the original scale. The same tiny shifts can stay in a cancellation interval for the entire shift. We add an initial-state test so we can shift through a fixed positive fraction of the original encounter time. We must guarantee this for *all trajectories counted by the acceptance integral*, including trajectories outside the constructed encounter tubes.

### Normalization and finite tests

Use the normalized coordinates of IV Lemma 5.1. A nonzero angular momentum on a joint has unit length and a fixed direction after the normalization, and the energy is $Z$. On the other levels the energy can be reduced to its sign. The fixed rotations and similarities change times and magnitudes by fixed factors. They multiply volume by a fixed positive constant. In normalized coordinates let all the absolute observation times and the reflected past window lie in $[a,A]\subset(0,\infty)$. Fix a positive rational $q<a/3$. All readings will be restored to their original units at the end.

Use the periodic construction of I Theorem 13.3 with
$$
 p=23/8,\qquad V_i=g^i,\qquad g^p=2^b,\qquad L_i=V_i^p ,
$$
where $b$ is the fixed large integer of IV §6.2. The stop rule acts only from index $n$ forward. The launch at $n$ already includes a miss on its past side. On a history stopping at $k$ the two scattering speeds have scales $V_n$ and $V_k$. By I Theorem 13.3(iv) both middles of the missed flights have occurred, in the respective time directions, within $O(V_n^{-1/8})$ of the launch, uniformly in $k$.

Take the launch weight $w_n$ of IV §6.1 with $d_n=2^{-n^2}$. It has compact support on the regular level by cutoffs in data norm, separation and the determinant of the Gram matrix of the constraint gradients. Multiply it by continuous piecewise linear cutoffs requiring, for positive weight,
$$
 \max_i |v_i|<C V_n,\qquad
 \min_{i\ne j}|q_i-q_j|>(C V_n^2)^{-1}.
 \tag{1}
$$
Here $q_i$ denotes position. As in IV, use weight one when the upper bound is halved and the lower bound doubled, with a linear transition in the tested quantity. Denote the product by $\widetilde w_n$.

At times $-q,q$ use the two scattering tests in IV §6.1, **requiring site projections on both sides**. We only need the following part. Choose the second and third bodies in nondecreasing mass order as the binary, fixing ties once. Use its center as one site and all other bodies as separate sites. For the negative side reverse velocities. Write $X_i,V b_i$ for the site positions and velocities, $(y,v')$ for binary relative position and velocity multiplied respectively by $V^2,V^{-1}$, and $\mu_b$ for its mass. The positive-weight conditions for $W_V^\pm$ are
$$
\begin{aligned}
 |b_i|&<C,\quad |b_i-b_l|>1/C\quad(i\ne l),&
 |X_i/(qV)-b_i|&<1/(100C),\\
 1/C&<|y|<C,\quad |v'|<C,& |y\wedge v'|&>1/C,\\
 1/C&<\mu_b/|y|-|v'|^2/2<C,& |e\cdot b_i|&>1/C .
\end{aligned}
\tag{2}
$$
Use a finite list of unit directions $e$ obtained by normalizing nonzero rational vectors. Include the coordinate axes. Apply the same cutoff convention. These functions are continuous after extension by zero at infinity, since they have bounded support in position and velocity for fixed $V$. Denominators can be kept away from zero where the weights already vanish. We do not require the discriminant test of IV. We need only a square-root bound for a finite list.

The hypotheses (i) and (ii) of IV Lemma 6.3, proved there to suffice for normality, are precisely the unprojected requirements of (2). For large $V$ the sites separate and their scaled velocities vary by $O_{q,C}(V^{-3})$. The binary stays in a fixed compact nondegenerate elliptic range in encounter units. Hence on $[2q,A+1]$ in the respective time direction the absolute site velocity and individual position projections for each tested direction are between $c_2 V$ and $C_2 V$. The upper bounds also hold for full positions and velocities. This persists for actual unit directions within $1/(4C^2)$ of the tested ones by (2).

For either binary member and such a direction write its scaled velocity projection as $f=e\cdot(B+\lambda v')$ with scaled center velocity $B$, and a fixed nonzero signed mass fraction $\lambda$. In encounter time the equation gives
$$
 f'=-\lambda\mu_b\,e\cdot y/|y|^3+o(1).
$$
If $|f|$ and $|f'|$ are small, $|e\cdot v'|$ is bounded below and $|e\cdot y|$ is small. Differentiation then bounds $|f''|$ below. The errors and the derivatives of the external force used here tend uniformly to zero. Indeed in encounter units other sites are at distance at least $c q V^3$, with bounded speeds and accelerations. The first three derivatives of $f$ are bounded. On any interval of length at least a fixed $\ell>0$ in encounter time, the fraction where $|f|<\eta$ is therefore at most $C_\ell\sqrt\eta$. Partition into intervals of lengths between $d$ and $2d$ for sufficiently small fixed $d<\ell/2$. On each meeting the sublevel set either $|f'|$ or $|f''|$ is bounded below throughout. In the latter case discard the $O(\sqrt\eta)$ interval where $|f'|\le\sqrt\eta$, then use monotonicity on either side. This also explains the interval estimate in I Corollary 13.5. The argument here applies to every positive test, without needing a retained history.

### Selecting the constants without assuming that a trial succeeds

Keep the enumeration by $\nu_2(n)$ of pairs consisting of $C$ and a rational direction list in IV §6.2. The installed procedure uses the modified tests for the trial volumes below. Its finite replay remains bounded even if the allocation of trials stalls. No direction approximation or normalization map that is noncomputable has to be supplied to the procedure.

After installation, restrict rotations on the seed section to a small closed ball of positive Haar measure with smooth boundary, avoiding perpendicularity to all actual directions and coordinate axes. Use the open patch of I Corollary 13.5, including the backward projections. The argument there shows that site velocities approach the common axis up to sign in their corresponding units. The scaled projection margins thus hold for nearby directions too. On this ball, all retained launch arcs stopping at $k$ satisfy (1)–(2) with weight one for $V_n$ in the past and $V_k$ in the future, for all sufficiently large $n$, after the following choices.

1. Take $C$ sufficiently large. For (1) use the uniform separation and speed bounds on the short launch arcs in I §13.3, p. 94. For (2) use I Theorem 13.3(iv), Lemma 13.1 and (13.6). The alignment errors at $q$ tend to zero uniformly, by the time-to-miss bound, the initial site displacements $O(V^{-2} L)$ and the subsequent scaled velocity variation $O(L^{-3/5})$ on each scattering end. The initial cutoff $w_n$ is one by I Theorem 13.3(iii), since every fixed power of $L_n$ is eventually smaller than $2^{n^2}$.
2. Approximate directions closely enough both for these weight-one bounds and for application of the preceding positive-test argument. On a shell use one fixed compact angular momentum box of positive measure, with the same choices throughout. The energy-gradient cutoff then follows from the joint rank estimate.
3. Restrict $n$ to the subsequence giving exactly these choices. For a fixed integer $d$ with $\nu_2(n)=d$, successive permitted $n$ differ by $2^{d+1}$. Thus we can require in addition
$$
  \tfrac54\,2^{j_0}<bn/p<\tfrac74\,2^{j_0},
  \qquad \nu_2(j_0)=x .
  \tag{3}
$$
Indeed there are arbitrarily large such $j_0$ and the open intervals of allowed $n$ have unbounded length. Any fixed factors $0<c_3<C_3$ are swallowed by the growing logarithmic margins, so all magnitudes in $[c_3 V_n,C_3 V_n]$ lie strictly in this band for large $n$.

## 3. Trial mass and the common shift

We include the mass argument to specify where the changes to IV §6 take effect. A fixed absolute loss on a section cannot be subtracted separately from each arbitrarily small program weight.

On the hypothetical departure section at $n-1$ write $G=(Q,\sigma,\zeta)$ for rotation, velocity scale and position scale. Use $D_n$, the middle half of $[1+1/(n+1),1+1/n]$, of length $h_n=1/(2n(n+1))$. Restrict to the rotation ball, the full velocity-scale interval and $D_n$. The reference marginal $\omega$ has a smooth positive density bounded above and below in these coordinates. Its total on the restricted region is $M_n\asymp h_n$.

Use the consecutive trial intervals $S_m$ of IV §§6.2–6.3. Each trial for an enumerated $u$ uses a fresh length
$$
 \ell_m=h_n 2^{-|u|}/n
$$
from the left of $D_n$. There is one accepted trial per completed input. Rejection leaves the old authorization in force and starts a new trial. Write $r$ for the desired output number. A trial has a lower authorized index $K_m$ and an eligible index $K_m^*$ by which its full authorization can be read. More precisely,
$$
 K_m>\max(K_{m-1}^*,n^4,16/\ell_m),\qquad K_0^*=n.
$$
Eligibility at $k\ge K_m$ requires
$$
 A_0 2^j < bk/p < A_1 2^j,\quad
 j=2^r(1+2^{m+1}(2l+1))\ge s
 \quad(l\ge0),
 \tag{4}
$$
with $1<A_0<A_1<2$ as in IV Lemma 4.7. Then the band identifies both $r$ and $m$. A reproduced authorization triggers the stop when the estimated $\zeta$ has distance from the complement of $S_m$ exceeding $\ell_m/4-1/k$.

The authorization is printed before determining $K_m^*$. As in IV §6.3 the encounter replays only a bounded prefix and uses only complete records with certified oracle answers. We invoke its estimate of $\zeta$ to $k^{-4}$ and its reproduction and exclusion argument. For a fixed finite record the required step bound and digit margins eventually hold. Eligibility recurs without bound. The authorization can therefore be fully reproduced at an eligible $K_m^*$ before spending time on the volume comparison. A continuing trajectory which passed that index without stopping cannot be stopped later by that record. The change in the estimated scale after the decision is $O(e^{-cK_m^*}+(K_m^*)^{-4})$, whereas the guard increases by at least $1/(K_m^*(K_m^*+1))$. Its true scale thereafter avoids the middle half of $S_m$. Conversely, a stop for that trial entails membership in $S_m$ at departure $K_m-1$.

Change the integral in IV (6.4) to
$$
 V(m)=\int \widetilde w_n\,
 W^-_{V_n}(-q)\max_{\substack{K_m\le k\le K_m^*\\ k\ \text{eligible}}}
 W^+_{V_k}(q)\,d\lambda ,
 \tag{5}
$$
where $\lambda$ is normalized level volume, meaning volume in the normalized coordinates. It need not be a probability. The initial measure with cutoff is finite and computable by IV Lemma 5.2. The integrand after the initial cutoff is a finite continuous test of the compactified states by (2), so IV Corollary 2.10 computes (5). The modified integral has exactly the role of the original one. No running-time estimate on integration enters the encounter. Dovetail the two strict tests $V(m)>d_n\ell_m$ for acceptance and $V(m)<2d_n\ell_m$ for rejection, using the first certificate in a fixed order. At least one always holds.

### A single charge for the absolute error

Write $f_M$ for the retained flux still following links at departure $K_M^*$. By I Theorem 13.3(i)–(ii), the starting retained flux is $M_n+O(e^{-c n})$. A marginal bound on any Borel set at departure $i$ has the reference mass as upper bound plus $O(e^{-c i})$. Drift from the starting parameters is $O(e^{-c n})$. This also keeps the inferred launch index correct because $D_n$ has margins of order $n^{-2}$. Applying the marginal bound **once** to the enlarged starting region less the middle halves of the trials gives
$$
 f_M\le M_n+O(e^{-c n})-c_0\sum_{m\le M}\ell_m .
$$
Here $c_0>0$ uses the original rotation and scale patch inside the enlargement. Its boundary layer costs $O(e^{-c n})$.

Conversely an accepted trial can have removed only $O(\ell_m+e^{-cK_m})$ by the guard at departure $K_m-1$. The accepted lengths sum to at most $h_n/n$ by prefix freeness. For a rejected trial every stopped seed supplied a launch arc of volume per unit flux at least a fixed multiple of $V_n^{-3}$ with integrand one in (5). This uses I Theorem 13.3(i), the injected tubes and the weight-one argument in §2. All its stops were by $K_m^*$. Hence the flux cost of this trial is at most $C_0 V_n^3 V(m)$. No future trial could have stopped by $K_M^*$. Subtraction gives
$$
 f_M\ge M_n-O(e^{-c n}+h_n/n)
           -C_0 V_n^3\!\sum_{m\le M,\,\mathrm{rejected}}\! V(m).
$$
On a shell compare these two estimates first for each joint in the angular box using the same shell decisions, with $V(m)$ on the right replaced by the joint integral. Integrate the comparison over the box. Coarea bounds each integrated trial mass by (5). Only **now** use rejection, $V(m)<2d_n\ell_m$. All other constants are uniform on the box. On either kind of level the result, after adjusting fixed constants, is
$$
 (c_0-C_1 V_n^3 d_n)\sum_{m\le M}\ell_m
 \le C_1(e^{-c n}+h_n/n).
 \tag{6}
$$
Since $V_n^3d_n\to0$, all finite prefixes use $O(h_n/n)$ length. For sufficiently large $n$ there is always room for another trial. Retries for a given input have equal positive length, so they terminate. Fix one such $n$ satisfying (3).

### From an accepted test to both words

For each accepted trial, (5) is bounded by the volume of its positive set, which therefore has at least $d_n\ell_m$ volume. Ignore null collision ends as in IV §6.5. Assign the first eligible positive forward test to each point. The continuation argument in §2 gives two normal ends.

Choose one small fixed $\ell>0$ and average over forward shifts of the launch,
$$
 0\le\tau\le\Delta=\ell V_n^{-3}.
$$
The entire support of the initial cutoff stays in a compact regular set. Indeed in launch units (1) bounds velocities by $C$ and gives separation at least $1/C$. Up to the first halving of this clearance accelerations are bounded by $4C^2$. Choose $\ell$ with $2C\ell+4C^2\ell^2<1/(2C)$. No halving is possible. The flow preserves rank and is continuous on the compact product of that support and the shift interval.

In the past encounter units the shift traverses length $\ell$, with reversed orientation. In the future units it traverses at least $\ell$. Both shifted lists stay in the time range of §2, for large $n$. Use the square-root estimate there and a union bound over the finitely many tested binary velocities. For a sufficiently small **fixed** $\eta>0$, at least half the shifts succeed simultaneously. No assumption on the two phases is needed. Upon returning to original units all these magnitudes lie between fixed positive multiples of $V_n$ for the past and of $V_k$ for the future. Choose the constants in (3) for these bounds. They are independent of $n$, since $\ell$ and $\eta$ depend only on the fixed test data. Equations (3) and (4) give the two strict bands, and $j\ge s$ gives the asserted future size.

For a trial use the Borel event in the common shifted compact set specified by the normal ends, the past band, its bounded window and the future bands allowed to the trial. A bound $K$ for the past window follows from §2 with $n$ now fixed. These events are disjoint, since the first future reading identifies the trial. Each fixed shift is injective and preserves level volume. Thus the volume of each event bounds its shift average from below and is at least $d_n\ell_m/2$ in normalized units. The fixed volume factor on undoing the normalization finishes Lemma 2.

## 4. From volumes to exact laws

Let $U$ be a reference universal prefix-free machine and let $M(y)$ be its output weights. Put $M_m(y)$ for the part enumerated through stage $m$. Fix $x$ and let $P_m(y)$ be the probability contributing to $P(x,y)$ with the **first future** magnitude strictly below $2^m$. By IV Lemmas 2.6–2.7 the survival domain and the interiors of the required reading events are effectively open and their discarded faces null. Hence $P_m(y)$ is uniformly left-c.e. and increases to $P(x,y)$. The empty word simply uses the interior of a union of bands, including the interval about zero.

Apply Lemma 2 to $U$. The positive minimum of the density on the shifted compact set turns its volumes into probability lower bounds. For some $d>0$,
$$
 P(x,y)\ge d M(y),\qquad
 P(x,y)-P_m(y)\ge d\big(M(y)-M_m(y)\big).
 \tag{7}
$$
Indeed all later signals are excluded from $P_m$ by their future size. The second inequality would not follow by subtracting two lower bounds. Reversing time changes the sign of angular momentum, leaves the oracle invariant and gives the column estimates.

For clarity, the table has total strictly below one. For example the survival bound used in IV Lemma 4.3 follows from positive explosion volume in I Theorem 1.1 on the nontrivial slab. Even for a single row there is also a simpler slack argument, since another row has positive probability by Lemma 2. Choose a dyadic power $a>0$ smaller than $d$ and than the missing mass of the row. Equation (7) makes
$$
 P(x,y)-a M(y)=\sup_m\big(P_m(y)-a M_m(y)\big)
$$
nonnegative and uniformly left-c.e. Allocate a prefix of weight $a$ for $U$ and the residual weights by the Kraft–Chaitin theorem, IV Lemmas 3.1 and 4.2. This attains equality for all outputs and retains universality. No effective choice of the size of that prefix is required.

For a nonempty enumerable $D$ choose one pair $(i,j)\in D$. In the machine for row $i$, reserve a simulation subtree that runs $U$ and prints $j$ on every halt. This leaves a uniformly left-c.e. remainder in that row, by enumerating the halts outside the subtree. Hence the probability of $D$ is $b\Omega_U$ plus a nonnegative left-c.e. remainder, with $b$ a positive dyadic power and $\Omega_U=\sum_y M(y)$. If necessary shrink $b$ so a reserved prefix and the remainder fit below one. The same allocation makes this number the halting probability of a universal machine, which is Martin-Löf random by the theorem recalled in IV §3. This proves parts 1–2. In particular, for agreement we have proved randomness of **how often** one gets a common word.

## 5. Which outputs are forced by the rows and columns?

This section concerns arbitrary tables of uniformly left-c.e. entries with total below one. Require every row and every column to be an exact universal output law. Write $F$ for a partial computable function of two words with word values. On a pair where it is undefined make no output. The weight of $z$ is
$$
 P_F(z)=\sum_{F(i,j)=z}P(i,j).
$$

**Theorem 3.** Every such table gives a universal law $P_F$ if and only if there are finitely many rows and columns whose union meets the preimage of **every** word under $F$.

**Proof of sufficiency.** List the finitely many lines, a line being one row or column. Split the entire table into copies, one per listed line, each with the same weight $2^{-t}$ small enough that the sum of the copies fits. Keep the leftover fraction as well. In the copy dedicated to a line we can run the machine for that line on a prefix of weight $2^{-t}$. This avoids using an intersection cell twice.

On each line simulate the following prefix-free procedure. Run $U$ and on output $z$ search by dovetailing for some cell on the list with $F(i,j)=z$. Use the same deterministic search in all procedures, including the choice of a line in the case of a tie. When that line is ours, print the other coordinate. Otherwise never return. Each procedure has a simulation prefix in the corresponding line machine. Make their weights equal to a common dyadic power $b$ after the copy factor, by reserving smaller fractions of their output weights if necessary. This subdivision is legitimate by splitting the enumerated weights in each simulation subtree by a dyadic fraction. It preserves uniform lower enumerability of the rest.

On applying $F$, the dedicated weights now give exactly $bM(z)$, since on every halt exactly one line acts. All other contributions can be enumerated from below, including those from unlisted cells, using the computations of $F$. Shrink $b$ further if needed for slack and allocate as in §4. This proves sufficiency and part 3 of Theorem 1.

**Proof of necessity.** Use numbers $i,j\ge0$ and take the single table
$$
 P(i,j)=4^{-i-1}M(j)+4^{-j-1}M(i).
$$
It has total at most $2/3$. Every line has a fixed dyadic multiple of $M$ plus a uniformly left-c.e. remainder, and is universal by allocation. Compare with
$$
 Q(i,j)=2^{-i-1}M(j)+2^{-j-1}M(i).
$$
The latter has total at most two, so $Q_F/2$ is a uniformly left-c.e. subprobability. By Kraft–Chaitin and prefix simulation, $Q_F(z)\le C_F M(z)$ for every $z$. If no finite list works, for each $h$ choose a $z_h$ with all preimages satisfying $i,j>h$. The assertion is vacuous on an empty preimage. Then
$$
 P_F(z_h)\le 2^{-h} Q_F(z_h)\le 2^{-h}C_F M(z_h).
$$
These choices need not be computable. The vanishing ratio rules out universal simulation, proving necessity.

For instance, for a filter keeping $y$ on $D$, the condition amounts to finitely many past words meeting all the fibers $D_y$. Indeed each of finitely many exceptional columns can be covered by one extra row if it has any preimage. A rule selecting past word zero on even $y$ and past word one on odd $y$ works. A bijective coding of the whole pair fails the criterion, as does returning $y$ only on $x=y$. This is a logical obstruction to deducing those two conclusions **from the lines alone**. It gives no counterexample in gravity.

## 6. Conditioning on extreme observations separates the two directions

Keep the hypotheses of Theorem 1. Let $L_\pm$ be the minimum absolute reading in the corresponding list, and $A_\pm$ the maximum absolute Cartesian position or velocity component over all bodies on fixed compact observation windows of the corresponding sign. Take these windows inside the survival slab, a positive distance from zero, enclosing the respective lists. Let $W$ denote the maximum over the entire slab on survival, denoted by $C$. Let $B_2$ denote normal scattering in both directions. Write
$$
 S(n)=\sum_{r>n} M(r)
$$
for the tail by **output number**, as in IV §7. Fix a nonempty enumerable relation $D$ and write $E_D$ for its successful event.

**Theorem 4.** For any nondecreasing unbounded computable functions $f,g$ from nonnegative to positive integers, there is a fixed finite $K$ such that, as $n\to\infty$,
$$
\begin{aligned}
 \Pr(B_2\cap E_D,\ L_+>f(n),\ A_-\le K)
    &\asymp S(n),\\
 \Pr(B_2\cap E_D,\ L_->g(n),\ A_+\le K)
    &\asymp S(n),\\
 \Pr(C,\ W>n)&\asymp S(n).
\end{aligned}
$$
One can require any one fixed successful pair in $D$ instead of $E_D$. Even adding finitely many projections to the respective lower-bound tests works. The constants may depend on the pair and the lists. Here $\asymp$ means bounds above and below by fixed positive multiples.

**Proof.** IV Lemma 7.1 gives the last upper bound. In brief, assign half the probability of survival with $j-2<W<j$ to output $j\ge1$. These are uniformly left-c.e. weights of total at most one. They are dominated by a constant multiple of $M$ and the intervals with $j>n$ cover $W>n$. A reading of size $h$ entails $W\ge c h$ for a fixed positive rational $c$, which can be taken strictly smaller than the reciprocal of each direction's sum of absolute components.

For any nondecreasing unbounded computable nonnegative integer function $a$, we have $S(a(n))\asymp S(n)$. For a lower bound simulate $U$ replacing $r$ by $a(r)+1$. For an upper bound replace $r$ by the least $t$ with $a(t)\ge r$. Each transformation costs at most a fixed prefix. Apply this also to rounded-down positive rational multiples of the thresholds, disregarding bounded initial terms. This gives both remaining upper bounds.

Choose $(x,y)\in D$. In Lemma 2 keep $x$ fixed. Use the machine that runs $U$ and replaces every output $r$ by the same $y$. Schedule its enumeration so no program appears before stage $\max(r,f(r),1)$, where $r$ is the original number. This is effective and every halt still appears. For $r>n$ all the corresponding signals then satisfy the first event with $A_-\le K$, and their total probability is at least a positive constant times $S(n)$. Include all Cartesian components at a terminal positive observation time as extra tests to get $W>n$ simultaneously. Extra tests in the proof only restrict the signals. The original event retains its interpretation. Reverse time for the second estimate and enlarge $K$ to cover both bounds. This proves the theorem.

For example compare the launch laws conditioned respectively on
$$
 E_D\cap\{L_+>f(n)\},\qquad E_D\cap\{L_->g(n)\}.
$$
The first assigns a probability bounded away from zero to $A_-\le K$. The second assigns it zero eventually, since every negative reading there has a fixed bound. Their total variation distance thus has positive lower limit. The same holds restricting both laws to normal ends, or replacing $E_D$ in both by the common slab survival event $C$. This contrasts with the same-time speed and diameter equivalence in IV §7. We obtain no estimate claiming that simultaneous large readings at opposite ends are negligible.

## 7. Limits and checks

Under the additional initial convergence and absolute continuity hypotheses of Paper V, Corollary 12.1, the limiting unrestricted word law has Theorem 1's properties. Indeed the convergence there in total variation applies to the two lists together with failure, including on these levels. Restricting to a row, taking any event, or applying a fixed partial output rule cannot increase total variation if missing mass is sent to failure. First take the semiclassical limit, then send the observation radius to infinity. The result gives neither a rate nor an assertion at a fixed positive Planck parameter.

The issue that remains in IV Theorem 8.1 is substantive. Our fixed band can change with the chosen opposite word. Summing separately obtained lower bounds over an unbounded selection of past words would require control of the different constants. Theorem 3 illustrates precisely what is lost without such control. The sharp sublevel cost in §2 and the opposite-end time scale also obstruct a direct reuse of the original short shift.

To see the square root directly, use a Kepler ellipse of eccentricity $e$ and semimajor axis one. Project perpendicular to the major axis, and choose a center drift that cancels the orbital term at periapsis. In units of that drift, the residual velocity at eccentric anomaly $E$ is
$$
 1-\frac{(1-e)\cos E}{1-e\cos E}
   =\frac{1-\cos E}{1-e\cos E}.
$$
For $0<h<1$, the fraction of a period below $h$ is
$$
 \frac{A-e\sin A}{\pi},\qquad
 A=\arccos\!\left(\frac{1-h}{1-eh}\right).
$$
Here $E-e\sin E$ is proportional to time. The leading term is $\sqrt{2h}(1-e)^{3/2}/\pi$. This is a local test of the binary estimate. We make no claim that a particular programmed scattering orbit attains tangency.

The accompanying code in **check.py** inverts the time equation by bisection on five ellipses and tests both shift directions, integer band margins and the table comparison. The separate **challenge.py** uses a circular orbit, a too-short shift and an exact diagonal example. **formal/Duplex.lean** checks seven inequalities used in the proof, from exclusion after a failed guard to separation in total variation. The files neither simulate the encounter construction nor formalize its existence, the infinite allocations or the measure arguments.
