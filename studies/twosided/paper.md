## Abstract

Consider the pressure inequalities used to bound the cost of multiplying many polynomials. We prove a concavity property of the inverse fee map along every direction of increasing widths. In particular, when a single fee increases and the other fees are fixed, a sufficiently small payment drop over a short step controls the drop over a longer step at a cost linear in the ratio of the increments. The previous estimate paid a quadratic factor. The new bound has no restriction on the length of the steps and its leading constant is sharp in the abstract model.

Applied to the recent analysis of deterministic integer 3SUM by Vassilevska Williams [V], this lowers the claimed time exponent from $1.81453948$ to $1.81453865$, including signed weighted counts at every target. The numerical gain is small. Exact rational certificates bound 46 cases of the new tensor estimate.

## 1. Results

**Theorem 1 (application using [V]).** For each fixed $k$, a deterministic word-RAM algorithm decides in $O(n^{1.81453865})$ time whether three distinct positions in a list of $n$ integers of magnitude at most $n^k$ sum to zero. A single program works for every word width $W\ge b_k(\lfloor\log_2 n\rfloor+1)$, for a sufficiently large fixed $b_k$. The same exponent suffices, for three lists of length at most $n$, to return
$$
  \sum_{i,j} \alpha_i\beta_j [A_i+B_j=C_l]
$$
at every target position $l$, with magnitudes of entries and signed integer weights at most $n^k$.

The comparison is to the written $1.81453948$ bound of [V, Appendix A, 1 January 2027]. The gain of $0.00000083$ in the exponent is asymptotic and entails very large constants. The main ingredient is the following analytic theorem.

**Theorem 2 (propagation of a payment drop).** In the analytic setting of §2, fix a finite list of at least two inputs with positive fees and positive payments. Multiply just fee $j$ by $1+t$ and let $e(t)$ be the drop from the original payment of $j$. Let $m$ be the least initial payment among the **other** inputs. Then for any $0<a\le b$,
$$
 \left[a-(1+b)e(a)/m\right]e(b)\le b e(a).
 \tag{1}
$$
In particular if $e(a)/a\le\varepsilon m/(1+b)$ for some $0<\varepsilon<1$, we have
$$
 e(b)\le\frac1{1-\varepsilon}\frac b a e(a).
$$
The linear dependence and leading constant one as $\varepsilon\to0$ are sharp in this class (§4). An initial flat interval forces constancy at all higher fees, as already implied by [V, (A.31)]. For positive drops the earlier estimate bounds the growth of $(1+t)e(t)/t^2$. Its direct use can lose a factor of order $(b/a)^2$ even with fixed $b$ and arbitrarily small initial drop.

Theorem 3 below concerns a different experiment. Fix all other **widths**, allowing their fees to move. The pivot payment is then a convex nonincreasing function of its fee. We prove the result also for groups of widths changing together. A comparison of the two experiments gives (1). Section 5 combines (1) with a second fee change to eliminate an unknown payment from the tensor estimate.

