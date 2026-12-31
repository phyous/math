## Abstract

A conventional fully isotropic laminate can lose its bending isotropy when the material stiffness varies through the thickness. We ask for a symmetric stack of equal plies at $0^\circ,+45^\circ,90^\circ,-45^\circ$ that keeps its in-plane, coupling and bending stiffness tensors isotropic under every common cubic depth profile. A finite exhaustive classification gives a minimum of 128 plies, compared with 48 for the uniform case in this design class. There are 29,505 partitions at the minimum, before assigning angle labels. Exactly one partition allows just eight $90^\circ$ interfaces, the fewest possible. A concrete assignment also limits consecutive identical plies to two. These are stiffness calculations for an ideal plate.

## Why an ordinary stack can fail

In classical laminate theory the three stiffness blocks integrate a rotated reduced stiffness tensor with weights $1,z,z^2$ in the through-thickness coordinate $z$. They describe in-plane response, extension-bending coupling and bending respectively. For a symmetric stack of identical plies, ordinary bending balance depends on a second moment. If a common stiffness multiplier includes a term proportional to $z^2$, bending also samples a fourth moment.

York [1, pp. 1–2 and discussion preceding Table 1] catalogs conventional laminate conditions and discusses earlier 48-ply stacks using four angles. Garulli et al. [2, §§2–3] develop groupwise coefficient searches for uncoupling and quasi-homogeneity. Montemurro [4] treats isotropy and quasi-homogeneity of higher-order stiffness matrices in third-order shear deformation theory. The higher moments therefore have precedents. Our contribution is the restricted minimum and interface count. We retain the classical plate model but require its angular balance to survive a class of depth-dependent changes. Equal power sums are also a familiar arithmetic topic. The bipartition setting in [3] illustrates the distinction from this four-way problem with mirror symmetry.

## Model and exact reduction

Take $2n$ plies of unit thickness reflected about $z=0$. A half-stack has positions $j=1,\ldots,n$ from center to surface. The ply at position $j$ and its mirror have the same angle. The reference ply has planar orthotropic stiffness $Q$. At depth $z$, rotate $Q$ by the local angle and multiply by any positive polynomial $g(z)$ of degree at most three. This covers a scalar stiffness drift common to all orientations. A block is isotropic if it is invariant under every in-plane rotation. In particular a coupling block can be isotropic and nonzero for an asymmetric drift.

For a scalar weight $h(z)$ write $H_r=\int_{\text{angle }r}h(z)\,dz$, with $r=0,1,2,3$ denoting the four angles in order. The relevant nonconstant angular harmonics are two and four. To see necessity for a generic orthotropic ply, its directional quartic is
$$
Q_{11}\cos^4\theta+Q_{22}\sin^4\theta+
2(Q_{12}+2Q_{66})\cos^2\theta\sin^2\theta .
$$
Assume its $\cos 2\theta$ and $\cos 4\theta$ coefficients are both nonzero. A constant summed quartic then requires
$$
H_0-H_2=H_1-H_3=H_0-H_1+H_2-H_3=0.
$$
Thus all four weights are equal. This is also sufficient for the whole tensor. The uniform average is invariant under rotation by $\pi/4$, and every component of a rotated fourth-rank tensor is a trigonometric polynomial of degree at most four. Invariance by $\pi/4$ leaves only the constant term.

Apply this criterion to $h=g,zg,z^2g$. Requiring it for every positive cubic is equivalent by linearity to testing monomials through degree five, since a sufficiently small multiple of any monomial can be added to the constant one while preserving positivity. Symmetry handles all odd moments. For the even ones use the doubled center $x_j=2j-1$. Integrating over each unit ply gives triangular combinations of $1,x_j^2,x_j^4$ with nonzero diagonal. For instance the ply average of $z^4$ is $(x_j^4+2x_j^2+1/5)/16$.

Consequently a stack works exactly when its half-positions split into four groups of equal size, equal sums of $x_j^2$, and equal sums of $x_j^4$. A quadratic profile already forces all three tests. The same group equalities suffice when the entries of the local material tensor vary as separate cubics shared by the orientations, by applying the averaging argument coefficient by coefficient.

