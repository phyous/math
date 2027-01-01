## Scope of the audit, January 1, 2027 UTC

We read OpenAI’s December 30 *Vacuum gravitational collapse VI*, especially §1.2, §§19.9.3.1–19.9.3.3, Lemma 19.20, Propositions 19.21–22 and (19.36) in §19.10.6.2. It gives the local minimum formulation, the jump law, area identification and transition of the unsampled Hessian tail. None is counted as new. Our minimax bounds start with a local function class and a known transverse coordinate. Application to the spacetime in that paper uses its claims conditionally. The indistinguishable pairs do not show that two vacuum skies can have those same samples.

A second internal researcher independently analyzed the sampling question before seeing the derivation. The predicted grid exponents matched, as did the principal concern about comparing contacts when the two minimizing branches move. The independent grid argument was a sketch. The full secant proof, sequential rates and material-transport statements require separate review.

## Tests against failure

* Sampling values at close angles need not sample close momenta at a crease. On an exposed disk for one model, concavity sandwiches the other model’s momentum between two measured secants. The chosen angular displacement pays for the cubic degeneracy. For later adaptive batches the predictor can itself be wrong. The old data bound the slope error before each batch and the new estimates apply to any surviving pair.
* The endpoints of a shrinking interval of hidden momenta can have unbounded derivatives with respect to latitude. The interpolation disk goes outward from the convex hidden region. The secant identity and the integrable inverse width replace a uniform estimate of those endpoint derivatives. A last round of smaller disks near the tips removes the logarithm for total error. The difference of two hidden sets cannot be estimated by comparing just their maximal widths.
* Measurements cannot determine curvature at an already hidden central momentum. The estimates use the boundary and the exposed set. In the mass calculation the difference of the unknown interior second derivatives is integrated by parts.
* The exact mesh example perturbs the generating function before minimization. Rational bounds on the whole bump rule out a new minimizer on any sampled column, even between sampled latitudes. Numerical controls evaluate the area by integrating the boundary of the initial material, and recover a known-shape row from five samples by two different scalar solvers. Neither numerical check is an implementation of the minimax estimator.

## Prior work

The literature search covered the arXiv title and abstract index available through December 31, public mathematical problem and research indexes including HexagonMath and RStation, Crossref, DataCite and Zenodo. Search terms included crease and caustic geometry, last Bondi cut, minimax kink detection, shock location or recovery, convex function sampling, Hamilton–Jacobi inversion, adaptive change points, preshocks and geometrical adhesion. This screen is incomplete and cannot establish priority.

The closest comparisons are cited in §§1, 8 and 10 of the paper. The one-sided character of exact inverse data is familiar, including Esteve and Zuazua’s Theorem 2.3. The physical quartic and ellipse in Frisch, Bec and Villone (33)–(36) are essential precedents. The proposed addition is a two-sided information bound when only an unknown minimum is sampled, with sharp deterministic costs for detecting a crease and finding its integrated strength or captured mass. The result covers neither general shock interactions nor unknown instrumental smoothing. The rates count samples, with no bound on the work to represent all consistent generators.


## Further adversarial review, January 1, 2027 UTC

I froze a comparison before seeing the derivation. It gave the same fixed-grid powers using a localized curvature change between columns or rows and a width estimate near each tip. The missing part was uniform exposure for competitors whose contact positions were not known. The proof handles this with opposite secant inequalities at sampled angles and two dense sets of test points for a single Taylor polynomial. Reading only the value error on the first model's minimizing branch would give a one-sided bound and would be insufficient. Equations (19.21)–(19.22) of the source identify the minimum representation and (19.36) gives the area law. I repeated the comparison search for adaptive sampling of shocks or caustics, sequential kink detection and inverse geometrical adhesion without locating the three rates together for this model.

I checked the sequential and transport arguments after reading the manuscript.

* The shift of the center used to hide later queries must be in angle space. A change in momentum smaller than the sampling radius would be exposed by the next minimum calculation. A linear tilt inside a nested smooth cutoff leaves the next active region exactly polynomial. The scale exponent is strictly greater than one for the allowed regularities.
* In (24), the comparison from the larger radius uses its **own** opposite contact. The other model need only be outside its hidden region at the chosen point. Uniform derivative estimates extend across a short chord. For longer chords the value discrepancy costs two inverse powers of the chord and the gradient discrepancy one. The lengths in (26) force the integral near a tip to converge without a logarithm. The $k=5$ case still has $k-1>15/4$ for the new angular queries and $(k-2)/2>5/4$ for tip motion.
* The transport uses the Jacobian of $(p,v)\mapsto(p,\Phi_v)$ on the region where the initial potential and its convex envelope differ. Uniqueness of the partial inverse and the assumption excluding other competing slopes matter here. The boundary formula on the old disk in (30) has positive sign, so it cannot cancel the mass gained in the new strip. The conclusion does not automatically transfer to other rules for transporting matter on intersecting shocks.

[Independent checks](challenge.py) use exact dyadic arithmetic to follow three ten-query sequences including probes at the current center. They also test 240 combinations of diameter scale, smoothness, noise and budget for circular hidden regions, comparing the tip integral in (27) with integrated elementary bounds. These exercises test the scheduling arguments. They do not solve the consistency problem for arbitrary incoming values.

## Further source check, January 1, 2027

We checked the profile and onset law against the source's equations. These geometric ingredients precede the sampling argument. We have also delimited the adhesion application using Liu and Pego's example of merging singularities. The decision and estimation bounds concern an isolated patch and the specified observation model.
