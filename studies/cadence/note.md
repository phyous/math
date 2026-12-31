> **Scope of this earlier working note.** Zhang and Cui had the limiting formula, the gap-excess calculation and the evenly spaced value first. Soga studied the moving-window optimum. The contribution retained here is the lower endpoint for triples that stay fixed and exactly which triples attain it. See the [revised paper](paper/paper.tex) and the [review](review.md).

# Three snapshots a day

**Question.** If you must look at a star at the same three times every day, how far apart should they be to avoid repeatedly missing a planet as it passes in front?

In a particular long-survey limit the worst spacing is every eight hours. A schedule with successive gaps of 4, 8 and 12 hours attains the best possible leading miss rate, 12.5% lower. The proposed result covers all fixed triples, including times separated by irrational fractions of a day. There are many ties.

Two cautions matter. A reduction in misses can be small in absolute terms. And a schedule that changes each day did much better in the catalogue test below. The main scheduling result has a direct proof. The connection to the release concerns how quickly the prediction becomes accurate. We also describe a five-day comparison of surveys that tests one quadratic Dirichlet hypothesis, then extend it to the full family of even characters.

## A test using actual periods and durations

We took 3,477 transiting planets from the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/), with reported periods from 1 to 20 days and durations under one day. Each object counts equally. For each one, choose the unknown transit phase uniformly, use a year of 365 days, and ask whether at least three **different transits** contain a snapshot. We integrate over all phases. Getting several snapshots of the same transit counts once.

| Three observations each day | Chance of fewer than three transits |
|---|---:|
| Hour 0, 8, 16 | 0.9124% |
| Hour 0, 4, 12 | 0.7996% |
| Hour 0, 1, 12 | 1.2688% |
| One random time per eight-hour block | 0.3100% |

The first change is **0.1128 percentage points**, or 12.36% of the original misses. The 0, 1, 12 example ties for the best leading rate in the mathematical limit and does worse than even spacing here.

The average conceals a tradeoff. Compared with even spacing, 0, 4, 12 helps 75 planets, hurts 124 and ties for 3,278. Its fewer wins are larger. No single planet reverses the average, but removing the nine largest wins does. The main comparison and catalogue selection were fixed in an internal plan before fetching the table. The nine-planet deletion was a later stress test.

The randomized row uses one recorded seed. Across 24 additional schedules the missed fraction ranged from 0.3025% to 0.3144%. In separate trials adding up to 30 minutes of random variation to each fixed time gave averages of 0.7912% for the even pattern and 0.7171% for the 0, 4, 12 pattern. The advantage of the fixed uneven schedule varied with the period range, falling to 4.82% relative for 1 to 10 days. The extra trials are exploratory.

This is a simulation with catalogue inputs. Known planets reflect the selection effects of past surveys. We held quoted values fixed, assumed an exact repeating orbit, unlimited visibility, no noise, and an instantaneous snapshot. Sampling part of a transit is a weaker requirement than establishing a discovery. Weather, exposure time, signal strength and daylight can dominate actual survey choices.

**Counting check.** For sorted times $t_i$ and duration $D$, a transit start must belong to the union of intervals $[t_i-D,t_i]$. Truncate overlaps on the real line before reducing modulo the period. The multiplicity on that circle counts distinct events. A second implementation kept the orbit labels separately and read the original decimal strings as integers in units of $10^{-11}$ hours. The two calculations agreed within $2\cdot10^{-12}$ on 45,834 fixed-schedule values. We also checked 388 randomized values with a separate labelled sweep.

## The idealized experiment

Use time in days. Put the fixed observation offsets in $H\subset[0,1)$ and repeat at $n+h$ for $0\le n<N$. Fix a transit duration equal to a fraction $w$ of each orbit. Choose the frequency $f$ in cycles per day uniformly on $[w,1]$, independently of the starting phase. This limits the duration to one day. The phase advances by $f$ per day. Write $M_{N,k}$ for the probability of sampling fewer than $k$ distinct transits.

Our proposed sharp bound for any fixed triple of distinct offsets and fixed $k$ is

$$\frac{7}{24}\le \lim_{w\to0,\ Nw\to\infty}\frac{\pi^2}{2}\,Nw M_{N,k}\le\frac13.$$

