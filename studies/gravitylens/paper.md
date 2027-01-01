## Abstract

Observe an isolated system of $n\ge2$ Newtonian point masses from one plane, using the highest angular harmonics of the tidal potential at one instant. The number of bodies and the physical units are known. For almost every state the masses, positions and velocities are determined by the values and first derivatives through harmonic $2n+1$, starting at harmonic two, and just **$n+1$ real second-derivative readings**. Only relabeling and a simultaneous reflection through the plane remain. Every fixed list of $n$ scalar linear second-derivative readings fails on an open set, even with all values and first derivatives. At high speed it can admit at least $2^{n-1}$ inequivalent explanations.

The full budget can be reduced to $7n+1$ real readings by linear projections. Almost every $7n$-reading layout fails for every split between orders. With uncompressed data, generic positions and masses suffice at **every** velocity, including radial motion and instantaneous rest, with stability against distant fits. For four or more bodies we identify the mass variations as the only flat directions of their dimension in the local data geometry. The distinction from the straight-path inverse problem comes from the sources' mutual gravity.

## 1. What the plane measures

[OpenAI, *Tidal observation and steering in the Newtonian N-body problem*, §2, Theorem 2.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Tidal-observation-and-steering-in-the-Newtonian-N-body-problem-December-29-2026/paper.pdf) studies the inverse geometry of moving masses separately from the encounter dynamics in that paper. Its trajectories in this inverse problem are straight lines. In three dimensions, values and first time derivatives of $2n$ complex harmonics and second derivatives of $n$ of them recover nonradial paths with separated nodes up to **independent** reflections. A radial path can have a continuum of alternatives even using all time derivatives. What happens to the inverse problem if we observe the actual acceleration of an interacting system? How much information about acceleration is indispensable?

Let $\mu_i>0$ denote the unknown masses. Write $X_i=(p_i,h_i)\in\mathbb R^3$ for positions relative to a fixed inertial origin and $V_i$ for velocities. We identify horizontal vectors with complex numbers by $\Pi X=X^1-iX^2$ and take $p_i=\Pi X_i$. With gravitational constant one let
$$
 A_i=\ddot X_i=\sum_{j\ne i}\mu_j\frac{X_j-X_i}{|X_j-X_i|^3}.
 \tag{1}
$$
All initial points are distinct and avoid the origin. We use these measurements at time zero, with their indicated time derivatives,
$$
 M_m(t)=\sum_i\mu_i\frac{(\Pi X_i(t))^m}{|X_i(t)|^{2m+1}},\qquad m\ge2 .
 \tag{2}
$$
Up to $4^{-m}\binom{2m}{m}$ these are the coefficients of $\rho^m e^{im\theta}$ in the Newtonian potential restricted to a horizontal circle of radius $\rho$ around the origin. This follows by the binomial expansion of each inverse distance, since only the $m$th power of the linear term reaches frequency $m$ at this order. We use neither the constant potential nor the uniform force.

Let $F_j$ denote the real vector of the real and imaginary parts, in that order, of $M_m^{(j)}(0)$ for $m=2,\ldots,2n+1$. Each vector has $4n$ real entries. A scalar linear reading means a fixed real linear combination of entries of one derivative order. A count of scalar readings refers to the recorded numbers. Implementing a combination may still require access to all the contributing harmonics.

**Theorem 1 (sharp acceleration count).** Given $F_0,F_1$, the first $n+1$ entries of $F_2$ determine the state globally up to permutation and common reflection for generic positions and velocities, for **every** fixed positive mass list. Competitors can have other positive masses and nongeneric states. On this generic set the data map has injective differential.

No $n$ fixed real linear readings of the second derivatives suffice generically, even allowing any finite orders $m\ge2$ in each combination and giving the entire sequences of values and first derivatives. There is a nonempty open set of true states with at least $2^{n-1}$ inequivalent solutions.

**Theorem 2 (total budget).** Take $3n$ real linear readings of $F_0$ and $3n$ of $F_1$, with generic matrices chosen independently, and keep the same explicit $n+1$ readings of $F_2$. These $7n+1$ numbers determine a generic state globally up to the stated symmetries. The differential has full rank there. For every split of $7n$ readings among the three orders, almost every choice of matrices fails on an open set. This last assertion concerns generic layouts. We make no impossibility claim for a specially designed $7n$-reading layout that is singular on every straight-path state.

Here generic means outside a semialgebraic subset of strictly smaller dimension in the indicated parameters. It yields an open dense full-measure set after taking the closure of the exclusion. In Theorem 2 the state includes the masses. We use standard facts on semialgebraic dimension, including preservation of semialgebraicity by projection, the finite-fiber dimension bound and the characterization of zero-dimensional sets as finite. They apply because distances and all measured jets used here are algebraic functions on the open physical domain.

**Theorem 3 (uncompressed data and radial motion).** Use all of $F_0,F_1,F_2$.

1. For generic positions and masses, at every velocity, the inverse has a local Lipschitz error bound against **all** physical fits sufficiently close in data space. No prior compact box of candidate states is required.
2. For generic positions at every prescribed positive mass list, the inverse is locally regular for **all** velocities, including zero. For generic positions and masses together, the global candidate list is finite at every velocity.
3. With two or three bodies, assume the horizontal positions are affinely independent, the projected nodes defined below are distinct and nonzero, and no height vanishes. Every velocity then gives global uniqueness, including the static case.
4. For $n\ge4$, at generic positions and masses, the normalized horizontal accelerations together with the values at time zero already distinguish all competing positions and masses. These accelerations can be extracted from $F_0,F_1,F_2$ at any velocity.

Consequently $F_0,F_1,F_2$ determine the state at generic positions and masses simultaneously for every velocity list for every $n\ge2$. With $F_0,F_1$ supplied one may keep only $2n+1$ generic real linear projections of $F_2$ for this uniform uniqueness conclusion, or only $n+1$ for all radial motions. Neither count can be lowered while retaining its generic-layout guarantee. The error bound in part 1 concerns full data, with constants that may depend on the state.

## 2. Reduction to one hidden scale per body

We recall the separation step from the source and use derivatives of the *actual* trajectories. Put
$$
 r_i=|X_i|^2,\quad b_i=p_i/r_i,\quad w_i=\mu_i/\sqrt{r_i},
 \quad t_i=\Pi V_i/r_i,\quad a_i=X_i\cdot V_i/r_i .
