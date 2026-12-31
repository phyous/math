## Abstract

We study two-stroke quantum heat engines whose two working bodies have arbitrary finite energy levels. A catalyst with at most $d$ levels takes part in the work stroke. We give the exact best efficiency when it returns perfectly and the exact cost of returning it imperfectly. With perfect return the heat $C$ given to the cold bath is at least $rH$, where $H$ is the heat drawn from the hot bath and $1-r$ is the best efficiency. If the catalyst comes back at trace distance $\epsilon$ from its initial state, $C$ can fall short of $rH$ by at most $(d-1)(\Delta_c+r\Delta_h)\epsilon$, where $\Delta_h,\Delta_c$ are the energy ranges of the bodies. For every $d\ge2$ and all small $\epsilon$ this is attained. We know of no earlier version of this law. For two-level bodies, Ruge Lin (27 December 2026) had already proved the exact optimum at fixed $d$, by the same method. We extend it to bodies with any finite spectra. The work stroke may use any unitary, with correlations allowed at the end. The optimum uses differences of sums of $d$ hot and cold energy levels under a strict temperature constraint, and a single permutation attains it. The proof also shows that a body in a full-rank diagonal state can give up energy with the help of a returned $d$-level catalyst exactly when $d$ copies of it can without one. The best efficiency can come with almost no work.

## The question

A small quantum system can help a heat engine by participating in its cycle and ending up in its original state. With only a few levels available, how much can it help? A design that can approach the Carnot efficiency using successively larger systems need not identify the best machine that fits a given budget. We optimize over the initial catalyst state as well as the work stroke. Efficiency is our objective. The work delivered at that efficiency can be almost nothing, as the numerical section shows. Then we ask what an apparent gain is worth if the catalyst comes back slightly changed.

### Prior work

Biswas, Łobejko, Mazurek and Horodecki [1, §§III–V] describe this engine model and optimize qubit efficiency for a specified class of simple permutations under the conditions of their Eq. (40). They also construct cycles for more general qubit ratios. The qubit construction has antecedents in [2]. Their §VII asks about catalytic improvements in general dimensions. A public issue of 18 October 2026 [7] records a short proof that some finite catalyst always beats the best engine without one. A public manuscript of 26 December 2026 [3] also gives unrestricted-size enhancement via two-level sectors. Our question fixes the dimension **before** optimizing. We make no claim on the unlimited-size conjecture.

Ruge Lin (27 December 2026) [6, Theorem 1] answered that question for one pair of two-level bodies with equal gaps. With $\alpha=\beta_h/\beta_c$ the best efficiency at budget $d$ is $1-r_d$, where
$$
 r_d=\min_{1\le m\le d}\frac{\lfloor\alpha m\rfloor+1}{m},
$$
and there is no engine when $r_d=1$. That theorem allows any joint unitary and final correlations and attains the optimum with a permutation. It also shows that $d$ fresh pairs without a catalyst reach the same best efficiency. Lin's proof has the three steps used below: strictly descending transfers read off from a top set, simple catalyst cycles on which the catalyst weights cancel, and a ring of disjoint swaps. Lin's Theorem 2 gives the exact largest work at the best efficiency when the reduced denominator of $r_d$ equals $d$. The first version of this paper did not cite this work.

What we add is the following. Theorem 1 treats two bodies with any finite spectra, including repeated levels. Integer pairs become pairs of energy differences, and Lemma 2 needs an extra reduction that keeps the swaps disjoint when labels repeat. The size criterion for activating a passive state applies to any full-rank diagonal state. Theorem 2 gives the sharp cost of imperfect return, for two-level bodies as well. We found no earlier version of it.

Sparaciari, Jennings and Oppenheim [4, §B, Eqs. (29a,b) and following paragraph] relate a particular $m+n$-level machine cycle acting on a passive qutrit to activation of $m+n$ copies. They explicitly discuss the missing converse for that cycle. Henao and Uzdin [5, Theorems 1–2] study catalytic transformations with restoring currents, including size requirements and cooling. We use the established idea of equal currents around a loop. The steps we need are a necessity argument for every coherent unitary at bounded dimension, realization of every strict aggregate direction, and control of the open paths left by marginal errors. Our converse permits any permutation, without requiring a prescribed cycle family. For passive states that are not completely passive, a public note of 27 December 2026 [8, §§4–5] already builds a returned system with $m$ levels from two lists of $m$ labels that activate $m$ copies. That is one direction of the size criterion below.

## Model and result

Take hot and cold Hamiltonians with finite spectra, each with at least two distinct eigenvalues, and inverse temperatures $0<\beta_h<\beta_c<\infty$. Use an energy product basis with joint labels $i$, including multiplicities. Write $h_i,c_i$ for their energies. The bodies begin uncorrelated, with populations