The times stay fixed while taking the limit. The upper endpoint occurs exactly for equally spaced times. The lower occurs exactly when two offsets are half a day apart and the doubled separation to the third, modulo one, is irrational or has a reduced denominator with an odd prime factor. In particular the ratio of misses for 0, 4, 12 versus 0, 8, 16 tends to $7/8$.

As a finite example use 365 days and $w=1/20$, so the allowed periods are 1 to 20 days. For one required event the miss probabilities are 0.22586% and 0.26270%, respectively. For three events the corresponding rigorous intervals are 0.22397–0.24105% and 0.26103–0.28873%. The intervals use outward rounding and conservative bounds, so the lower endpoint can lie below the single-event value. The ranking survives. A counterexample to extending the ranking to all widths occurs already at 103 days and $w=1/6$, with one-event misses of 0.10950% versus 0.08839%.

## Why narrow bands of periods matter

At a reduced frequency $a/q$, the daily observations repeat after $q$ days. On a circle of length one put marks at $\{ah\}$ for $h\in H$ and call the circular gaps $G_a$. Repeated marks contribute zero gaps. At $a/q$ the actual observation phases repeat this pattern in $q$ cells scaled by $1/q$. For $X=1/w$ write

$$V_q=\frac{1}{q(1-w)}
  \sum_{\substack{1\le a\le q\\(a,q)=1}}^{*}
  \sum_{g\in G_a}(g-qw)_+^2,\qquad u_+=\max(0,u).$$

The star gives half weight at $a=q=1$. Let $L=\lfloor N/k\rfloor$. If $Lw\ge\max(4,k+2)$, we have

$$\sum_{q<X}\frac{V_q}{N}\le M_{N,k}\le\sum_{q<X}\frac{V_q}{N-2kq}.$$

Here is a direct proof. A miss of the $k$-event criterion need not imply an empty block of days when a transit straddles a block boundary. To avoid that problem, first select a **single site** and split its visits into $k$ disjoint blocks of $L$ days. Different visits to that site hit different events, up to phase endpoints. Some block is empty at that site. Dirichlet approximation gives a reduced $a/q$ with $q\le L$ and $|qf-a|\le 1/L$. Set $\delta=f-a/q$. If $q\ge L/2$ the first $q$ visits leave gaps of at most $1/q+q|\delta|\le3/L$, impossible for a miss.

Within each residue class of days modulo $q$ the windows overlap, since the phase step is $q|\delta|\le 1/L$. The union for a block contains the core swept out after dropping at most $q$ days at either end. Consequently an empty block requires $q<X$ and

$$|\delta|\le\frac{1-qw}{q(L-2q)}.$$

The neighborhoods are disjoint by separation of distinct reduced fractions. For example, multiply two radii by $qq'$ and use $q+q'<2X\le L-2X$. The zero frequency neighborhood is outside our interval. All the others fit, except for the half at the right endpoint.

On each neighborhood $kq|\delta|\le w$. For each residue and site the $k$-fold covered region contains an interval of width $w+(N-2kq)|\delta|$, after a common translation. The $k$ visits there sample distinct transits. Conversely the union of all visits in that group fits inside the corresponding interval of width $w+N|\delta|$. These interval covers bound the missed length between sums of triangular functions $(g-qw-qB|\delta|)_+$ with $B=N$ and $B=N-2kq$. Integrating gives the two bounds.

For the exact one-event calculation we keep first and last visit times in each group of coincident phases. At positive detuning the gap closes at the last time of the left group minus the first time of the next group. At negative detuning interchange the groups. The integral on one side is half the squared initial uncovered gap divided by that speed. The program checks the ordering of both endpoint lists by bounding the possible relative shift by $(1-qw)/(N-2q)$. A second method split the frequency axis at all possible interval order changes on nine smaller cases, including the counterexample above. The single-event values agreed to better than $10^{-11}$. The three-event integrals lay inside the stated bounds.

## The sharp constant for all schedules

For a periodic or continuous quasiperiodic function $J$ of the marks, use the primitive-pair average

$$\mathcal{E} J=\zeta(2)\sum_{d\ge1}\frac{\mu(d)}{d^2}
    \lim_{R\to\infty}\frac1R\sum_{b=1}^{R}J(db).$$