$$
Thus $r_i$ is a squared distance. Suppose $b_i$ are distinct and nonzero. At zero, $M_m=\sum w_i b_i^m$. The matrix $(M_{2+j+k})_{0\le j,k<n}$ factors as $V\operatorname{diag}(w_i b_i^2)V^\top$ with $V_{ji}=b_i^j$. It is invertible. The monic polynomial of degree $n$ annihilating the sequence is obtained by solving the recurrence with this matrix. Its roots are the $b_i$, after which the weights follow by Vandermonde inversion. A competitor with a zero or repeated node cannot give this invertible matrix with only $n$ bodies.

This inverse is smooth after a local ordering of the roots. Differentiating it gives
$$
 a_i=-w_i'/w_i,\qquad t_i=b_i'+2a_i b_i .
$$
Thus $F_0,F_1$ recover $(b_i,w_i,t_i,a_i)$, which are $6n$ real scalars. Conversely these give **all** values and first derivatives in (2). For any off-plane candidate at a given site we need only choose
$$
 0<r<|b|^{-2},\quad
 p=rb,\quad h=\pm\sqrt{r-r^2|b|^2},\quad
 \mu=w\sqrt r,\quad \Pi V=rt,\quad V^3=(ar-p\cdot rt)/h .
 \tag{3}
$$
We use $x\cdot y=\operatorname{Re}(\bar x y)$ for horizontal vectors. At the endpoint $h=0$ one necessarily has $b\cdot(t-ab)=0$. At a true site with $h\ne0$ this is a proper hyperplane in the velocity, so generic first-order data exclude every equatorial competitor.

For $d=t-ab$, the normalized squared speed forced by (3) is
$$
 K(r)=\frac{|V|^2}{r}
 =a^2+r|d|^2+\frac{r^2(b\cdot d)^2}{1-r|b|^2}.
 \tag{4}
$$
Indeed $V-aX$ has horizontal part $rd$ and vertical part $-r^2(b\cdot d)/h$. This expression is strictly increasing in $r$ for $d\ne0$ and constant for radial motion.

Write
$$
 c_i=\Pi A_i/r_i,\qquad f_i=X_i\cdot A_i/r_i,\qquad e_i=f_i+K_i(r_i).
$$
Two differentiations give
$$
 \begin{aligned}
 M_m''=\sum_i w_i\big[&
 m(m-1)b_i^{m-2}t_i^2-2m(2m+1)b_i^{m-1}t_i a_i\\
 &+(2m+1)(2m+3)b_i^m a_i^2
 +m b_i^{m-1}c_i-(2m+1)b_i^m e_i\big].
 \end{aligned}
 \tag{5}
$$
The first three terms are known. When all second derivatives are supplied, $c_i,e_i$ are separately determined, for instance by differentiating the ordered inverse for $b_i,w_i$ twice. In fact $p_i/\mu_i^2=b_i/w_i^2$ and $r_i/\mu_i^2=1/w_i^2$ at every time. Their second derivatives are $c_i/w_i^2$ and $2e_i/w_i^2$ respectively.

## 3. Why one extra scalar removes the false scales

Let brackets $[\,\cdot\,]$ keep just our first $n+1$ scalar slots, including the real part first if a pair is split. Form the columns and linear maps
$$
 H_i=[w_i(2m+1)b_i^m],\qquad D_i(z)=[w_i m b_i^{m-1}z],\qquad
 U_i=\sum_{j\ne i}w_j b_j .
$$
Here $U_i$ is the horizontal acceleration at the origin from the other sources. We need the following open generic condition for every $i$,
$$
 \operatorname{rank}_{\mathbb R}(H_1,\ldots,H_n,D_i(U_i))=n+1 .
 \tag{6}
$$
To see it, fix $i$. In the last $n-1$ rows, starting at $m=3$, the $n-1$ columns $H_j$ for $j\ne i$ can be made invertible. The real and imaginary monomials used there are linearly independent as real functions on the complex plane, so their evaluation vectors span. Take distinct nonzero nodes realizing that rank and positive weights with $U_i\ne0$. Put $b_i=\epsilon e^{i\theta}$ and divide the last two test columns $H_i,D_i(U_i)$ by $\epsilon^2,\epsilon$, respectively. In the limit they are supported in the first two real rows and point along $e^{2i\theta},e^{i\theta}U_i$. Choose $\theta$ so they are independent. This proves that the relevant determinant polynomial is nonzero. At each fixed $\mu_i>0$ the attainable $(b_i,w_i)$ fill the open domain $w_i>\mu_i|b_i|$ off the equator. Thus (6) is generic even for each mass list.

Fix true positions and masses satisfying (6) with distinct nonzero nodes and all heights nonzero. Let $\ell$ be a nonzero real linear functional annihilating the $H_i$. A candidate in (3) has scale ratios
$$
 \lambda_i=\sqrt{\tilde r_i/r_i},\qquad
 \tilde p_i=\lambda_i^2 p_i,\qquad
 \tilde\mu_i=\lambda_i\mu_i.
$$
Each fixed choice of candidate signs gives analytic horizontal accelerations $\tilde c_i$ on the product of the open scale intervals. Collisions anywhere in this product are impossible because equal positions would have equal nodes. Let $S$ be the nonempty set of scales that change. At equality of the selected entries of (5) the unknown scalar $e_i$ terms drop out of
$$
 \ell\left(\sum_j D_j(\tilde c_j-c_j)\right)=0.
 \tag{7}
$$
This is a genuine restriction on the $|S|$ changed scales alone, with the others fixed to one. Indeed send any one such $\lambda_i$ to zero while holding the rest fixed. The other $c$-values stay bounded. Also
$$
 \tilde r_i\tilde c_i\longrightarrow
 \sum_{j\ne i}\frac{\tilde\mu_j\tilde p_j}{|\tilde X_j|^3}
 =U_i ,
$$
independent of their scales and signs. Condition (6) shows (7) cannot hold identically. Analyticity on the connected product before deleting the unchanged values ensures its semialgebraic zero set has dimension at most $|S|-1$.

Once the scales and signs are fixed, (5) and independence of the $H_i$ prescribe each individual difference $\tilde e_i-e_i$. The $f_i$ part is fixed by the two configurations alone. Thus at every $i\in S$ they prescribe
$$
 K_i(\tilde r_i)-K_i(r_i)=\text{a fixed real number}.
 \tag{8}
