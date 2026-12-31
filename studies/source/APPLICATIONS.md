# How the 25 applications connect to gln

[All studies](../../README.md) · [Technical audit](README.md) · [Declaration traces](clauses.txt) · [External verification tracker](https://math.mit.edu/~drew/gln/)

A research question can come from a release even when its answer needs no new theorem. Here we list the 25 studies with a concrete mathematical connection. The independent projects and the telescope observations appear in the [full index](../../README.md#table-of-contents).

## How to read the links

1. Each link opens a pinned section of the [specification](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean) at revision `2e2c0bfdd88e`. The specification describes the targets. It contains placeholders. The separate proof exports have their own checks.
2. The [audit scripts](README.md) inspect six declarations. Five contain results relevant to these studies. A sixth, [Results.words](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37621-L37625), includes an existence clause for local data used by several other results. The trace checks that the predicates match.
3. Reading an exported expression as an ordinary theorem in number theory takes additional work. Each study explains what it assumes. The finite checks use the [Lean files in this collection](../../formal/README.md). They are separate from the upstream verification.
4. For a proposed equivalence, both directions require review. A finite experiment cannot establish the infinite bound.

## Conditional claims

A specific hypothesis is needed for part of the result. The concrete examples and numerical checks can still be examined separately.

<a id="echo"></a>

### 01 · Wave sensing

**The eigenvalue ¼ correspondence**

We need the statement relating certain waves to finite representations, including the conductor condition. That would let us classify the patterns that could be missing from the sensor test.

- [`Results.eigenvalue_one_quarter_implies_artin`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648)

[Evidence and limitations](../echo/GUIDE.md) · [Full derivation](../../studies/echo/note.md) · [Illustration](https://phyous.github.io/math/#echo)

<a id="spin"></a>

### 06 · Quantum dynamics

**Grothendieck’s p-curvature conjecture**

The statement concerns solutions of differential equations. We use its contrapositive, then give an additional argument explaining how a property of the full spin evolution reaches one measured probability.

- [`Results.p_curvature_theorem`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37725-L37728)
- [Related specification lines](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L36044-L36058)

[Evidence and limitations](../spin/GUIDE.md) · [Full derivation](../../studies/spin/note.md) · [Illustration](https://phyous.github.io/math/#spin)

<a id="ring"></a>

### 10 · Combinatorics

**Joint Sato–Tate distribution**

Each count is tied to a curve. Knowing the distribution for each curve separately would leave the correlations open. We need a law for the six curves together, plus the paper’s argument about their joint symmetry group.

- [`Results.riemann_hypothesis_automorphic_and_sato_tate`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670)

[Evidence and limitations](../ring/GUIDE.md) · [Full derivation](../../studies/ring/note.md) · [Illustration](https://phyous.github.io/math/#ring)

<a id="flight"></a>

### 17 · Statistical physics

**Selberg’s eigenvalue conjecture**

We use the lower bound of one quarter for certain waves on curved surfaces. Along with a separate check of the rest of the spectrum, this lets us relate distance traveled on the infinite plane to spreading on the finite surface.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)
- [Related specification lines](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006)

[Evidence and limitations](../flight/GUIDE.md) · [Full derivation](../../studies/flight/note.md) · [Illustration](https://phyous.github.io/math/#flight)

<a id="cusp"></a>

### 44 · Phase transitions on curved surfaces

**The Selberg bound and the eigenvalue ¼ correspondence**

The family-wide law is equivalent to excluding cusp waves at or below the spectral edge at squarefree levels. We use two separate classical readings of the release. One excludes lower eigenvalues. The second must preserve the determinant and conductor to exclude equality.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)
- [`Results.eigenvalue_one_quarter_implies_artin`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648)

[Evidence and limitations](../cusp/GUIDE.md) · [Full derivation](../../studies/cusp/paper.md) · [Illustration](https://phyous.github.io/math/#cusp)

<a id="heading"></a>

### 103 · Statistical physics

**Selberg’s eigenvalue conjecture**

At weight zero the proposed bound eliminates low nonconstant cusp modes on a family of prime-level surfaces. The paper treats the remaining spectrum separately. The bounds themselves apply to any surface satisfying the stated spectral condition.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)

[Evidence and limitations](../heading/GUIDE.md) · [Full derivation](../../studies/heading/paper.md) · [Illustration](https://phyous.github.io/math/#heading)

## Stronger estimates

The core result stands on its own. Additional assumptions extend the prediction to a wider range or make it more precise.

<a id="sky"></a>

### 07 · Cosmology

**Riemann hypotheses for automorphic functions**

The link runs through earlier work on how evenly integer points spread over a sphere. We need its hypotheses for families of functions, including twists. They would limit how much information survives at short wavelengths.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../sky/GUIDE.md) · [Full derivation](../../studies/sky/note.md) · [Illustration](https://phyous.github.io/math/#sky)

<a id="waves"></a>

### 08 · Particle physics

**Riemann hypotheses for automorphic functions**

We use a conditional estimate of Shubin for the variation in the number of integer points in a spherical cap. The prediction applies to sufficiently large shells with a squarefree index. The 102-direction example uses index 81, outside that family.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../waves/GUIDE.md) · [Full derivation](../../studies/waves/note.md) · [Illustration](https://phyous.github.io/math/#waves)

<a id="cell"></a>

### 12 · Materials science

**Ramanujan bounds and Riemann hypotheses**

We restrict the large-scale question to prime cell sizes. The bound needs control of Hecke eigenvalues and zeros of certain L-functions. The finite test covering 400 to 450 allows both prime and composite sizes.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)
- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)
- [Related specification lines](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37637)

[Evidence and limitations](../cell/GUIDE.md) · [Full derivation](../../studies/cell/note.md) · [Illustration](https://phyous.github.io/math/#cell)

<a id="cavity"></a>

### 13 · Quantum chaos

**Bounds for products of waves**

The paper assumes uniform estimates for L-functions of pairs and triples of waves. We would need to derive these estimates from the tensor-product and spectral claims in the release. This is an indirect connection with an extra analytic step.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)
- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)
- [Related specification lines](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22069-L22073)

[Evidence and limitations](../cavity/GUIDE.md) · [Full derivation](../../studies/cavity/note.md) · [Illustration](https://phyous.github.io/math/#cavity)

<a id="powder"></a>

### 32 · Materials science

**Riemann hypotheses for two Dirichlet functions**

The sharp measurement ranges and the full-pattern uniqueness proof are unconditional. The upper growth bound for false peaks assumes the degree-one zero statement for the primitive character modulo 4, or modulo 3 when the crystal types are reversed. Those hypotheses predate the release.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../powder/GUIDE.md) · [Full derivation](../../studies/powder/paper.md) · [Illustration](https://phyous.github.io/math/#powder)

<a id="compass"></a>

### 39 · Geometry and number theory

**Riemann hypotheses for ring class fields**

The density theorem, the discrepancy estimate and the existence of suitable new levels are unconditional. For an explicit bound on how large the chosen primes must be, we use the degree-one Riemann hypothesis for the zeta functions of the relevant ring class fields.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../compass/GUIDE.md) · [Full derivation](../../studies/compass/paper.md) · [Illustration](https://phyous.github.io/math/#compass)

<a id="scatter"></a>

### 67 · Gas dynamics

**Riemann hypotheses for automorphic functions**

Shubin’s variance theorem assumes the classical Grand Riemann hypotheses for standard GL(2) and Dirichlet L-functions over the rationals. These give powers of the number of directions for the rates of convergence on large squarefree shells.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../scatter/GUIDE.md) · [Full derivation](../../studies/scatter/paper.md) · [Illustration](https://phyous.github.io/math/#scatter)

<a id="bose"></a>

### 94 · Statistical physics

**Selberg’s eigenvalue conjecture**

The proposed one-quarter bound, via Jacquet–Langlands transfer, excludes unusually low excited energies on a wider class of compact arithmetic surfaces. Controlling their combined contribution could also suffice.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)

[Evidence and limitations](../bose/GUIDE.md) · [Full derivation](../../studies/bose/paper.md) · [Illustration](https://phyous.github.io/math/#bose)

<a id="ghost"></a>

### 101 · Astronomical imaging

**Joint Sato–Tate distribution**

For a typical integer scene, the proposed law applied to a product of curves would give the same distribution at one fixed empty position as the prime length varies. The six-source check uses 57 curves. Symmetric scenes can behave differently.

- [`Results.riemann_hypothesis_automorphic_and_sato_tate`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670)

[Evidence and limitations](../ghost/GUIDE.md) · [Full derivation](../../studies/ghost/paper.md) · [Illustration](https://phyous.github.io/math/#ghost)

## Proposed equivalences

We propose two-way links between measurable quantities and specific statements in number theory. Testing finite cases leaves the infinite question open.

<a id="billiards"></a>

### 02 · Classical mechanics

**Riemann hypothesis**

For the proposed test we move an opening by exactly three eighths of its width. We ask how quickly the error in the survival prediction shrinks. The optimum offset of about 0.382 widths is a different result.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../billiards/GUIDE.md) · [Full derivation](../../studies/billiards/note.md) · [Illustration](https://phyous.github.io/math/#billiards)

<a id="cadence"></a>

### 03 · Exoplanet surveys

**Riemann hypotheses for even Dirichlet characters**

The number-theory test compares two visits every five days and then generalizes to other repeating schedules. It uses a fixed distribution of planet frequencies. The three-visit schedule and the catalogue comparison are separate calculations.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../cadence/GUIDE.md) · [Full derivation](../../studies/cadence/note.md) · [Illustration](https://phyous.github.io/math/#cadence)

<a id="photon"></a>

### 09 · Quantum optics

**Riemann hypothesis**

The proposed equivalence concerns the speed of convergence of an inversion formula with exact readings at more and more frequencies. It does not govern the calibration guarantee for the two-frequency design.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../photon/GUIDE.md) · [Full derivation](../../studies/photon/note.md) · [Illustration](https://phyous.github.io/math/#photon)

<a id="paths"></a>

### 14 · Discrete geometry

**Riemann hypotheses for Dirichlet functions**

The proposed equivalence compares a family of rules and all sufficiently large grids. A reversal in one particular game does not answer that question.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../paths/GUIDE.md) · [Full derivation](../../studies/paths/note.md) · [Illustration](https://phyous.github.io/math/#paths)

<a id="hall"></a>

### 52 · Quantum Hall physics

**The ordinary Riemann hypothesis**

The sharp error estimate for the limiting density under a specified smooth weight is equivalent to the ordinary Riemann hypothesis. The covering constants and the local profile formula do not require that hypothesis.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../hall/GUIDE.md) · [Full derivation](../../studies/hall/paper.md) · [Illustration](https://phyous.github.io/math/#hall)

<a id="corridors"></a>

### 69 · Kinetic theory

**The ordinary Riemann hypothesis**

The proposed accuracy for long free flights through a four-dimensional cubic grid holds if and only if the ordinary Riemann hypothesis is true. A similar criterion holds after two averages in eight dimensions. The impossibility for the raw estimate from dimension seven up needs no such assumption.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../corridors/GUIDE.md) · [Full derivation](../../studies/corridors/paper.md) · [Illustration](https://phyous.github.io/math/#corridors)

<a id="visible"></a>

### 70 · Mathematical diffraction

**The ordinary Riemann hypothesis**

The detector estimate after subtracting two explicit terms holds precisely under the ordinary Riemann hypothesis. It concerns a Gaussian response on the positive vertical ray. The main direction result and the correction do not require that hypothesis.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../visible/GUIDE.md) · [Full derivation](../../studies/visible/paper.md) · [Illustration](https://phyous.github.io/math/#visible)

<a id="hyperhole"></a>

### 75 · Black hole theory

**Selberg’s eigenvalue conjecture**

For either reflection rule, having exactly the same onset as the plane on every mean-zero principal congruence horizon is equivalent to the classical weight-zero Selberg bound. The two plane values use no conjecture.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)

[Evidence and limitations](../hyperhole/GUIDE.md) · [Full derivation](../../studies/hyperhole/paper.md) · [Illustration](https://phyous.github.io/math/#hyperhole)

<a id="ford"></a>

### 89 · Number theory

**The ordinary Riemann hypothesis**

For a step of X divided by log X, a bound on the average squared difference in either observable is equivalent to the ordinary Riemann hypothesis. The one-sixth correlation in a shorter range and the lower bounds use no zero conjecture.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../ford/GUIDE.md) · [Full derivation](../../studies/ford/paper.md) · [Illustration](https://phyous.github.io/math/#ford)

<a id="lattice"></a>

### 92 · Mathematical crystallography

**Ramanujan’s bound for Maass forms**

At the prime 2 the proposed bound on level-one Maass forms is equivalent to a limiting variance rate of 8/9 for repeated averaging. The proof that one measurement suffices for mean-square approximation uses established results.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)

[Evidence and limitations](../lattice/GUIDE.md) · [Full derivation](../../studies/lattice/paper.md) · [Illustration](https://phyous.github.io/math/#lattice)