Here $\mu$ is the Möbius function. Averages of the needed continuous functions on the orbit closure exist by trigonometric approximation. The formula follows by expanding the coprimality indicator for $a,q$ and averaging over the triangular region $0\le a\le q$. For rational offsets of common denominator $m$ it is just the uniform average over pairs $(a,b)$ modulo $m$ with $\gcd(a,b,m)=1$, using only $a$ to form the marks.

More explicitly, replace $a,q$ by $db,dr$ in $w\sum V_q$. For each $d$ take the Cesàro average over $b$ up to $r$, then the Riemann sum with variable $drw$. Convergence for the positive-part weights is uniform in that variable by their common Lipschitz bound. The absolute contribution for $d$ is bounded by a constant times $1/d^2$. Integrating $(g-u)_+^2$ gives $g^3/3$. Thus

$$\lim Nw M_{N,k}=\frac{2}{\pi^2}C(H),\qquad C(H)=\mathcal{E} \sum_{g\in G_a}g^3.$$

For a nonintegral real separation $t$, write $B(x)=x^2-x+1/6$ on the unit interval and extend periodically. Then $\mathcal{E} B(\{at\})=0$. This follows by the uniformly convergent Fourier series of $B$, or by averaging over multiples of $d$ in the preceding formula. For rational $t$ of denominator $m>1$ the Euler product contains a factor $1-p^2/p^2$ for $p\mid m$. For irrational $t$ the inner average is zero. In particular two distinct sites always give $C=1/2$.

For three sites the gap identity is

$$\sum g^3=1-\frac32\sum g(1-g)+3g_1g_2g_3.$$

The three $g(1-g)$ are the pairwise separations on the circle evaluated by $x(1-x)$. Therefore $C=1/4+3\mathcal{E}(g_1g_2g_3)$. If two times are half a day apart, translate to $H=(0,1/2,t)$. Even $a$ gives zero product. Odd $a$ has primitive-pair weight $2/3$ and product $u(1-u)/8$, with $u=\{2at\}$. Conditioned on odd $a$ the average of $B(u)$ is zero unless $2t$ has denominator a power of two, when it is negative. Indeed for a reduced denominator $b$, averaging $B$ over odd multiples gives $1/(6b^2)$ for odd $b$ and $-1/(3b^2)$ for even $b$. The Möbius average now uses odd $d$ only and any odd prime factor cancels. This proves the claimed lower endpoint and equality criterion in this case.

## Excluding better or worse triples

Here are details of the global argument, including the finite check. For a rational number of reduced denominator $b$ put

$$R(t)=\prod_{p^e\parallel b}(-p^{2-4e}),$$

with value 1 on integers and 0 on irrationals. The periodic Bernoulli polynomial $B_4$ has primitive-pair mean $-R(t)/30$ on $\{at\}$. For each prime power dividing $b$ the factor is $p^{-4e}(1-p^2)/(1-p^{-2})$, by the same averaging as for $B$.

Write the three offsets as a vector $h$. For a primitive nonzero integer triple $\nu$ of sum zero, counted once up to overall sign, let $H_\nu$ be its largest absolute entry. Define

$$W_\nu=\mathbf{1}_{H_\nu=1}+\frac13\sum_{\substack{i<j\\\nu_i\nu_j\ne0}}\frac{1}{\nu_i^2\nu_j^2}.$$

Then the exact expansion is

$$40(C-3/10)=\sum_{\nu} W_\nu R(\nu\cdot h).$$

To verify it put $v_i=g_i(1-g_i)$. The product of gaps equals $(\sum v_i)^2/4-\sum v_i^2/2$. Use $v_i=1/6-B$ at each pair difference, and the identity

$$B^2=B_4+B/3+1/180.$$

For a cross term expand the two copies of $B$ using Fourier coefficients $1/(2\pi^2 n^2)$ for nonzero $n$. Group multiples of each primitive direction up to sign. The mean uses the identity

$$\sum_{k\ge1}\mathcal{E}\cos(2\pi ka\,\nu\cdot h)/k^4=\zeta(4)R(\nu\cdot h).$$