$$
p_i=Z^{-1}e^{-\beta_h h_i-\beta_c c_i}>0.
$$

An initially independent catalyst has zero Hamiltonian, arbitrary density matrix $\sigma$, and at most $d$ levels, $d\ge1$. An externally driven work stroke implements any joint unitary. Its final catalyst marginal must be exactly $\sigma$. Next, both bodies are independently replaced by their bath Gibbs states, erasing correlations. Define $H$ as the hot body's mean energy loss in the work stroke, $C$ as the cold body's mean energy gain. Thus the hot bath supplies $H$, the cold bath receives $C$, and extracted mean work is $W=H-C$. An engine has $H>0$ and $W>0$. Its efficiency is $\eta=W/H$. We place no restriction on stroke duration or power.

For a body transition $i\to j$ put

$$
A=h_i-h_j,\qquad B=c_j-c_i,\qquad
\log(p_i/p_j)=\beta_c B-\beta_h A .
$$

Let $\mathcal D_d$ consist of the sums $(A,B)$ of at most $d$ such transition vectors, repetitions allowed. Equivalently choose any two sums of $d$ hot energies and subtract, and independently choose the difference of two sums of $d$ cold energies. The spectra are independent and zero transitions pad shorter lists. Write $b=\beta_h/\beta_c$ and

$$
r=\min\left(\{1\}\ \cup\
       \{B/A:(A,B)\in\mathcal D_d,\ A>0,\ B>bA\}\right).
$$

**Theorem 1.** Every allowed stroke has $C\ge rH$. A positive-work engine exists exactly when $r<1$. Then the maximum attainable efficiency is $1-r$, attained by disjoint transpositions in a product basis. In particular $r>b$. Coherence cannot raise this optimum.

For two-level bodies with equal gaps this is Lin's Theorem 1 [6].

The strict inequality $B>bA$ is essential. A pair of equally populated product states carries no current when interchanged.

### From arbitrary unitaries to strictly directed transfers

Diagonalize $\sigma$ and write $q_t$ for its eigenvalues. The initial joint diagonal is $z_{ti}=q_t p_i$. In the same basis the final diagonal is $z'=Dz$, where $D_{kl}=|U_{kl}|^2$ is doubly stochastic. The final diagonal suffices for the two energy means and the diagonal of the catalyst marginal.

**Lemma 1.** The change $z'-z$ can be represented by nonnegative transfers from labels with a net loss to labels with a net gain, each transfer going from a strictly larger initial population to a smaller one.

**Proof.** A subset consisting of the $k$ largest initial values, with arbitrary tie breaks, cannot increase in total. Its final sum is a combination of initial values with weights between zero and one summing to $k$. For any value $x$, take all labels with $z>x$ together with exactly the gaining labels at $z=x$. This is a top subset. Consequently losses at $z>x$ cover all gains at $z\ge x$. Process recipients in descending order of $x$, taking the required amounts from remaining losses strictly above them. The inequality ensures enough supply after earlier recipients, and equal totals finish the matching. This also handles zero eigenvalues. $\square$

Project each transfer from $(t,i)$ to $(u,j)$ onto an edge $t\to u$, retaining its positive mass and its body labels. Loops and parallel edges are allowed. Exact return makes every vertex balanced. The finite weighted graph decomposes into simple directed cycles with positive weights. Indeed, follow positive edges until a vertex repeats and subtract the smallest weight on the intervening cycle. This preserves balance and deletes at least one edge.

Every cycle uses at most $d$ edges. Each donor has $q_t>0$, hence the catalyst factors cancel upon multiplying the strict inequalities $q_t p_i>q_u p_j$ around the cycle. For the sum $(A,B)$ on that cycle this gives $B>bA$. If $A>0$, the definition yields $B\ge rA$. If $A\le0$, we have $B>bA\ge rA$. Summing with the positive cycle weights gives $C\ge rH$. Finiteness gives $r>b$.

### Attaining a strict direction

**Lemma 2.** If a list of at most $d$ transitions satisfies $\prod_t p_{i_t}>\prod_t p_{j_t}$, some exact-return permutation gives $(H,C)=\delta(A,B)$ with $\delta>0$.

**Proof.** Delete trivial transitions. Whenever two cyclically adjacent transitions have $j_t=i_{t+1}$, replace them by $i_t\to j_{t+1}$, deleting any new trivial transition. This preserves the aggregate and the product ratio. The strict ratio prevents an empty list. Let its final length be $m$. Use $m$ catalyst states in cyclic order and interchange

$$
(t,i_t)\ \longleftrightarrow\ (t+1,j_t)
$$

for each $t$ modulo $m$. The pairs are disjoint by the preceding reduction, including for a single nontrivial loop. To make each net transfer equal, solve

