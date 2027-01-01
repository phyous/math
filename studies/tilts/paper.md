## Abstract

For $N=2^n$ we obtain a depth-two integer circuit for the Walsh–Hadamard transform with $O(N^{1.377017273549})$ wires. Ye's December 31 revision gives limiting exponent $1.3778576650\ldots$. We first improve this to $1.377309784085$ by optimizing the shape of a nested cover and using a second circuit away from the central tilt. A global lower estimate shows that the same cost formula leaves less than $10^{-12}$ of room. We then pass that limit by allowing the column to use the query-conditioned routing developed by Ye for partial match. We solve the associated choice of relative speeds and certify an exponent within $10^{-12}$ of the limit of this second formula. Both lower estimates concern the specified cost analyses. The optimal wire exponent of unrestricted circuits remains open.

## 1. A bound on the wires

For $x,y\in\{0,1\}^n$ put $H_n(x,y)=(-1)^{x\cdot y}$. A depth-two linear circuit is a factorization $H_n=LR$. The number of columns of $L$ can be arbitrary. Write $d_L$ for the largest number of nonzeros in one row of $L$, and $d_R$ for the largest number in one column of $R$. The number of wires is the sum of the nonzero counts of both matrices.

**Main bound (Theorem 3, §8).** There is an absolute constant $C$ such that $d_L+d_R\le C N^{0.377017273549}$ for suitable integer factors at every length. We give the ordinary construction first to isolate the consequence of conditioning.

**Theorem 1.** There is an absolute $C$ such that for each positive integer $n$ there are integer matrices $L,R$ with $H_n=LR$ and
$$
 d_L+d_R\le C N^{0.377309784085}, \qquad N=2^n.
$$
In particular the number of wires is at most $C N^{1.377309784085}$. The same bound holds over the complex numbers.

For an indication of the scale, the improvement of Theorem 3 over [1, Theorem 18.14] is about $0.000840$ in the exponent. The proof uses a large fixed block and gives no practical crossover size. It bounds the connections at inputs and outputs and leaves the degrees of the middle gates unrestricted.

We use the nested covers, extraction, colored circuits and rebalancing in [1, §18]. The path formula and the curve we follow are Ye's. Ye notes in Remark 18.11 that using several paths would need a separate certificate, with an earlier example for partial match in [2, Theorem 12.20]. We supply such a certificate for $H_n$ and bound how much more the formula can give. Section 3 alone suffices for the upper bound after the definitions and inputs in §2. Sections 4–6 give the converse for the ordinary score. Sections 8–9 prove the improved bound and the second converse. Section 10 gives direct proofs of the remaining asymptotic inputs.

## 2. Inputs from the circuit construction

Use binary logarithms and $h(p)=-p\log p-(1-p)\log(1-p)$. Choose $0<p,q<1$ with
$$
 R(p,q)=h(p)+h(q)-1>0.
$$
Here $R(p,q)$ denotes a rate, distinct from the matrix factor $R$. A staircase with $k$ steps has both $u_i$ and $v_i$ decreasing strictly from $u_0=v_0=1$ to $u_k=v_k=0$. Starting at $(u_i,v_i)$, go left and then down to $(u_{i+1},v_{i+1})$. In [1, (18.12)] take $s=k-1$ and use $\pi_i=u_{i+1}/u_i$, $\alpha_i=1-v_{i+1}/v_i$ for $i<k-1$. The last step corresponds to the terminal dictionary.

Given positive prices $\rho,\eta$ and a tilt $0<\tau<1$, the path cost and exponent from [1, (18.13)] are
$$
\begin{aligned}
 C_\tau={}&\sum_{i=0}^{k-1}(u_i-u_{i+1})(1+\eta)^{1-\tau}
                    (\rho+v_i^{1/\tau})^\tau\\
 &+\sum_{i=0}^{k-1}(v_i-v_{i+1})
                    (\eta+u_{i+1}^{1/(1-\tau)})^{1-\tau},\\
 F_\tau={}&\log C_\tau-\tau\big((1-p)\log\rho+h(p)\big)\\
 &-(1-\tau)\big(q\log\eta+h(q)\big).
\end{aligned} \tag{1}
$$
The score is $F_\tau/R(p,q)$. We include the subscripts on the costs even when many parameters change at once.

For a coloring of the middle gates, let $a_j,b_j$ be the two maximum degrees counting just the gates of color $j$. Omit colors unused on either side. The colored volume is $V(\tau)=\sum_j a_j^\tau b_j^{1-\tau}$. Three results of [1] enter.

1. **Construction.** For fixed staircase and rational $p,q$, let $\ell$ be sufficiently large with $p\ell,q\ell$ integers. For the block of $H_\ell$ with those row and column weights, Proposition 18.8 gives one integer circuit whose colored volume satisfies $\log V(\tau)\le\ell F_\tau+O(k\log\ell)$. The circuit works simultaneously for the tilts and prices in (1).
2. **Extraction.** By Corollary 18.3 this circuit restricts, after reordering, to $H_m$ whenever $1\le m\le R(p,q)\ell-4\log(\ell+1)-c_0$, with an absolute $c_0$. Volume cannot increase. By Lemma 18.1 the logarithm of each fixed circuit's volume is convex in $\tau$, and transposition sends $\tau$ to $1-\tau$.
3. **Rebalancing.** For a finite collection of colored integer circuits for $H_m$ including the one-color trivial pair $(H_m,I),(I,H_m)$, Lemma 18.12 at weight one gives an integer circuit for $H_{mt}=H_m^{\otimes t}$ with
$$
 d_L+d_R\le 2^{o(t)}
 \left(\max_{0\le\tau\le1}\min_j V_j(\tau)\right)^t .
 \tag{2}
