## Adversarial review on 31 December 2026

### Comparison

Miller and Erker, arXiv 2603.04556 p. 7 and Remark 11, ask whether symmetric control can be relaxed in their no-gain result. Their Eq. (F2) identifies each flip by clock and source bit. Thus updating a count from the direction is legal, with no elapsed-time measurement. Definition 1 and Appendix D use singleton memory for the constant benchmark. The rates in the example are allowed to differ by direction. The original symmetric theorem remains intact.

The subtle issue on pp. 16–17 is that the readout itself can exploit memory. The two-bit counterexample uses equal weights on all jumps and beats the optimum over all constant-policy weights. It does *not* beat the more powerful fixed-rate readout with memory. The second comparison optimizes both classes with full memory and proves strict separation for every G at least two at cap 5G. I checked Miller's ETH thesis, DOI 10.3929/ethz-c-000785372, pp. 62–64, Theorem 4.3.4 and p. 103. The thesis already illustrates gains from readout memory at specified constant rates. It explicitly raises more restrictive control as a direction to study.

### Priority

Searched the arXiv title and abstract corpus through December 2026 for classical clocks, clock uncertainty, feedback, Markov control, stochastic clocks, birth and death chains and Airy variational problems. Checked local records of alternative and AI-generated answers by article number, title and these phrases. Searched DataCite and Zenodo for 2603.04556, classical clockworks, the feedback title, incoherent feedback protocols in timekeeping, clock uncertainty and feedback, stochastic clock or clock array with Airy or Markov control. I found the primary paper and the thesis, no earlier matching solution. This does not exclude work using other terminology. The reciprocal waiting-time bound and its optimal readout are prior results of Prech et al. and Macieszczak. The optimization over dynamics, the equal-weight counterexample and the asymptotic loss laws are the proposed contributions.

### Attempts to break the proof

* An arbitrary controller can break exchange symmetry. Conditioning on count and using cut flux before applying convexity gives the correct lower bound without assuming a Markov projection. Only the attaining policy needs count as a Markov state.
* At fixed rates heterogeneous settings might flatten the exit rate. The exchanged partial derivatives have strict ordering after positive rescaling. The polynomial was expanded independently in symbolic arithmetic and checked in Lean. The boundary case of a rate at its cap uses one-sided optimality.
* A trial law can violate rate constraints in a tail where the objective is small. The binomial convolution enforces the cap at every integer and a separate estimate checks the lower rate. Its smoothing has width at most the square root of m, negligible only under the specified growth of the cap. The half-line boundary follows from stochastic domination and local compactness, including the artificial zero node just before the first state.
* The energy controls the derivative of the square root locally. The coefficient of two is recovered only away from zeros and then by exhaustion. Tightness and control of the negative first moment avoid losing either mass or potential energy.
* Numerical values use a separate backward average-cost recursion with a stationary residual check. The large-size tests are floating point. Exact arithmetic checks the four-state value. Lean checks finite polynomial and rational certificates, not probability theory or convergence.

Physical implementation with delays, finite switching work or lost jump labels could alter the comparison. The exponent concerns an asymptotically small fraction of the total score. This is an analytical result for the cited ideal control model.

## Separate computational check

[challenge.py](challenge.py)

Reconstruct a renewal calculation and lower bounds for the fixed-rate comparison. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
