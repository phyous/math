## Review of the thin-start mixing bounds

January 1, 2027. AI-assisted research and internal review. An independent derivation recovered the leading variation and power times, the entropy profile and the rare-height mechanism. A second review tested the resolvent and cusp arguments. After the first comparison we extended the proof to a uniform estimate for orders decreasing to one. The revised argument was challenged again.

### Closest work

We screened arXiv, OpenAlex, Crossref, DataCite and recent AI research indexes for hyperbolic Brownian cutoff, spectral gap, entropy and power windows. The precise normalization and the roles of injectivity and compactness were checked against Golubev–Kamber and Bordenave–Mathien. Grenfell already supplies sharp graph windows and much of the strategy for the entropy argument. We found no earlier manifold result with this combined dependence on arbitrary initial local volume, a bounded-error time, a cusp power profile and the change of order near one. Prior work searches are incomplete. OpenAI's arithmetic claim would give a class of applications. We have checked the stated implication only.

### Attempts to falsify the claim

* A trace estimate uniform only in total volume would fail in the cusp. Lift counting gives the needed $1/v$ normalization even with many nearby translates. The difference of spherical means is bounded on the entire spectrum above the required edge. A bound on the individual rescaled means would fail right at the edge.
* The power-two argument needs the actual $t^{-1/2}$ factor in the squared norm. We checked growth of the wave support, the sign of the shifted Dirichlet form, the interior comparison on the universal cover and the multiplier estimate even just below the edge. The radius used in the heat estimate grows only as $\sqrt S$.
* The sign of the tilted hitting-time drift is essential. For powers below two estimating each exit time separately can lose a polynomial factor. The proof retains those times in the spherical mixture. At two the reflection correction survives if the starting height is only proportional to the square root of time. Independent integration agrees with the exact squared correction to within $2\cdot10^{-15}$.
* In the expansion near order one, the late mass supplies the subtraction in (31). A bare $O(\eta)$ remainder would change the limit. We checked the smaller remainder from the moving shell cutoff, both branches of the maximum in (34) and the cutoff for a partial terminal shell. The bound on the second branch reduces to $C\eta z^2\exp(C\eta z^2-cz^2)$.
* A separate reflected half-line calculation includes every path hitting the boundary. The model supplies a check on constants and scaling. It cannot certify the manifold theorems. The formal checks are algebraic and the full analysis still needs external review.