$$
u_t=(1+p_{j_t}u_{t+1})/p_{i_t}.
$$

Composition once around the cycle is affine with positive intercept and slope $\prod_t p_{j_t}/p_{i_t}<1$. Its fixed point is positive and finite, and substitution gives all $u_t>0$. With $\delta=1/\sum_t u_t$ and $q_t=\delta u_t$, each swap moves exactly $\delta$ forward. Thus every catalyst population returns, and the output is diagonal. Unused levels can be appended with zero weight. $\square$

When $r<1$, take a minimizing list. The lemma gives $H>0$ and $C=rH$ and proves Theorem 1.

### A size criterion for activating a passive state

The same argument applies to any strictly positive population vector $p$ and any real diagonal energy $E$ in the same basis. One copy and an exactly returned catalyst of dimension at most $d$ can lower mean energy if and only if $d$ independent copies without a catalyst can lower mean total energy under a unitary.

Indeed, a catalytic decrease requires some cycle with $\sum_t(E_{i_t}-E_{j_t})>0$ and larger donor product. Padding with identical body labels gives two $d$-copy eigenstates whose swap lowers energy. Conversely a $d$-copy decrease contains a strict transfer between such eigenstates by Lemma 1, applied to the copy populations and additive energy. Split the two strings into paired letters and use Lemma 2. This criterion concerns existence of positive extraction. The two work amounts need not agree.

## If the catalyst comes back slightly changed

**Theorem 2.** Use the same initial model but allow arbitrary final catalyst marginal $\sigma'$. Write $\epsilon=\|\sigma'-\sigma\|_1/2$ and let $\Delta_h,\Delta_c$ be the spectral spans of the two bodies. Then

$$
rH-C\ \le\ (d-1)(\Delta_c+r\Delta_h)\epsilon .
$$

For each $d\ge2$ and all sufficiently small positive $\epsilon$ the bound is attained. This statement concerns one stroke, with no free reset of the altered catalyst assumed.

**Proof.** The sum of the positive vertex imbalances is at most $\epsilon$. Indeed it is the change in probability of a single projector onto the gaining catalyst labels, bounded by trace distance. Remove directed cycles as before. The remaining acyclic flow splits into directed paths of length at most $d-1$, with total path weight equal to the sum of positive imbalances. To see this, add a temporary vertex sending the missing inflows to source vertices and receiving the excess inflows at sinks. Decompose the balanced graph into simple cycles and delete this vertex. Each cycle through it leaves just one path. Each edge contributes at most $r\Delta_h+\Delta_c$ to the defect per unit of mass, while closed cycles contribute at most zero.

For sharpness take body labels $i$ with both energies maximal and $j$ with both minimal. On a line of $d$ catalyst labels choose positive normalized $q$ so that

$$
q_t p_i-q_{t+1}p_j=\delta>0,\qquad 1\le t<d .
$$

Take $u_d=1$, solve backwards as in Lemma 2 and normalize. For $0\le\epsilon\le\delta$, use disjoint two-dimensional rotations between $(t,i)$ and $(t+1,j)$ with squared sine $\epsilon/\delta$. Each transfers exactly $\epsilon$. Coherences vanish in the catalyst marginal because $i\ne j$. Only the two endpoint populations change by $\pm\epsilon$, so the trace distance is exactly $\epsilon$. Here $H=(d-1)\Delta_h\epsilon$ and $C=-(d-1)\Delta_c\epsilon$, proving equality. $\square$

The sharp example spends a catalyst resource. Interpreting its apparent efficiency as repeatable engine performance would be incorrect.

## Numerical consequences and checks

The two-level examples below illustrate Theorem 1 and are not separate results. They are Lin's theorem [6] in other units. Lin sets both gaps and the cold inverse temperature to one, but only the ratio $\alpha=\beta_h\omega_h/(\beta_c\omega_c)$ enters the constraint. Counting energy in units of each body's own gap turns the ratio $r_d$ into $r=(\omega_c/\omega_h)r_d$ whenever $\alpha<1$ and that value is below one.

For qubits with gaps $\omega_h,\omega_c$, each candidate in the minimum is

$$
\frac{n\omega_c}{m\omega_h},\qquad 1\le m,n\le d,\qquad
n\beta_c\omega_c>m\beta_h\omega_h .
$$

Take gaps $2,1$ and inverse temperatures $(\log 2)/2,\log 3$. The constraint is the integer test $3^n>2^m$. The following plateaus include every dimension through 41.

| Catalyst levels | Best $(m,n)$ | Maximum efficiency |
|:--|:--|:--|
| 1–2 | $(1,1)$ | $1/2$ |
| 3–10 | $(3,2)$ | $2/3$ |
| 11–18 | $(11,7)$ | $15/22$ |
| 19–41 | $(19,12)$ | $13/19$ |