$$
Here $j$ indexes circuits. The collection is fixed before $t$ tends to infinity. The order of maximum and minimum in (2) matters.

## 3. Two blocks suffice

All decimals specifying the construction are exact rationals. Put $G=0.377309784085$.

**Outer interval.** For $3/8\le\tau\le9/20$ use [1, (18.14)–(18.15)]. Take $p=2/5$, $q=1/5$, $\rho=2$, $\eta=1/11$, $k=20$, $v_i=1-i/k$ and $u_i=v_i/5$ for $1\le i<k$.

**Inner interval.** For $9/20\le\tau\le1/2$ use
$$
\begin{aligned}
 p&=0.39808624, &q&=0.204320315,\\
 \rho&=2.065638922, &\eta&=0.092050413.
\end{aligned}
$$
Take $k=100000$, $v_i=1-i/k$ and
$$
 f(v)=v\sqrt{\frac{\eta(1+\eta)}{\rho-\eta v^2}},\qquad
 u_i=f\left(1-\frac{i-1/2}{k}\right)\quad(1\le i<k).
 \tag{3}
$$
In both cases retain the stipulated endpoints. The curve in (3) is increasing with $f(1)<1$. The last vertical step is at zero. The other vertical steps use midpoints. Both rates are positive.

**Certificate.** The following are strict upper bounds from direct evaluation of (1). The last displayed digit of each score is rounded upward.

| Steps | Tilt | Upper bound on $F_\tau/R(p,q)$ |
|---|---|---|
| 20 | $3/8$ | 0.376017286253556 |
| 20 | $9/20$ | 0.374813263310983 |
| 100000 | $9/20$ | 0.377153358858657 |
| 100000 | $1/2$ | 0.377309784084708 |

The program `check.py` evaluates the two sums with 128-bit Arb balls. The last comparison uses the upper endpoint of the enclosure, including the errors of the powers, logarithms and sums. An independent rational check in §7 gives looser bounds still strictly below $G$.

**Proof of Theorem 1.** Let $b$ be the maximum of $3/8$ and the four entries in the last column. Fix $0<\epsilon<(G-b)/3$. Given a common target length $m$, choose the two source lengths separately. For each, round $m/R(p,q)+K\log(m+1)$ upward to a multiple of the denominators of $p,q$. A sufficiently large constant $K$ gives the extraction inequality because $\log(\ell+1)=\log(m+1)+O(1)$. For every large enough $m$ these two restrictions give circuits for exactly the same matrix $H_m$. The common labels can be restored independently by row and column permutations.

The logarithmic volume divided by $m$ is bounded at both specified endpoints of each circuit by $b+O(k\log(m+1)/m)$. Fix $m$ so large that the error is at most $\epsilon$ for both. Convexity on each closed interval separately bounds the respective circuit by $b+\epsilon$ throughout that interval. No convexity of a minimum is needed. The circuit $(H_m,I)$ has normalized logarithmic volume $\tau$, covering $[0,3/8]$. Add the transposes of all three circuits. Symmetry of $H_m$ gives a cover of $[0,1]$ by these six circuits.

Apply (2). For all large $t$ this gives $d_L+d_R\le 2^{(b+2\epsilon)mt}$. Write $n=mt+j$ with $0\le j<m$ and tensor with $(H_j,I)$, increasing the sum of degrees by at most $2^m$. Since $m$ is fixed and $b+2\epsilon<G$, one constant covers these lengths and the finite set of shorter ones. The strict slack is essential for this fixed-exponent assertion. This proves Theorem 1.

## 4. How close to optimal is the balanced cost?

**Theorem 2.** For every finite staircase, positive prices, and real $0<p,q<1$ of positive rate,
$$
 \frac{F_{1/2}}{R(p,q)}>g,\qquad g=0.377309784084.
 \tag{4}
$$
In particular a certificate taking the maximum over tilts of the minimum of the scores (1), with transposes and trivial scores allowed, has infimum at least $g$. Even at the middle tilt alone it cannot do better. Conversely the paths in §3 certify a maximum below $G$ even for the formula itself. For fixed parameters each term of $C_\tau$ has convex logarithm. Up to an affine function it is of the form $t\log(c+2^{z/t})$ with $t=\tau$ or $1-\tau$, the perspective of a convex function. A zero base in a power simply gives an affine logarithm there. Sums preserve log-convexity by Hölder's inequality, so $F_\tau/R(p,q)$ is convex separately for each path. Apply the two interval bounds as before. The upper and lower limits differ by $10^{-12}$. This does not give a lower bound on a circuit's actual volume. Cancellations, improvements to the volume estimate or a different extraction could change the exponent.

**Eliminating the densities.** Set
$$
 P=\frac{2}{1+2g},\quad x=\frac{1}{\sqrt{1+\rho}},\qquad
 y=\sqrt{\frac{\eta}{1+\eta}},\quad
 M(a)=\left(a^P+(1-a^2)^{P/2}\right)^{1/P}.
$$
Thus $1<P<2$, $0<x,y<1$, and $M$ increases up to $1/\sqrt2$ and decreases thereafter, with maximum $2^g$. This follows by differentiation. For $c>0$ the maximum of $h(t)+t\log c$ is $\log(1+c)$ at $t=c/(1+c)$. Use this with $1-p$ and $q$ in $F_{1/2}-gR(p,q)$. It suffices to prove
$$
 W:=\frac{C_{1/2}}{\sqrt{(1+\rho)(1+\eta)}}
   >2^{-g}M(x)M(y). \tag{5}
