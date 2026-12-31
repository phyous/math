## Abstract

For a spherical Newtonian fluid with nonincreasing density, the normalized moment $q=5I/(2MR^2)$ and static quadrupolar potential Love number $k_2$ obey sharp constraints. Existing work gives the full feasible interval for $q\le35/39$ and a universal rigidity bound. We determine the remaining curve for $35/39<q<1$. The minimum response in the sense of an infimum comes from a singular $r^{-2/3}$ interior, a density drop and a uniform outer layer. Its parameters follow from one quadratic and one monotone scalar inversion. A comparison function retaining the local density fraction proves optimality against arbitrary admissible profiles. Just across the transition the normalized rigidity ceiling drops by $(49\sqrt3/192)(q-35/39)^{5/2}$ to leading order.

## The missing part of the tidal constraint

A planet with much of its mass near the center has a smaller moment of inertia. Its tide also depends on how the mass is distributed. Which pairs of values are possible without choosing a specific composition?

Take a spherical reference body of radius $R$, total mass $M$, and axial moment $I$. Its radial density is positive inside, nonincreasing outwards, bounded with a positive central limit and piecewise continuously differentiable up to one-sided endpoints on a finite partition. Downward jumps and a final jump to vacuum are permitted. We use the Newtonian linear equilibrium tide, with no elastic or frequency-dependent response. Write
$$
 q=\frac{5I}{2MR^2},\qquad z=\frac1{1+k_2},\qquad
 g=\frac{3q^{5/2}}{2k_2},\qquad
 a=\frac{35}{39},\quad h=\frac79,\quad C=\frac{21}{16}a^{5/2}.
$$
The homogeneous sphere has $q=1$, $k_2=3/2$. Ragazzo [1] showed $g\le C$ and asked about sharpness. The public manuscript [2, §§7–8] gives a matched-core resolution and the full interval at $q\le a$. Zhang and Cui [3] treat finite layer budgets and a density cap. We address the remaining fixed-moment problem above $a$.

**Theorem.** For $a<q<1$ the attainable potential Love numbers are precisely
$$
 \boxed{\quad \frac{1-Z_*(q)}{Z_*(q)}<k_2<\frac{3q}{5-3q}.\quad}
$$
The upper endpoint is known [1]. The lower endpoint uses the algebraic curve defined below. Equivalently the rigidity supremum
$$
 \Gamma(q)=\frac32 q^{5/2}\frac{Z_*(q)}{1-Z_*(q)}
$$
is strictly decreasing from $C$ to $1$ and satisfies
$$
 C-\Gamma(q)=\frac{49\sqrt3}{192}(q-a)^{5/2}
              +O((q-a)^3)\qquad(q\downarrow a).
$$
Thus using $C$ above $a$ gives a strictly weaker test for proposed interiors. For $q\le a$ the known lower endpoint is $3q^{5/2}/(2C)$. Its limiting value at $a$ is $8/7$.

## Computing the new curve

Choose $0<w<1$. Think of $w$ as the radius of the interior divided by the outer radius. Let $u$ denote the outer layer density divided by the mean density inside the interface. Define
$$
 \begin{aligned}
 D&=u+(1-u)w^3,& N&=39u+(35-39u)w^5,\\
 E&=7+9u+(8-9u)w^5,& T&=5D(7+9u)-3uE,\\
 Q&=N/(39D),& F&=u/D,\qquad Z=T/(5DE).
 \end{aligned}
$$
We specify $u=u_0(w)$ as the unique root in $(0,h)$ of
$R(w,u)=R_0(w)+R_1(w)u+R_2(w)u^2=0$.
Here are the coefficients of each power of $w$.

| Power | $R_0$ | $R_1$ | $R_2$ |
|---:|---:|---:|---:|
| 0 | $-147$ | $402$ | $-243$ |
| 1 | $-441$ | $1206$ | $-729$ |
| 2 | $-882$ | $1712$ | $-783$ |
| 3 | $-690$ | $1140$ | $-405$ |
| 4 | $135$ | $-510$ | $405$ |
| 5 | $557$ | $-1322$ | $783$ |
| 6 | $576$ | $-1296$ | $729$ |
| 7 | $192$ | $-432$ | $243$ |

The function $q_0(w)=Q(w,u_0(w))$ decreases strictly from $1$ to $a$. Solve $q_0(w)=q$, then set
$$
 Z_*(q)=Z(w,u_0(w)),\qquad f_*(q)=F(w,u_0(w)).
$$
For example the values below use the interface radius as the independent variable.