This gives the displayed weights. The total weight is $3+2\zeta(2)^2/\zeta(4)=8$.

Let $d_\nu$ be the denominator of $\nu\cdot h$, infinite for irrational values. If there are two different directions with finite denominators, the offsets after translation have finite common denominator $m$ and

$$m\le H_\nu d_\nu\, H_\eta d_\eta.$$

Indeed solve for the differences to the first offset using the other two coordinates of each direction. The determinant has absolute value at most $H_\nu H_\eta$, by checking the six vertices of the unit hexagon $\max(|x|,|y|,|x+y|)\le1$. Two distinct directions give nonzero determinant.

Let $W_j$ be the sum at height $j$. We have $W_1=4$. At larger heights, listing the triple $(a,j-a,-j)$ and the three positions of its negative entry gives

$$W_j=\sum_{\substack{1\le a<j\\(a,j)=1}}\left(\frac{1}{a^2(j-a)^2}+\frac{2}{a^2j^2}\right).$$

Set $T(n)=\sum_{j\ge1}W_j\min(1/4,j^2/n^2)$. This is an exact finite calculation by subtracting the low heights from $8/4$. The negative part of each $R$ is at most $\min(1/4,1/d_\nu^2)$ and its positive part is at most $\min(1,1/d_\nu^2)$.

- For the lower bound, exclude the already treated half-day case. Any individual negative weighted contribution has magnitude at most $4/27$ at height one or $1/8$ at greater heights. If all products $H_\nu d_\nu$ are at least 18 then total negative magnitude is at most $T(18)<1/3$. Otherwise one product is at most 17. For $m\ge544$ or for irrational offsets all others are at least 32, so the negative magnitude is at most $4/27+T(32)<1/3$.
- For the upper bound, one positive contribution is at most $1/2$, since distinct sites exclude integral separation at height one. If all products are at least 9 the total is at most $4T(18)<4/3$. Otherwise all but one are at least 14 for the same large denominators and the total is at most $1/2+4T(28)<4/3$.

For reduced common denominators 3 through 543, we used integer arithmetic on all 3,710,850 distinct sorted triples of positive gaps. Cyclic translation and reversal generate every permutation of three gaps. For each residue $a$ its weight is the number of $b$ with $\gcd(a,b,m)=1$. The code compares the weighted cube sums directly with $7/24$ and $1/3$, and checks equality in exactly the cases stated above. A separate enumeration through 32 uses the product of gaps. The evidence includes the extrema and number of ties at every denominator.

## What the release would add

Take the full frequency range $[0,1]$ and one required transit. Let $S_H(w)$ be the long-survey limit of $N$ times the miss probability. This means including the half-weight zero frequency in the sum of $V_q$ and removing its conditioning factor $1/(1-w)$. The restricted quantity for any fixed $k$ follows by subtracting $(1-w)^2/2$ and dividing by $1-w$.

For any fixed rational schedule with denominator $m$, the generalized Riemann hypothesis for even Dirichlet characters modulo $m$ would give

$$S_H(w)=\frac{2C(H)}{\pi^2 w}+B_H+O_{H,\epsilon}(w^{1/2-\epsilon}).$$

For the 4, 8, 12 and the even schedules $B_H=0$ and ordinary RH suffices. Here and in the next comparison the hypothesis is the classical degree-one interpretation of the [standard Riemann clause in the release](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637). These are longstanding conjectures. Our project neither verifies the source formalization nor establishes these hypotheses.

For detail, put $z=s+1$ and $\ell(a)=\sum_{g\in G_a}g^{s+2}$, with positive gaps only. The Mellin transform in $w$ is $2/[s(s+1)(s+2)]$ times

$$\sum_{d\ge1}\frac{\mu(d)}{d^z}\sum_{r\ge1}\frac{1}{r^z}
\sum_{b=0}^{r}{}^{*}\ell(db).$$

