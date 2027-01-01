## Review, 1 January 2027

The ordinary scalar chord identity is prior art. The claimed advance is control of its angular concentration, leading to explicit two-sided load gaps for each inertia tensor, a quantitative inverse statement and an optimized angular test. Ellipsoidality for every loading remains open.

### Priority and competing approaches

I checked [Mortazavi, §§1, 5–7](https://arxiv.org/abs/2612.48237v1), [Song's outer theorem](https://doi.org/10.5281/zenodo.25554554) and [open-range estimates](https://github.com/ssong26/Eshelby_Open_Range/tree/v1.0.0), plus public work on [Physics Commons PC-90197](https://github.com/OpenRSI-Foundation/physics-commons/issues/2021), including the December 31 listings. I screened arXiv titles and abstracts, Crossref, DataCite and Zenodo for the anchor identifier, Eshelby conjecture, single loading, uniform strain, covariance, rigidity and quantitative stability. The search also covered public preprint and machine-assisted research indexes including HexagonMath and Research Station, and a direct GitHub repository and issue search. The latter was essential because recent physics submissions were missing from the indexed results. Priority is provisional in this very active area.

* The major near match is D. Zhang's [endpoint note](https://github.com/dawn-yearn/strong-eshelby-conjecture/blob/a0a069f043f9d67cb3b7cc4f4b9872140f70b8f0/releases/v0.3.0/notes/endpoint_gap.md). It has the lower bound for mean deficit used here and the threshold filling calculation for a density bounded by one before normalization. This yields a volume bound and a conditional nonnumerical gap. It does not give the opposite estimate on every directional deficit. In the same public snapshot the [angular identity](https://github.com/dawn-yearn/strong-eshelby-conjecture/blob/a0a069f043f9d67cb3b7cc4f4b9872140f70b8f0/releases/v0.3.0/notes/chords.md) uses a different direction of comparison between the pair distance and the inertia.
* Song's [long-inclusion work](https://github.com/OpenRSI-Foundation/physics-commons/issues/16291) reports failure of extending the sign argument for the first field alone. The [flat and long results](https://github.com/OpenRSI-Foundation/physics-commons/issues/16742) require additional hypotheses. Neither the equilibrium-measure sign nor the existence of a nearby or matched ellipsoid enters the proof. Some older ranges are strictly stronger for particular nonpositive loadings. For example nonrotation excludes every nonpositive parameter. The lower bounds in the axis-aligned table illustrate the angular calculation.
* Local results on perturbations of spheroids and generic ellipsoids by [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2398), [conditional matching](https://github.com/OpenRSI-Foundation/physics-commons/issues/2429), [vertical sections](https://github.com/OpenRSI-Foundation/physics-commons/issues/12993), [special height profiles](https://github.com/OpenRSI-Foundation/physics-commons/issues/15399) and [zero-parameter field matching](https://github.com/OpenRSI-Foundation/physics-commons/issues/15922) address different restrictions. The argument here avoids local deformation or thickness assumptions. Announced estimates depending on unreleased proofs were not treated as verified inputs.

### Stress tests

The projected-length comparison must match the two transverse moments as well as the mass. Multiplying the unit ball by a constant density is what supplies all three. Off its projection the sign of the tangent remainder favors the lower bound. The proof does not replace a disconnected line section with an interval without accounting for the sign of the change in pair distance.

In an independent derivation from the question and the chord formula, the equal-volume ball was used instead. In covariance coordinates let $I=v/5$ be one moment and $I_0=r^2I$ that of the equal-volume ball. The tangent bound gives $\int\ell^3\ge12I_0-24(I-I_0)$, hence $d_0\le3(1-r^2)$. This confirms the universal factor three. The manuscript keeps the sharper factor for known volume. The angular Jacobian direction is important. Its lower bound is $\det S/\|S\|^3$, which was rechecked by solid-angle integration. The explicit scalar and box examples check normalization and sign.

The rational tests isolate the endpoint extrema to within two millionths. Floating-point searches are checked by exact substitution and coverage of the entire split interval. The secondary sorted-cell and box integrations are numerical diagnostics only. Lean verifies ordered-ring steps only. The square-root lower example concerns the scalar measurement alone. It cannot rule out a better stability exponent from the complete strain field.

## Independent bounds and a tilted load

An independent derivation, starting from Mortazavi's §6 before seeing the manuscript, used chords of the equal-volume ball directly in the cubic tangent bound. In isotropic coordinates, let $I$ be the second moment along any unit vector, $I_0$ that of this ball, and $b$ its projection length. The tangent term in $\int\ell^3$ is $3\int b^2(\ell-b)\ge -24(I-I_0)$ by matching mass and summing the two transverse moments. Thus $H_0\ge 2I_0-4(I-I_0)$ and $d_0\le3(1-I_0/I)$. Coulomb rearrangement gives $D_0\ge1-I_0/I$. The manuscript's comparison with a constant-density profile sharpens this estimate. In transporting the bound, the relevant minimum Jacobian is $\det S/\|S\|_{\rm op}^3$.

The [second calculation](challenge.py) tests 99 concentric shells with rational radii. For the unit ball minus a concentric ball of radius $a$, the direction-independent deficit is $5(a^3-a^5)/(2(1-a^5))$. Summing ordered pair distances within and between the two intervals on each line agrees with the difference of the two self-energies and their cross term, with the signs from subtracting the inner ball.

The same calculation certifies a genuinely tilted example with $S=\operatorname{diag}(4,2,1)$ and $e=(1,1,1)/\sqrt3$. For any density allowed in §6 and sign $\epsilon$, the signed integral is bounded above by
$$
 \lambda + 3\int(\epsilon H_c-\lambda)_+\,d\omega .
$$
Use the three positive faces of the cube, with $v$ having one coordinate equal to one and the other two ranging over $[-1,1]$. The opposite faces contribute equally by evenness of the integrand. With $n=v/|v|$, the paired area element is $dv/(2\pi|v|^3)$ in the two free coordinates, and
$$
 \frac{H_c}{|v|^3} =
 8\frac{(1-c)|Sv|^2-\big(\sum_i(Sv)_i\big)^2}{|Sv|^5}.
$$
The calculation encloses the integrand on $512^2$ squares per face by integer square roots and directed rounding. For $(\epsilon,c,\lambda)=(1,0.91,-0.123)$ it gives an upper bound below $-0.0066$. For $(-1,-1.36,-0.268)$ the upper bound is below $-0.0036$. Thus in this example a nonellipsoidal solution of the field laws would require $-1.36<c<0.91$. These certified bounds are deliberately exterior to the optimal relaxed endpoints. The common scale of $S$ cancels.

## Second comparison with earlier work, January 1, 2027

Translating a contrast problem into a transformation strain problem requires tracking the isotropic contrast map. For the nondegenerate contrast in the cited theorem the eigenvalue multiplicities are preserved. The case of two equal eigenvalues here differs from both the hydrostatic and the fully distinct cases. The older ellipsoid-matching condition and the rotationally invariant case impose additional hypotheses. We credit the scalar nonnegativity argument and the cubic perturbation to their source. The improvement to examine is the explicit pair of inward shifts for general tilt.
