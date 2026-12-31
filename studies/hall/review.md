# Critical windows and the coverage test

## What is prior

[Blomer, Risager and Shparlinski](https://arxiv.org/abs/2411.17823), version 3 pp. 3–4 and Theorems 1.7 and 1.8, are the closest identified source. They already find empty disks on the inverse square-root scale and explain excess points at the origin. We checked that material precisely because neither the exponent nor an example of a hole is a sufficient novelty claim. [Humphries](https://arxiv.org/abs/2003.09955) works at one denominator. [Avron, Kenneth and Yehoshua](https://arxiv.org/abs/1308.3334) supply the physical label rule. We also checked [Satija](https://arxiv.org/abs/2507.13418), and searched for critical scale, covering radius, small boxes and varying-modulus discrepancy. The claims proposed for review concern the explicit local law and the limiting constants with rounding error. We found no priority guarantee.

## Failure tests

* Reusing the large-cell limit for all cells would predict the same largest hole. Smaller cells of size comparable to the square root of the cutoff fill out a diagonal. We account for those samples even though they give zero limiting local mass off the origin. The two constants differ in the corresponding finite checks.
* A formula for fixed rational centers would leave open a worse hole at a moving target. The weighted rectangle estimate is uniform with Dirichlet approximants of two different sizes. We checked the sign of the determinant, the two Jacobian factors and the widths of the reciprocal coordinates. The strips crossing coordinate zero are handled in the original variables and via support of the smooth weight.
* The compactness step only isolates the origin up to a bounded multiple of the critical scale. Rounding a point of the first hyperbola then supplies the stronger error bound. The upper-half restriction keeps both signs of the isolated unit solutions. Distances and lower bounds are taken on the torus.
* Direct integration of discrete Berry curvature checked 40 labels at two mesh resolutions. Exact coordinate enumeration used four different rational centers. The covering computation converts every floating-point search proposal into integer inequalities for full boxes and checks one target against all sites. Only the inequalities certify those six finite enclosures.
* A Mellin weight can mask a zero. The specified sampling rule has a convergent nonvanishing product in the needed half-plane. This separate equivalence applies to the limiting profile alone. No inference from a finite plot to the Riemann hypothesis is made.

The model counts possible labels, without assigning experimental visibility to them. Further work could test how restricting gap widths or changing lattice geometry alters the coverage problem.


## Additional check before inclusion

A second internal proof review inverted both frames and recalculated the zero-frequency progression, shifts, mixed variation, Jacobian and covering optimization. We clarified the difference between the support and positive pointwise density, and the rounding at zero. The limiting atom alone misses the sparse diagonal. Both the numerical test and the proof distinguish these cases.

## Second review, 31 December 2026

Two AI-assisted reviews recomputed the covering radius independently, one by Delaunay circumcenters followed by a grid refinement and one by a periodic Voronoi calculation carried to 65,536 cell sizes. Both landed inside the six published enclosures and both found the axial worst case that the proof predicts. One review also tested the local formula directly at four rational centers at $Q=4096$, including the scaling of the atom by $1/P$, and found agreement to about one percent. Neither review found an error in the proofs.

What changed. The abstract now says that the scale $Q^{-1/2}$ and the shape of the holes in this point set are due to Blomer, Risager and Shparlinski, and that the new content is the uniform local law and the two constants. We added the earlier covering theorem of Fujii and Kitaoka (1997) for a single prime modulus, the related paper of Fujii (1992), and Erdős problem 445 with Heath-Brown's exponent. We added Pouly (21 December 2026), who counts the same triples and bounds the mean square of the counting error over translates of a cube, which cannot bound the worst position. We also report that the upper-half enclosures are still about 1.7 percent below the limiting constant at $Q=1024$ and rise with the cutoff, so the table is consistent with the constants but does not confirm them.

Still open. We read the covering theorem of the 1997 paper from page images of the scan. Of the 1992 paper we could read only the opening paragraph, so we state no theorem from it. A sharper correction at order $1/Q$ proposed by one review, zero for the full set and $-2/3$ for the upper half, is not claimed here. The physical reading of the map is unchanged: this counts labels and says nothing about gap widths.