With $\alpha=\log2/\log3$ Lin's formula gives $r_d=1,\ 2/3,\ 7/11,\ 12/19$, which are twice the values of $r$ in these rows. Thus going from three to ten levels buys no improvement in this objective. A different test with $\beta_c=\log 4$ and $d=2$ has an apparently better pair $(2,1)$ exactly at equality. It moves no heat. The optimum stays at $1/2$, rising to $3/4$ if $\beta_c$ is changed to $\log 5$. This illustrates why Eq. (41) of [1] requires care at vanishing current.

**Almost no work at the best efficiency.** Write $\eta_C=1-\beta_h/\beta_c$ for the Carnot value. Every exact-return stroke with $H>0$ and efficiency $\eta$ obeys
$$
 H\le\tfrac12\beta_c\Delta_h^2(\eta_C-\eta).
$$
This bound is in [3, §5]. It follows because the relative entropy of the final joint state to the initial one equals $\beta_c(\eta_C-\eta)H$. Pinsker's inequality bounds that entropy below by $2(H/\Delta_h)^2$. So an efficiency close to Carnot forces a small heat input at every catalyst size. In the table the best efficiency with 19 levels lies within $0.00033$ of Carnot, so no machine with that efficiency can deliver more than $0.0005$ cold gaps of work per stroke. Without a catalyst the best efficiency is $1/2$ and a single swap at that efficiency delivers $1/12$, about $0.083$. The permutation of Lemma 2, with the cold rises spread evenly around the cycle, delivers about $0.0118$, $0.0018$ and $0.00022$ at 3, 11 and 19 levels. We recomputed these three values from the full swapped joint tables in this revision.

The Python replay exhausts all $8!$ permutations for each of these three two-level-catalyst tests, solving the return equation separately for each permutation. It also checks the full swapped joint tables through dimension 41, open-chain equality, and a two-qutrit example using direct enumeration of product populations. With spectra $(0,4,10)$ and $(0,1,4)$ and the first temperature pair, the first three optimum efficiencies are $3/5,2/3,15/22$. A negative case with gaps $2,5$ has no engine at dimensions one and two, but efficiency $1/6$ at dimension three.

Lean verifies the signed transfer sums and the closed and open inequalities for rational data under their stated hypotheses, plus the exact integer bounds and witnesses behind the table. The spectral, graph and unitary arguments are written proofs.

## References

1. T. Biswas, M. Łobejko, P. Mazurek and M. Horodecki, [Catalytic enhancement in the performance of the microscopic two-stroke heat engine](https://arxiv.org/abs/2402.10384v2), Physical Review E 110, 044120 (2024). See Theorem 4, Eqs. (40)–(41), and §VII.
2. M. Łobejko et al., [Catalytic advantage in Otto-like two-stroke quantum engines](https://arxiv.org/abs/2401.15173).
3. [Full finite-dimensional catalytic efficiency advantage in microscopic two-stroke engines](https://github.com/blakestone-x/math/blob/0416ce941e6b590384dd39657bffa141720de0be/Mathematical-Physics/Biswas-Lobejko-Mazurek-Horodecki-Finite-Catalytic-Two-Stroke-Engine-All-Heat-Rays-20261226/main.md), public manuscript dated 26 December 2026. See §§1 and 5. No external validation assumed.
4. C. Sparaciari, D. Jennings and J. Oppenheim, [Energetic instability of passive states in thermodynamics](https://arxiv.org/abs/1701.01703).
5. I. Henao and R. Uzdin, [Catalytic transformations with finite-size environments](https://arxiv.org/abs/2010.09070v3).
6. R. Lin, [Catalytic engine work](https://github.com/GoGoKo699/Catalytic-Engine-Work/blob/bcfb86058db0fb3c6b5873fc8bb2534b0f3026c5/science/frontier.md), public repository, 27 December 2026. Theorem 1 is in the linked file. [Theorem 2](https://github.com/GoGoKo699/Catalytic-Engine-Work/blob/bcfb86058db0fb3c6b5873fc8bb2534b0f3026c5/science/cycle.md) is in the companion file on work.
7. Public repository the-omega-institute/trureturing, [issue 18568](https://github.com/the-omega-institute/trureturing/issues/18568), 18 October 2026, statement BLMH-1 and its five-step proof.
8. [Permanent negative collision-energy cost with passive ancillas](https://github.com/blakestone-x/math/blob/3117844836ac28a8122044df6fdb291087a61888/Mathematical-Physics/Grimmer-EtAl-Primitive-Passive-Collision-20261228/Proof.md), public manuscript, first posted 27 December 2026, §§4–5.