$$
Indeed the subtracted terms after taking out the constant $+g$ are at most
$$
 P^{-1}\log(1+\rho^{P/2})+P^{-1}\log(1+\eta^{P/2}).
$$
For example, the maximizing densities in this relaxation are $p=1/(1+\rho^{P/2})$ and $q=\eta^{P/2}/(1+\eta^{P/2})$. This reduction also guided the search for (3).

**Two ways to sum the path.** Reverse the path so that it is increasing. Its normalized horizontal and vertical prices are
$$
 A(v)=\sqrt{1-x^2+x^2v^2},\qquad B(u)=x\sqrt{y^2+(1-y^2)u^2}.
$$
Write $u(v)$ for the position of the vertical motion at height $v$ and $v(u)$ for that of the horizontal motion at abscissa $u$. Values at the finitely many corners do not matter. Summation by parts gives both identities
$$
\begin{aligned}
 W&=1+\int_0^1\big(B(u(v))-u(v)A'(v)\big)\,dv,\\
 W&=x+\int_0^1\big(A(v(u))-v(u)B'(u)\big)\,du .
\end{aligned} \tag{6}
$$
For example, the first is obtained by integrating the differential of $uA(v)$ along the path. Both identities also hold for an increasing piecewise smooth curve.

For fixed path and $x$, $W$ is nondecreasing in $y$, while $M(y)$ decreases for $y\ge3/4$. We may restrict to $0<y\le3/4$.

## 5. Reducing the path to a two-variable inequality

First let $x\le1-y^2$. Then $A'(1)=x^2\le x(1-y^2)=B'(1)$. In the first integral of (6) minimize pointwise by solving $B'(u)=A'(v)$. This is feasible for every $v$, because both derivatives increase from zero. It gives exactly the curve (3) for the corresponding prices. If necessary, end with a horizontal segment at $v=1$. Substitution gives
$$
\begin{aligned}
 W&\ge 1+xy I(x,y),\\
 I(x,y)&=\sqrt{1-s}\int_0^1
     \frac{\sqrt{1-zt^2}}{\sqrt{1-s(1-t^2)}}\,dt,\\
 s&=x^2,\qquad z=\frac{x^2y^2}{(1-x^2)(1-y^2)} .
\end{aligned} \tag{7}
$$
In this region $z\le (1-y^2)/(2-y^2)\le1/2$. The minimizer is monotone, so continuous-path cost can approach equality by finer staircases.

For $x\ge 1-y^2$ minimize instead in the second line of (6). Here $B'(1)\le A'(1)$ and we obtain
$$
 W\ge x+\sqrt{1-x^2}\,J(y),\qquad
 J(y)=\int_0^1\sqrt{1-\frac{(1-y^2)^2u^2}{y^2+(1-y^2)u^2}}\,du .
 \tag{8}
$$
At $x_0=1-y^2$ the two minimizing curves are inverses describing the same path. They reach $(1,1)$ since the two endpoint derivatives agree. Evaluating (6) on this path shows that the right sides of (7) and (8) agree there.

For fixed $y$, (8) is a linear functional of the vector $(x,\sqrt{1-x^2})$, whose $\ell_P$ norm is $M(x)$. For $x_0\le x<1$ this vector is a nonnegative combination of the vectors at $x_0$ and $1$, with strictly positive coefficient at $x_0$. At $1$ the linear form equals $1\ge2^{-g}M(y)$. Consequently the triangle inequality propagates a strict bound at $x_0$ to this whole region. It remains to show
$$
 D(x,y):=1+xy I(x,y)-2^{-g}M(x)M(y)>0
 \quad (x+y^2\le1,\ 0<y\le3/4). \tag{9}
$$

## 6. Certifying the last two variables

**Edges.** For $x\ge0.99$ we have $y\le0.1$. The $\ell_1$ bound gives $M(x)\le1.142$ and $M(y)\le1.1$, with product below $2^g$. For $r=\min(x,y)\le\delta=1/1024$, set $w=\max(x,y)$. We have $M(r)\le1+r^P$. If $w$ lies outside $[0.45,0.9]$, monotonicity and
$$
 (1+\delta)\max(M(0.45),M(0.9))<2^g
$$
suffice. Otherwise $z<10^{-4}$ and $I\ge0.999\sqrt{1-x^2}$ by (7). If $r=y$, use the smaller endpoint value of $w\sqrt{1-w^2}$ on the given interval. If $r=x$, use $w\ge0.45$. In either case $xyI>0.39 r>r^P$, since $\delta^{P-1}<0.39$. The program checks these numerical margins.

**Interpolation.** Extend the formula for $D$ to rectangles within $0<x,y<1$ with $z\le1/2$, even across the curve $x+y^2=1$. The square of the integrand in (7), with its leading factor included, is
$$
 1-\frac{x^2 t^2}{(1-y^2)(1-x^2(1-t^2))}.
$$
It is concave and nonincreasing in each variable separately. This follows from convexity and monotonicity of $a^2/(1-ca^2)$ and $1/(1-a^2)$ for $0<a<1$, $0\le c\le1$. Taking the square root preserves both properties. Multiplication by the variable preserves concavity here because the second derivative becomes the variable times the old second derivative plus twice the nonpositive first derivative. Thus $xyI$ is separately concave.

On the other hand, $M''(a)\ge-(1-a^2)^{-3/2}$. Indeed the norm is convex in its two coordinates and its partial derivative in the second is between zero and one. The only negative curvature needed in the chain rule is the second derivative of $\sqrt{1-a^2}$. Since $2^{-g}M\le1$, a rectangle $[a,b]\times[c,d]$ in the extended region has
$$
 D_{xx}\le (1-b^2)^{-3/2},\qquad D_{yy}\le(1-d^2)^{-3/2}.
$$
For $f''\le K$ the function $f(x)-Kx^2/2$ is concave, so a chord over an interval of length $l$ is at most $Kl^2/8$ above $f$. Apply this twice. Positivity follows if every corner of the rectangle exceeds
$$
 E=\frac18\left(\frac{(b-a)^2}{(1-b^2)^{3/2}}
                 +\frac{(d-c)^2}{(1-d^2)^{3/2}}\right).
 \tag{10}
$$
Only the extended formula is interpolated. We never apply the first pointwise minimization outside its stated domain.

**Corner arithmetic.** In (7) expand $\sqrt{1-zt^2}$ through order $H=16$ in $zt^2$ and double its last coefficient. Every nonconstant coefficient is negative, and successive absolute terms have ratio at most $1/2$. This is a lower polynomial. For the other factor truncate the positive series for $(1-s(1-t^2))^{-1/2}$ at $K=40$. The product gives a lower bound, even if the first polynomial were negative there. Put
$$
 c_{j,0}=-\frac{\binom{2j}{j}}{4^j(2j-1)(2j+1)},\qquad
 c_{j,k}=c_{j,k-1}\frac{2k-1}{2k+2j+1}
$$
with $c_{H,0}$ doubled before recurrence. These coefficients integrate the product term by term, using the ratio for $\int_0^1 t^{2j}(1-t^2)^k\,dt$ and the binomial coefficients. Thus
$$
 I(x,y)\ge\sqrt{1-s}\sum_{j=0}^H z^j\sum_{k=0}^K c_{j,k}s^k .
$$

The program `barrier.py` starts at $[\delta,0.99]\times[\delta,0.75]$. It discards only boxes with $a+c^2>1$. When $z(b,d)\le1/2$ it tries the four comparisons against (10), replacing $I$ by this lower polynomial. If a box is neither discarded nor certified it is split into four equal rectangles. Endpoints and domain tests are rational. All comparisons involving transcendental functions use strict separation of Arb balls. The run certifies 2,204 boxes, discards 1,493 and reaches depth 21, using 3,627 distinct corners. No unresolved box remains. This proves (9), hence Theorem 2.

## 7. Independent rational check of the construction

The program `challenge.py` avoids real-number libraries. It rounds each positive $d$-th root upward to the next multiple of $10^{-23}$ using two integer-power comparisons. For logarithms it reduces the argument to $1\le a\le2$ by powers of two. It bounds $\ln a$ via the first 40 terms of $2\operatorname{arctanh}((a-1)/(a+1))$, with each rounding error and the geometric tail included. It lower-bounds both entropies. In the score the resulting positive upper numerator is divided by the lower rate. This gives a second direct evaluation for the short path.

For the long path at the center, use the **unnormalized** first line of (6), with $A(v)=\sqrt{(1+\eta)(\rho+v^2)}$ and $B(u)=\sqrt{\eta+u^2}$, replacing the constant 1 by $A(1)$. The minimum cost there is
$$
 C_*=\sqrt{(1+\rho)(1+\eta)}
       +\sqrt\eta\int_0^1\frac{\sqrt{1-\eta v^2/\rho}}
                                    {\sqrt{1+v^2/\rho}}\,dv .
$$
The degree-15 binomial sum in $\eta v^2/\rho$ overestimates the numerator because all omitted coefficients are negative. The alternating degree-64 sum in $v^2/\rho$ overestimates the reciprocal denominator. Both are positive. Multiply and integrate exactly.

Since $B''\le1/\sqrt\eta$, Taylor expansion at the minimizing abscissa gives
$$
 C_{1/2}-C_*\le
 \frac{1}{\sqrt\eta}\frac{\eta(1+\eta)\rho^2}{(\rho-\eta)^3}
 \frac{k+3}{24k^3}.
$$
The middle factor bounds $f'(v)^2$. The integral of squared distance to the midpoint is $1/(12k^3)$ in each of $k-1$ intervals. On the interval adjacent to zero the abscissa is forced to zero, so this integral is $1/(3k^3)$. The resulting score is below $0.3773097840849093$.

For $\tau=9/20$, let $A,B$ denote the two unnormalized unit prices in (1). The identity $C_\tau=A(1)+\int B(u(v))\,dv-\int u(v)\,dA(v)$ still holds. Divide the height into 4,096 equal intervals $[a,b]$. In each one use the upper estimate $f(\min(1,b+1/(2k)))$ for $u$ in the positive integral. In the negative integral use zero if $a<1/k$, otherwise $f(a-1/(2k))$ rounded down. For these nondecreasing lower estimates $l_i$, the sum $A(1)-\sum_i l_i(A(b_i)-A(a_i))$ has nonnegative coefficients after collecting terms. Upper root estimates thus suffice for the $A$ values. The resulting score is below $0.3771741595631483$.

To reproduce the three checks run the following with assertions enabled.

```sh
uv run --python 3.12 check.py
python3 challenge.py
uv run --python 3.12 barrier.py
```

The first command is sufficient for the numerical part of Theorem 1. The third checks the comparisons for Theorem 2. The analytic reductions and the circuit theorems cited from [1] require mathematical review.

## 8. Beating the ordinary path limit

The reason (4) can be bypassed is that the column of a Walsh matrix knows more than the monomial it is sending. It knows which coordinates belong to the column but are absent from that monomial. We can let those coordinates leave the root at a different rate. This is Ye's query conditioning for partial match [2, pp. 208–209, (A.28)]. We apply it to an integer Walsh factorization, optimize its two simultaneous horizontal motions and obtain a second sharp interval for the score.

**Theorem 3.** Theorem 1 holds with $0.377017273549$ in place of $0.377309784085$. Thus the wire exponent can be taken to be $1.377017273549$.

Give the path a second horizontal coordinate $w_i$, decreasing from $1$ to $0$ on the same steps as $u_i$. Write $\Delta u_i=u_i-u_{i+1}$ and likewise for $v,w$. Define
$$
\begin{aligned}
 C_\tau^+={}&\sum_{i=0}^{k-1}
 (\rho+v_i^{1/\tau})^\tau
 \big((\Delta u_i)^{1/(1-\tau)}
       +\eta(\Delta w_i)^{1/(1-\tau)}\big)^{1-\tau}\\
 &+\sum_{i=0}^{k-1}
 \Delta v_i(\eta+u_{i+1}^{1/(1-\tau)})^{1-\tau}.
\end{aligned}\tag{11}
$$
Define $F_\tau^+$ by replacing $C_\tau$ in (1). The ordinary case has $w=u$.

### From monomials to the conditioned path

We give the details for the special case needed here, following [1, Definitions 18.5 and Proposition 18.8] and [2, Lemma A.33 and (A.28)]. This also gives a direct proof of the construction input in §2. Fix the schedule and the densities throughout. Put $X,Y\subseteq[\ell]$ of sizes $p\ell,q\ell$. The integer identity
$$
 (-1)^{|X\cap Y|}=\sum_{U\subseteq Y}(-2)^{|U|}\mathbf1[U\subseteq X]
$$
allows a gate to collect several monomials $U$. The desired left coefficients are zero or one. Each right coefficient is a sum of integer weights.

At round $i<k-1$ the universe is $W$, initially $[\ell]$. Its partition known to the column consists of $U\cap W$, $(Y\setminus U)\cap W$ and $W\setminus Y$, of sizes $M,b,c$. Call the last two classes optional and outside. The three sizes are part of the gate label. Require a root $T\subseteq W$ containing $U\cap W$ and having
$$
 b'=\lceil b w_{i+1}/w_i\rceil,\qquad
 c'=\lceil c u_{i+1}/u_i\rceil
$$
optional and outside elements. From a covering family for the label, the pair $(Y,U)$ chooses one such root. The row side, given $T$, reports $h=|X\cap T|$ and chooses a core $D\subseteq X\cap T$ of size $j=\lceil h(1-v_{i+1}/v_i)\rceil$ from a covering family for that $h,T$. In each family fix an order and always take the first eligible owner. Continue in $T\setminus D$. In the final universe the column reports its remaining monomial exactly, and the row tests inclusion.

Each complete sequence of labels, roots, cores and terminal monomial specifies a middle gate. The row checks all row choices and final inclusion. The column sums $(-2)^{|U|}$ over monomials consistent with all column choices given the sequence. For a fixed $X,Y,U$, exactly one sequence passes both sides if $U\subseteq X$, and none otherwise. At a root we discard no coordinate of the remaining monomial, and at a core all discarded coordinates are known to be in $X$. This proves the identity by induction. In particular the column may use $Y$ as well as $U$ to select roots. There is no need for a single root function of $U$ alone.

### Counts for a fixed color

Color by the list of sizes $(M,b,c,h)$ and the terminal monomial size. There are $\ell^{O(k)}$ colors. A color determines how many coordinates leave at each upper step (outside $T$) and lower step (in $D$). At the terminal step these two sets are the complement of the reported monomial and the monomial itself.

At a given root label put $K=M+b'+c'$. A uniform $K$-subset serves one fixed partition with probability $\binom b{b'}\binom c{c'}/\binom{|W|}{K}$. At the core step a uniform $j$-subset of $T$ serves a fixed $h$-set with probability $\binom hj/\binom Kj$. At each choice take independent draws numbering $\ell^2$ divided by that probability, rounded up. Use independent families at different rounds and labels, including the underlying sets in the labels for sampling. The failure probability for a given request is at most $e^{-\ell^2}$. Even including every possible partition and subset, there are only $2^{O_k(\ell)}$ requests. Thus all are covered with probability tending to one.

For a fixed sequence of sets of this color, the expected multiplicity in the sampled families is at most a polynomial in $\ell$ times
$$
 \Pi=\prod_{i<k-1}\left[\binom{b_i}{b'_i}
                 \binom{c_i}{c'_i}\binom{h_i}{j_i}\right]^{-1}.
$$
This follows by dividing each draw count by the number of possible subsets and using independence across steps. Let $N_L$ count set sequences consistent with the row sizes, cores contained in $X$ and terminal inclusion. Let $N_R$ count set sequences admitting at least one column witness $U\subseteq Y$ with the stated sizes, root containment and partition counts, and terminal monomial. We ignore the specific owner choices. These counts are the same for every row, respectively column, by permutation symmetry. Expectation, Markov's inequality and a union bound over the colors give a realization with average degrees at most polynomial factors times $N_L\Pi,N_R\Pi$ in all colors, simultaneously with covering.

Here is the repair to maximum degrees [2, Lemma 12.10]. If there are $J$ colors, at least half of all columns have degree at most $2J$ times each color average, simultaneously. Make $\ell+1$ copies with simultaneous coordinate permutations of rows and columns. Independent uniform permutations miss a good copy for a specified column with probability at most $2^{-\ell-1}$, so some family covers every column. Each column uses just one good copy and every row uses all copies. Entries are unchanged by simultaneous permutation. The row averages rise by at most $\ell+1$. Repeat with the roles exchanged. This gives the required maximum degree bounds with polynomial overhead.

### Summing the exit costs

For fixed $0<a<1$ and $j=\lceil an\rceil$, the inverse binomial $\binom nj^{-1}$ is at most a polynomial factor times $a^j(1-a)^{n-j}$. For example the binomial mass at a mode is at least $1/(n+1)$, and the indicated index is at most one step away with adjacent ratio bounded by a polynomial for fixed $a$. The case $n=0$ gives one. In $\Pi$, assign the core factors to the row and the root factors to the column.

For a row-consistent sequence the product of the assigned coordinate factors is fixed by its color. An $X$ coordinate leaving at an upper or lower step $i$ receives respectively $v_i$ or $\Delta v_i$. A coordinate outside $X$ can only leave at an upper step and receives one. Similarly, for one witness per column-consistent sequence an outside coordinate receives $\Delta u_i$ at an upper exit and $u_{i+1}$ at a lower exit. A coordinate of $Y$ receives $\Delta w_i$ at an upper exit. At a lower exit it is either in the monomial with factor one, or optional with factor $w_{i+1}\le1$. We upper-bound this last choice by one, counting the sequence just once. These products follow by telescoping successive survival fractions, including the terminal step.

For clarity, write $e$ for a type of exit. For a given color the product of arbitrary weights $z_e>0$ over all coordinates is constant because the multiplicities of exits are fixed. In $N_L^\tau N_R^{1-\tau}\Pi$ insert $z_e^{1/\tau}$ on the row side and $z_e^{-1/(1-\tau)}$ on the column side per coordinate. The assigned row and column factors are likewise raised to $1/\tau$ and $1/(1-\tau)$ on the respective sides. A list of exit types for the coordinates determines all sets of the sequence. Dropping size constraints therefore bounds each sum by a product of one-coordinate sums. Denote those sums for coordinates outside and inside $X$ by $L_0,L_1$ and for coordinates outside and inside $Y$ by $R_0,R_1$.

Use the entropy inequality
$$
 L_0^{1-p}L_1^p\le
 \frac{\rho L_0+L_1}{\rho^{1-p}2^{h(p)}},\qquad
 R_0^{1-q}R_1^q\le
 \frac{R_0+\eta R_1}{\eta^q2^{h(q)}}.
$$
In the two numerators the exit contributions have the forms $z_e^{1/\tau}a_e,z_e^{-1/(1-\tau)}b_e$. At an upper step the pair $(a_e,b_e)$ is
$$
 (\rho+v_i^{1/\tau},\;(\Delta u_i)^{1/(1-\tau)}
                        +\eta(\Delta w_i)^{1/(1-\tau)}).
$$
At a lower step it is $((\Delta v_i)^{1/\tau},\eta+u_{i+1}^{1/(1-\tau)})$. Taking $z_e=(b_e/a_e)^{\tau(1-\tau)}$ makes the contributions equal to $a_e^\tau b_e^{1-\tau}$. Both numerators become (11). Raising to the powers $\ell\tau,\ell(1-\tau)$, respectively, and summing over colors gives
$$
 \log V(\tau)\le\ell F_\tau^+ + O_k(\log(\ell+1)).
$$
The implicit polynomial constants may depend on all the ratios of the fixed staircase. The weights and prices entered only in estimating the fixed circuit. This is why interpolation of that circuit remains valid.

### Certificate for Theorem 3

For the outer interval change the join to $19/40$ and retain the 20 steps of §3. At the inner interval take
$$
\begin{aligned}
 k&=200000,& K&=1.81228397,\\
 p&=0.39864636,&q&=0.2052259,\\
 \rho&=2.05669115,&\eta&=0.093026665 .
\end{aligned}
$$
Take $v_i=1-i/k$ and $u_i=\sqrt{\eta/K}(1-(i-1/2)/k)$ for $1\le i<k$, keeping all prescribed endpoints. Use
$$
 \Delta w_i=\frac{\Delta u_i}{Z\sqrt{K+v_i^2}},\qquad
 Z=\sum_{i=0}^{k-1}\frac{\Delta u_i}{\sqrt{K+v_i^2}} .
 \tag{12}
$$
These increments are positive and sum to one. Section 9 explains this choice.

| Steps | Tilt | Upper bound on the score |
|---|---|---|
| 20 | $3/8$ | 0.376017286253556 |
| 20 | $19/40$ | 0.375933549715411 |
| 200000 | $19/40$ | 0.376619466314646 |
| 200000 | $1/2$ | 0.377017273548773 |

The program `conditioned.py` evaluates (11) at these parameters using Arb, enclosing also the normalizing sum in (12). Each endpoint is strictly below $0.377017273549$. The same extraction, fixed-circuit interpolation and rebalancing as in §3 prove Theorem 3. There is no need to tensor circuits of different target lengths.

## 9. The new limit after conditioning

**Theorem 4.** For every choice of schedules in (11), positive prices and positive rate,
$$
 F^+_{1/2}/R(p,q)>0.377017273548.
$$
This lower limit is specific to (11) and the extraction rate of §2. In particular it allows the path and both prices to be optimized separately at each tilt. The central tilt remains an obstruction for any collection of such estimates.

**Proof.** In this section use $g=0.377017273548$ and recompute $P,M$ as in §4. Again it suffices to prove (5), now for the normalized conditioned cost $W^+$. Set $d=\sqrt{1-y^2}$. For a horizontal move of lengths $du,dw\ge0$ at height $v$ its cost is
$$
 \sqrt{1-x^2+x^2v^2}\sqrt{d^2du^2+y^2dw^2}.
$$
For a vertical move the price is $B(u)$ of §4. Choose $t\ge0$ with $t^2+x^2<1$. By Cauchy–Schwarz the horizontal cost is at least
$$
 A_t(v)\,du+ty\,dw,\qquad
 A_t(v)=d\sqrt{1-x^2-t^2+x^2v^2}.
$$
The second term sums to $ty$. Write $z=\sqrt{1-t^2}$, $h=\sqrt{1-x^2-t^2}$. The two identities in (6), with the new horizontal price, give two useful bounds.

* The first starts at $A_t(1)=dz$. At each height,
$$
 B(u)-u A_t'(v)\ge xy\frac{h}{\sqrt{h^2+x^2v^2}}
$$
by taking the scalar product of $(y,d\cdot u)$ with the unit vector proportional to $(h,xv)$ and multiplying by $x$. Equivalently, minimize over all nonnegative abscissae, including values beyond one. Integration gives
$$
 W^+\ge dz+ty+yh\operatorname{atanh}(x/z)=:W_1(x,y,t).
 \tag{13}
$$
* The second starts at $B(1)=x$. Here
$$
 A_t(v)-v B'(u)\ge \frac{dhy}{\sqrt{y^2+d^2u^2}}\ge dhy
$$
by the same scalar product inequality. Thus $W^+\ge x+y(t+dh)$. Taking $t=\sqrt{1-x^2}/\sqrt{1+d^2}$ gives
$$
 W^+\ge x+y\sqrt{(1-x^2)(2-y^2)}=:W_2(x,y).
 \tag{14}
$$

To see where the construction came from, return to unnormalized prices. Split the horizontal price by taking $K=\rho-(1+\rho)t^2$. The lower estimate per step is $\sqrt{K+v^2}\,\Delta u+\sqrt{\eta(\rho-K)}\,\Delta w$. Equality requires $\Delta w/\Delta u=\sqrt{(\rho-K)/\eta}/\sqrt{K+v^2}$. The stationary vertical abscissa is $u=v\sqrt{\eta/K}$. These equations suggest the straight line and the normalized reciprocal weights of (12). Neither exact equality nor optimality of the chosen decimal parameters is assumed in the upper proof.

**Boundary comparisons.** For fixed $y$, $W_2$ is a linear functional of $(x,\sqrt{1-x^2})$. At $x=1$ it is at least $2^{-g}M(x)M(y)$. At $x=0$ it is strictly larger for $y\ge0.94$, by monotonicity and a check at $0.94$. This proves (5) for these $y$ by the same cone argument as §5. At $x=0.98$ verify strict comparison for all $y$ by splitting $[0,1]$ into 128 intervals. In each take $W_2$ at the left endpoint and bound $M(y)$ by its maximum on that interval. A second application of the cone argument covers $x\ge0.98$.

For $r=\min(x,y)\le\delta=1/1024$ the total horizontal cost is at least $\sqrt{1-x^2}$ by the triangle inequality. Also (13) with $t=0$ gives $W^+\ge\sqrt{1-y^2}$. Thus $W^+\ge\sqrt{1-r^2}$. This suffices if the larger variable is outside $[0.45,0.9]$ by comparing $\sqrt{1-\delta^2}$ with $2^{-g}(1+\delta)\max(M(0.45),M(0.9))$. Otherwise put $t=y$ in (13). Since $\operatorname{atanh}(u)\ge u$ on $[0,1)$,
$$
 W^+\ge1+xy\sqrt{1-\frac{x^2}{1-y^2}}>1+0.39r>1+r^P .
$$
When $y$ is smaller the middle inequality follows by checking $x=0.45,0.9$ with $y=\delta$, since the squared coefficient is concave in $x^2$. When $x$ is smaller use $y\ge0.45$ and $1-y^2\ge1-0.9^2$.

**Interior comparisons.** For fixed $t$, (13) is separately concave. Indeed $f(u)=\sqrt{1-u^2}\operatorname{atanh}u$ has $f''(u)=-\operatorname{atanh}(u)/(1-u^2)^{3/2}$ and $h\operatorname{atanh}(x/z)=z f(x/z)$. The other terms are separately concave. So is (14), since $y\sqrt{2-y^2}$ is increasing and concave on $[0,1]$. Hence (10) applies to either lower estimate minus the discounted norms.

Start with $[\delta,0.98]\times[\delta,0.94]$. Try (14) at all four corners. If it fails, use a **single** trial $t$ for the rectangle, chosen near a maximum of (13) at its center by 40 bisections on the derivative. Accept this trial only if $x^2+t^2<1$ even at the right edge and all four comparisons strictly pass. Otherwise subdivide in both coordinates. The comparisons are independent of the accuracy of the maximization. We do not interpolate a maximum of different functions. The run uses 894 rectangles certified by (13), 43 by (14), and reaches depth 21. All corner inequalities use 128-bit balls. This proves Theorem 4.

Run `uv run --python 3.12 conditioned.py` in the directory containing `check.py` for both conditioned theorems. An independent integer calculation, `python3 replica.py`, bounds the denominator in (12) from below by rounding each summand down. It bounds the horizontal cost after factoring out $\Delta u_i$, computes the square roots at the center using integer inequalities at scale $10^{24}$, and uses groups of 40 consecutive heights at $19/40$. In each group the reciprocal weight is largest at the lowest height and both ordinary prices are largest at the highest height. This gives strict upper bounds $0.377017273548772320$ at the center and $0.376642939853686267$ at $19/40$.

## 10. Direct versions of the two remaining circuit inputs

For completeness we verify the asymptotic forms of extraction and rebalancing used above. In the extraction we allow an unspecified constant times $\log(\ell+1)$ in the loss. This has no effect on either exponent. The input lemmas themselves are due to the prior work discussed in [1, §18].

### Simultaneous extraction

Let $S\subseteq\mathbb F_2^\ell$. For a uniformly random subspace $A$ of codimension $a$ we claim that $\Pr(S+A=\mathbb F_2^\ell)>1/2$ if $a+s\le\ell$ and $|S|\ge2^{a+s+11}$, where $s=\lceil\log_2(\ell+1)\rceil$.

Start with a uniform subspace of codimension $a+s$ and take a uniform random coset. For each element, membership has probability $2^{-a-s}$. For any two distinct elements the membership indicators have nonpositive covariance because the coset has a fixed size and the affine group is doubly transitive. The count from $S$ has mean at least $2^{11}$ and variance at most the mean. By Chebyshev the expected missing fraction is at most $2^{-11}$. By Markov the initial missing fraction $z_0$ is at most $2^{-7}$ except with probability at most $1/16$.

Adjoin $s$ independent uniform random vectors, one at a time, allowing redundant vectors. Conditionally on the old covered set the expected missing fraction at the next step is $z_i^2$ since a point and its random translate must both be missing. Except with total probability at most $\sum_{i\ge0}2^{-i-4}=1/8$, we have $z_{i+1}\le 2^{i+4}z_i^2$ at every step. Since $\sum_{i\ge0}(i+4)2^{-i-1}=5$, the successful event gives $z_s\le 2^{-2\cdot2^s}<2^{-\ell}$, hence full coverage. Complete to codimension $a$ uniformly if needed. Invariance under invertible linear maps makes the final subspace uniform.

Use $S$ and $T$ for the weight layers. Their sizes are at least $2^{h(p)\ell}/(\ell+1)$ and $2^{h(q)\ell}/(\ell+1)$ by the binomial mass at a mode. Thus for $1\le m\le R(p,q)\ell-O(\log(\ell+1))$, with sufficiently large loss, choose codimensions $a,b$ summing to $\ell+m$ and satisfying the two size conditions above. For example make $a=\lfloor\log_2 |S|\rfloor-s-11$ and put $b=\ell+m-a$. Choose a uniform pair of subspaces $A,B$ with those codimensions and $B\subseteq A^\perp$. Each marginal is uniform since the number of compatible partners depends only on dimension. Positive probability remains for both coverings.

The dot product gives a perfect pairing between $B^\perp/A$ and $A^\perp/B$, each of dimension $m$. Choose representatives of their classes in $S$ and $T$ respectively, possible by the coverings. Their dot products are unchanged by the choices. In dual bases this submatrix is $H_m$. This proves the form of extraction required in §§3 and 8.

### A potential for the rebalancing recursion

Let $V_*=\max_\tau\min_j V_j(\tau)$ for the finite collection computing $H_m$. Use natural logarithms in this paragraph. For $a,b>0$, and fixed $\kappa>0$, put
$$
 P(a,b)=\exp\max_{0\le u\le1}\left(u\ln a+(1-u)\ln b+\kappa u(1-u)\right).
$$
Let $u_*$ be the maximizer. The expression inside the maximum falls by at least $\kappa(u-u_*)^2$, also when $u_*$ is an endpoint. For positive degree pairs $(r,s)$ it follows by completing a square that
$$
 P(ar,bs)\le P(a,b) r^{u_*}s^{1-u_*}
 \exp\left(\frac{(\ln r-\ln s)^2}{4\kappa}\right).
$$
Let $B_0$ be the largest absolute log difference over the finite degree lists. Choose the circuit minimizing volume at $u_*$. The sum of the child potentials over its colors is at most $P(a,b)V_*\exp(B_0^2/(4\kappa))$.

Concretely, for each color take the part of the circuit through gates of that color and tensor it with its own circuit for the remaining factors. The sum is correct by distributivity since every child computes the same remaining matrix. Concatenating the gates costs at most the sum of left degrees times $r$, and likewise on the right with $s$, so $a,b$ pass to the child as $ar,bs$. At an empty tensor power the weighted cost $a+b$ is at most $2P(a,b)$. Starting at $a=b=1$ for $t$ factors gives
$$
 d_L+d_R\le2\exp\left(\kappa/4+tB_0^2/(4\kappa)\right)V_*^t .
$$
Set $\kappa=\sqrt t$ for $t\ge1$. This proves (2) with an explicit subexponential factor. It also explains why the maximizing tilt can be handled by a different circuit at each node.

## References

1. Lixi Ye. [Depth–Size Tradeoffs for the Walsh–Hadamard Transform](https://arxiv.org/abs/2612.27217v2). December 31, 2026 revision, §18 and Appendix C. See especially Proposition 18.8, the discussion after (18.13), Remark 18.11, Lemma 18.12 and Theorem 18.14.
2. Lixi Ye. [New Perspectives on Depth-2 Linear Circuits](https://arxiv.org/abs/2612.05835v1). December 3, 2026. Theorem 12.20 and Proposition 12.18 for partial match. See Appendix A.12, especially Lemma A.33 and the query-conditioned cost (A.28) on p. 209.
3. Masamichi Iizumi. [Sparse Representations of the Binary Inner Product and Depth-Two Walsh–Hadamard Circuits](https://doi.org/10.5281/zenodo.25220519), December 2026. Ye develops the use of shared gates beyond this construction.
4. Big O Speedrun. [Depth-two Walsh–Hadamard transform](https://bigospeedrun.com/other/walsh-hadamard-depth-two). Race definition and comparison, January 1, 2027.
