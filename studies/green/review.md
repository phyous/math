## Review of the screened Green comparison

Priority and proof checks through January 1, 2027. This is an AI-assisted draft. Two derivations from the question preceded comparison of the arguments. We then checked the expanded manuscript, concentrating on the singular weight in §5.

### Scope and priority

We searched arXiv, the recent public problem and AI research indexes, Crossref, DataCite and OpenAlex for Green function comparisons, fake distance, resolvent decay, Ricci curvature, gradient gaps and volume pinching. Colding and Mari–Rigoli–Setti already give the core inverse-radius idea and unscreened comparisons. Manea and Kim–Park provide the closest positive-curvature parallels. Avetisyan gives radial resolvent estimates. In particular an unnormalized stochastic inequality already follows from the comparison on ordinary distance balls and a pointwise kernel lower bound. The claims retained here are the normalized comparison, volume control at one level and linear transfer to the eigenfunction measurement for arbitrary positive screening and nonpositive model curvature. We found no earlier statement giving these conclusions in this range. Priority screening is incomplete.

### Checks against failure

* Near a pole in dimension two the regular part changes the limiting radial slope. Its sign follows from comparison. At infinity a crude gradient bound would not exclude an excessive maximum on a flat background. The trace term of the square in (3) supplies a strictly positive uniform penalty when the gradient is too large.
* The moving-boundary identity for $N$ requires the term $\lambda H W$. The first working derivation omitted a boundary contribution and was corrected. The independent derivation and direct integration both give (7). The argument allows nonintegrable $GN$ over the whole space.
* A naive comparison of the weights in (4) and (7) fails at the pole. The annular argument keeps the squared Hessian term to handle regions of zero gradient. In dimension two the conjugation cancels the drift. The second resolvent supplies a bounded nonnegative test with the required Laplacian. We rechecked its sign, uniform smallness and the cutoff errors.
* The radial calculations include compact examples with a vanishing tail, unequal curvatures and smooth perturbations inside and outside the observed radius. For a perturbation outside radius three at observation radius 1.5 both gaps changed while the ordinary volume did not. The Bessel quadrature gives 1.20919957616 for the normalized flat example. Fourier propagation gives 1.000000002 at the hyperbolic endpoint.
* The formal checks cover seven algebra and order statements. The numerical replays rely on floating-point solvers. Neither checks all geometric or analytic arguments. There is no claim of an independent journal review.