| $w$ | $u_0$ | $q$ | $\inf k_2$ | $\sup g$ |
|---:|---:|---:|---:|---:|
| 0.25 | 0.59680226 | 0.99004086 | 1.46268969 | 1.00016548 |
| 0.50 | 0.67524963 | 0.95299185 | 1.32855490 | 1.00100148 |
| 0.75 | 0.73679668 | 0.91399457 | 1.19632887 | 1.00138185 |
| 0.95 | 0.77098597 | 0.89816747 | 1.14518767 | 1.00140073 |

## Forward equations and the uniform shell

Use the same letters $q,z$ for a body truncated at $r$. Write $m(r)$ for its mass, $f=4\pi r^3\rho(r)/(3m(r))$ and a dot for differentiation in $\log r$. The moment formula and Clairaut–Radau equations are [1, Eqs. (4.111)–(4.113)]
$$
 q=\frac{5}{3m(r)r^2}\int_0^r t^2\,dm(t),\quad
 \dot q=X(q,f)=5f-(3f+2)q,\quad
 \dot z=Y(z,f)=5z(1-z)+\frac{6f}{5}(1-5z).
$$
The central limits are $q=f=1,z=2/5$. The last variable is $(2+\eta)/5$ in the usual Radau notation and stays in $[2/5,1)$. Both $q,z$ are continuous through density jumps. Monotonicity implies
$$
 0<f\le q\le1,\qquad \dot f\le3f(1-f)
$$
between jumps, and $f$ can jump only downwards. Indeed the constant component at density $\rho(r)$ contributes exactly $f$ to $q$ and the remaining mass has nonnegative inertia. Also $m(t)/m(r)\ge(t/r)^3$ for $t\le r$, giving $q\le1$ by integration by parts. At a nonuniform truncation $f<q<1$. At a uniform truncation $q=1$ even if one takes the post-jump $f$.

A singular interior proportional to $r^{-2/3}$ has $q=a,f=h$ and constant solution $z=7/15$. Its use as a limit of regular profiles will be justified below. Add a constant-density layer with $0<u<h$. Within this layer $\dot f=3f(1-f)$ and $v=z+3f/5$ satisfies $\dot v=5v(1-v)$. Just after the density drop $v=(7+9u)/15$. At the outer surface $v=(7+9u)/E$. Direct moment integration gives $q=Q,f=F$, hence $z=Z$. This derives the three functions above without an optimality assumption.

## Algebra certifying the curve

The following signs are used globally. We give an exact finite certificate to keep large polynomial expansions reproducible. Differentiate in the parameter coordinates $(u,w)$ and use subscripts $q,f$ for derivatives in the image coordinates $(Q,F)$. Direct differentiation gives
$$
 \begin{aligned}
 Q_u&=\frac{w^3(1-w)(4w^4+4w^3+4w^2+39w+39)}{39D^2}>0,\\
 Q_u F_w-Q_w F_u&=\frac{10w^7(9u-7)}{39D^3}<0,\\
 Z_q&=-156D/E^2,\qquad Z_f=(1-w)^3R(w,u)/(5E^2).
 \end{aligned}
$$
All statements in this section use $0<w<1$. The derivative $R_u$ is positive throughout $0\le u\le h$, while $R(w,0)<0<R(w,h)$. Thus the root $u_0$ exists, is unique and depends analytically on $w$. It tends at $w=0$ to a positive root and at $w=1$ to $h$ since $R(1,u)=100(9u-7)$. Hence $q_0$ tends to $1,a$ respectively.

Define the integer polynomials
$$
 \begin{aligned}
 P&=(N_wD-ND_w)R_u-(N_uD-ND_u)R_w,\\
 A&=40ND^2-T(5DE-T).
 \end{aligned}
$$
The resultants in $u$ of $R$ with $P$ and with $A$ are both nonzero on $0<w<1$. The first gives $q_0'(w)=P/(39D^2 R_u)\ne0$ on the root, so the endpoint limits force strict decrease. The second gives
$$
 -2q Z_*'(q)-5Z_*(q)(1-Z_*(q))
 =\frac{A}{5D^2 E^2}\ne0.
$$
Indeed $Z_*'=Z_q$ because $Z_f=0$ on the root. The left side equals $-2q Z_*(1-Z_*)\Gamma'/\Gamma$. As $w$ goes from zero to one, $Z$ on the root tends from $2/5$ to $7/15$. Thus $\Gamma$ has limits $1$ at $q=1$ and $C>1$ at $q=a$. Its derivative never vanishes, so $\Gamma'<0$ and the displayed left side is **positive**.

### Sign certificate

For a polynomial $p(w)=\sum_i p_i w^i$ of degree $d$, compute
$$
 c_j=\sum_{i\le j}p_i\binom{d-i}{j-i},\qquad 0\le j\le d.