Both endpoints have weight one half. This follows from the triangle integrals and Möbius inversion for $\Re s>1$. The inner sum is its period mean times $r$, plus an odd periodic function of $r$ by the evenness of $\ell$. The mean depends only on $\gcd(d,m)$. For squarefree $d$ write $d=e u$, $e=\gcd(d,m)$, so $(u,m)=1$. Expanding the dependence on $u$ in even characters yields reciprocals of $L(z,\chi)$, with finite factors. The mean term contributes $\zeta(z-1)$ and the periodic term is a combination of Hurwitz zetas of zero average. The pole at $s=1$ has the coefficient already found by averaging. The possible residue at $s=0$ defines $B_H$. With only principal even characters the reciprocal pole of zeta gives a zero here and the residue vanishes.

Shift to $\Re s=-1/2+\epsilon$. Under the hypothesis, the reciprocal bounds there are $O_\epsilon((1+|\Im s|)^\epsilon)$ for fixed modulus, by the usual Littlewood bound to the right of the critical line. The shifted zeta term grows at most linearly up to an arbitrarily small power, and the periodic terms satisfy the usual fixed-modulus convexity bounds. The denominator is cubic, so the shift needs no sum over zeros. This proves the estimate.

## Two fixed observing plans and one Riemann hypothesis

The following is a separate mathematical experiment. It uses the very same planet population for both schedules. Choose orbital frequency $f$ on $[0,1]$ cycles per day with density $3(1-f)^2$, the law of the smallest of three independent uniform draws. This favors longer periods. Use a uniform phase and the same fraction $w$ of each orbit in transit. We count just one hit.

Observe twice per five-day block. Both plans start at day zero. In plan A return on day one, in B return on day two. Repeat for $N$ blocks. Let $D(w)$ be the limit of $N$ times the difference in miss probabilities, A minus B. Write $\chi(1),\dots,\chi(5)=1,-1,-1,1,0$ and repeat periodically.

We propose that the following estimate, for every $\epsilon>0$, is **equivalent** to the Riemann hypothesis for the quadratic Dirichlet function of conductor five.

$$D(w)=\frac{48\,\zeta(2)}{3125\,L(1,\chi)}+O_\epsilon(w^{1/2-\epsilon}).\tag{1}$$

The leading term is about 0.05870. For example at $w=1/250000$ we obtain 0.058698 for the long-survey contrast. These are scaled differences. They are not the chances of missing a planet. The test concerns the rate of approach over arbitrarily small widths, beyond what finite data can establish.

### The proof for five-day blocks

Use frequency $5f$ in units of blocks. At a reduced resonance $a/q$ the marks for plan A are $0,\{a/5\}$, and for plan B they are $0,\{2a/5\}$. For $v_+=\max(v,0)$ put

$$K(y)=(4/5-y)_+^2+(1/5-y)_+^2-(3/5-y)_+^2-(2/5-y)_+^2.$$

The difference of the two gap sums is exactly $\chi(a)K(qw)$. In the long-survey limit the triangular gap integrals can be multiplied by the frequency density at the center of each triangle by continuity. The endpoint resonances cancel. Thus

$$D(w)=\frac3{125}\sum_{q\ge1}\frac{K(qw)}q
 \sum_{\substack{1\le a\le5q\\(a,q)=1}}\chi(a)(5-a/q)^2.$$

The constant and first moments of $\chi$ over a period vanish. The second moment is 4. Applying Möbius inversion to the inner sum leaves

$$D(w)=\frac{12}{125}\sum_{q\ge1}\frac{K(qw)}{q^2}
 \sum_{d\mid q}d\,\mu(d)\chi(d).\tag{2}$$

Indeed for $q=dr$ and $a=dk$ the unrestricted sum over $k$ gives $4/r$ times $\chi(d)$. A uniform or linear frequency density makes the entire contrast vanish. More generally, among quadratic densities only the coefficient of $f^2$ contributes.

Put $t=s+2$ and $H(s)=4^t+1-3^t-2^t$. The Mellin transform of (2) for $\Re s>1$ is

$$\frac{24\,H(s)}{125\cdot 5^{s+2}s(s+1)(s+2)}
 \frac{\zeta(s+2)}{L(s+1,\chi)}.\tag{3}$$

Under the hypothesis the previous contour shift applies. The only crossed pole is at zero and its residue gives (1). The leading constant itself follows without the hypothesis. The prime number theorem in fixed progressions with its classical exponential error gives $\sum_{d\ge1}\mu(d)\chi(d)/d=1/L(1,\chi)$. In (2), write $q=dr$ and sum in $d$ first. The total variation of $K(drw)$ in $d$ is uniformly bounded, so summation by parts and then the convergent outer sum $\sum 1/r^2$ give the stated constant.