$$
For fixed true positions this is a nonconstant quadratic in that site's velocity, by (4) and the independent variation of $d_i$ when $h_i\ne0$. The constraints are in disjoint three-variable blocks. Admissible true velocity tuples for fixed competing scales have dimension at most $3n-|S|$. Allowing the scales in (7) increases this to at most $3n-1$. Taking the finite union over signs and changed sets and including the equatorial hyperplanes of §2 still gives an exceptional set. This argument controls a continuum of possible competitors without choosing any finite prior range of distances.

### Independent sign changes

If no scale changes, the velocities and positions only reflect site by site. To see why a nonglobal sign change fails generically even in the first real acceleration reading, put $f(X)=\operatorname{Re}((\Pi X)^2/|X|^5)$. The second spatial differential applied to the velocities is invariant under each individual reflection. The force contribution to $\operatorname{Re} M_2''$ is
$$
 \sum_{i<j}\mu_i\mu_j
 \frac{(\nabla f(X_i)-\nabla f(X_j))\cdot(X_j-X_i)}{|X_j-X_i|^3}.
 \tag{9}
$$
Choose a pair with different reflection signs and take $X_j=(1+\epsilon)X_i$ for $\epsilon\downarrow0$, with nonzero height and $f(X_i)\ne0$. Keep all other points separate, also after reflection. The pair term diverges as a nonzero multiple of $1/\epsilon$ by homogeneity of degree $-3$. The reflected pair stays apart. Consequently the two expressions differ as analytic functions, for every fixed positive mass list. The comparison extends analytically to the connected configuration space with the origins, collisions and reflected collisions removed. These are linear exclusions of codimension three. We may include the equators for this identity test. Thus equality for any noncommon reflection is exceptional.

### Rank and the lower bound

The derivative of the selected second readings in the hidden $r_i$ with all first-order data fixed has rank $n$ generically. To see it choose any off-plane velocities with every $d_i\ne0$ and increase all velocities by a common factor $B$. After dividing by $B^2$ the derivative converges to the columns $-H_i K_i'(r_i)$ for the original velocities, since the gravitational terms are independent of velocity. The derivatives in (4) are strictly positive. Together with the ordered inverse of §2 this gives the claimed full differential rank.

Now give the observer **all** values and first derivatives and fix any $n$ independent scalar linear second-derivative readings, each with finite harmonic support. Fewer or dependent readings can be completed to such a list. The resulting $n$ columns $H_i$ with these rows are invertible for generic nodes. Indeed applying the row functionals to $((2m+1)b^m)_m$ gives $n$ independent real polynomials by independence of the real and imaginary harmonics. Their evaluation vectors span. Nonzero weight factors do not affect rank.

Scale the true velocities by $B$, holding the positions and masses fixed. In the second readings divide by $B^2$. In (3) the competing velocities likewise scale by $B$ at fixed competing scales. The data at $B^{-2}=0$ are exactly the straight-path data, identical at the true scales for all $2^n$ sign patterns. For each pattern the derivative in the scales is now an invertible square matrix, by the preceding calculation. By the implicit function theorem for all sufficiently large $B$ a solution persists near each of these sign patterns at the same scaled data, since the acceleration correction is smooth in $B^{-2}$. This persists on an open set of true states. Ordered distinct nodes prevent new equivalences by permutation, and common reflection pairs the solutions. This proves Theorem 1.

The same high-speed mechanism explains a conditioning problem. With all lower-order data unchanged, the independent sign alternatives can be almost indistinguishable in readings normalized by the squared velocity scale. The extra scalar gives generic exact separation without a uniform relative error threshold.

## 4. Compressing to one above the state dimension

The parameter count is $7n$. A dimension count alone would not guarantee global uniqueness. We first show why independent compression of just the first two blocks is allowed. Denote the explicit $n+1$ entries from Theorem 1 by $G$.

The following differential ranks or lower bounds hold on a generic set,
$$
 \begin{array}{c|ccc}
 \text{map}&G&(F_0,G)&(F_1,G)\\ \hline
 \text{rank at least}&n+1&4n+1&5n .
 \end{array}
 \tag{10}
$$
For the first two use nonzero radial velocities $V_i=\alpha_i X_i$ as a rank witness only. Vary $t_i$ horizontally holding $a_i$ fixed, possible since $h_i\ne0$. At the radial state the speed term in (4) has no first variation in these directions. In (5) the coefficient on $\delta t_i$ is
$$
 -2w_i \alpha_i m(m+2)b_i^{m-1}.
$$
The complex Vandermonde matrix has full row rank for the used frequencies, at most $n$ of them. Thus these variations alone span the real scalar rows. The $3n$ base variables $(b_i,w_i)$ are recovered from $F_0$.

For the third column of (10), $F_1$ has rank $4n$ for $b_i'\ne0$ at every site. Write its complex entries as $\sum_i[w_i' b_i^m+w_i m b_i^{m-1} b_i']$. Variation of $b_i'$ and $b_i$ at fixed $w_i,w'_i$ spans the complex columns $m b_i^{m-1}$ and $m(m-1)b_i^{m-2}$. These are independent. A left null polynomial using powers $2,\ldots,2n+1$ would have derivative vanishing doubly at all $b_i$ and also at zero. Its derivative must vanish identically. The hidden $r_i$ directions add $n$ further ranks through $G$ by §3.

Consider two states $x,x'$ with generic $x$ as in Theorem 1 and (10), and with $G(x)=G(x')$. The competitor $x'$ need not be generic. Let $S\subset\{0,1\}$ index the full blocks agreeing, before compression. For $S=\{0,1\}$ the competitor is already equivalent. For other $S$ the dimension of such pairs is at most $14n-r_S$, where $r_S$ is the corresponding rank bound in (10). Indeed the equality equations have that much rank in $x$ alone. For a fixed pair every independently drawn row on a differing block must annihilate a nonzero vector for the compressed data to agree. This costs $3n(2-|S|)$ dimensions of the joint matrix space. After varying the pair, for generic matrices the dimension of true states with such competitors is at most
$$
 14n-r_S-3n(2-|S|)<7n .
