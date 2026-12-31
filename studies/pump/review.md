## Adversarial audit

The [pumping-restriction theorem of Chernyak and Sinitsyn](https://arxiv.org/abs/0808.0205), equations (6)–(9), already supplies the unrestricted dimension cap and the obstruction from frozen cycles. [Raz, Subaşı and Jarzynski](https://arxiv.org/abs/1509.06323), §5.4, tune two barrier matrices after the desired currents are given. That freedom removes the finite-setting question studied here. We searched stochastic pumps, controllability, fixed barriers, current-space restrictions and arboricity. The forest union result and the interpolation are classical. Equivalent restrictions could exist in another literature.

* A loop-current direction is weaker than a specified amplitude. A triangle with unbounded site rates still has a strict open interval of achievable loop currents for the stated two settings. Integrated divergence alone would miss the unique gradient constraint in each stage.
* For a finite duration the endpoint is generally different from the stationary distribution. The fixed-point argument corrects this error before concatenating stages. The local result instead uses the nonsingular endpoint derivative on the zero-sum plane and holds under open bounded control ranges near the baseline.
* A count of free links alone gives an incorrect finite threshold. With a frozen star on four fully connected states, the other links form a cycle and two settings lose a degree of freedom. Direct integer row ranks agree with the forest minimum on 65,712 binary programs. Independent master-equation simulation recovers the dimension change.
* The robust design permits continuous changes and requires that stage losses be known before choosing the site factors. Its exact rank can coexist with sensitivity to noise. No finite-time claim about a noisy device or matching entropy production is made.

Lean checks the exact triangle equality, the independent columns of the four-state example and a polynomial recovery identity. The arbitrary-graph argument, endpoint proof and numerical integration are separate.


## Additional check before inclusion

We checked that the finite-time endpoint argument obtains exact positive distributions, including for small changes around equilibrium. On the graph side the signed incidence columns on each selected forest are independent. We also verified the distinction from a two-stage solution whose barriers depend on the desired current.

## Reassessment · 31 December 2026

The controllable span and the unrestricted dimension have antecedents. The contribution here is the rank with frozen barriers at a fixed budget, attainment in one hold per setting and the exact reachable region when site rates have no upper bound.

Goel’s Eq. (2.4) supplies the span, Chernyak and Sinitsyn give the dimension with unrestricted variation, and Whiteley’s general frame theorem yields the all-free forest count. The new statements use a fixed program before target selection. The backup construction assumes missing stages are known before selecting the site energies.
