# Internal adversarial review

[Loew and Bottasso](https://doi.org/10.5194/wes-7-1605-2022) treat online rainflow and carryover stress history. [Brokate, Dressler and Krejčí](https://zbmath.org/980296) relate rainflow to hysteresis. [Terzi and Mungan](https://arxiv.org/abs/2001.08486) already count reachable relay states in a threshold-permutation model. We distinguish minimum memory for scalar output alone on a tied grid and the optimal conservative approximation problem. Prior work on scalar realizations could narrow priority.

- Simply counting switch states could overstate the necessary memory. We exhibit one-step scalar probes separating every reachable vector even with identical positive weights. Their descending response is checked in Lean for integer weights. A linear cost is a boundary control with only $M+1$ states.
- The replay traverses binary relays for 255 slope patterns, checks 78,125 histories including ties with direct four-point removal and compares all 4,096 partitions of endpoint 13 at five budgets. Exact integer tests cover every range at the three larger endpoints. A packed-state implementation is cross-checked against direct cycles.
- The 1% error is a one-sided cumulative guarantee at every prefix. Individual increments need not have small relative error. The state optimum among exact realizations of convex fixed surrogates does not bind arbitrary approximate streaming algorithms.
- Unknown starting histories, uncounted incomplete cycles, mean-sensitive damage and readback from external storage alter the problem. No claim of material calibration or device testing.


## Additional check before inclusion

We tested the potential gap between counting reachable relay states and the information needed for one scalar output. The descending probes distinguish the states even when different relays have equal weights. The error guarantee applies to the accumulated model damage at every prefix and does not bound individual increments.

## Reassessment · 31 December 2026

The bound on individual readings applies to every deterministic monitor in this model. Even with a one-sided 1% allowance, controlling each change needs at least 920 bits at 4,096 levels. A 176-bit curve suffices when the same accuracy is required only for accumulated wear.

The Preisach staircase and the fill and empty rules have earlier sources. We separate those from the minimum state count, the fixed-surrogate program, and the bound without a fixed surrogate. The individual-update lower bound uses distinguishable continuations of reachable words. The small-instance check starts with traces evaluated by direct four-point counting and removes pairs separated by some continuation. It compares 304,045 pairs and separately tests 58,504 pairs in the proposed packing.

## Separate computational check

[challenge.py](challenge.py)

Independently eliminate distinguishable pairs from finite automata for five tolerances through seven bits. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.

## False variants and limits, January 1, 2027

A second exact dynamic program optimizes over all predecessors at each endpoint. It avoids the original early cutoff and chord test. It independently reproduces the three integer counts, including the 176-bit result for the stated surrogate at 4,096 levels. Both 175 and 177 fail this comparison. Separate geometric packings and feasible partitions at powers as large as $2^{1024}$ test the scale of the logarithm. The exact approximate-memory requirement for every increment remains open.

From the repository root, run `python3 scripts/mutations.py rainflow` to test the [deliberate changes](mutations.json) on disposable copies.
