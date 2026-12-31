# Global identification of eccentric Kepler orbits from one rotating station’s Doppler trace

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/orbitclock.pdf) · [Review](review.md) · [Lean](../../formal/Orbitclock.lean)

We show that 19 readings at almost any times can tell every eccentric orbit apart in this model, even with unknown gravity, station spin, gain and a constant frequency offset. With 18 readings that guarantee fails.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py orbitclock` and `lean formal/Orbitclock.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

At an orbit with the same period as the station, we used Newton’s equation to check both local ranks exactly. We also reproduced indistinguishable signals for an equatorial station and for circular orbits.

Exact two-body motion and instantaneous Doppler data at a station away from the equator and poles. One reading per station rotation leaves a mirror-image twin of nearly every orbit, however long we listen. Noisy data need separate checks.

Checks the distance elimination, pole parity, extremum and gain identities, and the resonant test geometry. The transcendence and sampling proofs are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
