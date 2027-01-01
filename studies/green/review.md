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

## Further source check, January 1, 2027

Manea's Theorem 1.1 ties the screening parameter to a positive Ricci lower bound and gives a sharp spherical gradient inequality. We checked the operator and equality case directly. The inverse model distance and gradient method have earlier precedents, including the unscreened comparison of Mari, Rigoli and Setti. The new target is the radial distribution at an independent exponential time and quantitative control of volume from one reading.

## False variants and limits, January 1, 2027

The [nonradial test](cylinder.py) sums periodic images of the three-dimensional screened kernel on $\mathbb R^2\times(\mathbb R/L\mathbb Z)$, with screening parameter one. Centered differences test the Bochner identity against the kernel Hessian at 36 points across three periods. The largest absolute discrepancy was about $4\times10^{-9}$. At 24 radius and period pairs, section integrals test the level flux, normalized tails and the weighted volume estimate with $N=e^{x_1}$. At $L=1$ and radius 12 the observed loss reached 0.774 times the linear bound, enough to reject a halved coefficient. Radial integration also checks the flat constant at three screening parameters.

The other changes test both directions of a sharp equality, the role of curvature in the Janus example, the derivative term in the nonradial identity and the three-dimensional constant. The finite experiments do not justify the global maximum argument or uniform Poincaré estimates.

From the repository root, run `python3 scripts/mutations.py green` to test the [deliberate changes](mutations.json) on disposable copies.
