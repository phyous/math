# Internal review · 30 December 2026

**Decision** · Candidate theorem. Main contribution is a support bound and exact attainability test with repeated complex zeros, nonuniform spacings and mode-dependent paired damping. No claim that the triangular example or single-mode filters are new.

**Prior-art challenge** · [Kozma and Oravecz, Theorems 2–3](https://arxiv.org/abs/math/0601021) already give sharp zero-free interval lengths for arithmetic progressions in the undamped, first-order setting. We separate that overlap and make no claim to solve their wider gap question. [Manning](https://hdl.handle.net/1853/22566) treats multi-mode designs, including optimization with residual tolerances. [Kang](https://doi.org/10.1371/journal.pone.0276669) discusses prescribed duration, robustness orders and negative impulses below a half-period. Screened bibliographic records on input shapers, trigonometric positivity and characteristic-function zeros. The two-mode comparison paper was located bibliographically. A 2024 [multi-mode study](https://doi.org/10.1007/s42791-024-00084-y) was available only as a publisher abstract. Equivalent positive moment results elsewhere remain a novelty risk.

**Attacks** · A lower bound just comparing pulse trains misses the possibility of continuous averaging. The integral argument covers positive measures. Reversing the complex branch-cut orientation would give the wrong sign, checked separately via direct residues and real integration at 72 points. The pairs must have the same exponential rates and orders for both shifted terms to be available. A signed polynomial at frequencies 3, 4, 16 and 17 shows why attaining the duration bound is conditional. The progression transition was also checked on 810 parameter choices.

**Limits** · Robustness concerns a derivative at a specified mode. Tolerance across a full band is a different objective. No claim of exact optimality for real hardware or for signed pulse sequences.


## Additional check before inclusion

Checked that complementary frequencies have matching order and decay so both frequency shifts belong to the permitted span. The integral forces all the mass onto grid zeros, including the two endpoints. The sign of the first interior coefficient still excludes shorter equality beyond the arithmetic transition. The 23.2% comparison uses the specified four-filter baseline.

## Reassessment · 31 December 2026

The timing bound and the grid construction have earlier sources. The tests here decide when equality is possible. A new continuation argument and four interval certificates extend the shortest-time proof to detuned modes.

For a strictly positive starting design, the transpose of the square moment Jacobian gives a separating function after perturbation. The interior nodes remain double zeros with positive curvature. We checked full intervals around them, including uneven spacing. The percentage savings compare with four filters in series for the four-mode examples.