We submitted this [written result](https://github.com/phyous/3sum-inverse-fees/tree/809d11965d27a54483dfab0165e046b2510ad33b) to [Big O Speedrun in issue 47](https://github.com/bigospeedrun/site/issues/47). Our [earlier Lean verification](https://bigospeedrun.com/receipts/direct-issue-472-53161025528-1-lean) covers the exponent $1.8145806374$.

At 19:56 UTC on January 1, 2027, [Big O Speedrun accepted the entry for listing](https://github.com/bigospeedrun/site/issues/47#issuecomment-8289608909). At 19:58 UTC it ranked first on the [3SUM board](https://bigospeedrun.com/3sum), marked **Claimed**. The organizers checked that the theorem matches the problem statement. They did not check the proof or run the scripts. The new exponent and the appendix on which it depends both rely on written proofs.

### Inputs and credit

We use the definitions, lemmas and exact parameter values in Appendix A of the [pinned version of V](https://github.com/virgito/integer-3sum/blob/2362fd2746a82000f27634b9adcf63910d61816e/Integer-3SUM.pdf). In particular the application relies on the polynomial comparison (A.29), the transfer inequality (A.40), the site law estimates underlying Lemma A.5.1, and the word-RAM reduction. We supply new witnesses for all rows and identify the altered parameter in §8. We do not provide a Lean verification of the algorithm. Theorems 2 and 3 are independent of these sources under their explicit analytic hypotheses.

## 2. A change of coordinates

In [V, pp. 72–77] pressure at fees $f>0$ is a constant plus the maximum of the log polynomial multiplication profile minus $f\cdot x$ over input widths $x\ge0$. Positive deletion losses ensure uniqueness of the optimizer $x(f)$, which is minus the pressure gradient. We isolate exactly the properties used below.

**Analytic hypotheses.** Let $x$ be a locally Lipschitz map of the positive orthant in finite dimension into itself. Write $D_f=\operatorname{diag}(f)$ and $p_i(f)=f_i x_i(f)$. Assume on some full-measure set that $-Dx(f)=M_f$ exists, with $Dx$ denoting the Jacobian, and
$$
 D_f M_f D_f=\operatorname{diag}(p(f))+L_f,
$$
where $L_f$ is the Laplacian of an undirected graph with nonnegative edge weights. For every pair $f,h$ in that set assume
$$
 (x(h)-x(f))^\top M_f^{-1}(x(h)-x(f))
 \ \ge\ (h-f)^\top M_h(h-f).
 \tag{2}
$$
These are the payment structure of [V, §A.10, (A.27)] and the two-point curvature estimate [V, Theorem A.10.1, (A.29)] obtained by a filtration with curved subdivisions.

In log-fee coordinates the payment derivative is $-L_f$. Hence the payment sum is constant, say $D$, and all payments are unchanged by common scaling of fees. Increasing one fee weakly decreases its payment and weakly increases all other payments. We call the latter property exchange. These facts follow by integration along lines in the relevant fixed direction, first for almost every parallel line and then by continuity for all of them. In particular widths scale inversely with fees.

### The inverse map

For any two fee vectors $f,h$ put $r=\max_i h_i/f_i$ and choose an index $k$ attaining the maximum. Relative to $r f$, at $h$ fee $k$ is unchanged and the others are no greater. By exchange,
$$
 x_k(h)\le x_k(r f)=x_k(f)/r,
 \qquad \max_i h_i/f_i\le\max_i x_i(f)/x_i(h).
 \tag{3}
$$
In particular $x$ is injective and its inverse on the image is order reversing. Applying (3) in both orders shows that the inverse is 1-Lipschitz in log coordinates for the supremum norm. The image is relatively closed in the positive orthant, since a convergent sequence of log widths has Cauchy log fees. It is open by invariance of domain. This proves surjectivity. Write $F_0$ for the inverse, locally Lipschitz in ordinary coordinates.

At $w=x(f)$ with $f$ in the full-measure set, $DF_0(w)=-M_f^{-1}$ by the linear approximation and the local Lipschitz bound for the inverse. Such $w$ form a full-measure set since locally Lipschitz maps send null sets to null sets. On compact positive boxes of widths, $M_f^{-1}$ is bounded above and below by strictly positive multiples of the identity. This follows from the Laplacian structure, positivity of payments and local Lipschitz continuity of $x$ on the compact inverse image.

## 3. Concavity of a reciprocal fee

**Theorem 3.** Fix a nonzero vector $v\ge0$ and an ordered ray of widths $z+s v$, $s>0$, with $z\ge0$ on the boundary of the orthant and $z+s v>0$. Under the hypotheses of §2,
$$
 s\longmapsto \frac1{v\cdot F_0(z+s v)}
 \tag{4}
$$
is an increasing concave bijection of the positive half-line onto itself. Equivalently, when the fee $y=v\cdot F_0(z+s v)$ is varied and the widths move on this ray, the payment $s y$ is convex and nonincreasing in $y$.

**Proof.** Set $f_s=F_0(z+s v)$, $c(s)=v\cdot f_s$, and $q=1/c(s)$. At good widths the derivative is $c'(s)=-v^\top M_{f_s}^{-1}v$. The compact bounds of §2 imply strict decrease with a locally Lipschitz inverse. For this inference integrate first on almost every parallel line and use continuity on translated compact segments. As $s$ increases to infinity, $c(s)\le D/s$ tends to zero. As $s$ decreases to zero every fee increases weakly. On indices outside the support of $v$ the fees are bounded by $D/z_i$. If $c$ were bounded, all fees would have positive finite limits, impossible since the limiting widths would have a zero coordinate. This proves the bijection assertion.

Write $s=X(q)$ for its inverse. The function
$$
 P(q)=X(q)/q=D-z\cdot f_{X(q)}
$$
is positive and nondecreasing, by the inverse order in §2. For now take a line on which almost all widths are good, hence almost all $q$ are good as well by local Lipschitz continuity of the change of variable. At such $q$,
$$
 G(q):=X'(q)=\frac1{q^2 v^\top M_{f_s}^{-1}v}\ge\frac{X(q)}q.
$$
The inequality follows from monotonicity of $P$.

Take two good $0<q<r$ and use (2) for $f=f_{X(q)}$, $h=f_{X(r)}$. The left side is $(X(r)-X(q))^2 v^\top M_f^{-1}v$. Cauchy–Schwarz bounds the right side below by
$$
 \frac{(v\cdot(h-f))^2}{v^\top M_h^{-1}v}
 =\frac{(1/r-1/q)^2}{v^\top M_h^{-1}v}.
$$
Thus
$$
 \frac{X(r)-X(q)}{r-q}\ge\sqrt{G(q)G(r)}.
 \tag{5}
$$

Fix a good $q$ and $0<k<G(q)$. For good $r>q$, positivity of $X(q)$ and (5) give
$P(r)\ge(1-q/r)\sqrt{G(q)P(r)}$, so $G(r)\ge P(r)\ge(1-q/r)^2 G(q)$. The set of good $r\ge q$ with $G(r)\ge k$ thus contains $q$ and is unbounded. By (5) the function $X(r)-kr$ is nondecreasing on this set and by continuity on its closure. An open gap of the closure would have strictly negative derivative of this function almost everywhere, contradicting the order of its endpoint values by absolute continuity. Thus $X(r)-kr$ is nondecreasing on the entire half-line starting at $q$. This gives $G(r)\ge k$ for every good $r>q$. Letting $k$ increase to $G(q)$ shows that $G$ is nondecreasing on the good set. Integration gives convexity of $X$.

The inverse (4) is now concave. For an arbitrary ray, approximate any compact segment by translates on good parallel lines. Each such line can be parametrized from its first boundary point in direction $v$, and translating the parameter preserves concavity. Pass the concavity inequality to the limit. Finally $s y=y X(1/y)$ is convex by the perspective rule for convex functions, and equals $P(1/y)$, which is nonincreasing. The perspective transformation is reversible, proving the equivalence. $\square$

An ordered-ray interpretation in the notation of [V] is useful. With positive deletion losses, $F_0=\nabla\Pi$ on positive widths. Write $I$ for the support of $v$ and $D_I$ for the rate on $I$ alone. By [V, (A.24)] the total payment on $I$ is at most $D_I$. Thus $1/c(s)\ge s/D_I$. Since $1/c$ is concave, its slope is at least $1/D_I$ everywhere it exists. Equivalently $c'+c^2/D_I\le0$ almost everywhere, the concavity criterion for $\exp(\Pi/D_I)$ along the ray. The latter concavity is [V, Lemma A.9.2] and already enters the hypotheses through [V]. Here the additional conclusion orders the slopes of the reciprocal marginal fee itself.

## 4. From fixed widths to fixed fees

**Proof of Theorem 2.** Start at fees $f$, with initial widths $w=x(f)$. Keep $w_{-j}$ fixed and vary the pivot width so its fee becomes $(1+t) f_j$. By Theorem 3 for $v$ the $j$th coordinate vector, the payment drop $\widehat e(t)$ along this path is nonnegative, nondecreasing and concave in $t$, with $\widehat e(0)=0$.

At increment $a$ on the original path, every nonpivot width has increased weakly by exchange. Return these widths to $w_{-j}$ while retaining the pivot width. The pivot fee can only increase by (3), so to recover fee $(1+a)f_j$ the pivot width must increase weakly. Thus $\widehat e(a)\le e(a)$.

At increment $b$, let $p_i'$ denote the new payments and put
$$
 \gamma=\max_{i\ne j}\frac{p_i'}{p_i(f)}\le 1+e(b)/m.
$$
The inequality holds since the nonpivot gains are nonnegative and sum to the pivot drop. Scale all the new fees by $\gamma$, leaving payments unchanged. The nonpivot widths are now at most $w_{-j}$. Returning them to $w_{-j}$ can only decrease the pivot fee. To restore that fee the pivot width must decrease weakly. With $1+r=(1+b)\gamma$ this gives $e(b)\le\widehat e(r)$. Since $r\ge b\ge a$, concavity gives
$$
 e(b)\le\widehat e(r)\le \frac r a \widehat e(a)
 \le \frac{b+(1+b)e(b)/m}{a}\,e(a).
 \tag{6}
$$
This proves (1), including an initial zero drop. $\square$

### Leading constant

Take two fees, let $\rho>0$, $u=\rho f_j/f_i$ and
$$
 p_j=\frac1{1+u},\quad p_i=2-p_j,\qquad x_k=p_k/f_k.
$$
The normalized matrix is $\operatorname{diag}(p)$ plus the two-vertex Laplacian with edge weight $K_f=p_j(1-p_j)$. To verify (2), first observe that $M_f f=x(f)$ and $f\cdot x(f)=2$. Hence (2) is equivalent to $x(h)^\top M_f^{-1} x(h)\ge f^\top M_h f$, invariant under rescaling $h$. Take $h_i=f_i$ and $h_j=\lambda f_j$ for $\lambda>0$. At $\lambda=1$ (2) is immediate.

Put $\Delta=p_j(f)-p_j(h)$. Divide (2) by $(1-1/\lambda)^2$. The right side becomes $p_j(h)+K_h$. The left is the inverse quadratic for $D_f M_f D_f$ evaluated at $-D_f(x(h)-x(f))/(1-1/\lambda)$, whose pivot component is $p_j(f)+\Delta/(\lambda-1)$. In the dual expression $v^\top M^{-1}v=\max_y(2v^\top y-y^\top M y)$, testing the pivot coordinate vector gives the lower bound $p_j(f)+2\Delta/(\lambda-1)-K_f$. The difference of this lower bound from the required right side is
$$
 \frac{1+\lambda}{\lambda-1}\Delta-K_f-K_h=\Delta^2\ge0.
$$
Thus all hypotheses hold. At equal initial fees, $m\ge1$ and
$$
 e(t)=\frac{\rho t}{(1+\rho)(1+(1+t)\rho)}.
 \tag{7}
$$
For any $0<a\le b$, $e(b)/(b e(a)/a)\to1$ as $\rho\downarrow0$. This holds even along varying steps with $\rho(1+b)\to0$, allowing arbitrarily large ratios $b/a$. We claim sharpness of the leading constant and order under the analytic hypotheses only. We do not assert that this example comes from a polynomial multiplication profile.

### Regularity at every positive fee

The scalar comparison is related to the [minimum principle for derivatives](https://arxiv.org/abs/2409.00959) in one-dimensional dynamics and to order-two matrix monotonicity. We record a separate implication under the same hypotheses. It is not needed for the numerical certificate.

**Corollary 4.** Both $x$ and $F_0$ are $C^{1,1}_{\rm loc}$ on the positive orthant. In particular (2) holds there for every pair. For the polynomial profiles of [V] whenever the hypotheses of §A.10 hold and the pressure and log profile have respective gradients $-x$ and $F_0$ as in its local duality argument, both functions are $C^{2,1}_{\rm loc}$ in the positive interior.

**Proof.** Fix a unit vector $v$ of arbitrary signs. On a generic line let $c(s)=v\cdot F_0(w+sv)$ and $B(s)=-c'(s)=v^\top M_{F_0(w+sv)}^{-1}v$ at good points. Cauchy–Schwarz in (2), now without a reciprocal change, gives
$$
 \left(\frac{c(s)-c(t)}{t-s}\right)^2\le B(s)B(t).
$$
This is the order-two Löwner determinant inequality for $-c$. For continuously differentiable functions the scalar comparison theory is classical. See [Heinävaara, Theorem 20](https://arxiv.org/abs/1608.07516) for the divided-difference and differential characterizations. Here we start with an almost-everywhere hypothesis and give the short argument.

On a compact subinterval interior to the line domain, the upper and lower bounds on $B$ are uniform by §2. Let $H$ be the upper semicontinuous envelope of $B^{-1/2}$ from good points, taking the supremum in shrinking neighborhoods. The secant inequality extends to every pair with right side $H(s)^{-2}H(t)^{-2}$ by approaching each endpoint on its own sequence and using continuity of $c$. If $H$ falls strictly below an affine chord, this persists on an open component with endpoint values at least the chord. For that component $(l,r)$ and chord $h$ we get
$$
 \frac{c(l)-c(r)}{r-l}
 =\frac1{r-l}\int_l^r B(s)\,ds
 \ge\frac1{r-l}\int_l^r H(s)^{-2}\,ds
 >\frac1{r-l}\int_l^r h(s)^{-2}\,ds
 =\frac1{h(l)h(r)},
$$
contradicting the extended bound. Hence $H$ is concave in the interior. Sending $t$ to a good $s$ in that bound gives $B(s)\le H(s)^{-2}$, so equality holds almost everywhere.

On concentric balls of radii $r,2r$ within the positive orthant the bounds on the larger closed ball and concavity give a uniform Lipschitz bound for $H$ in every line segment in the smaller ball. The same is true of $B=H^{-2}$ there, using this continuous representative. Thus $\partial_v^2(v\cdot F_0)$ is locally bounded as a distributional derivative by integration along the lines. The tensor of second distributional derivatives of $F_0$ is fully symmetric, since its first derivative is symmetric almost everywhere and mixed derivatives commute. Polarize the cubic contraction using finitely many directions to conclude that all second derivatives are locally essentially bounded. This yields $F_0\in C^{1,1}_{\rm loc}$. The local positive bounds on $-DF_0$ now hold everywhere by continuity, so the inverse map has the same regularity. Passing to the limit proves the remaining comparison. $\square$

## 5. A second test at a more distant fee

We now describe the quantities from [V] to which Theorem 2 applies. At a spectral point the tensor has three terminals $A,B,C$ of unit joint diagonal rate. Section A.8.4 of [V] chooses a single center $P$, the minimizer of weighted distances for
$$
 z=(.97085,1.338959,.98936).
$$
Set $r_l=d(P,l)\in[0,1]$ for $l=A,B,C$. For planar unit vectors with $\sum z_l e_l=0$, put
$$
 F(T)=\tfrac12\sum_{l<k}\|T_l r_l e_l - T_k r_k e_k\|.
$$
Write $\mathcal H(T)$ for the diagonal rate including $P$ and the terminals moved to fractions $T_l$ of their radii on the segments from $P$. We need $F(T)\le\mathcal H(T)$, $\mathcal H(\mathbf1)=1$, and, for every positive fee vector $f$, $f_*=\min f_l$,
$$
 \mathcal H((f_*/f_l)_l)\le \sum_l (f_*/f_l)p_l(f).
 \tag{8}
$$
These are [V, (A.20), Lemma A.9.3]. In the associated pressure model for the three terminals with output at $P$, the payments have sum one and satisfy $1-\sum_{k\ne l}r_k\le p_l\le r_l$ by [V, (A.24)]. The lower bound applies also to each deletion loss.

For (8) and (9), any optimizer suffices even if a deletion loss vanishes [V, §A.9.5]. The trajectory arguments below begin only after (10) guarantees positive losses. Use the reference fees $(1,t,1)$ with $t=.8035,\ \zeta=1-t$. Let
$$
 T_*=(t,1,t),\quad p_l=p_l(0),\quad
 d=r_B-p_B,\quad U=r_B+(t-F(T_*))/\zeta .
$$
Here zero denotes the reference configuration. By (8),
$$
 F(T_*)\le t+\zeta(r_B-d),\qquad 0\le d\le U.
 \tag{9}
$$
The special cases treated separately in §6 allow us to work here under the conditions
$$
 1-\sum_{k\ne l}r_k\ge.038\quad(l=A,B,C),\quad
 U\le.00291,\quad r_B\ge.29,\quad
 \alpha:=d/\min(p_A,p_C)\le h_0=.0355.
 \tag{10}
$$
In particular $p_B\ge97d$, and $p_A,p_C\ge28.1d$.

### Choosing the pivot

For $.30\le y\le.45$, put $R_y=1/[t(1-y)]$. Divide both non-$B$ fees by $R_y$. Let $d_y$ be the new deficit, $\Delta=d_y-d$, and $w_A,w_C$ the two gains summing to $\Delta$. They are nonnegative by exchange and homogeneity. Put
$$
 \lambda_y=
 \begin{cases}
 [d_y/R_y-d]_+/\Delta,&\Delta>0,\\
 0,&\Delta=0.
 \end{cases}
$$
The deficit comparison [V, (A.32)] gives
$$
 d_y/R_y\le d\max_{i=A,C}(1+w_i/p_i),\qquad
 0\le\lambda_y\le\alpha .
$$
In particular if $d=0$ all deficits vanish. An upper bound $h\ge\lambda_y$ with $h<t(1-y)$ gives, by (8),
$$
 \mathcal H(1,1-y,1)
 \le 1-y r_B+y\frac{1-h}{t(1-y)-h}d .
 \tag{11}
$$
This is (A.34) of [V]. It works also outside our interval with $h\ge\alpha$ under the same denominator condition.

Let $\Lambda$ be the maximum of $\lambda_y$ over this one closed interval. For $d>0$ continuity at $\Delta=0$ follows from $R_y>1$, and for $d=0$ take $\Lambda=0$. If $\Lambda\ge .02998$ choose a maximizing $y$ and let $i$ maximize $w_i/p_i$, with $j$ the other non-$B$ input. Use any certified lower endpoint $.02998\le l\le\Lambda$. Write
$$
 x=\Delta/d=\frac{1-t(1-y)}{t(1-y)-\Lambda},
 \quad z'=lx,\qquad Z=d/l-p_i.
$$
Then $w_i\ge z'p_i$, $Z\ge0$ and $w_j\le z' Z$.

### Tracking the same input

Increase just the reference fee of $j$ to $1+v$, and write $e_v=e(v)$ for its payment drop. If $q_v$ is the gain of $B$, the new deficit is $d-q_v$, the new payment of $i$ is $p_i+e_v-q_v$, and $0\le q_v\le e_v$.

The comparison of [V, §A.12] uses the ratios of the optimizing widths at the target $y$ to those at this perturbed reference. Divided by $R_y$ these are
$$
 \frac{p_i+w_i}{p_i+e_v-q_v},
 \qquad
 \frac{(1+v)(p_j+w_j)}{p_j-e_v}.
 \tag{12}
$$
The first is strictly greater at zero, since $w_j/p_j\le(h_0-l)x<lx$. At any tie, [V, (A.32)] implies that each ratio displayed in (12) is at least $(1+z')d/(d-q_v)$, with $d-q_v>0$. Indeed the second original ratio is at least $R_y$. Multiply by the respective denominators and add. Here $p_i+p_j=1-p_B\ge d$ because $r_B\le1$, so $p_i+p_j-q_v\ge(1-q_v/d)(p_i+p_j)$. Canceling this last factor and using $\Delta=x d$ gives
$$
 v(p_j+w_j)\ge z'(p_i+p_j)-\Delta=z'(p_j-Z).
 \tag{13}
$$
While the first ratio is greater, apply (A.32) to it alone to find
$$
 (1+z')e_v+
 \left(\frac{p_i+w_i}{d}-(1+z')\right)q_v
 \le w_i-z'p_i\le z' Z.
 \tag{14}
$$
By (10) the coefficient of $q_v$ in (14) is positive, so it can be discarded. We keep the actual $Z$ in (13).

### Testing two larger fees

We bound the part of $Z$ left after increasing the fee of $j$. Put $\xi=Z/d$ and $\tau=h_0\xi$. By (10) and the range $.02998\le l\le\Lambda\le .0355$,
$$
 0\le\xi\le1/l-1/h_0\le5.2,\qquad
 Z/p_j\le\tau<.185,\qquad
 d/m\le h_0,\quad m=\min(p_i,p_B).
$$
Also $.024<z'<.05$ by the displayed formula for $x$. Since $w_j\le z' Z$, (13) implies that the first possible tie has $v$ at least
$$
 a=z'\frac{1-\tau}{1+z'\tau}.
$$
Use (14) at $a$, by continuity if needed. Then $e_a\le z' Z/(1+z')$. Since $(1+z')/(1+z'\tau)>1.018$, this gives
$$
 1.018(1-\tau)e_a\le a Z .
$$
For any $v\ge a$, (6) with $b=v$ gives $a e_v\le e_a[v+(1+v)e_v/m]$. Combining the inequalities and rearranging yields
$$
 [1.018-(2.018+v)h_0\xi]\,e_v\le v Z .
 \tag{15}
$$
In contrast to [V, §A.12.1] this propagation uses ordinary fee increments and retains a bound linear in the ratio. We need two cases.

* **Far.** If $0\le\xi\le 1.75$, take $v=.84$ and $\mu=0$.
* **Near.** If $1.75\le\xi\le5.2$, take $v=.465$ and $\mu=.8$.

In either case $e_v\le Z-\mu d$. Indeed the bracket $C(\xi)$ in (15) is positive, and $\xi-v\xi/C(\xi)$ is concave, so a lower bound by $\mu$ needs only the two endpoint tests. After multiplication by $2{,}000{,}000$, the two brackets are $2036000-202918\xi$ and $2036000-176293\xi$, respectively.

It follows that $p_j-e_v\ge1-r_B+d-d/l+\mu d$. Now also raise $B$'s fee from $t$ to one. This can only increase $j$'s payment by exchange. In (8) the factors for $B$ and $i$ are now both one, so their individual payments disappear. With $k=v/(1+v)$ and $T^{\rm c}$ equal to one except at $j$, where it is $1/(1+v)$, we obtain the crucial second test
$$
 F(T^{\rm c})\le 1-k+k r_B+k(1/l-1-\mu)d .
 \tag{16}
$$

## 6. The signed tensor and the full cover

Use base $N$ widths as in [V]. Write $\widetilde R$ for asymptotic tensor rank. We use the following parameters with the new flag budget from §8 already included in $Y$.
$$
 \begin{array}{c|r}
 X &1.247710520929772\\
 Y &1.679439562313645\\
 L & .624576675660854\\
 H & .363886273214607\\
 u-\ell & .129155633801310
 \end{array}
$$
The tensor in [V, (A.6)] has the form
$$
 T_{(\lambda,I,\omega),(\lambda',J),(K,\omega')}
   =[\lambda=\lambda'][\omega=\omega']\,C_{\lambda,I,J,K,\omega},
 \tag{17}
$$
with arbitrary coefficients. The shared indices $\lambda,\omega$ have widths $H,L$. The private indices $I,J,K$ have widths $X-L-H,Y-H,X-L$. These are upper bounds, with harmless rounding as in [V, §A.15].

**Proposition 5.** Under these caps, over the fields used for the computation in [V],
$$
 \log_N\widetilde R(T)+u-\ell\le1.8145386499 .
 \tag{18}
$$
As with the other spectral statements we use the algebraic closure for the inequalities and [V, §A.15] for execution in a fixed finite extension.

### Costs for each row

For clarity we give the transfer rule used in the certificate. This part is [V, §§A.8, A.13]. Set
$$
 E_0=L/2,\quad R_0=H/2,\quad
 a_0=X-E_0-R_0,\quad b_0=Y-R_0,\quad c_0=X-E_0.
$$
In a separate Euclidean plane take vectors $U_0,V_0$ with lengths $b_0,c_0$ at distance $a_0$. Put $b(q)=\|U_0-q\|$, $c(q)=\|V_0-q\|$. The quantities $E_0,R_0$ are shares available on the edges $AC,AB$. The radial weights at $A,B,C$ start at $a_0,b_0,c_0$ in [V, (A.19)]. Moving $q$ to $q'$ changes the last two weights from $b(q),c(q)$ to $b(q'),c(q')$ at cost at most $\|q-q'\|$ times the current $BC$ distance [V, Lemma A.8.1].

Let $1=y_0>y_1>\cdots>y_m>y_{m+1}=0$. Give planar vectors $q_0,\ldots,q_{m-1}$, put $q_m=0$, and choose positive shares $D_j,W_j$ with $D_*=\sum D_j\le E_0,\ \sum W_j=R_0$. Use positive step lengths $s_j=\|q_{j-1}-q_j\|$. Define
$$
 G_j=\frac{(s_j D_j+D_j W_j+W_j s_j)^2}{4s_j D_j W_j}.
$$
This upper bounds the all-fields rectangular multiplication cost (A.18), including the regime where the positive part in that formula vanishes. When an upper bound on $s_j$ replaces the true length, first use monotonicity of (A.18) and then this upper bound. This order avoids a monotonicity assumption on the displayed rational expression.

Use a row with upper parameter $h$ valid in (11) at its scales. The logarithmic spectral cost including the suffix is at most
$$
 \begin{split}
 C={}&u-\ell+(a_0+E_0-D_*)r_A+(c(q_0)+E_0-D_*)r_C\\
 &+r_B\left(\sum_{j=0}^m(y_j-y_{j+1}) b(q_j)
             +\sum_{j=1}^m y_j W_j\right)\\
 &+\sum_{j=1}^m G_j\left(1-y_jr_B+y_j\frac{1-h}{t(1-y_j)-h}d\right).
 \end{split}
 \tag{19}
$$
Indeed in descending order of $j$, move $B$ to radius $(1-y_j)r_B$ and transfer $q_j$ to $q_{j-1}$. Combine the resulting edge with $D_j$ on $AC$ and $W_j$ on the moved $AB$, paying $y_j W_j r_B$ to move the latter. Bound this triple by (A.18) and (11), and finish the radial estimate at $P$, paying the unused $AC$ share via $P$. This is (A.40) plus the suffix. For an uncontracted single step the analogous price is
$$
 u-\ell+(a_0+E_0-D_1)r_A+
 b(q_0)r_B+(c(q_0)+E_0-D_1)r_C+G_1 .
 \tag{20}
$$

### Cases

We describe which upper bounds the file applies. The direct estimate from [V, §A.8.2] is $X(r_A+r_C)+Y r_B+u-\ell$. The planar cosines on the two edges involving $B$ are at most $-.65$, and that on $AC$ is negative. Projection on the respective non-$B$ rays and the bound $\|r_A e_A-r_C e_C\|\ge .70(r_A+r_C)$ give
$$
 1\ge F(\mathbf1)\ge.85(r_A+r_C)+.65 r_B .
$$
Thus for $r_B\le.29$ or $r_A+r_C\ge.962$ the direct estimate is below $1.808$, by maximizing the linear expression at the corresponding endpoint.

The other cases are these, in order.

* **Single.** If $r_B+r_C\ge.962$, $r_A+r_B\ge.962$, or $U\ge.00291$, use (20), adding nonnegative multiples of $1-F(\mathbf1)$ and the applicable expression $r_B+r_C-.962,\ r_A+r_B-.962,\ U-.00291$. These rows have labels $A,C,U$, respectively.
* **Static.** All deletion losses are now at least $.038$, and $0\le d\le.00291$. If $\alpha\ge h_0$, use the lesser payer $i$ of $A,C$. Set $s=h_0\zeta/(t+\zeta\cdot.00291/.038)$. The test [V, §A.11.1, large initial ratio] is $F(T)\le t+\zeta r_B$, where $T=T_*$ except $T_i=t/(1-s)$. In fact lowering this fee to $1-s$ cannot raise the $B$ payment. The width at $i$ is at most $p_i/(1-sp_i/.038)$ by (A.25). Since $p_i\le d/h_0$, the extra charge $ts p_i/(1-sp_i/.038)$ in (8) is at most $\zeta d$. Use (19) with $h=.077\ge .00291/.038$.
* **Base.** Under (10), if $\Lambda\le.02998$ take $h=.02998$ in (19).
* **Near or far.** For $.02998\le\Lambda\le.0355$, take $l,h$ bounding $\Lambda$. For $i=C$ take this full interval. For $i=A$ use one of the 19 intervals with consecutive endpoints, in millionths, from
$$
 \begin{array}{rrrrrrrrrr}
 29980&30000&30015&30035&30055&30075&30095&30115&30135&30155\\
 30175&30195&30220&30260&30310&30390&30550&30900&31175&35500.
 \end{array}
$$
Compute $Z$ for that $l$ and use (16) with the corresponding near or far test of §5. In (19) use the row for this same test, interval and maximizing input.

Every nonsingle row adds a nonnegative multiple of the right side minus the left side of (9), using the inequality involving $d$. It also adds a nonnegative multiple of the second test's slack, zero in the base row. For all rows, lower bound each subtracted perimeter by its supporting linear form at the trial radii in the certificate. The total is affine in $r_A,r_B,r_C,d$. Maximize over the unit cube for the radii and $[0,.00291]$ for $d$, by taking positive parts. In single rows the coefficient of $d$ is zero so the restriction on $d$ is unnecessary.

The case and row may depend on the spectral point. Each row bounds that point's cost for the same tensor (17). The checked bounds in §7 and the asymptotic spectrum theorem used in [V, §A.8] prove (18). $\square$

## 7. Finite inequalities

The certificate uses only integers and rational arithmetic in `check.py`. Each line of `paths.csv` starts with case, label, lower and upper parameters in millionths. All subsequent entries are integers in units of $10^{-15}$. The first five are the three trial radii and the two slack multipliers in the order of §6. For a single step the remaining three are the coefficients of $q_0$ on $U_0,V_0$ and $D_1$. Otherwise the remaining entries are successive groups of five
$$
 (y_j,\ [q_{j-1}]_U,\ [q_{j-1}]_V,\ D_j,\ W_j).
$$
Use the exact residual $R_0-\sum_{j<m}W_j$ in the last group in place of the rounded value. Static rows have 12 steps, all other nonsingle rows 24.

The squared length of $sU_0+t'V_0$ is $b_0^2s^2+c_0^2t'^2+(b_0^2+c_0^2-a_0^2)st'$. All positive square roots in the certificate are bounded above by taking the integer square root after scaling by $10^{48}$ and flooring, adding one, and dividing by $10^{24}$. All uses in lengths have nonnegative multipliers before grouping. For the perimeter supporting form, if the trial radii are $\rho$, put $x=T_i\rho_i,\ y=T_j\rho_j,\ c_{ij}=(z_k^2-z_i^2-z_j^2)/(2z_i z_j)$. The term from this pair in the coefficient of $r_i$ is
$$
 \frac{T_i(x-c_{ij}y)}{2\sqrt{x^2+y^2-2c_{ij}xy}}.
$$
Every cosine is negative, so using an upper root gives a lower coefficient. Homogeneity makes the tangent a linear form through the origin. This verifies the direction of all roundings.

| Case | Rows | Maximum including suffix, rounded up |
|---|---:|---:|
| Single | 3 | 1.814534081870 |
| Static | 2 | 1.814535431506 |
| Base | 1 | 1.814538612968 |
| Near | 20 | 1.814538642785 |
| Far | 20 | 1.814538637807 |

Run `python3 check.py` with assertions enabled. It also checks the rational margins in §§5–6. The Lean file `formal/Twosided.lean` verifies the algebra taking the short-test inequality and (6) to the normalized form of (15), and both implications from the cleared inequalities to the claimed retained margins. It leaves the analytic, rank and algorithm arguments to the written proof.

### Finding the paths

We describe the separate numerical search because the resulting small system may help with longer chains. It need not succeed, or even be run, to validate the certificate. Fix the radii and $d$ at dual trial values, and write $Q_j$ for the parenthesis multiplying $G_j$ in (19). The partial derivative of $G(s,D,W)$ in $s$ is $\cos^2(\theta_s/2)$ when $1/s,1/D,1/W$ form a triangle, with $\theta_s$ the angle opposite $1/s$. This follows by differentiating the rational expression and applying the cosine rule.

At an interior stationary chain with multiplier $\xi$ for the total $W$ share, we therefore prescribe
$$
 Q_j\cos^2(\theta_{D_j}/2)=r_A+r_C,\qquad
 Q_j\cos^2(\theta_{W_j}/2)=\xi-y_jr_B.
$$
This determines the third angle, and hence the length of the vector
$P_j=Q_j\cos^2(\theta_{s_j}/2)(q_{j-1}-q_j)/s_j$. Put $P_0=r_C(V_0-q_0)/c(q_0)$. Differentiation in the planar positions gives
$$
 P_j-P_{j-1}=r_B(y_{j-1}-y_j)\frac{U_0-q_{j-1}}{b(q_{j-1})}.
$$
The lengths of each vector and each successive difference determine the polygon up to a starting rotation and a choice of turns. Taking the same turn throughout gives both the step directions and the directions to $U_0$. Consecutive rays intersect to give step lengths up to an overall scale. The terminal position $q_m=0$ and the fixed $U_0,V_0$ geometry set the scale and orientation. Sine rules return the shares. The optional search `generate.py` uses equally spaced scales with endpoints chosen to equalize neighboring $W$ shares at either end. It solves for the trial radii, deficit, share multiplier, one or two slack multipliers and two scale endpoints. The resulting system has at most nine variables regardless of chain length. The search writes `paths-new.csv`, which can be checked with `python3 check.py --paths paths-new.csv`. The chains need not be optimal.

## 8. Changing the flag budget and finishing Theorem 1

We specify the use of [V] to distinguish a gain for a tensor from one for the full algorithm. In [V, §§A.3–A.7] the input is projected to addresses of width one and colors of width $u$. One computes the offset array (A.2) by signed contractions, lists the unwanted terms surviving the sign cancellations, and subtracts them. The repeated offset-array calls identify the projection errors. The flag consists of nested subspaces in a group of width $v$. A larger truncation budget $D$ saves more on the correction lists and enlarges the output index in the signed computation.

Keep the site distributions, all other entries of Table A.3 and the logical split of [V] fixed. Change only
$$
 D_{\rm old}=.185460520001,\qquad
 D_{\rm new}=.185461350001,\qquad
 \delta=D_{\rm new}-D_{\rm old}=.00000083.
$$
The flag can use the new rational budget because $0<D_{\rm new}<v=.376872699184427$. Here are the parameter dependencies.

1. In (A.3) use truncation at $\lfloor sJD_{\rm new}/v\rfloor$ for $s$ blocks and $J$ levels. Lemma A.4.1 saves $D_{\rm new}$ up to $v/J$ and the same arbitrarily small grouping and rounding losses. Its construction and the functions supplied to it do not use the old cutoff. In particular the entropy, agreement and moment estimates in §§A.6–A.7 are before the flag. In (A.17) the same $D$ is subtracted on both sides. In §A.7.7 each live count used for Lemma A.5.1 gets the same saving. The rate comparisons through (A.9) and Table A.2 retain that common subtraction. The subsequent conditional minimizations and list operations of §A.5 thus give correction rate $2-D_{\rm new}$. This invokes the site construction and numerical bounds of [V, Table A.4] unchanged.
2. In (A.6)–(A.7) the output width is $B-\gamma-v+D$, where $B=1.870861709648380$ is the raw width and $\gamma=.000010798151308$. At $D_{\rm new}$ this is exactly $Y=1.679439562313645$ used in §6. The shared widths are unchanged. The same balancing of group levels in [V, §A.15.1] gives $Y+v/b_*+o(1)$ for fixed group size $b_*$. Rounding and that extra width can be paid by an arbitrarily small exponent loss, by taking $b_*$ large and applying the private-output splitting used there. No further increase by $\delta$ is needed.
3. By (18) the signed rate including input and output transforms is at most
$$
 \max\{1.8145386499,\ X+u-\ell,\ Y+u-\ell\}
 =1.8145386499 < 2-D_{\rm new}=1.814538649999 .
$$
The smaller scalar contractions use $2X/\sqrt 3<1.441$. The other costs in the outer reduction of [V, §A.3] remain below the budget, including the $N^{1+u}$ projection volumes and $N^{2-u}$ bucket arrays, where $u=.376866154731082$. The tables, the fixed powers costing an arbitrarily small rate loss, and the exact arithmetic are as in [V, §A.15].

Take $\eta=5\cdot10^{-14}$ as in the final paragraph of that proof. Choose the prime for the carry enumeration, then the fixed flag resolution, grouping and block parameters and tensor powers so the array loss is at most $\eta$. The next admissible $N$ is $O(n^{1+\eta})$. The carry strings and remaining logarithmic factors cost at most $O(n^{2\eta})$ together. Thus
$$
 (1+\eta)(2-D_{\rm new}+\eta)+2\eta
 \le 1.814538649999240727 < 1.81453865.
$$
The fixed decompositions, clearing of denominators and simulation by signed operations in [V, pp. 87–88] use $O_k(\log n)$-bit arithmetic and addresses, with no operation requiring the machine's actual word width. Taking $b_k$ large enough prevents overflow throughout. As in [V, Corollary A.1.2], to enforce distinct positions one can use three disjoint bit-pattern classes on at most two index bits that separate a witnessing triple, trying every choice and every ordering, negating the target class. The resulting logarithmic factor is included above. This proves Theorem 1. $\square$

### Additional checks of the inputs

The separate stress test `python3 challenge.py` evaluates the unrounded costs in Cartesian coordinates, checks all 16 corners per row and counts signed flag cancellations on small block systems. It provides a numerical cross-check on the directed calculation in §7.

An optional independent arithmetic check of [V, §§A.6–A.7] uses `python3 sites.py FILE`. For `FILE`, pass the path to the archive `Integer-3SUM-source.zip` in the pinned repository below. The script reads only the two identified JSON data members and checks their digests. It enumerates the 432 affine permutations of the nine sites, all 512 masks and their projections. For each base-two logarithm reduce to $1\le v\le2$, then compute $\log(v)/8$ by 40 alternating terms at $v^{1/8}-1<.091$. Integer roots and floors use a $10^{50}$ scale. Each power incurs less than two scaled units of error since the multiplier is below $.091$, so truncation and rounding cost at most $.091^{41}/41+121\cdot10^{-50}<10^{-42}$. Divide by the same calculation at $2$, whose result exceeds $1/12$, and floor the quotient to 35 places. Each logarithm costs less than $2\cdot10^{-35}$ of absolute error. The script reserves $10^{-28}$ per comparison, more than enough for coefficient sums below 100. It confirms positive margins, including $4.00520\cdot10^{-13}$ for the changed views. This checks the arithmetic of the unchanged site laws. The arguments from those laws to the algorithm remain those of [V].

## Sources

* [V] Virginia Vassilevska Williams, [*Faster Integer 3SUM via Correlated Encodings*](https://github.com/virgito/integer-3sum/tree/2362fd2746a82000f27634b9adcf63910d61816e), Appendix A, pp. 40–89. The author name and the attribution to ChatGPT 6.3 Astra are as printed. The [earlier Lean repository](https://github.com/virgito/integer-3sum-lean/tree/b282abf24c74acf3c61757fe8c5e0ee2961b4ffb) concerns the preceding decision exponent $1.814566046703$.
* J. Alman, A. Conner, M. Michałek and V. Vassilevska Williams, [*The sharp universal exponent for asymptotic tensor rank*](https://hexagonmath.org/pdf/2612.05793), Theorems 1.1 and 2.2, and the polynomial filtration used in [V]. See also [*Upper and lower bounds for the universal asymptotic rank exponent*](https://hexagonmath.org/pdf/2611.01211) for the geometric framework.
* K. Löwner, [*Über monotone Matrixfunktionen*](https://doi.org/10.1007/BF01170633), Math. Z. 38 (1934), 177–216. For the classical implication from monotonicity of order two on a half-line to scalar concavity see R. Mathias, [*Concavity of monotone matrix functions of finite order*](https://doi.org/10.1080/03081089008818003). We give the scalar argument from the almost-everywhere inequalities directly.
* A. Amanov, M. van den Berg and J. Zuiddam, [*Multiplying matrices via polynomials, exposition and barriers*](https://arxiv.org/abs/2610.30054), Theorem 1.2 on the all-fields bound used in (A.18). The reduction and flag methods of Yilin Liu and Tao He and the [earlier three-coefficient transfer](https://github.com/bigospeedrun/verifier/issues/472) enter through [V, pp. 43–44].
