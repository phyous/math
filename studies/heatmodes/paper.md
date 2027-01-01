## Abstract

The heat-current uncertainty bound of Acciai and Sobrino depends on the number of terminals and on a directional transmission ratio. They observed near saturation in random single-channel networks. We determine when the bound can be approached. If the reverse transmission must be at least a fraction $\rho\in(0,1)$ of the forward transmission, then with four or more terminals and at most $K$ modes in the measured lead, the bound is sharp exactly when $\rho$ is rational with reduced denominator at most $K$. Three terminals are exceptional. For a single measured mode we derive the sharp bound uniform in the number of terminals using a compression of matrix relative entropy. At $\rho=1/2$ the best unrestricted constant is between 0.66048294 and 0.66048295, while one mode forces a value between 0.73794239 and 0.73794240. The distinction persists even with arbitrarily many modes in the other leads.

## What is being optimized

How steadily can electrons carry heat out of one reservoir for a given entropy cost? [Acciai and Sobrino](https://arxiv.org/abs/2612.07836) bound the precision of this heat current in normal coherent conductors. Their Eq. (39) gives a stronger bound when the terminal count $M$ is fixed. In Fig. 4 they sample one channel per lead, and in Sec. IV report numerical evidence for saturation. There are two questions here. Is the bound sharp among conductors with arbitrarily many channels? Can the single-channel model used for the samples reach it?

We work with their stationary elastic scattering model in units $k_B=h=1$. A mode is one independent incoming channel in a lead, with the same number of outgoing channels. At each energy $E$ a unitary matrix $U$ scatters incoming modes to outgoing modes. Reservoir $i$ supplies all its modes with occupation $f_i=(1+\exp((E-\mu_i)/T_i))^{-1}$, $T_i>0$. Define

$$
P_{ij}=U_{ij}U_{ij}^\dagger,\qquad
T_{ij}=\operatorname{tr}P_{ij},\qquad V(p)=p(1-p)
$$

for the block from lead $j$ to lead $i$. Here $T_{ij}$ is a transmission and a single subscript on $T_i$ denotes temperature. Both row and column sums of the transmissions equal the corresponding mode count.

Use lead 0 as the measured lead and require, at each energy,

$$
T_{j0}\ge \rho T_{0j}\quad(j\ne0),\qquad 0<\rho<1.
\tag{1}
$$

Thus the asymmetry factor $\Lambda_0$ of Eq. (32) in the cited paper is at most $1/\rho$. This is a constraint on aggregate transmission between leads. We impose no matching of individual channels. In particular the inequality does not constrain ratios between two other leads.

Write $p=f_0$ and define binary relative entropy with the source occupation first,

$$
D(x\Vert y)=x\log(x/y)+(1-x)\log((1-x)/(1-y)).
$$

This argument order reverses the notation of Eq. (30) there. The energy densities of particle current, noise before heat weighting, and entropy production are

$$
\begin{aligned}
J&=\sum_{j\ne0}T_{0j}(p-f_j),\\
B&=\sum_{j\ne0}T_{0j}(V(p)+V(f_j))
 +\tfrac12\sum_{i,j}\operatorname{tr}(P_{0i}P_{0j})(f_i-f_j)^2,\\
S&=\sum_{i,j}T_{ij}D(f_j\Vert f_i).
\end{aligned}
\tag{2}
$$

These are Eqs. (2), (7) and (29) of the cited model. The shot term in $B$ is nonnegative by positivity of the matrices. We study

$$
\mathcal R=\frac{S_Q\,\sigma}{2Q^2},\qquad
Q=\int (E-\mu_0)J\,dE>0,\quad
S_Q=\int (E-\mu_0)^2B\,dE,\quad
\sigma=\int S\,dE.
$$

Assume the integrals are finite. A uniform single-energy lower bound $BS/(2J^2)\ge c$ on the set where $(E-\mu_0)J>0$ implies $\mathcal R\ge c$. Discarding the rest increases the upper bound on $Q$, and Cauchy–Schwarz gives $Q\le\int |E-\mu_0|\sqrt{BS/(2c)}\,dE\le\sqrt{S_Q\sigma/(2c)}$. By complementing all occupations at a negative heat weight we may always analyze $p<1/2$, $J>0$.

Conversely a single energy with $p<1/2$, $J>0$ and prescribed occupations can be approached by choosing chemical potentials to give those occupations there, applying the prescribed unitary in a shrinking interval and reflecting everything outside it. The ratio tends to $BS/(2J^2)$ by continuity. We use infima because the emitted current can tend to zero in such limits.

## Two sharp bounds

Let $m=M-1$. Define the cheapest return through $m$ edges and a normalization by

$$
L_m(p,q)=\min_{y_0=p,\,y_m=q}\sum_{i=1}^m D(y_{i-1}\Vert y_i),
\qquad A(p,q)=\frac{V(p)+V(q)}{2(p-q)^2}.
$$

The intermediate occupations can be restricted to $[q,p]$ for $0<q<p<1/2$, since clipping both arguments to this interval only reduces each divergence. This follows from the derivative signs in each argument on either side of equality. The finite-terminal constant of Acciai and Sobrino, Eq. (C12), is

$$
C_M(\rho)=\inf_{0<q<p<1/2}
A(p,q)\left[D(q\Vert p)+\rho D(p\Vert q)+(1-\rho)L_m(p,q)\right].
\tag{3}
$$

Write $H_m(p,q)$ for the bracketed factor in (3). The expression with $L_m$ omitted is denoted by $C_\infty(\rho)$, with the infimum and first two terms retained. It is the limit of $C_M$ since the equally spaced path has cost $O(1/m)$ for fixed $p,q$.

**Theorem 1.** For $M\ge3$ the infimum of $\mathcal R$ subject to (1) with no mode limit is $C_M(\rho)$. With at most $K\ge1$ modes in the measured lead and arbitrary mode counts elsewhere, the following statements hold.

* For $M=3$ the infimum is $C_3(\rho)$ for every $\rho$.
* For $M\ge4$ the infimum equals $C_M(\rho)$ if and only if $\rho=a/b$ for integers $0<a<b\le K$. Otherwise there is a strictly positive gap for fixed $M,K,\rho$.

**Theorem 2.** With one measured mode, allowing any finite number of other leads and modes, the sharp infimum is

$$
\begin{aligned}
C_{\rm one}(\rho)
&=\inf_{0<q<p<1/2} A(p,q)
\left[D(q\Vert p)+\rho D(p\Vert q)+E_\rho(p,q)\right],\\
E_\rho(p,q)
&=\min_{d,t\in[q,p]}\big[(1-\rho)D(p\Vert d)+\rho D(t\Vert d)
 +(1-\rho)D(t\Vert q)\big].
\end{aligned}
\tag{4}
$$

In particular

$$
C_{\rm one}(\rho)\ge C_\infty(\rho)+\frac{\rho(1-\rho)}{4(1+\rho)}.
\tag{5}
$$

Thus adding reservoirs cannot fully compensate for having just one mode. For $\rho=1/2$ a concrete five-lead example using two measured modes gives $0.72606< BS/(2J^2)<0.72607$, below the one-mode lower bound $0.73794239$ for *any* number of leads. The original lower bounds remain valid.

## The finite-terminal threshold

### The circulation argument and constructions

At one energy view every off-diagonal $T_{ij}$ as a flow from $j$ to $i$. It is balanced at every vertex. Extract a two-cycle of weight $\rho T_{0j}$ between 0 and each $j$, possible by (1). Decompose the remaining circulation into simple cycles by removing a minimum edge weight around each cycle until no edges remain. The remaining incoming flow from $j$ is $(1-\rho)T_{0j}$. Each such cycle pays the cost of returning from 0 to $j$ in at most $m$ edges. Shorter paths can be padded with repeated occupations.

Put $I=\{j\ne0:f_j<p\}$, $s_j=V(p)+V(f_j)$ and $\delta_j=p-f_j$. Define

$$
A_0=\sum_{j\in I} T_{0j}s_j,\quad
B_0=\sum_{j\in I} T_{0j}\delta_j^2/s_j,\quad
J_+=\sum_{j\in I} T_{0j}\delta_j.
$$

The cycle decomposition gives the inequalities underlying the earlier bound,

$$
B\ge A_0,\qquad J^2\le J_+^2\le A_0 B_0,\qquad
S\ge\sum_{j\in I}T_{0j} H_m(p,f_j)\ge 2 C_M B_0.
\tag{6}
$$

For $\rho=a/b$ use $b$ modes at each lead. In $a$ of the mode layers swap 0 with the lead of occupation $q$ and reflect the others. In the remaining layers send $q$ to 0 and follow a full return cycle through a minimizing path from $p$ to $q$. These are unitary permutations. The measured row receives only $q$, so there is no shot noise there. The entropy is $bH_m(p,q)$, the current $b(p-q)$ and the noise $b(V(p)+V(q))$. Taking infima proves sufficiency. For unrestricted modes approximate any real $\rho$ by rationals from above, keeping the chosen occupations fixed before taking the infimum. Every approximating network obeys (1).

At $M=3$ use one mode per lead, at occupations $p,q,d$ where $d$ is the intermediate value on the minimizing return path. Send $q$ entirely into lead 0. Send the remaining two inputs $p,d$ to outputs $q,d$ by a real orthogonal splitter with squared entries

$$
\begin{pmatrix}\rho&1-\rho\\1-\rho&\rho\end{pmatrix}.
$$

This gives exactly $H_2(p,q)$ for the entropy and attains the local comparison for arbitrary $\rho$.

### Where near optimizers must lie

We give a useful reduction that applies to both (3) and (4). Write $u=1-2p$, $v=1-2q$ and represent any occupation on $[q,p]$ as $(1-u-(v-u)s)/2$, $0\le s\le1$. In the coordinate $z=1-2f$, negative binary entropy has second derivative $1/(1-z^2)$. A divergence between two nodes is its Taylor remainder at the second node. Thus, after multiplying by $A(p,q)$, it is an integral along the segment of a nonnegative linear distance to the source node times

$$
\frac{2-u^2-v^2}{2[1-(u+(v-u)s)^2]}.
\tag{7}
$$

Put $x^2=(v^2-u^2)/(1-u^2)$. The expression in (7) is at least the expression for endpoints $0,x$, since

$$
1-(u+(v-u)s)^2=(1-u^2)(1-x^2 s^2)-2u(v-u)s(1-s).
$$

Consequently all three infima, including $C_\infty$, can use $p=1/2$ in the limiting sense. This substitution applies to the whole path, with node fractions unchanged.

For fixed $m$ and interior $\rho$, every sequence approaching (3) has $p\to1/2$ and $q$ staying in a compact subinterval of $(0,1/2)$. Here are the endpoint checks. At $u=0$ and $x\downarrow0$ the normalized expression tends to

$$
c_0=\tfrac12\big(1+\rho+(1-\rho)/m\big).
$$

The leading path problem is minimization of a sum of squared steps, and the kernel in (7) tends uniformly to one. For equally spaced nodes the next term is

$$
x^2\left[-\tfrac16+(1-\rho)\frac{1-m}{12m^2}\right]+O(x^4).
$$

Indeed the correction to the kernel is $x^2(s^2-1/2)$. Its integrals against $1-s$ and $s$ are $-1/6$ and 0. On the return path integrate against $s-i/m$ on $[i/m,(i+1)/m]$ and sum. Thus $C_M<c_0$. At $x\uparrow1$ the reverse term with weight $\rho$ diverges. So $x$ stays away from 0 and 1. If $u$ were bounded away from zero, the strict excess in (7) over the reduced kernel would be bounded below on $1/4\le s\le3/4$, because $2u(v-u)/(1-u^2)=2ux^2/(u+v)$. The full incoming edge has positive weight across this interval. This would contradict near optimality. The same compact interval argument shows $C_M>0$.

### Why the mode count is necessary

Suppose that positive-current single energies approach $C_M$ for fixed $M\ge4,K,\rho$. It suffices to consider single energies by the integration inequality. Pass to subsequences as needed and pad the measured lead with fully reflecting modes to size $K$. Write $\tau=\sum_{j\ne0}T_{0j}>0$. It may initially tend to zero. All inequalities in (6) must approach equality in ratio. Since $V(p)\le s_j\le 2V(p)$ on $I$, the thermal noise on the other edges forces $\sum_{j\notin I,\,j\ne0}T_{0j}=o(\tau)$.

Call an incoming edge significant if $T_{0j}/\tau$ has a positive limit, taking a subsequence on which all such fractions converge. There is at least one. The two unit vectors on $I$ with entries

$$
\sqrt{T_{0j}s_j/A_0},\qquad \sqrt{T_{0j}/(s_j B_0)}\,\delta_j
$$

have inner product tending to one. At each significant edge the first entry stays bounded away from zero, so the second does too. Hence every such edge has $A(p,f_j)H_m(p,f_j)\to C_M$ by the last weighted average in (6). By the preceding argument $p\to1/2$ and each significant $f_j$ tends along a subsequence to an interior value. All these values agree, say at $q$, because the ratios $\delta_j/s_j$ must agree in the limit and this ratio strictly decreases with $f_j$ on $(0,p)$. In particular $B_0$ is of order $\tau$ and the total entropy discarded or lost to return-path bounds in (6) is $o(\tau)$.

For any one significant edge, at least one residual cycle through it has weight bounded below by a positive multiple of $\tau$. There are only finitely many simple cycles. Its return path must approach the minimum $L_m(1/2,q)$. Such a path uses all $m$ steps, with strictly decreasing occupations. In fact after clipping, a local reversal or repetition can be removed without increasing the cost. Splitting a nonzero step at a strictly intermediate occupation strictly decreases the cost since

$$
D(a\Vert c)-D(a\Vert b)-D(b\Vert c)
=(a-b)\log\frac{b(1-c)}{c(1-b)}>0
$$

for $b$ strictly between $a$ and $c$. The clipped paths lie in a compact interval, and the minimum varies continuously by using the fractional coordinates in (7). Every limiting internal node is strictly interior, so even the original unclipped occupations converge there. This accounts for all $M$ reservoirs with distinct limiting values. Only one incoming edge can be significant.

Label its source $b_*$ and order the other nonzero leads $1,\ldots,M-2$ down the unique decreasing return route. Up to $o(\tau)$ in each off-diagonal transmission, the network consists of

* a swap between 0 and $b_*$ of weight $\rho\tau$,
* the cycle $0\to1\to\cdots\to M-2\to b_*\to0$ of weight $(1-\rho)\tau$.

Any other residual cycle through the significant edge loses a positive limiting cost. Cycles through insignificant incoming edges have total weight $o(\tau)$. Cycles avoiding 0 also have weight $o(\tau)$ because every off-diagonal edge has positive limiting cost.

Now use *amplitude* orthogonality. Define the following matrices on the $K$ incoming modes of the measured lead,

$$
P=I-U_{00}^\dagger U_{00},\qquad
Y=U_{b_*0}^\dagger U_{b_*0},\qquad Z=U_{10}^\dagger U_{10}.
$$

They satisfy $P=Y+Z+E$, $E\ge0$, $\operatorname{tr}E=o(\tau)$, $\operatorname{tr}P=\tau$ and $\operatorname{tr}Y=\rho\tau+o(\tau)$. Reflections may be large in any lead. On the measured lead, near equality in (6) makes the shot term $o(\tau)$. Its summands involving reflection give

$$
\operatorname{tr}P(I-P)=\operatorname{tr}P_{00}(I-P_{00})=o(\tau)
$$

because every other occupation stays separated from $p$. For output leads $b_*$ and 1, even allowing reflection, the input supports up to leakage are $\{0,b_*,M-2\}$ and $\{0,1\}$. Their intersection is only 0 since $M\ge4$. Orthogonality of the block rows gives

$$
U_{b_*0}U_{10}^\dagger=-\sum_{j\ne0}U_{b_*j}U_{1j}^\dagger,
\qquad
\operatorname{tr}(YZ)=\|U_{b_*0}U_{10}^\dagger\|_F^2=o(\tau).
$$

Each term on the right has one factor of Frobenius norm $o(\sqrt\tau)$ and another of operator norm at most one. This estimate is independent of the number of modes elsewhere. Consequently

$$
\operatorname{tr}Y(I-Y)=
\operatorname{tr}Y(I-P)+\operatorname{tr}YZ+\operatorname{tr}YE=o(\tau)
$$

since $0\le Y\le P\le I$.

Each eigenvalue $\lambda\in[0,1]$ has distance from the nearer of 0 and 1 at most $2\lambda(1-\lambda)$. Thus $\tau$ and $\rho\tau$ are within $o(\tau)$ of integers in $[0,K]$. In particular $\tau$ cannot tend to zero. Taking a subsequence gives $\tau\to b$ and $\rho\tau\to a$ with $0<a<b\le K$. This proves necessity, including the possibility of vanishing transmission, and finishes Theorem 1. The support intersection at three leads includes an additional column, precisely what permits the splitter. $\square$

## A sharp penalty for a single measured mode

We prove Theorem 2 without keeping the number of other terminals fixed. A flow decomposition by itself would lose information here. The column carrying the single outgoing amplitude must be orthogonal to all the other columns of the unitary.

### A matrix entropy fact

For Hermitian matrices with eigenvalues strictly between 0 and 1, write $\mathcal D(X\Vert F)$ for the sum of the matrix relative entropies of $(X,F)$ and $(I-X,I-F)$, with $\operatorname{tr}X(\log X-\log F)$ as the first term. Let $h(x)=-x\log x-(1-x)\log(1-x)$, $\ell(x)=\log((1-x)/x)$, $\phi(a)=\log(1+e^{-a})$. Then

$$
\mathcal D(X\Vert F)=\operatorname{tr}\big[-h(X)+X\ell(F)+\phi(\ell(F))\big].
$$

It is nonnegative, as is seen by expanding in eigenbases to obtain a sum of scalar divergences weighted by squared overlaps. It cannot increase when both matrices are compressed to the same subspace. We include details of the latter fact to specify the precise inequality used.

Let $\mathcal P$ delete the cross terms between the subspace and its orthogonal complement. For positive $X,F$, on the matrix space with the trace inner product set $\Delta(Y)=FYX^{-1}$. Left and right multiplication commute, so $\operatorname{tr}X(\log X-\log F)=\langle\sqrt X,-\log\Delta\,\sqrt X\rangle$. Write $X_0=\mathcal P X,F_0=\mathcal P F$. The map $V_0(Y)=Y X_0^{-1/2}X^{1/2}$ from block-diagonal matrices is an isometry by cyclicity of trace and the block structure. It sends $\sqrt{X_0}$ to $\sqrt X$. Direct evaluation of inner products gives $V_0^\dagger\Delta V_0(Y)=F_0 Y X_0^{-1}$. For an isometry, compression of a positive definite inverse dominates the inverse of the compression by the Schur complement. Apply this to $\Delta+tI$ and integrate over $t>0$ after subtracting $(1+t)^{-1}I$. The logarithm formula gives $V_0^\dagger(-\log\Delta)V_0\ge-\log(V_0^\dagger\Delta V_0)$. This proves monotonicity under $\mathcal P$. Apply it also to the complements, then discard the other block by nonnegativity of its binary divergence.

In (2) let $F$ be the diagonal matrix of occupations on all modes. The total $S$ is exactly $\mathcal D(UFU^\dagger\Vert F)$ by expansion. For any Hermitian $C$ and $0<Z<I$ we will also use

$$
\operatorname{tr}\big[Z C-h(Z)\big]\ge-\operatorname{tr}\phi(C),
\tag{8}
$$

obtained by taking $F=(I+e^C)^{-1}$ in nonnegativity.

### Compress to three directions

Let $r=|U_{00}|^2$, $\tau=1-r>0$ and $q=\sum_{j\ne0}T_{0j}f_j/\tau$. By positivity of $J$ we have $0<q<p$. Here $q$ can be an average over different occupations. With one mode, the shot term is the variance of the input occupation under the full row probabilities, including reflection. Adding the thermal term cancels the conditional second moment and gives

$$
J=\tau(p-q),\qquad B=\tau[V(p)+V(q)+r(p-q)^2].
\tag{9}
$$

In the outgoing space denote the measured mode by $e_0$. Absorbing a phase, the column of $U$ from input 0 has the form

$$
u=\sqrt r\,e_0+\sqrt\tau\,v,\qquad
v=\sqrt\rho\,b+\sqrt{1-\rho}\,c.
$$

Here $b,c$ can be chosen orthonormal with disjoint mode supports and $\langle b,Fb\rangle=q$. To see this, the squared norm of $v$ in lead $j$ is $T_{j0}/\tau$, at least $\rho T_{0j}/\tau$. Split off exactly this latter amount in each lead and assign it to the first component. Rotations among modes with the same occupation do not change $F$. If needed, first add a perfectly reflecting mode of the same occupation in each other lead, leaving $S,J,B$ unchanged. The rotation then realizes any desired split of that lead's component of $v$ across two directions. Normalizing the groups gives the required $b,c$. Put $d=\langle c,Fc\rangle$.

Compress the two matrices to the span of $e_0,b,c$. The reference is $\operatorname{diag}(p,q,d)$. The actual output has eigenvalue $p$ on $u$. On the remaining two directions

$$
k=\sqrt\tau\,e_0-\sqrt r\,v,\qquad
w=\sqrt{1-\rho}\,b-\sqrt\rho\,c
$$

let the output block be $Z$. Since $e_0=\sqrt r\,u+\sqrt\tau\,k$ and its output occupation is $rp+\tau q$, we have $Z_{kk}=q$. There is no assumption on its off-diagonal entry.

Put $a=\ell(p),\,x=\ell(q),\,y=\ell(d)$, $l=\rho x+(1-\rho)y$ and $g=(1-\rho)x+\rho y$. The compression of the reference logit $\operatorname{diag}(a,x,y)$ to $k,w$ is

$$
B'=\begin{pmatrix}
\tau a+rl & -\sqrt{r\rho(1-\rho)}(x-y)\\
-\sqrt{r\rho(1-\rho)}(x-y)&g
\end{pmatrix}.
$$

Shift its first diagonal entry by $\tau(x-a)$ to obtain $C$. The two eigenvalues of $C$ are $x$ and $\tau g+ry$ by its characteristic polynomial. This choice of shift uses the one known entry $Z_{kk}=q$. From compression, (8) and convexity of $\phi$,

$$
\begin{aligned}
S&\ge -h(p)+p(ra+\tau l)+\phi(a)+\phi(x)+\phi(y)
       +\operatorname{tr}[Z B'-h(Z)]\\
 &\ge -h(p)+p(ra+\tau l)+\phi(a)+\phi(y)-\phi(\tau g+ry)-\tau(x-a)q\\
 &\ge \tau\,[p(l-a)-q(x-a)+\phi(y)-\phi(g)].
\end{aligned}
\tag{10}
$$

Take $t=(1+e^g)^{-1}$. Expanding the last bracket as binary divergences gives

$$
D(q\Vert p)+\rho D(p\Vert q)+(1-\rho)D(p\Vert d)
 +\rho D(t\Vert d)+(1-\rho)D(t\Vert q).
$$

Clipping $d,t$ to $[q,p]$ can only decrease it. Inserting the minimum and using (9) proves the lower bound (4) even with partial reflection and arbitrary phases.

### A sequence reaching the bound

Use individual one-mode leads of occupations $p,q,d$. Feed $q$ entirely into 0. Send the $p$ input and a further input of occupation $t$ into the $q,d$ outputs through the same orthogonal splitter as for three leads. Close the network by sending the $d$ input along a chain ending at the $t$ lead. With $n$ edges and equally spaced occupations from $d$ to $t$, this adds $O(1/n)$ entropy because the second derivative of negative binary entropy is bounded on the fixed occupation interval. The map is a permutation followed by one orthogonal splitter, hence unitary. It has $T_{0q}=1$, $T_{q0}=\rho$, zero measured shot noise and no additional contribution to the measured current. The five displayed divergence terms are exactly its entropy apart from the chain. Choosing $p,q,d,t$ before increasing $n$ and shrinking the energy window proves sharpness.

For (5), on $[q,p]\subset(0,1/2]$ the second derivative of negative binary entropy is at least $1/V(p)$. Thus each divergence costs at least the squared difference divided by $2V(p)$. Weighted Cauchy–Schwarz on the three differences $p-d,d-t,t-q$ gives

$$
E_\rho(p,q)\ge\frac{(p-q)^2}{2V(p)}\left(\frac2{1-\rho}+\frac1\rho\right)^{-1}.
$$

Multiplication by $A(p,q)$ proves (5). $\square$

## Numerical constants with reproducible bounds

The endpoint comparison (7) permits $p=1/2$ in the infima. Put $q=(1-v)/2$, $0<v<1$. For $E_\rho$ first minimize over $d$ at fixed $t$. The derivative in $d$ vanishes at $d=(1-\rho)p+\rho t$, the unique minimum. Writing $t=(1-x)/2$, the derivative in $t$ now gives

$$
\operatorname{atanh}x-\rho\operatorname{atanh}(\rho x)
=(1-\rho)\operatorname{atanh}v.
$$

The left side is strictly increasing, with derivative $(1-\rho^2)/[(1-x^2)(1-\rho^2x^2)]$. Its value at $x=v$ exceeds the right side. The derivative of the cost in $t$ changes from negative to positive at the unique solution $0<x<v$, so this is the minimum. Substitution and cancellation using this equation give the two objectives

$$
\begin{aligned}
C_\infty&=\inf_{0<v<1}\frac{1-v^2/2}{v^2}
 \left[v\operatorname{atanh}v+\tfrac{1-\rho}2\log(1-v^2)\right],\\
C_{\rm one}&=\inf_{0<v<1}\frac{1-v^2/2}{v^2}
 \left[v\operatorname{atanh}v+\tfrac12\log\frac{1-x^2}{1-\rho^2x^2}\right].
\end{aligned}
$$

For $\rho=1/2$ the second objective uses $v=(3x-x^3)/2$ by the double-angle formula. The map from $x$ to $v$ increases from 0 to 1. The following enclosures use exact rational certificates.

| Allowed modes in lead 0 | Infimum over all finite networks at $\rho=1/2$ |
|---|---|
| Any number | $0.66048294<C_\infty<0.66048295$ |
| One | $0.73794239<C_{\rm one}<0.73794240$ |

Here is how to verify them. Expand the brackets as $\sum_{n\ge1}w_n T^n$ with $T=v^2$ in the first case and $T=x^2$ in the second. The first series has coefficients $w_n=1/(2n-1)-1/(4n)$. For the second use $\operatorname{atanh}v=2\operatorname{atanh}x-\operatorname{atanh}(x/2)$, giving $w_1=15/8$ and for $n\ge2$

$$
w_n=\frac{4n^2-8n-3+4^{-n}(8n^2+2n+3)}{2n(2n-3)(2n-1)} .
$$

In both series $0<w_n<2$ for $n\ge3$ by these formulas. Define $b(T)=v^2/T$, equal to 1 or $(3-T)^2/4$. With $N=80$ or 36 respectively, for the proposed lower endpoint $c$ the polynomial

$$
(1-Tb(T)/2)\sum_{n=1}^N w_n T^{n-1}-c\,b(T)
$$

is strictly positive on $[0,1]$. The replay verifies positivity by converting to Bernstein coefficients and bisecting intervals until every coefficient is positive, with 10 and 11 final intervals. This works because the Bernstein basis is nonnegative and sums to one. The omitted series terms are positive. For the upper endpoints the replay uses $v=0.84039354$ or $x=0.65061653$ and bounds the omitted terms after division by $T$ by $2T^N/(1-T)$.

For the five-lead comparison combine a swap with a cycle. The successive return occupations are
$$
 (0.49,0.38,0.26,0.16,0.08).
$$ Direct substitution in (2) gives the quoted $0.72606$–$0.72607$ range. It can also be checked using the expansion
$$
 \log z=2\sum_{j\ge0}\frac{y^{2j+1}}{2j+1},\qquad y=\frac{z-1}{z+1},
$$
with a geometric tail bound. A sufficiently narrow positive-width filter still beats the sharp single-mode limit. This is a network at fixed asymmetry with two measured modes.

## Checks, scope and references

Run `python3 check.py` with the standard library. Along with the polynomial bounds, it tests 480 random complex scattering matrices directly from (2), grouping multiple modes in some leads. It evaluates the five-lead example and the long-chain limit. The rational certificates concern the two infima and the five-lead comparison at $\rho=1/2$. The random tests are numerical. `formal/Heatmodes.lean` checks the endpoint identity, noise reduction, shifted characteristic polynomial, weighted square decomposition and double-angle algebra. The matrix and limiting arguments are proved above.

The finite-mode theorem identifies when the existing constant is sharp. It does not compute the exact fixed-$M$ gap for each forbidden denominator. The one-mode envelope is sharp over all finite terminal counts. Both results use stationary noninteracting fermions, elastic unitary scattering and positive net emitted heat. They concern ratios as power can tend to zero, and give no bound on useful cooling at a prescribed nonzero throughput.

* M. Acciai and N. Sobrino, [Thermodynamic uncertainty relations for heat currents in coherent conductors](https://arxiv.org/abs/2612.07836), Eqs. (2), (7), (29)–(39), Fig. 4, Sec. IV and Appendices B–C. Their $c_M(\Lambda_0)$ is (3) with $\rho=1/\Lambda_0$.
* K. Brandner and K. Saito, [Thermodynamic Uncertainty Relations for Coherent Transport](https://arxiv.org/abs/2502.07917) and [Thermodynamic bound on current fluctuations in coherent conductors](https://arxiv.org/abs/2507.01214), especially §2.4 of the latter for narrow-filter saturation of a related particle-current bound.