## Finite classification

Put $v_j=j(j-1)/2$. Since $x_j^2=1+8v_j$, the test is equivalent to equal group sizes, equal sums of $v_j$ and equal sums of $v_j^2$. Four equal sizes require $4\mid n$, and the total
$$
\sum_{j=1}^n v_j=\binom{n+1}{3}=n(n-1)(n+1)/6
$$
must be divisible by four. For $4\mid n$ the two neighboring factors are odd, so $8\mid n$. We need only test multiples of 16 in full thickness.

**Enumeration algorithm.** First generate all groups of size $n/4$ reaching one quarter of each total. A call with the first $k$ indices available and $h$ choices remaining needs two residual sums $a,b$. Reject it if either sum is below the sum of its $h$ smallest eligible terms or above the sum of its $h$ largest. Also reject $a^2>hb$ by Cauchy–Schwarz or $b>v_k a$ by termwise comparison. Otherwise recurse with index $k$ included or excluded. Accept an empty remainder exactly when both sums vanish.

Then choose a first group containing position one, a second disjoint group containing the first uncovered position, and a third disjoint group containing the next uncovered position. The fourth group is forced by subtraction and automatically meets both sums. Each partition occurs exactly once, since least-uncovered order fixes all labels. A 64-bit mask suffices at the largest half-size, and all moment calculations use signed 64-bit integers. The largest intermediate sum is below $64\cdot2016^2$, with products for the pruning tests well within range.

| Total plies | Eligible groups | Partitions before labeling |
|---:|---:|---:|
| 16 | 0 | 0 |
| 32 | 0 | 0 |
| 48 | 0 | 0 |
| 64 | 0 | 0 |
| 80 | 22 | 0 |
| 96 | 283 | 0 |
| 112 | 4,829 | 0 |
| 128 | 169,734 | 29,505 |

Thus even thousands of individually admissible groups at 112 plies cannot make a complete stack. The lower bound is computational. The supplied C++17 program performs the full search. A second development pass used squared and fourth-power distances directly and checked the last group by membership in the enumerated set, obtaining the same counts.

## A shortest design

A $90^\circ$ interface connects one of two pairs of opposite labels. Over all label permutations there are just three possible pairings. The program tests all three per partition. Each transition in the half-stack occurs twice in the reflected plate, and the central interface repeats one angle. Exactly one partition has four half-stack opposite transitions. All others have at least five. The winning half-stack, read from center to surface, is

~~~
01230230110110321232230332101223
01033032321012302011011223031032
~~~

Concatenate the two lines. The labels mean $0^\circ,+45^\circ,90^\circ,-45^\circ$ respectively. The half-stack groups each have 16 positions and the common values
$$
\sum x_j^2=87{,}376,\qquad \sum x_j^4=858{,}818{,}704 .
$$
Right-angle jumps follow half-positions 5, 48, 49 and 60. At most two identical plies are consecutive in the full stack. If manufacturing policy prohibits every $90^\circ$ interface, **none** of the 128-ply solutions qualifies. We have not determined the shortest stack under that extra restriction.

## Controls and limits

The Python replay drops the fourth-moment condition and directly tests the smaller eligible sizes by combinations. It recovers the ordinary 48-ply minimum in this class. One independently generated conventional control has half-word

~~~
000111233223320132102310
~~~

With $g(z)=1+(z/n)^2$ the range of its four bending weights divided by their mean is about 15.84%. The 128-ply design has zero spread. This control is not the best conventional stack of its size. This compares orientation weights in an ideal plate, without converting them into failure strength or measured strain. The sixth moments of our design differ, so a quartic stiffness drift can break its bending isotropy. Also, specially degenerate materials with missing harmonics, unequal thicknesses, other angles or unsymmetric stacks need separate minima.

The Python file integrates all physical ply intervals with rational arithmetic, checks every angle assignment of the winning partition and compiles the exhaustive search. A C++17 compiler available as `c++` is required. Lean checks the common moments, interfaces, run bound and sixth-moment failure of the witness. It also proves the integer change of variables. The global search is outside Lean.

## What if a small error is acceptable?