Conversely the asserted rate, after subtracting the constant at zero, makes (3) holomorphic in $-1/2<\Re s<0$. The argument of the zeta numerator has real part greater than one. To check the other numerator, put $u=\Re t$ and $v=2^t$. Completing the square in $\cos(\operatorname{arg} v)$ gives

$$|v^2-v+1|^2\ge\frac34(|v|^2-1)^2.$$

Since $\sqrt3(4^u-1)/2>3^u$ for $u\ge3/2$, it follows that $H(s)\ne0$ there. Hence no zero of the denominator can hide in this strip. The functional equation gives the other half of the assertion.

## How much can other block lengths test?

In the same fixed population, take **all** integer block lengths $m\ge1$. Observe on day zero and on day $b$ of each block, $0\le b<m$, with $b=0$ meaning just one observation. Let $S_{m,b}(w)$ be the limit of $N$ times the one-event miss probability, using $N$ blocks. Allow a constant $B_{m,b}$ given by the residue below.

We propose that the following rates for the entire collection, with no uniformity required in $m,b$ and for every $\epsilon>0$, are equivalent to the generalized Riemann hypothesis for **all even Dirichlet characters**.

$$S_{m,b}(w)=\frac{1+\mathbf{1}_{b=0}}{\pi^2 w}+B_{m,b}+O_{m,b,\epsilon}(w^{1/2-\epsilon}).\tag{4}$$

### Forward implication

For $z=s+1$ put $h_s(x)=\{x\}^{s+2}+(1-\{x\})^{s+2}$. The same triangle integral shows that the Mellin transform is $2D_{m,b}(s)/(s(s+1)(s+2))$ with

$$D_{m,b}(s)=\sum_{q\ge1}q^{-z}
 \sum_{\substack{0\le a\le mq\\(a,q)=1}}^*
 \frac3m(1-a/(mq))^2 h_s(ab/m).$$

The star denotes half weight on endpoints. Removing coprimality with $q=dr$ and $a=dk$ gives

$$D_{m,b}(s)=\sum_{d\ge1}\frac{\mu(d)}{d^z}
 [A_d(s)\zeta(s)+C_d(s)\zeta(s+2)],\tag{5}$$

where the coefficients are

$$A_d=\frac1m\sum_{j=0}^{m-1} h_s(jdb/m),\qquad
 C_d=\frac3m\sum_{j=0}^{m-1} B(j/m) h_s(jdb/m).$$

Here $B$ is the second Bernoulli polynomial used earlier. Indeed, for $k\equiv j\bmod m$ the sum of $(1-k/(mr))^2$ over that class with endpoint weights is

$$r/3+1/2-j/m-\mathbf{1}_{j=0}/2+B(j/m)/r.$$

The middle terms cancel by symmetry. The $A_d$ depend only on the common factors of $d,m$ and $C_d$ are even and periodic in $d$. The earlier finite character decomposition therefore applies. The pole at one has the stated coefficient by the two-site gap identity. Define $B_{m,b}$ as the residue of the whole Mellin transform at zero, which is finite unconditionally. Shifting the contour gives (4).

### Preventing cancellation