$$
This uses projection and the generic fiber dimension bound on each semialgebraic incidence set. Thus the compression preserves generic global identification. For the differential assertion note that the $3n$ projected rows of $F_0$ retain rank on the base for generic projections. With that base fixed, $F_1$ has rank $3n$ on $(t_i,a_i)$ by §2, also retained generically. The $r_i$ directions are then tested by $G$ as before.

### Why generic layouts of size $7n$ fail

Write $S_j$ for the same blocks computed on rectilinear motion, deleting $c_i,f_i$ in (5). We will use the maximal generic ranks
$$
 \begin{array}{c|rrrrrrr}
 \text{orders}&0&1&2&01&02&12&012\\ \hline
 \text{rank}/n&3&4&4&6&7&7&7 .
 \end{array}
 \tag{11}
$$
The ranks involving only blocks zero and one were proved above. We verify $02$ and $12$, which also imply the remaining entries.

Take positive real $b_i$ at widely separated scales and use variables $b_i,w_i$ and
$$
 l_i=t_i/b_i,\qquad a_i,\qquad K_i=K_i(r_i).
$$
These are local coordinates where the motion is nonradial and $h_i\ne0$ by (4). Set $l_i=i_{\mathbb C}$, the imaginary unit, $a_i=0$ and $K_i=1/2$. This is realized by $r_i b_i^2=1/2$ and vertical velocity zero. The complex summands of $S_1,S_2$, divided by $w_i b_i^m$, are
$$
 \begin{aligned}
 &m l_i-(2m+1)a_i,\\
 &m(m-1)l_i^2-2m(2m+1)a_i l_i+(2m+1)(2m+3)a_i^2-(2m+1)K_i .
 \end{aligned}
 \tag{12}
$$

We use a short determinant observation repeatedly. The $2n$ columns in pairs $b_i^m P(m),b_i^m Q(m)$, with rows $2\le m\le2n+1$, are independent for some common choice of widely separated positive $b_i$ whenever $P/Q$ takes distinct values at consecutive row indices and $Q$ is nonzero there. Set $b_i=\epsilon^{n+1-i}$. The least power of $\epsilon$ in the determinant assigns the smallest two row exponents to the smallest node, then the next two to the next node, and so on by the strict rearrangement inequality between groups. Its coefficient is up to sign the product of the nonzero two-row determinants. Finitely many such tests hold together for sufficiently small $\epsilon$. Factors $w_i$ may be removed from the column pairs.

For $02$, with $b_i,w_i$ fixed, the real and imaginary differentials of $S_2$ split into two independent real tests. The real rows on $(\operatorname{Im} l_i,K_i)$ have column factors $m(m-1)$ and $2m+1$ up to constants. The imaginary rows on $(\operatorname{Re} l_i,a_i)$ have factors $m(m-1)$ and $m(2m+1)$. Both pass the determinant test, giving $4n$ additional ranks.

For $12$, denote variations by
$$
 \delta b_i/b_i=x_i+i_{\mathbb C}y_i,\quad
 \delta w_i/w_i=u_i,\quad
 \delta l_i=\alpha_i+i_{\mathbb C}\beta_i,\quad
 \delta a_i=v_i,\qquad\delta K_i=k_i .
$$
Suppose both differentials vanish. In the following, an equation on summands means their sum with weights $w_i b_i^m$ vanishes at every row. The imaginary differential of $S_1$ has summands $m(u_i+m x_i+\beta_i)$, so $x_i=0,\ \beta_i=-u_i$. The real differential of $S_2$ then has summands
$$
 m(m-1)u_i-(2m+1)(K_i u_i+k_i),
$$
giving $u_i=k_i=0$. The real differential of $S_1$ has summands $-m^2 y_i+m\alpha_i-(2m+1)v_i$. Subtracting $2m$ times this equation from the imaginary differential of $S_2$ gives summands
$$
 m[m(m+1)-(2m+1)/2]y_i-2m\alpha_i .
$$
The determinant test gives $y_i=\alpha_i=0$. Finally the real differential of $S_1$ gives $v_i=0$ by ordinary Vandermonde inversion. This proves (11).

Take row counts $k_j$ totaling $7n$. If any subset has count greater than the corresponding rank in (11), then even the actual Newtonian map has rank below $7n$ everywhere after compression. Indeed the only nontrivial upper bounds beyond block sizes and total dimension are those on $F_0$ and $(F_0,F_1)$, unchanged by gravity. Maximal-rank open patches then have positive-dimensional fibers by the constant rank theorem.

Otherwise a generic compressed **straight** map has full differential rank at a state realizing (11). To see this, classify nonzero tangent vectors up to scalar by the subset $S$ of full differentials they annihilate. Their projective dimension is at most $7n-r(S)-1$, with $r(S)$ the rank in (11) and $r(\varnothing)=0$. Requiring their other images to vanish after compression costs $\sum_{j\notin S} k_j=7n-\sum_{j\in S}k_j\ge7n-r(S)$ independent matrix dimensions. Projection excludes these bad matrices generically.

At a full-rank straight state the same rank holds on every independently reflected copy. Scale velocities by $B$ and divide readings of order $j$ by $B^j$. In this normalized problem the Newtonian perturbation is $O(B^{-2})$ smoothly, and at zero perturbation the copies give the same values. The implicit function theorem again supplies competing full solutions on an open set. This proves Theorem 2. The open ambiguity is a large-speed effect at positive masses, with no change of the force law.

## 5. Full second-order readings and distant fits

Now $c_i,e_i$ are known separately. Consider a true state with off-plane sites and distinct nonzero nodes, for which global uniqueness and injective differential hold. In §§5–7 we verify both conditions at generic positions and masses independently of the velocities. We show that if arbitrary physical states have data converging to these full data, the states converge up to permutation and common reflection. Together with the injective differential this gives a local Lipschitz bound for the distance of any such fit from the true state in terms of its data error.

The recovered nodes, weights and their first two derivatives converge after ordering by the Hankel inverse. Thus $b_i,w_i,t_i,a_i,c_i,e_i$ converge. Candidate $r_i$ stay bounded above by $|b_i|^{-2}$, so positions and masses are bounded. Pass to a subsequence of converging positions and masses. We may require at the true state
$$
 c_i\ne0\quad\text{for every }i,\qquad
 \sum_{i\in J} w_i b_i\ne0
 \quad\text{for every nonempty subset }J .
 \tag{13}
