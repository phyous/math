## Review of the inradius embedding

January 1, 2027. An initial question about parallel planes led to two independent constructions. One used a digit expansion and smoothing. Another covered possible double points by alternating holes on the two sheets. After checking the first proof, we replaced the digit argument to remove logarithmic losses and give a map even on unbounded domains. A separate reviewer checked both the revised construction and its final written proof.

### Closest results and priority

We checked Vicente's precise question, the grid hypotheses in Opshtein–Schlenk and the codimensions in Haim-Kislev–Hind–Ostrover. In four dimensions the grid result already gives the order in Corollary 2. In higher dimensions taking a product with free directions would delete planes of the wrong dimension. Irie's general displacement-energy estimate already gives control of several capacities by the inradius. The new statement provides a single exact embedding into a cylinder, allowing an arbitrary open Euclidean base, with a constant uniform in the number of sheets. The exceptional-dimension discussion credits the compact obstruction of Swoboda–Ziltener and displacement argument of Guggisberg–Ziltener.

We screened arXiv, DataCite including Zenodo, Crossref, OpenAlex and public AI-research collections for symplectic and Lagrangian barriers, parallel fibers and grids, nonsqueezing, inradius, displacement, cotangent disks and cylindrical capacity. No earlier proof of this embedding estimate was found. Searches were incomplete and can miss earlier work.

### Attempts to break the proof

* The sign at the left side of a corner in a preliminary derivation was wrong. In (7) the coefficient of $r$ must be **positive** at an even integer. The opposite sign breaks the match with the right side. The revised equation, the neighboring patches and the negative control were rechecked.
* A direct smoothing of a triangular wave can make the transverse derivative vanish. Here at most one scale is in transition and only one part of that transition is dangerous when it is the highest differing digit. The two-coordinate derivative uses the value of the profile as well as its slope.
* Extending the turn number to arbitrarily negative integers requires an expansion finite on both sides. Balanced ternary gives differences through size two. The first higher block contributes at least three units, leaving the required positive margin. A signed carry was checked through a hundred digits.
* All time-seam singularities on the support of the transverse cutoff lie in the missing balls. The cutoff derivative could cancel the extra separating term, but the change in the basic function across $k$ turns is bounded by $4k$, and the cosine coefficient dominates that entire error. Terms do not accumulate with the number of turns.
* Cotangent lifting of the opening map uses the derivative of the **inverse**. It stays bounded even though the angular stretch of the opening map diverges. The radius perturbation, disjointness of supports and exact primitive after winding were checked separately.
* Counting the number of holes and optimizing the multiplicative constant are different questions. Only the order is sharp here. The full smooth and geometric arguments remain subject to outside review.
