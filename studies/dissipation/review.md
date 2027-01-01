## Adversarial review

Maier, Kunz and Seifert, arXiv:2612.12007v1, bottom right of p. 16, expressly leave (C10) conjectural when consecutive visible jumps may have intervening hidden jumps. We checked their factor definition and state departure-to-arrival clock. Ertel and Seifert, arXiv:2312.08246, prove the half factor for blurred transitions. Related snippet, committor and transition-observation literature includes arXiv:2309.07665, 2106.11511, 2504.16015, 2512.07772 and 2612.39986. GitHub searches for the source ID, title, Markovian events, waiting times and (C10) found bibliographic mentions and a different sampling problem. Priority remains provisional.

- Discarding selected paths from a sum of signed jump log ratios is unsafe. We proved the missing sign by separately accounting for the pointwise convexity gap and a quadratic form. The squared forward/backward difference uses the total departure rates on the diagonal even where visible jumps have been removed.
- The reverse of a segment carries exactly the same interior holding-time density. Direct state-to-state jumps can produce atoms at zero. We use measures and reversal-compatible labels so the proof includes both cases.
- A second computation eliminates interior vertices and sums geometric loop weights. It agrees with the independent hitting equations on 500 balanced networks and on an explicit example where the old restriction fails. A biased triangle approaches saturation of the mixed coefficient without state and jump events coinciding.
- We make no extrapolation to arbitrary detectors, unsteady dynamics or diffusions. Additional unknown hidden-path terms in the decomposition are diagnostic and need not be observable.


## Additional check before inclusion

We checked the final paragraph of Appendix C and inequality (C10) of Maier, Kunz and Seifert. Summing the rates of selected paths gives the factor aᵢ Hᵢⱼ bⱼ, even when a visible jump enters a monitored state. We expanded the quadratic identity and recalculated the triangle limit that forces the mixed coefficient. The bound assumes the appropriate waiting times and pair rates.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both agree that the paper proves the case that Maier, Kunz and Seifert left as a conjecture at the end of Appendix C, and that the three weights are the best possible. Identity (6), the vanishing cross terms and the count of jumps in (3) were rederived line by line. A separately written test on 3,965 random networks with lumped labels found no violation. On 31 December arXiv still showed only the first version of the source paper.

What changed in the paper:

- The abstract and the comparison with earlier work now say which case Maier, Kunz and Seifert proved and that the estimator, the weights and the reduction to (C10) are theirs.
- A new paragraph explains that a detector that clicks without giving a direction still records a jump. Counting such clicks as state visits doubles the true rate on a driven triangle. The two-line calculation was added in this revision.
- The paper now says that the bounded quantity is an entropy production rate, and that reading it as heat needs local detailed balance and a complete list of dissipative processes.
- Wen's Theorem 3.1 of 26 November 2026 is credited as the closest earlier inequality for forward and backward hitting probabilities.

Still open: independent expert review, the statistics of finite recordings, and priority. The conjecture is recent and someone else may have solved it at the same time.

## False variants and limits, January 1, 2027

The second implementation forms observed consecutive pairs from the stationary flows. It keeps zero-duration atoms separate and includes both orders for mixed pairs. A five-state example has three strictly positive contributions. Collapsing the time bins recovers a separate calculation by vertex elimination. The near-extremal examples constrain the coefficients independently. General continuous waiting times and the data-processing step require the written argument.

From the repository root, run `python3 scripts/mutations.py dissipation` to test the [deliberate changes](mutations.json) on disposable copies.

## Further source check, January 1, 2027

Ertel and Seifert already give the sharp all-transition case. We also separate out full state observation. The contribution concerning sharpness is the limiting triangle for the mixed term. The general proof of (C10) and the nonnegative remainder allow hidden paths between recorded transitions. These are distinct from the original authors' proposed estimator and their proof in the restricted case.
