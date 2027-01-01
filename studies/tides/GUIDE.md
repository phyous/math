# How weak can a planet’s tide be if we know how its mass is spread out?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#tides) · [Full paper](../../docs/papers/tides.pdf) · [Source](../../studies/tides/paper.md) · [Lean](../../formal/Tides.lean)

**100 · Planetary science · Significant · 13/20** · Research draft awaiting independent review

Two planets can have the same mass and radius and still behave differently. Put more mass close to the surface and it takes more effort to change how fast the planet spins. A nearby moon also raises a bulge. If we know the first measurement, how small could the bulge be?

## What we found

We determine the missing part of a tidal limit for planets whose mass is spread relatively far from the center. The weakest possible response is approached by a dense interior surrounded by a uniform outer layer.

**Written proof · Numerical test**

Independent integration checks examples on the proposed boundary. The full exclusion curve relies on comparison for Newtonian fluids with monotone density.

## Why it matters

A proposed interior must fit the measured tide and moment of inertia at once. The new curve rules out combinations that Ragazzo’s earlier universal bound still allowed. The change is small, at most about 0.14%.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

The missing high-inertia branch completes a sharp tidal exclusion curve by a scalar inversion. It covers monotone Newtonian fluids under static tides and approaches its limit through singular profiles.



## Connection to the release

Independent of gln. We extend a published inequality and a public manuscript that resolves the other side of the transition.

## Proof and calculations

We built a planet with a dense center and a uniform outer layer, then worked out how its tidal response changes as we add material. We used that calculation to bound every planet in the model, including planets whose density drops abruptly. Regular planets can get arbitrarily close to the limit.

We checked the boundary by integrating a separate equation on 12 model interiors and testing 295 randomly layered planets in the relevant range. We also checked the two key polynomial signs with a second method.

[Read the argument](../../studies/tides/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the moment derivative, shell Jacobian, two uniform-layer flow identities, a comparison identity and matched core arithmetic. Python certifies the global polynomial signs.

* [Tides.lean](../../formal/Tides.lean) — `momentDerivative`, `jacobian`, `radialMotion`, `otherFence`, `uniformFlow`, `matchedCore`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Static Newtonian fluid with density decreasing or constant outward. We solve the branch above 35/39 of the uniform sphere’s moment. The limiting center is singular.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