$$
These are generic even at fixed masses. A subset of sources projecting strictly into the same half-plane has nonzero sum, and a horizontally extreme source has nonzero projected acceleration. The corresponding functions are analytic on the collision-free domain.

Suppose some $r_i$ approach zero and others do not. Let $I$ be the shrinking set. Sum the horizontal force equations over $I$ with mass weights and divide by its total mass. The internal forces cancel. The left side tends to zero since $\Pi A_i=r_i c_i$. The acceleration from the other bodies tends to $\sum_{j\notin I}w_j b_j$ at each shrinking site, contradicting (13).

Suppose instead all $r_i$ approach zero. Let $R=\max_i\sqrt{r_i}$. The horizontal momentum identity $\sum w_i r_i^{3/2} c_i=0$ and (13) force at least two radii $\sqrt{r_i}$ comparable to $R$. Hence the positive potential energy magnitude $U$ is at least a constant times $R$ by the term for this pair. On the other hand the elementary virial sum gives
$$
 U=\sum_{i<j}\frac{\mu_i\mu_j}{|X_i-X_j|}
 =-\sum_i\mu_i X_i\cdot A_i
 =\sum_i \mu_i r_i(K_i-e_i).
 \tag{14}
$$
The right side is $O(R^3)$ by (4), which is bounded at small squared distances. This is a contradiction.

With all limiting radii positive, distinct limiting nodes prevent collisions. The accelerations stay bounded, so the definition of $e_i$ bounds all velocities, even approaching the equator. Any converging subsequence now gives a valid exact solution in the limit and hence the true state up to the symmetries. This proves the claimed convergence. On a small ordered and oriented neighborhood the inverse function theorem on a full-rank minor gives the Lipschitz bound. The compactness argument forces every sufficiently close fit into such a neighborhood modulo symmetries.

### Rank independent of velocity

The map $(X_i,\mu_i)_i\mapsto(b_i,w_i,c_i)_i$ is independent of velocity. To test rank in the hidden scales, let $\lambda_i$ vary infinitesimally from one in (3), with derivatives $s_i$. Choose true positions with a common nonzero first coordinate $x$, distinct second coordinates $y_i$, and a common nonzero height $h$. They have distinct nodes and are collision free. The variation of the first component of $c_i$ is
$$
 \frac{2x}{r_i}\sum_{j\ne i}\frac{\mu_j(s_j-s_i)}{|y_j-y_i|^3}.
$$
If all vanish, the maximum principle on this positive complete graph makes the $s_i$ equal. For a common infinitesimal scale $s$, the first variation of every pair distance is $2s$ times that distance, since the unperturbed heights agree. The second component of $c_i$ thus has derivative $-5s$ times itself, accounting for mass, distance, projected separation and $r_i$. At an extreme $y_i$ that component is nonzero. Hence $s=0$.

This rank test holds generically for every fixed positive mass list. Indeed the scaled variation keeping $b_i,w_i$ fixed is
$$
 \delta p_i=2p_i s_i,\quad
 \delta h_i=(h_i^2-|p_i|^2)s_i/h_i,\quad
 \delta\mu_i=\mu_i s_i .
$$
Multiplying each column by $h_i$ yields analytic coefficients also across the equators. A nonzero minor at the witness therefore gives generic rank across sign choices by connectedness of the ambient configuration domain. Together with the first derivatives giving velocities once positions and masses are known, this proves local regularity for all velocities. In particular the inverse can stay well conditioned on a sufficiently small compact patch around a static state, where the straight-path distance test degenerates.

As a map on positions and masses the displayed acceleration map has rank $4n$ generically. Its critical image and the image of any equatorial configuration have dimension below $4n$. Indeed the critical and equatorial loci themselves have smaller dimension. Their preimages under the regular part of the map have smaller dimension as well since that part has locally discrete fibers. Thus for generic positions and masses **all** competing configurations are off-plane regular points. The semialgebraic fiber is discrete, hence finite, and the velocities are then unique per configuration. This proves part 2 of Theorem 3 and the rank needed for part 1.

## 6. Two or three bodies at any velocity

When $n=2,3$ and the horizontal positions are affinely independent, the vectors $\Pi A_i$ span dimension $n-1$. Indeed the mass-weighted accelerations are a complete graph Laplacian with positive weights applied to the projected coordinates, up to sign. Its kernel on scalar labels consists of constants. Thus the dependence $\sum_i\mu_i\Pi A_i=0$ is unique up to scalar. At any fit the projected acceleration is multiplied by $\lambda_i^2$ and the mass by $\lambda_i$. Hence all $\lambda_i$ are one common $\lambda$.

At each site the projected differences to the others are independent. Comparing coefficients in the two acceleration equations gives
$$
 |\tilde X_j-\tilde X_i|^3=\lambda |X_j-X_i|^3 .
$$
The new potential is therefore $\tilde U=\lambda^{5/3}U$. By (14),
$$
 \big(\lambda^{-4/3}-1\big)U
 =\sum_i\mu_i r_i(\tilde K_i-K_i).
 \tag{15}
$$
If $\lambda<1$ the left side is positive and the right side nonpositive by (4). If $\lambda>1$ the signs reverse, including for any equatorial fit. At an equatorial endpoint $b\cdot d=0$, and the actual normalized speed there is at least $a^2+\tilde r|d|^2$ since the vertical component can only add to it. Thus $\lambda=1$ even for bodies instantaneously at rest.

All masses and radii agree. The pair distances and horizontal separations now determine every product $h_i h_j$ since the height squares are known. With all heights nonzero this leaves one common reflection. Formula (3) gives the velocities. This proves part 3.

## 7. A configuration test that works at every velocity

For $n\ge4$ there is a stronger fact. For generic positions and masses the recovered values $b_i,w_i,c_i$ alone determine positions and masses up to the stated symmetries. Thus even a system at instantaneous rest has a unique explanation with the full data.

The main issue is possible repeated covering of the same image by two local inverses. At fixed nodes, varying the masses traces a family of flat planes in the data. We will recognize these planes intrinsically from second derivatives of the data map **in its parameters**. These are used in the proof only. The observer needs no higher time derivatives.

### The horizontal force map

Work with ordered distinct nonzero $b_i$ and use inversion coordinates
$$
 Z_i=(b_i,z_i)=X_i/r_i,\quad L_i=|Z_i|^2=1/r_i,\quad
 D_{ij}=|Z_j-Z_i|^2.
