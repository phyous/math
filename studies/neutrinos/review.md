# Adversarial review

## Closest results

* [Richers, equations (21)–(25) and (33)](https://arxiv.org/abs/2206.08444) gives the crossing-depth proxy and the complete order-one polynomial sign check. Our sign threshold agrees. The new target is a sharp lower bound on the integrated signed masses from the two species’ separate moments, including off-axis pressure components.
* [Johns & Nagakura](https://arxiv.org/abs/2104.04106), [Cornelius et al.](https://arxiv.org/abs/2506.20723) and [Chakraborty et al.](https://arxiv.org/abs/2607.12558) motivate the distinction between guaranteed and estimated quantities. We used no simulation records or machine learning results as evidence for the bounds.
* [Nishiyama, Proposition 1](https://arxiv.org/abs/2212.05820) gives a close numerical bound for the equal-mass example. We distinguish exact spherical optimality and unequal masses. The equivalent qubit common-matrix program already appears in [Brun et al., equations (13)–(14)](https://arxiv.org/abs/1310.5325). We do not count this connection as a separate result.
* Targeted searches covered crossing criteria, total variation bounds with moments, angular closure, and state compatibility. An arXiv search rate limit interrupted some secondary checks of the qubit literature. The paper makes no priority claim.

## Ways to defeat an overstatement

1. The signed moments alone do not force any crossing in the four-cap example. Integrated depth becomes inescapable only with the separate full pressures. Both axial marginals are identical. In this example the actual unmatched mass is 0.90. The certified minimum is smaller, about 0.87762.
2. The first-order formula had to handle exact streaming, tangency and unequal masses. A separate bisection by disk centers and boundary intersections agrees on 420 cases including all three nonsingular branches. Coincident, orthogonal and single streaming controls exercise singular cases.
3. The pressure program could be too loose if its matrices were not realizable by angular measures. The zero-trace decomposition shows sufficiency, and an explicit atom sum at the extremum reproduces both species’ fluxes and pressure components. Lean checks the two rational endpoints directly.
4. A lower bound on the diagnostic does not imply such a lower bound on the physical growth rate. The pressure claim requires measured or independently evolved pressures. Treating a closure estimate as exact would defeat the interpretation.

## Replication

Run `python3 check.py` without dependencies. The mathematical optimizer and pressure proof require further review. The Lean file verifies algebra and rational threshold signs, leaving the interval monotonicity and moment realization argument to the manuscript.


## Additional check before inclusion

Checked the three-ball equality case, the zero-trace decomposition and the symmetry reduction to two transverse entries. In the cap example the two angular distributions share the same projection along the axis. The 87.762% conclusion is a lower bound from extra angular data. It does not specify a rate of flavor conversion.

## Reassessment · 31 December 2026

Matsumoto already solved the symmetric example. The unequal-input formula and a pressure example are the narrower contributions. At small angular separations the symmetric formula only improves the triangle bound for very forward-directed flux.

The three-ball constraints for normalized fluxes are the qubit common-part program of Brun, Hsieh and Perry. Matsumoto’s Section 8.3 evaluates it for symmetric qubit pairs and gives the ellipsoid for equality with trace distance. The 0.74 example is a substitution into that result. The pressure program uses a standard rank-one decomposition. The synthetic unequal species example and the pressure construction are separate. They give no claim about flavor development or the accuracy of a closure.