We require conventional exact balance for a uniform
material in the same mirrored, four-angle, equal-ply class. We measure the
range of the four orientation bending weights, divided by their mean,
under the multiplier $1+\delta (z/n)^2$ with $2n$ total plies and
$\delta=0.1$. This is the paper's metric with the edge made 10% stiffer
than the middle. No requirement about real manufacturing tolerances
or service loads is implied.

| Total plies | Minimum spread | Minimum if 90° jumps forbidden |
|---:|---:|---:|
|16, 32|No conventional design|No conventional design|
|48|0.198588%|2.786376%|
|64|0.010931%|0.165831%|
|80|0.000345%|0.019422%|
|96|0.000043%|0.001248%|

These values are percentages. The particular 48-ply example used above has a spread of 2.390224% on this test. It illustrates loss
of exactness, but it understates what a well-chosen conventional stack
can do. A 64-ply stack even without any 90° jump meets a hypothetical
0.2% tolerance. Real plate tests and a joint constraint on consecutive
layers could change the choice considerably.

### Checking the comparison

Number the half-intervals $[i-1,i]$. Each group needs $n/4$ positions
and sum of differences of cubes $n^3/4$. This gives conventional
balance. Let $D_g$ be the sum of differences of fifth powers for that
group, $b=\max D_g-\min D_g$. Integrating the quadratic stiffness
profile with the additional bending factor $z^2$ and dividing by the
four-group mean yields

$$
\frac{12|\delta|\, b}{(5+3\delta)n^5}.
$$

Thus the optimizing designs are the same for every nonzero $\delta>-1$.
The number of right-angle interfaces depends only on which two pairs of
the four group labels are opposite. All three pairings are tested.
The two halves give the same count, and there is no central jump.

The C++ search recursively includes or omits the highest available
interval, rejecting impossible sizes and cube sums by monotonicity.
To avoid generating unnecessary groups it caps $|D_g-n^5/4|$ by
the desired upper bound on $b$. This is necessary since the mean is
between the extremes. If $k$ intervals remain below height $u$ and
their cube differences must sum to $r$, their fifth differences must
sum to some $s$ with $5r^2\le9ks$ by Cauchy–Schwarz and
$3s\le5u^2 r$ by $z^4\le u^2 z^2$. These inequalities and monotone
endpoint sums justify the remaining pruning. At 80 and 96 plies the
initial caps are 90,000 and 36,000 respectively. In both cases even
the no-jump optimum is found below the cap.

Groups are sorted by absolute deviation. The first group contains the
first position, the second the first unused position, the third the next
unused position. The fourth is forced. A decreasing upper bound skips
only candidates whose deviation or range already exceeds a known
solution. Thus this is a finite computational certificate. The code
uses 64-bit signed sums and unsigned masks through $n=48$. The Python
check separately integrates each interval of the resulting designs
with exact fractions for $\delta=0.1,-0.1,1$. It also verifies the
label jumps, conventional balance and the control.

Run `python3 laminate_tolerance.py` with a C++17 compiler.
The word at the end of each output line is the half-stack from middle
to surface. The labels 0, 1, 2 and 3 mean 0°, +45°, 90° and −45°.

## References

1. C. B. York, [Stacking Sequences for Extensionally Isotropic, Fully Isotropic and Quasi-Homogeneous Orthotropic Laminates](https://doi.org/10.2514/6.2008-1940), AIAA (2008), [author manuscript](https://eprints.gla.ac.uk/4526/1/AIAA-2008-1940-765.pdf).
2. T. Garulli et al., [Quasi-trivial stacking sequences for the design of thick laminates](https://doi.org/10.1016/j.compstruct.2018.05.120), Composite Structures 200 (2018), 614–623, [author manuscript](https://hal.science/hal-02354468).
3. J. P. Buhler, S. Golan, R. Pratt and S. Wagon, [Littlewood polynomials, spectral-null codes, and equipowerful partitions](https://arxiv.org/abs/1912.03491), Mathematics of Computation (2021).
4. M. Montemurro, [The polar analysis of the Third-order Shear Deformation Theory of laminates](https://hal.science/hal-01152427v2), 2015.