$$
The vertical coordinate $z_i$ can have either sign or be zero. Since $|X_j-X_i|^2=D_{ij}/(L_iL_j)$, the map from the hidden $z_i$ and observed $w_i$ to horizontal accelerations is
$$
 C_i(w,z)=c_i=\sum_{j\ne i}w_j g_{ij},\qquad
 g_{ij}=\left(\frac{L_i}{D_{ij}}\right)^{3/2}(L_i b_j-L_j b_i).
 \tag{16}
$$
The dependence on $b$ is suppressed. Where $C_z$ has rank $n$, define the vector-valued quadratic form
$$
 \mathcal Q(v,u)=D^2 C[(v,u),(v,u)]\bmod \operatorname{range} C_z ,
 \qquad v=\delta w,\quad u=\delta z .
$$
This is the second fundamental form of the parametrization $(w,z)\mapsto(w,C(w,z))$, with normal vectors represented in a quotient. Indeed the columns from $w$ are already detected in the first coordinates. Every lifted affine line in the image has tangent satisfying $\mathcal Q=0$ because its second derivative is zero. The subspace $u=0$ always satisfies this test by linearity in $w$.

**Lemma 4.** At generic $(b,w,z)$, the only complex $n$-plane on which $\mathcal Q$ vanishes identically is $u=0$.

We use complex planes solely to transfer an explicit example to generic parameters. All physical data and lifts are real.

### A test with one dominant mass

Evaluate the derivatives at $w_1=1$ and all other $w_j=0$. These boundary weights are only a test of analytic coefficients. For $j>1$ let $A_j,B_j$ be the two columns of the derivative of $g_{1j}$ in $(z_1,z_j)$, and $E_j,F_j$ the two columns for $g_{j1}$ in that same order. Within each pair of columns we may divide by the force prefactor $(L_i/D_{ij})^{3/2}$ at the test point, doing the same for the corresponding second derivative. We use this convention for the numerical table.

Choose the positions so both column pairs for every $j$ are nonsingular and all $B_j$ are pairwise independent. Then $C_z$ has rank $n$, since a variation at row $j>1$ is $E_j u_1+F_j u_j$ up to a nonzero factor. The first row of $C_z$ is zero. Here the quadratic test requires
$$
 \sum_{j>1}\kappa_j v_j(A_j u_1+B_j u_j)=0,\qquad \kappa_j>0 ,
 \tag{17}
$$
where $\kappa_j$ restores any removed prefactor.

For each $j>1$ define the binary quadratic
$$
 Q_j(s,t)=
 \frac{\det(D^2 g_{j1}[(s,t),(s,t)],F_j)}{\det(E_j,F_j)}
 =\alpha_j s^2+\beta_j st+\gamma_j t^2 .
$$
On a **pure** hidden vector $(0,u)$ the remaining quadratic tests are exactly
$$
 Q_2(u_1,u_2)=Q_3(u_1,u_3)=\cdots=Q_n(u_1,u_n).
 \tag{18}
$$
Indeed the second derivative in row $j$ must be representable using the same coefficient of $E_j$ in every row. Its coefficient of $F_j$ is free.

First consider a plane projecting onto all $v$, written $u=T v$. In (17) the $v_j^2$ coefficients force $T_{1j}=T_{jj}=0$ for every $j>1$. The $v_1 v_j$ coefficients force $T_{11}=T_{j1}=0$. The $v_jv_k$ coefficients for distinct $j,k>1$ then force $T_{jk}=T_{kj}=0$ by independence of $B_j,B_k$. Thus $T=0$. In particular the linearization of the plane equations in $T$ at zero is injective, as (17) is linear in $T$.

Suppose instead the projection onto $v$ has image $W$ of codimension $s\ge1$. The pure hidden vectors in the plane have $u$ in a subspace $H$ of dimension $s$. Assume all $\gamma_j\ne0$. If $s\ge2$, choose $0\ne u\in H$ with $u_1=0$. Then all $u_j$, $j>1$, are nonzero by (18), so such vectors form at most a line. Hence $s=2$ and there must also be $y\in H$ with $y_1=1$. Along $y+\tau u$, (18) makes the polynomials
$$
 \alpha_j+\beta_j(y_j+\tau u_j)+\gamma_j(y_j+\tau u_j)^2
$$
identical. Their values at the stationary points are $\alpha_j-\beta_j^2/(4\gamma_j)$. We choose these different for $j=2,3$ to rule this out.

It remains to exclude $s=1$. For a nonzero $u\in H$, polarizing (17) against every lift of $v\in W$ shows that the map in (17) at this fixed $u$ vanishes on the hyperplane $W$. Thus all $A_j u_1+B_j u_j$ span at most a line. If $u_1=0$, (18) again makes all $u_j$ nonzero for $j>1$, contradicting this line condition. Normalize $u_1=1$. A common direction $d=(X,Y)\ne0$ must satisfy
$$
 u_j=\frac{N_j}{P_j},\qquad
 N_j=-\det(A_j,d),\qquad P_j=\det(B_j,d)\ne0 .
$$
No denominator can vanish by independence of the corresponding $A_j,B_j$. Set $R_j=Q_j(P_j,N_j)$. Equation (18) requires a common projective zero of the binary quartics
$$
 R_2 P_3^2-R_3 P_2^2,\qquad R_2 P_4^2-R_4 P_2^2 .
 \tag{19}
$$

### Exact witness and passage to generic data

Take $Z_1=(1,0,1)$, $Z_2=(0,1,2)$, $Z_3=(1,1,1)$, $Z_4=(2,1,-1)$. Direct differentiation gives
$$
\begin{array}{c|rr|rr|rrr}
 j&A_j^1&A_j^2&B_j^1&B_j^2&\alpha_j&\beta_j&\gamma_j\\ \hline
 2&-25/2&7&1&-2&53/27&14/27&-10/27\\
 3&1/2&5&-2&0&-1/5&22/5&-28/15\\
 4&3&3&0&2&-10/9&5/9&-1/2