$$
These are the coefficients of $(1+t)^d p(t/(1+t))$. If all nonzero coefficients have the indicated sign, it holds on $0<w<1$. The replay forms both resultants as determinants of the Sylvester matrices with descending powers of $u$, the $R$ rows first. Exact outputs are as follows.

| Polynomial | Degree | Nonzero coefficients | Sign |
|:---|---:|---:|:---|
| $R(w,0)$ | 7 | 8 | negative |
| $R(w,h)$ | 7 | 7 | positive |
| $R_u(w,0)$ | 7 | 8 | positive |
| $R_u(w,h)$ | 7 | 8 | positive |
| $\operatorname{Res}_u(R,P)$ | 47 | 40 | negative |
| $\operatorname{Res}_u(R,A)$ | 50 | 40 | negative |

Linearity of $R_u$ in $u$ handles the interval between its two tests. The certificate also checks the cleared derivative identities by integer polynomial arithmetic.

## The global comparison

Optimizing among the displayed shell models alone would not establish the theorem. A competing interior can have arbitrary smooth gradients and downward jumps. To compare them we keep the state $f$ as well as $q$.

**Constructing a barrier.** For fixed $q$ start with the shell curve given by $Q(w,u)=q$ and increase $w$ from zero. On this curve $F$ decreases strictly by the Jacobian identity. Its starting limit is $q$, since
$$
 u=\frac{qw^3-aw^5}{1-w^5-q(1-w^3)}.
$$
The part used to define $B(q,f)$ is as follows.

* For $q<a$, use $0<w<\sqrt{q/a}$. This takes $F$ from $q$ down to zero. Set $B(q,F)=Z$.
* For $q=a$, use $0<w<1$. This takes $F$ from $a$ down to $h$ by the formula for $u$ and its limit at $1$. Set $B(a,F)=Z$, extending by $7/15$ for $f\le h$.
* For $a<q<1$, stop at the unique $w$ with $q_0(w)=q$. Set $B(q,F)=Z$ on this part and $B(q,f)=Z_*(q)$ for $f\le f_*(q)$.
* At $q=1$ set $B=2/5$.

To verify the stated ranges, at earlier $w$ one has $aw^2<q<q_0(w)$, so $0<u<u_0(w)<h$ by $Q_u>0$. Thus $B_f<0$ on the open shell part and $B_f=0$ on the constant extension. In particular $B$ cannot decrease when the density jumps downwards.

The two definitions have matching derivatives at $f=f_*(q)$ by $Z_f=0$. At $q=a$, $f\le h$, a shell point approaching that part must have $w\to1$ by the strict ranges just proved. Then $D\to1,E\to15$, $B\to7/15$, $B_q\to-156/225$ and $B_f\to0$. The extension from above has the same limits. Near $q=1$ both parts give $B\to2/5$, since the retained shell segment has $w\to0$ and $F\ge f_*(q)\to1$. The partial derivatives on each open part are bounded by their explicit formulas. These matching limits justify piecewise chain rules, including contact with the seams, or equivalently the continuous first derivative on the interior $0<f<q<1$.

**Comparison inequality.** On the shell part, varying the outer radius with the inner body and layer density fixed gives
$$
 B_q X(q,f)+B_f\,3f(1-f)=Y(B,f).
$$
Since $B_f\le0$ and actual $\dot f\le3f(1-f)$, the actual derivative of $B$ is at least $Y(B,f)$. On the constant extension in $f$ for $q>a$, the difference
$$
 Z_*'(q)X(q,f)-Y(Z_*(q),f)
$$
is affine in $f$. It vanishes at $f=f_*(q)$ by the shell identity. At $f=0$ it is strictly positive by the resultant argument. Hence the same comparison holds, strictly for $f<f_*(q)$. At $q=a$ the limiting inequality suffices.

For any profile $z-B$ therefore has no upward jumps and satisfies
$$
 (z-B)^{\displaystyle\cdot}\le [5-5(z+B)-6f](z-B).
$$
The coefficient tends to $-5$ at the center, where $z-B\to0$. Integrate from $\log r\to-\infty$, or start at the end of a uniform core, to conclude $z\le B$ everywhere. At a zero surface-density limit take the interior limit of the inequality.

**Strictness.** For $q>a$, $X(q,f_*(q))>0$. Indeed on any shell trajectory starting at $q=a$, $u<h$, the moving equilibrium $5f/(3f+2)$ increases strictly outwards. Subtracting it from the actual $q$ gives a variable with strictly negative derivative at every zero and initially positive value. Before the crossing $q$ decreases from $a$. Whenever the trajectory reaches $q>a$ it must therefore be increasing. Also $X$ is increasing in $f$. For a regular body ending in $a<q<1$, the moment had to decrease from one on some set of positive logarithmic length with $q>a$. There $f<f_*(q)$ and the comparison is strict. Integration preserves a strict deficit at the surface. Thus $z<Z_*(q)$ for all admissible profiles.

