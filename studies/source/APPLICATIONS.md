# How the 11 applications connect to gln

[All studies](../../README.md) · [Technical audit](README.md) · [Declaration traces](clauses.txt) · [External verification tracker](https://math.mit.edu/~drew/gln/)

A research question can come from a release even when its answer needs no new theorem. Here we list the 11 studies with a concrete mathematical connection. The independent projects appear in the [full index](../../README.md#table-of-contents).

## How to read the links

1. Each link opens a pinned section of the [specification](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean) at revision `2e2c0bfdd88e`. The specification describes the targets. It contains placeholders. The separate proof exports have their own checks.
2. The [audit scripts](README.md) inspect six declarations. Four contain results relevant to these studies. Another, [Results.words](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37621-L37625), includes an existence clause for local data used by several other results. The trace checks that the predicates match.
3. Reading an exported expression as an ordinary theorem in number theory takes additional work. Each study explains what it assumes. The finite checks use the [Lean files in this collection](../../formal/README.md). They are separate from the upstream verification.
4. For a proposed equivalence, both directions require review. A finite experiment cannot establish the infinite bound.

## Conditional claims

A specific hypothesis is needed for part of the result. The concrete examples and numerical checks can still be examined separately.

<a id="cusp"></a>

### 20 · Phase transitions on curved surfaces

**The Selberg bound and the eigenvalue ¼ correspondence**

The family-wide law is equivalent to excluding cusp waves at or below the spectral edge at squarefree levels. We use two separate classical readings of the release. One excludes lower eigenvalues. The second must preserve the determinant and conductor to exclude equality.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)
- [`Results.eigenvalue_one_quarter_implies_artin`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648)

[Evidence and limitations](../cusp/GUIDE.md) · [Full derivation](../../studies/cusp/paper.md) · [Illustration](https://phyous.github.io/math/#cusp)

<a id="heading"></a>

### 40 · Statistical physics

**Selberg’s eigenvalue conjecture**

At weight zero the proposed bound eliminates low nonconstant cusp modes on a family of prime-level surfaces. The paper treats the remaining spectrum separately. The bounds themselves apply to any surface satisfying the stated spectral condition.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)

[Evidence and limitations](../heading/GUIDE.md) · [Full derivation](../../studies/heading/paper.md) · [Illustration](https://phyous.github.io/math/#heading)

## Stronger estimates

The core result stands on its own. Additional assumptions extend the prediction to a wider range or make it more precise.

<a id="ghost"></a>

### 35 · Astronomical imaging

**Joint Sato–Tate distribution**

For a typical integer scene, the proposed law applied to a product of curves would give the same distribution at one fixed empty position as the prime length varies. The six-source check uses 57 curves. Symmetric scenes can behave differently.

- [`Results.riemann_hypothesis_automorphic_and_sato_tate`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670)

[Evidence and limitations](../ghost/GUIDE.md) · [Full derivation](../../studies/ghost/paper.md) · [Illustration](https://phyous.github.io/math/#ghost)

<a id="compass"></a>

### 39 · Geometry and number theory

**Riemann hypotheses for ring class fields**

The density theorem, the discrepancy estimate and the existence of suitable new levels are unconditional. For an explicit bound on how large the chosen primes must be, we use the degree-one Riemann hypothesis for the zeta functions of the relevant ring class fields.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../compass/GUIDE.md) · [Full derivation](../../studies/compass/paper.md) · [Illustration](https://phyous.github.io/math/#compass)

<a id="scatter"></a>

### 41 · Gas dynamics

**Riemann hypotheses for automorphic functions**

Shubin’s variance theorem assumes the classical Grand Riemann hypotheses for standard GL(2) and Dirichlet L-functions over the rationals. These give powers of the number of directions for the rates of convergence on large squarefree shells.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../scatter/GUIDE.md) · [Full derivation](../../studies/scatter/paper.md) · [Illustration](https://phyous.github.io/math/#scatter)

<a id="bose"></a>

### 45 · Statistical physics

**Selberg’s eigenvalue conjecture**

The proposed one-quarter bound, via Jacquet–Langlands transfer, excludes unusually low excited energies on a wider class of compact arithmetic surfaces. Controlling their combined contribution could also suffice.

- [`Results.ramanujan_selberg`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)

[Evidence and limitations](../bose/GUIDE.md) · [Full derivation](../../studies/bose/paper.md) · [Illustration](https://phyous.github.io/math/#bose)

## Proposed equivalences

We propose two-way links between measurable quantities and specific statements in number theory. Testing finite cases leaves the infinite question open.

<a id="corridors"></a>

### 12 · Kinetic theory

**The ordinary Riemann hypothesis**

The proposed accuracy for long free flights through a four-dimensional cubic grid holds if and only if the ordinary Riemann hypothesis is true. A similar criterion holds after two averages in eight dimensions. The impossibility for the raw estimate from dimension seven up needs no such assumption.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../corridors/GUIDE.md) · [Full derivation](../../studies/corridors/paper.md) · [Illustration](https://phyous.github.io/math/#corridors)

<a id="visible"></a>

### 27 · Mathematical diffraction

**The ordinary Riemann hypothesis**

The detector estimate after subtracting two explicit terms holds precisely under the ordinary Riemann hypothesis. It concerns a Gaussian response on the positive vertical ray. The main direction result and the correction do not require that hypothesis.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../visible/GUIDE.md) · [Full derivation](../../studies/visible/paper.md) · [Illustration](https://phyous.github.io/math/#visible)

<a id="ford"></a>

### 36 · Number theory

**The ordinary Riemann hypothesis**

For a step of X divided by log X, a bound on the average squared difference in either observable is equivalent to the ordinary Riemann hypothesis. The one-sixth correlation in a shorter range and the lower bounds use no zero conjecture.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../ford/GUIDE.md) · [Full derivation](../../studies/ford/paper.md) · [Illustration](https://phyous.github.io/math/#ford)

<a id="hall"></a>

### 43 · Quantum Hall physics

**The ordinary Riemann hypothesis**

The sharp error estimate for the limiting density under a specified smooth weight is equivalent to the ordinary Riemann hypothesis. The covering constants and the local profile formula do not require that hypothesis.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../hall/GUIDE.md) · [Full derivation](../../studies/hall/paper.md) · [Illustration](https://phyous.github.io/math/#hall)

<a id="paths"></a>

### 46 · Discrete geometry

**Riemann hypotheses for Dirichlet functions**

The proposed equivalence compares a family of rules and all sufficiently large grids. A reversal in one particular game does not answer that question.

- [`Results.riemann_hypothesis_standard_and_pairs`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)

[Evidence and limitations](../paths/GUIDE.md) · [Full derivation](../../studies/paths/note.md) · [Illustration](https://phyous.github.io/math/#paths)