\end{array}
$$
For reproduction, in (16) write $g=\kappa V$, $\kappa=(L/D)^{3/2}$, with derivatives taken along the indicated variation. Then $g'/\kappa=V'+aV$, $g''/\kappa=V''+2aV'+(a^2+a')V$ where $a=3(L'/L-D'/D)/2$. Both derivative pairs are nonsingular at each site. The stationary values for $j=2,3$ are $193/90$ and $67/28$. The coefficient lists in ascending powers of $Y$, with $X=1$, of the two quartics in (19) are
$$
 \frac1{135}(25200,43920,21688,-18812,-27113),\qquad
 \frac1{54}(1996,-8732,-11705,306,243).
$$
The Sylvester determinant using the four right shifts of the first list starting at shift zero followed by those of the second is
$$
 -35107686261593634949446656/119574225\ne0 .
$$
A common projective zero would annihilate this matrix on the degree-seven monomial vector. Thus there is none. For $n>4$ choose the additional $Z_j$ generically. Each required nonsingularity and $\gamma_j\ne0$ holds on a dense open set for this fixed $Z_1$ by the example. Likewise $B_j$ avoids any finite set of lines generically since the example has nonparallel directions. None of these additions changes the first three binary tests.

Here are details ensuring that an isolated good example suffices. Represent the quotient by choosing a fixed nonsingular $n$-row minor of $C_z$ at this witness, using elimination on those rows. After clearing the determinant we have analytic coefficients in $b,w,z$, and the forms vanish on $u=0$ identically. In the complex coefficient space of quadratic forms with that restriction, the set admitting a different $n$-plane is constructible. Indeed vanishing on a plane is polynomial in each of finitely many matrix charts on the Grassmannian, and the inequality excluding $u=0$ is constructible. Apply the projection theorem for constructible sets.

The example is outside the ordinary closure of this bad set. Otherwise a sequence of competing planes would converge along a subsequence by compactness of the complex Grassmannian. Its limit must be the standard plane by (17)–(19). Thus the planes eventually have graphs $T\to0$, $T\ne0$. Their equations have linear part in $T$ bounded below by a fixed positive constant times $\|T\|$, by the injectivity just proved and continuity. The remainder is uniformly $O(\|T\|^2)$, impossible. For a complex constructible set the ordinary and Zariski closures agree, since a nonempty Zariski open set in an irreducible complex variety is dense there in the ordinary topology. Therefore a polynomial in the coefficients vanishes at all bad systems and is nonzero at this one.

Composing that polynomial with our analytic coefficients gives an analytic test on the connected domain of ordered distinct nonzero planar nodes, all real $z$ and all real $w$. It is nonzero at the example, hence its zero set is exceptional also for positive masses. All coefficients are semialgebraic there. The chosen minor is generically nonzero by the same argument. This proves Lemma 4.

### From the plane test to global uniqueness

Suppose a full-dimensional set of true configurations has an inequivalent fit with the same $b,w,C$. By the finite-fiber argument of §5 we may work on an open set of regular fits with distinct nonzero nodes and no vanishing heights. There is a smooth local choice $\hat z=\hat z(b,w,z)$ of a competing fit on some open set. Indeed semialgebraic selection followed by smooth cell decomposition gives such a choice, or one can take a full-dimensional regular patch of the pair incidence and invert its projection. Then
$$
 C(w,\hat z)=C(w,z).
$$
Differentiating in $z$ shows that $\partial\hat z/\partial z$ is invertible because the right side has rank $n$ there. Thus we can locally use $\hat z$ as coordinates with $b,w$ retained.

Hold $\hat z$ and $b$ fixed. Varying $w$ along any line, the left side is affine by (16). Its lift on the right has tangent $u=T v$, where $T$ is the derivative of $z$ in $w$ with $\hat z$ held fixed. Lemma 4 at a generic true configuration forces $T=0$. Differentiating along those same lines now gives
$$
 \hat g_{ij}=g_{ij}\quad\text{for every ordered pair}.
$$
Require pairwise linearly independent planar $b_i$, generically. Comparing the two coefficients in (16) shows $\hat L_j/\hat L_i=L_j/L_i$. Thus all sites have one common scale factor $\lambda$ in (3). The force equality also gives $|\hat X_i-\hat X_j|^3=\lambda |X_i-X_j|^3$, by the physical formula for each pair's contribution to $c_i$.

Four generic positions affinely span space. Equality of the rescaled pair distances implies $\hat X_i=\lambda^{1/3} O X_i+a$ for one orthogonal $O$ and translation $a$, by comparing Gram matrices of differences. But $\Pi\hat X_i=\lambda^2\Pi X_i$. Applying these two relations to differences gives $\Pi O=\lambda^{5/3}\Pi$, forcing $\lambda=1$ by row norms. The positions now agree up to common reflection by the height products as in §6. This contradicts the choice of inequivalent fit, proving that their occurrence is exceptional. The velocities then follow from (3) for every velocity list.

### A smaller uniform budget

The proof yields a useful distinction between generic velocities and prescribed or unknown special velocities. For generic positions and masses, **$2n+1$ generic linear readings of $F_2$ with $F_0,F_1$ suffice simultaneously at all velocities**. For radial velocities, **$n+1$ generic linear readings of $F_2$ suffice simultaneously at every choice of the radial rates**, even if competitors can move nonradially.

Here is the dimension argument. Keep generic true positions and masses of dimension $4n$. The unknown competitor with the same $F_0$ can be parametrized by its $n$ inverted heights. The difference of the second-order blocks, by (5), has entries
$$
 \sum_i w_i\left[m b_i^{m-1}(\hat c_i-c_i)
 -(2m+1)b_i^m(\hat f_i-f_i+\hat K_i-K_i)\right].
 \tag{20}
$$
For inequivalent fits agreeing through first order this is nonzero by the all-velocity uniqueness just proved, using §6 when $n\le3$. Apart from the configurations, only the $n$ real speed differences enter. Thus pairs consisting of a true configuration and such a nonzero difference vector lie in a set of dimension at most $6n$. Each independent projection row annihilating it costs one dimension in the space of matrices. Using $2n+1$ rows leaves dimension at most $4n-1$ in true configurations for generic matrices, as in §4.

For radial true velocities $t_i=\alpha_i b_i$, $a_i=\alpha_i$, every competitor off the equator has $\hat K_i=K_i=\alpha_i^2$ by (3). At an equatorial competitor the free vertical velocity can add a speed difference only at that site, where its inverted height has been fixed to zero. Thus the $n$ candidate heights and speed differences together cost at most $n$ parameters, including all equator patterns. The same argument now gives $n+1$ rows.

