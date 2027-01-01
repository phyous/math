## Abstract

A distance from a known tag on a planar rigid body to a known anchor gives one number. We ask how many fixed pairs make those numbers identify position and heading **at every possible pose**. We prove a sharp minimum of five. The tags can lie on a circle and the matching anchors on a larger ellipse. Any five distinct pairs in this family work, giving the sharp budget $5+2f+e$ for $f$ arbitrary faulty readings and $e$ known losses. In contrast, almost every layout of five pairs fails at some pose, while almost every layout of six works everywhere. This generic count is what the theory of parallel platforms with extra legs would suggest. What we add is that four pairs fail in every layout and that a special layout of five never does. We give an algebraic test for any layout and bounds on noise amplification for equally spaced angles. These are ideal ranging results. There is no hardware trial.

## The distinction between a generic measurement and a generic layout

Fix labelled points $a_i$ in a room and $b_i$ on a body, all in a plane. At a pose consisting of a translation $t$ and a rotation $R$, the reported numbers are
$$
d_i=|t+Rb_i-a_i|^2.
$$
A nonnegative square root adds no information. Every pair is chosen before measurement. Points may repeat. The body may turn but cannot reflect. We allow every translation in the plane, including placements where a distance vanishes.

Zhou and Roumeliotis [1, Corollary 2 and Lemma 3] study the same distance geometry with known robot displacements. They obtain generic uniqueness results for measurements from varying trajectories. A generic set of measurements can identify the pose while a particular pair of poses defeats the same layout. Jiang et al. [2, Appendix A] discuss complete communication between tags and anchors, with the three-anchor, two-tag trilateration construction giving six cross distances. We count individual distances, allow sparse pairings, and insist on a single layout that separates **every** pair of poses. Our five-reading design uses five anchors and five tags. Two tags may be cheaper in a different engineering objective.