## Sharpness and the other endpoint

It remains to approach the singular interior with the **same** mass and moment. We use the two-moment matching method of [2, §7.3] with a rational interface. In unit interior coordinates, replace $r^{-2/3}$ inside $e$ by two constant layers with values
$$
 \rho(r)=
 \begin{cases}
 (229/91)e^{-2/3},&0\le r<e/2,\\
 (101/91)e^{-2/3},&e/2\le r<e .
 \end{cases}
$$
Write $d=229/91$, $l=101/91$. The equations $l+(d-l)/8=9/7$ and $l+(d-l)/32=15/13$ match scaled mass and inertia exactly. Thus from $e$ to one $q=a,f=h$. The uniform transfer for $v$ followed by $\dot z=-5(z-7/15)(z+2/5)$ gives
$$
 \frac{7/15-z(1)}{z(1)+2/5}=\frac{21}{130616} e^{13/3}.
$$
In particular $z(1)\to7/15$. Scale this interior to radius $w$ and add the constant outer layer prescribed by $u_0(w)$. Its density is lower than the interior's surface density since $u_0<h$. The final $q$ is exactly the required one and $z\to Z_*(q)$ by continuity. This proves sharpness.

For the other endpoint the known comparison $z>1-3q/5$ for nonuniform regular bodies follows by evaluating
$$
 Y(1-3q/5,f)+\tfrac35 X(q,f)=\tfrac95(q-f)(1-q).
$$
It is strictly positive at nonuniform truncations. The same integrating factor argument as above gives the claim with the inequality reversed. A homogeneous component of mass fraction $1-\beta$ plus a concentric uniform ball of radius $b$ and mass fraction $\beta=(1-q)/(1-b^2)$ has the exact moment at unit radius for $b^2<q$. As $b\to0$ the outer layer transfer sends $v$ to one and the final $f$ tends to $q$, yielding $z\to1-3q/5$. Finally, normalize any two approximants to equal mass and radius. Convex combinations preserve the fixed moment and admissibility. The approximants have constant central balls, so continuous dependence from their common smaller core gives every intermediate response. This proves the claimed open interval.

## Transition law and checks

Set $t=1-w$. The root is analytic at one since $R_u(1,h)=900$ and $R_w(1,h)=-350/3$. Hence $u_0=h-(7/54)t+O(t^2)$. Substitution in the rational formulas gives
$$
 q_0=a+\frac{35}{117}t^2+O(t^3),\qquad
 \frac{\Gamma(q_0)^2}{C^2}=1-\frac7{162}t^5+O(t^6).
$$
For the second cancellation the replay substitutes $u=h-(7/54)t+v t^2$ with $v$ an indeterminate, clears the denominator, and checks all terms below degree six in $t$. Eliminating $t$ gives the stated $5/2$ power and coefficient.

The replay also integrates the original Radau variable independently for twelve regularized interiors, perturbs the interface at fixed moment, and compares 295 monotone layered controls in the new branch. Lean verifies the moment derivative, Jacobian, radial shell flow, the opposite comparison and matching identities. The remaining finite polynomial signs use the included integer and rational certificate. The comparison theorem itself is an analytic proof. No finite layer budget, maximum central density, elastic response or material equation of state is incorporated into this envelope.

## References

1. C. Ragazzo, [The theory of figures of Clairaut with focus on the gravitational rigidity modulus](https://arxiv.org/abs/1811.07759), Eqs. (2.33), (4.99)–(4.114) and Theorems 4.1–4.2. [Journal version](https://doi.org/10.1007/s40863-019-00162-3).
2. EDGE-Public, [Sharp moment–Love regions for Newtonian fluid bodies](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/newtonian-moment-love-feasible-region/paper.md), §§7–8, public manuscript. The matched-core construction and subcritical sharpness are prior work.
3. X. Zhang and Z. Cui, [How close can a layered planet come to the inertia–tide bound?](https://github.com/DelicateNorman/planet-inertia-tides/blob/baaf51f567066a284a503e2e1043a5ed7bcd614e/proof.md), §§2–7, public research draft on density caps and layer penalties.
4. A. Consorzi, D. Melini and G. Spada, [Relationship between the moment of inertia and the $k_2$ Love number of fluid extra-solar planets](https://arxiv.org/abs/2307.03583), §§2–3, for the inference problem.