### Sharpness of the generic-layout guarantees

For both uniform budgets, one fewer row leaves an open set of bad matrices. Each such matrix fails on an open set of true configurations, for at least one velocity list per configuration. Here the failure for an open set of matrices rules out a generic success theorem. We do not assert failure for every design.

Choose generic $b,w$ and an off-plane candidate $\hat z$ at which $C_z$ has rank $n$. Some true $z$ with all $r_i\ne\hat r_i$ and all sites off the plane satisfies
$$
 C(w,\hat z)-C(w,z)\notin\operatorname{range} C_z(w,\hat z).
 \tag{21}
$$
Indeed the linear span of these differences has dimension greater than $n$. Allow all $z$ in taking the span by continuity. As one $z_i$ tends to infinity, division by $z_i^2$ isolates, up to sign, the vector supported in row $i$ with value $U_i$ from (6). This gives $n$ independent directions. At $z_1=z_2=1$ the row-one derivative in $z_2$ is a nonzero multiple of $b_1$ by (16), independent of $U_1$ generically. That derivative belongs to the span as well. This proves (21).

Consider first choosing all velocities zero. In (20) the speed differences vanish. As a map of $\hat z$ the difference vector has rank $n$ at our candidate, and its value does not belong to its derivative range. This follows from (21) because (5) embeds the acceleration variables $(c,e)$ injectively for fixed first-order data, by §2. Choose $n$ projection rows annihilating this value and invertible on its derivative range. The implicit function theorem now preserves a competing solution with zero velocities for every sufficiently small change of the rows and true configuration, solving in $\hat z$. This proves the radial lower bound.

For the uniform bound over all velocities introduce the $n$ differences $\hat K_i-K_i$ in (20) as additional independent variables. For every site they range over the open half-line with sign $\hat r_i-r_i$ by (4), since the same $a_i,t_i$ must be used in both fits and one may vary $d_i$ transversely to $b_i$. These choices are possible simultaneously by (3). Choose values in the interior. The derivative of (20) in $\hat z$ and these speed differences has rank $2n$, again with its value outside the range by (21). Choose $2n$ rows annihilating the value and invertible on that range. The same implicit argument supplies competing fits under small changes of the rows and true configuration, since the strict sign conditions persist. This finishes Theorem 3.

## 8. A certified eight-way ambiguity

The lower bound of Theorem 1 is asymptotic. Here is a fixed four-body instance. Take unit masses and unit radii, all positive heights, and horizontal positions
$$
 (3/5,0),\quad(0,4/5),\quad(-2/3,-1/3),\quad(2/7,-3/7).
$$
Take $V_i=1000\,(-p_i^2,p_i^1,0)$ where upper indices denote real components. The four scalar acceleration readings are the real and imaginary parts of $M_2'',M_3''$. **Eight inequivalent systems** match them and every value and first derivative. For each false branch the following table gives the discrepancy in the fifth reading $\operatorname{Re} M_4''$, candidate minus true, rounded to five decimals.

| Height signs | Fifth reading discrepancy |
|:---|---:|
| $+++-$ | $+6.58601$ |
| $++-+$ | $+1.64415$ |
| $++--$ | $+5.34395$ |
| $+-++$ | $-2.40375$ |
| $+-+-$ | $+4.45754$ |
| $+--+$ | $-0.31024$ |
| $+---$ | $+3.66482$ |

We fix the first sign positive to remove common reflection. The ordered nodes are distinct. The table certifies at least one solution on each indicated branch and separation from the true data by the fifth scalar. It does not rule out further solutions outside the boxes used.

Here is the existence certificate implemented in the companion script. Denote the force part of the first four entries in (5) by $G_{\rm grav}(r,\sigma)$, using the candidate signs $\sigma$ in (3). In this example $b_i\cdot d_i=0$, so the kinetic part is linear in $r$. Write $P$ for the four by four matrix with columns $|b_i|^2 H_i$ restricted to the first four scalar rows. The first four equations are equivalent to
$$
 r=\mathbf1+10^{-6}P^{-1}\big[G_{\rm grav}(r,\sigma)-
                         G_{\rm grav}(\mathbf1,+)\big].
$$
On each sign choice the script encloses the right side over the whole box $[0.999,1.001]^4$ by outward integer rounding with denominator $10^{26}$, including for the square roots. It verifies inclusion in the box and strictly positive denominators. The map is continuous, so Brouwer's fixed point theorem supplies a solution. Repeating the enclosure eight times retains every such solution. The script verifies that both endpoints of each final residual interval round to the stated decimal, and that its absolute value exceeds $0.31$. The same file independently differentiates the physical straight-path potential, testing all seven ranks of (11) by exact rational elimination for $n=2,\ldots,7$.

## 9. Comparison and limits

The projected-moment technique predates the motivating preprint. [Nara and Ando, 2002](https://doi.org/10.1299/kikaia.68.407) discuss two orthogonal projections for a three-dimensional Poisson field. Their [2003 paper](https://doi.org/10.1088/0266-5611/19/2/307) uses projected multipole equations for point sources from boundary measurements. A different inverse problem in [Abdelmoula, Moakher and Philippe](https://doi.org/10.1080/17415977.2014.906412) fits equivalent masses to approximate a potential field. Our observations consist only of the highest harmonics from one plane and their local time derivatives.

The direct starting point is [OpenAI, §2.1–2.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Tidal-observation-and-steering-in-the-Newtonian-N-body-problem-December-29-2026/paper.pdf). We use its harmonic identity and the Prony separation step. Mutual interactions account for both the simultaneous-reflection result and the need for a scalar beyond the $n$ hidden scales. The source intentionally extracts **straight-path** derivatives in a separate encounter construction. We do not show how to obtain the measurements here inside that construction. The inertial origin in (1)–(2) is a reference location, without its own gravitating mass or recoil.

All counts assume a known number of point masses and noiseless scalar readings. The terms at high angular orders can be extremely small for distant masses. No uniform conditioning is claimed near node coincidences, very small masses, high-speed sign ambiguities or other exceptional sets. The uncompressed local error bound does not furnish a numerical recovery method at finite signal-to-noise ratio. The Lean checks cover finite identities and inequalities only, including the scale dependence of the speed, rank tests and the obstruction to a competing plane in §7.