For $m=1$ we get $D_{1,0}(s)=(\zeta(s)+\zeta(s+2)/2)/\zeta(s+1)$. At a hypothetical off-line zero $z$ on the right, $|\Im z|>3\cdot 10^{12}$ by [Platt and Trudgian, Theorem 1](https://arxiv.org/abs/2004.09765). At that height the functional equation and [Leong, Corollary 4](https://arxiv.org/abs/2405.04869) give

$$|\zeta(s)|\ge\frac{\sqrt{|\Im z|/(4\pi)}}{30.812\log|\Im z|}>500.$$

Indeed the functional equation factor has modulus at least $\sqrt{|\Im z|/(4\pi)}$ in this real strip by the uniform Stirling bound, or by logarithmic differentiation from real part zero. In the latter argument $\Re\psi(1-s)\ge\log\lfloor|\Im z|\rfloor-2$ by the first $\lfloor|\Im z|\rfloor$ terms of the digamma series and a nonnegative tail. This bound makes the logarithmic derivative in the real direction negative. Meanwhile $|\zeta(s+2)|\le\zeta(3/2)<3$. So (4) rules out such a zero.

For a nonprincipal primitive even character $\chi$ of conductor $c$, set

$$U=\sum_{k=1}^c k^2\chi(k),\qquad
 K_l=\sum_{b\bmod cl}\overline{\chi}(b)h_s(b/(cl)).$$

Here $U\ne0$ by the Fourier series of $B$ and the Gauss sum, since $L(2,\overline{\chi})\ne0$. Project $D_{m,b}$ over $b$ with weights $\overline{\chi}(b)$. When $m=c$, this gives

$$\frac{3 U K_1}{c^3}\frac{\zeta(z+1)}{L(z,\chi)}.$$

As in (2), the sum of the character times the quadratic weight over complete periods uses only its second moment. At a putative zero with $1/2<\Re z<1$ this rules out cancellation unless $K_1=0$.

Take $m=cl$ with a prime $l\nmid c$. For a numerator $a$, summation over $b$ gives $\chi(a)K_l$ if $l\nmid a$ and $l\chi(a/l)K_1$ otherwise. Both expressions vanish when $a$ shares a prime with $c$, by primitivity and the sum over fibers. At general $s$ the projection becomes

$$\frac{3 U \zeta(z+1)}{m^3 L(z,\chi)}
 \left[lK_l+(lK_1-\chi(l)K_l)\,l^2
 \frac{1-l^{-z-1}}{1-\chi(l)l^{-z}}\right].\tag{6}$$

Indeed using $\chi(a)K_l$ unrestricted gives the first term. Correcting at $a=la'$ needs $l\nmid q$, so Möbius inversion omits the Euler factors at $l$ in both series. Rescaling the quadratic weight gives $l^2$.

If $K_1=0$ at our zero, the bracket is $lK_l(1-l\chi(l))/(1-\chi(l)l^{-z})$. At the fixed $s$ in question,

$$K_l\sim\frac{\tau(\overline{\chi})(s+2)L(2,\chi)}{\pi^2 l}.$$

To see this, two integrations by parts give Fourier coefficient $2(s+2)/(2\pi n)^2+o(n^{-2})$ for $h_s$ at nonzero index $n$ tending to infinity. Its second derivative inside a period is integrable. Summing over the repeated character retains the indices divisible by $l$ and gives the displayed nonzero coefficient by the primitive Gauss sum. Thus (6) has a pole for all sufficiently large such primes. This contradicts the holomorphy implied by (4) after removing the two elementary terms. The primitive cases suffice, since imprimitive factors have their extra zeros on $\Re z=0$.

### Checks on the comparison

The direct sum over both five-day layouts and all reduced frequencies agreed with (2) for twelve widths in exact arithmetic. We checked the moment reductions through denominator 400. A separate integration used the actual ordering of transit boundaries in finite surveys of 4 to 128 blocks. It included the control with uniform frequencies. Finally, we compared 950 coefficients in the projection identity at conductors 5, 7, 8, 9 and 12, including complex characters. These exercises would catch a sign or scale error in the proposed arithmetic correspondence. They cannot establish a hypothesis about all zeros.

## Can catalogue errors reverse the ranking?

Yes. In a separate adversarial check on the 3,477 objects, the average advantage of 0, 4, 12 over 0, 8, 16 survives any allowed adjustment of **32 objects**. A specific set of **33** reverses it. This minimum is exact in the error model below. The changes were picked to hurt one schedule. We do not assign probabilities to them.

The input is a second NASA table query with the same rows and the same central values. We used each reported lower and upper error as an allowed deviation, holding a component fixed if either error was missing. Three negative lower bounds for duration were clipped to zero. A quoted error of zero stays zero. We allowed period and duration to vary separately for each object. This rectangular uncertainty model ignores correlations. It supplies a stress test of the catalogue calculation.

Define the advantage as the average missed fraction with even spacing minus that with uneven spacing, in **percentage points**. At catalogue values it is $+0.11277$. The following extrema are rounded.

| Allowed changes | Minimum | Maximum | Fewest objects for reversal |
|---|---:|---:|---:|
| Period only | +0.04834 | +0.19302 | Impossible |
| Duration only | -0.00076 | +0.21656 | 176 |
| Both | -0.06930 | +0.30705 | 33 |

The worst 32 changes leave an advantage of $+0.000265$ points. At 33 it is $-0.001141$. All 33 witness durations are positive. Restricting adjustments to the 3,093 objects with complete error fields while keeping the others in the average requires 41 changes. Using only those 3,093 in the average reduces it to 21.

There is also a common scale threshold. Shrink all allowed deviations, after clipping, by a factor $u$. At $u=0.65186$ every assignment still favors the uneven schedule. At $u=0.65187$ there is a reversing assignment. We certified the first value using boxes rounded outwards and the second using boxes rounded inwards. The two tests answer distinct questions about how many inputs need to change and how far each is allowed to move.

### Why the finite search suffices

Use hours. Denote the period by $P$ and duration by $D$. For snapshot $t_i$ the event with integer index $k$ is seen when its starting phase lies in

$$[t_i-kP-D,\ t_i-kP]\cap[0,P].$$

Here $-1\le k\le364$ and $D<P$. Fixing the order of these endpoints and the two phase boundaries makes the length on which fewer than three distinct indices occur an affine function of $(P,D)$. The difference of the two missed fractions is this kind of affine expression divided by $P$. On any segment its value is a positive weighted average of its endpoint values. A maximum and minimum occur at vertices of the resulting subdivision, including degenerate cases by continuity.

All visit times are multiples of four hours. Changes of order occur only along lines $nP=4j$ or $D=4j-nP$ for integers $n,j$. We can take $|n|\le366$ and $|j|\le2190$. At an interior intersection the period is $4j/n$ with doubled index bounds. At the edges also include intersections with the duration limits and the period endpoints. The same rule with one coordinate fixed gives the one-variable tests.

Our first implementation enumerated 196,076 rational period choices across the sample. At each one we sorted the visit phases and considered each intervening gap. From its left endpoint $x$ to its right endpoint $y$, let $z$ be the phase of the third **distinct** cycle encountered moving forward through the visits starting at $y$. At a wrap, add $P$ to the folded phase and subtract one from that visit's cycle number. The missed length on the gap is

$$(z-x-D)_+-(z-y-D)_+.$$

This gives all relevant duration breakpoints at that period. We evaluated 592,049 combinations, including nominal values. A second program enumerated vertices by time differences and explicitly tracked integer event labels. For 3,185 objects simple inner and outer interval bounds already certify a zero difference throughout the box. These bounds take intersections or unions of each visit window over the rectangle in units of $P$ before folding. The second program examined 118,241 combinations including the nominal checks for those objects.

The two methods agreed exactly on all 20,862 extrema. The inputs use integer units of $10^{-11}$ hours and exact rational scaling at vertices. Since the per-object contributions add and all boxes are independent, sorting each object's largest possible reduction in advantage gives the exact minimum number of changes. The companion file **reversal.csv** gives the explicit 33-object example, including its rational coordinates.

## Scope and sources

- [Von Braun, Kane and Ciardi](https://arxiv.org/abs/0907.1614), [Beatty and Gaudi](https://arxiv.org/abs/0804.1150) and [Burke and McCullough](https://arxiv.org/abs/1406.6381) treat transit survey windows and statistical completeness. Here we isolate repetitions caused by exact timing, derive a leading optimization over triples and give a separate character test.
- [Bunimovich and Dettmann](https://arxiv.org/abs/math/0603373) related circular escape to characters, and [Dettmann](https://arxiv.org/abs/1103.1225) analyzed horizons in the Lorentz gas. In our schedule the shifts depend on the unknown frequency. The arithmetic of the gaps therefore depends on the numerator of the nearby resonance. This distinction matters in the comparison above.
- The data snapshot uses the [composite table and documented units](https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html) retrieved 30 December 2026. The query, audit and exact integer comparisons are in the download. We also include the earlier comparison under an exponential distribution, which is separate from the fixed five-day test. This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.

All work here is an internal proposal. The literature search was targeted. Correctness and priority remain open to independent review.