[Riz, Palopoli and Fontanelli, Cases 1–4 and Theorems 2–5](https://arxiv.org/pdf/2209.00567v3#page=7) count ambiguities by the numbers of measurements at each anchor and show how a fourth measurement can resolve the pose subject to critical-line exceptions. These exceptional sets depend on the candidate placements. Our layout must already work before any observations are available, even at the exceptional poses of a smaller set of pairs.

The same geometry describes a planar parallel platform. Legs of measured length join fixed points $a_i$ to points $b_i$ of a moving plate, and a pose is singular when the Jacobian of the lengths loses rank. Extra legs shrink the singular set. Nawratil and Rasoulzadeh [3, §2.1] state for spatial platforms of Stewart–Gough type that extra legs lower its dimension by the number of redundant degrees of freedom. The same count in the plane starts from a surface of singular poses for three legs. It suggests isolated singular poses for five legs and none for six. The lemma below shows that a layout fails to separate two poses exactly when it has a singular pose, so the count agrees with the generic results below. It does not decide what holds for every layout of four or for special layouts of five. Gosselin, Laliberté and Veillette [4] remove the singularities of a planar platform in a different way, with a redundant leg that gives the mechanism a fourth degree of freedom. We found no earlier proof that four fixed legs always fail and no earlier five-leg design that never does.

## Exact criterion for a collision

Identify planar vectors with complex numbers and use $x\cdot y=\operatorname{Re}(x\bar y)$ for the real inner product. Write $r$ for the unit complex number of the rotation and $v=\bar r t$ for translation in body coordinates. Subtract $|a_i|^2+|b_i|^2$ from each reading. The result is a real linear map $L$ of seven coordinates $(|t|^2,t,v,r)$, with rows
$$
L_i(u,x,y,z)=u-2a_i\cdot x+2b_i\cdot y-2a_i\cdot (zb_i).
$$
Here $u$ is real and $x,y,z$ are complex. Let $T=\ker L$ and assume at least one reading.

**Lemma.** A layout fails to separate two poses exactly when $T$ has a nonzero element satisfying either
$$
z\ne0,\qquad K=u|z|^2-2x\cdot(zy)=0,
$$
or
$$
z=0,\qquad |x|=|y|.
$$
The same criterion describes a rank loss of the squared-distance Jacobian somewhere in the plane.

**Proof.** For a difference of lifted poses put $x=t_1-t_2$, $y=v_1-v_2$, $z=r_1-r_2$ and $u=|v_1|^2-|v_2|^2$. If the rotations differ, then
$$
v_1=(x-r_2y)/z,\qquad v_2=(x-r_1y)/z.
$$
Subtract their squared norms to get $K=0$. Conversely, scale a kernel vector with $K=0$ so that $0<|z|\le2$. Choose two points on the unit circle with difference $z$ and use these formulas for $v_j$, then $t_j=r_jv_j$. Direct substitution realizes the scaled vector exactly. With equal rotations, $x=ry$ is necessary. Equal norms suffice, since $x=y=0$ would force $u=0$ in the kernel, and otherwise we can choose $v_2$ freely to make $2v_2\cdot y+|y|^2=u$.

For a tangent vector the equations are $z\cdot r=0$, $x=zv+ry$ and $u=2v\cdot y$. These imply the same tests. For $z\ne0$ choose either unit $r$ perpendicular to $z$, then $v=(x-ry)/z$. Orthogonality and $K=0$ give $2v\cdot y=u$. For $z=0$, choose $r$ taking $y$ to $x$ and solve $2v\cdot y=u$. This proves both directions. $\square$

## Why four can never work

With at most four readings, $\dim T\ge3$. Consider the rank of projection from $T$ onto $z$.

* **Rank two.** Restrict to a plane in $T$ on which projection is invertible. The continuous odd cubic $K$ has a zero on its unit circle, by considering antipodal values. All those points have $z\ne0$.
* **Rank zero.** The quadratic form $|x|^2-|y|^2$ cannot be definite on a space of dimension at least three, because each projection onto a single complex coordinate has a nontrivial kernel. A nonzero null vector follows.
* **Rank one.** Set $T_0=T\cap\{z=0\}$, of dimension at least two. Unless the same quadratic form is definite on $T_0$, the previous null-vector test works. If positive definite, projection of $T_0$ onto $x$ is injective, hence onto. If negative definite, the same is true for $y$. Fix an element of $T$ with $|z|=1$ and any reading $i$. Add elements of $T_0$ to arrange $x=-zb_i$ in the first case or $y=\bar z a_i$ in the second. In the first case $L_i=0$ gives $u/2=-b_i\cdot y=x\cdot (zy)$, and in the second it gives $u/2=a_i\cdot x=x\cdot (zy)$. Either way $K=0$.

Every case gives an actual ambiguity. Zero readings is immediate.

## Why almost every five fails and almost every six works

Here generic means outside a proper real algebraic subset of the paired point coordinates. For five readings, if the first five columns of $L$ are independent, the kernel projects onto $z$, so the rank-two argument still applies. For six, it suffices that the signed vector of maximal minors has $K\ne0$. This implies full row rank and $z\ne0$, and excludes an ambiguity because this vector spans $T$.

Both polynomial conditions occur. With $e_1,e_2$ the coordinate vectors, use $(0,0)$ for the pair of origins and take pairs $(e_j,e_j),(2e_j,4e_j)$ for $j=1,2$. The first five equations uniquely force $u=0$, $x=(2c,2c)$, $y=(3c,3c)$ for $z=(c,s)$. The sixth pair $(e_1,e_2)$ imposes $s=-c$. The kernel generator with $c=1$ has $K=-24$. The nonzero polynomial tests therefore hold almost everywhere at their respective sizes.

## A circle and an ellipse attain five

Affine matching of anchors is classical in Stewart–Gough geometry. See [Nawratil, Theorem 3, factor $W_1$ and Remark 3](https://www.geometrie.tuwien.ac.at/nawratil/lin_sing_surf.pdf), [the survey, §3](https://www.geometrie.tuwien.ac.at/nawratil/Tech_Report_222.pdf#page=5), and [the related singular-value criterion, Theorem 5](https://www.geometrie.tuwien.ac.at/nawratil/ProjectiveSG_techreport.pdf#page=7). In that literature each plate is planar but the motion is spatial. Six affinely paired points on conics as below are singular in every spatial pose. Indeed the readings and their differentials occupy at most five harmonic coordinates, fewer than the six spatial degrees of freedom. Here those same coordinates suffice for global recovery under planar motion.

Place the body tags at $b=(\cos\phi,\sin\phi)$ and anchors at $a=Ab$ with $A=\operatorname{diag}(\alpha,\beta)$ and $1<\alpha<\beta$. Put $w=v-At$, $\Delta=\beta-\alpha$ and $r=c+is$. Each adjusted reading is
$$
|t|^2-(\alpha+\beta)c+
2w\cdot b+\Delta(c\cos 2\phi-s\sin 2\phi).
$$
The angle of the body is encoded in the second harmonic. A real trigonometric polynomial of degree two is determined by any five distinct angles modulo $2\pi$. Multiplying a difference by $e^{2i\phi}$ gives an ordinary polynomial of degree at most four in $e^{i\phi}$, so five distinct zeros force equality.

Recover $c,s$ from the second harmonic and $w$ from the first. Solve
$$
(R^\mathsf{T}-A)t=w.
$$
The smallest singular value of the matrix is at least $\alpha-1$ by the reverse triangle inequality. This proves global recovery for every subset of five pairs. At four cardinal angles, $t=0$ and either of the headings $\pm90^\circ$ yield the same data. If the world ellipse is changed to a circle, all readings at $t=0$ depend on the heading only through its cosine. Thus the axis difference has a concrete purpose.

**Fault budget.** This is the [standard minimum-distance argument for errors and erasures](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/chapters/chap1.pdf#page=19). The geometry gives minimum Hamming distance $N-4$ for the $N$-pair family, $N\ge5$, since two distinct poses can agree at four readings and cannot agree at five.

Suppose $e$ specified readings can be lost and at most $f$ of the rest give arbitrary incorrect numbers at unknown indices. If $N\ge5+e+2f$, any two poses consistent with the error allowance agree on at least five uncorrupted positions common to both. They coincide. One algorithm in exact arithmetic interpolates each candidate subset of five and checks agreement with the other readings. Conversely, after losses with fewer than $5+2f$ remaining positions, take up to four of them, leaving at most $2f$. Some two distinct poses agree at the selected positions by the lower bound. Split the remaining positions into groups of at most $f$ and report one pose on each. Both are consistent. This lower bound applies to any fixed paired geometry.

## Noise and calibration limits

For the complete regular $N$-gon with $N\ge5$, the columns $1,\cos\phi,\sin\phi,\cos2\phi,\sin2\phi$ are orthogonal, with squared norms $N,N/2,N/2,N/2,N/2$. This maximizes the least singular value of this interpolation matrix among angle choices, since the squared norms of the two first-harmonic columns always sum to $N$. This statement concerns coefficient fitting in that specific basis.

If each adjusted squared range has error at most $\epsilon$, ordinary least squares gives errors at most $\epsilon/\sqrt2$ in $w$ and $\sqrt2\epsilon/\Delta$ in the raw rotation pair, by the orthogonal column norms. Radial projection to the nearest unit rotation at most doubles the latter error by the triangle inequality. The reconstructed translation therefore obeys
$$
|\hat t-t|\le
\frac{\epsilon/\sqrt2+2\sqrt2\epsilon |t|/\Delta}{\alpha-1}.
$$
This bound assumes all angles are available. Clustered survivors can make interpolation arbitrarily ill-conditioned. Ordinary distance errors must be converted to squared errors, which increase with true range. Arbitrarily small generic calibration changes can destroy the five-reading guarantee over the **whole** unbounded plane. A bounded work area may still be well behaved. The construction does not model clock offsets, reflected paths or tag-height uncertainty.

## Reproduction and scope

The Python replay generates geometric readings with rational rotations and solves the inverse independently. It recovers three test poses from every five-element subset of nine, corrects altered readings at all 36 pairs of positions for a fourth pose, and constructs an ambiguity with two errors among eight readings. It checks both generic rank examples and 500 exact secant cases. The Lean file proves the secant polynomial identity, the harmonic expansion and the four-direction collision. The dimension, continuity, interpolation and stability arguments are analytical.

## References

1. X. S. Zhou and S. I. Roumeliotis, [Robot-to-Robot Relative Pose Estimation From Range Measurements](https://doi.org/10.1109/TRO.2008.2006251), IEEE Transactions on Robotics 24 (2008), Corollary 2 and Lemma 3.
2. H. Jiang et al., [Efficient Planar Pose Estimation via UWB Measurements](https://arxiv.org/abs/2209.06779), ICRA (2023), Assumption 4 and Appendix A.
3. G. Nawratil and A. Rasoulzadeh, [Kinematically Redundant Octahedral Motion Platform for Virtual Reality Simulations](https://arxiv.org/abs/1704.04677) (2017), introduction and the end of §2.1.
4. C. Gosselin, T. Laliberté and A. Veillette, [Singularity-Free Kinematically Redundant Planar Parallel Mechanisms With Unlimited Rotational Capability](https://doi.org/10.1109/TRO.2015.2409433), IEEE Transactions on Robotics 31 (2015), 457–467. We read only the abstract.
