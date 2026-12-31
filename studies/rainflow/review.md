# Internal adversarial review

[Loew and Bottasso](https://doi.org/10.5194/wes-7-1605-2022) treat online rainflow and carryover stress history. [Brokate, Dressler and Krejčí](https://zbmath.org/980296) relate rainflow to hysteresis. [Terzi and Mungan](https://arxiv.org/abs/2001.08486) already count reachable relay states in a threshold-permutation model. We distinguish minimum memory for scalar output alone on a tied grid and the optimal conservative approximation problem. Prior work on scalar realizations could narrow priority.

- Simply counting switch states could overstate the necessary memory. We exhibit one-step scalar probes separating every reachable vector even with identical positive weights. Their descending response is checked in Lean for integer weights. A linear cost is a boundary control with only $M+1$ states.
- The replay traverses binary relays for 255 slope patterns, checks 78,125 histories including ties with direct four-point removal and compares all 4,096 partitions of endpoint 13 at five budgets. Exact integer tests cover every range at the three larger endpoints. A packed-state implementation is cross-checked against direct cycles.
- The 1% error is a one-sided cumulative guarantee at every prefix. Individual increments need not have small relative error. The state optimum among exact realizations of convex fixed surrogates does not bind arbitrary approximate streaming algorithms.
- Unknown starting histories, uncounted incomplete cycles, mean-sensitive damage and readback from external storage alter the problem. No claim of material calibration or device testing.


## Additional check before inclusion

We tested the potential gap between counting reachable relay states and the information needed for one scalar output. The descending probes distinguish the states even when different relays have equal weights. The error guarantee applies to the accumulated model damage at every prefix and does not bound individual increments.
