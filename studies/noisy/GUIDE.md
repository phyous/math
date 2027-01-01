# Can one random force eventually break smooth flow from rest?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#noisy) · [Full paper](../../docs/papers/noisy.pdf) · [Source](../../studies/noisy/paper.md) · [Lean](../../formal/Noisy.lean)

**128 · Stochastic fluid dynamics · Minor · 9/20** · Research draft awaiting independent review

The same pattern works for each positive viscosity, each initial velocity in the stated class and every positive amplitude. All lifetime moments are finite. With mild control of the low frequencies, the mean lifetime from rest is exponential in the inverse squared noise strength, up to constants in the exponent.

## What we found

If the reported stable deterministic collapse exists, one generic spatial pattern driven by a single Brownian motion causes finite-time loss of regularity with probability one, even from rest and at arbitrarily low noise strength.

[OpenAI · Navier–Stokes V, Theorem 1.5 and Lemma 7.6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Conditional result · Partial check**

The Fourier test checks forcing identities. The finite-time loss conclusion depends on stability of a proposed deterministic singularity. No such singularity is verified here. This result relies on a premise we have not established. Its Advance score is capped at 2/4.

## Why it matters

Noise can disrupt the precise motion needed for a singularity. The same noise can also keep launching fresh attempts. The result quantifies which effect wins for smooth additive forcing in the whole space.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The stochastic transfer specifies how a single forcing could reach an unstable regime. The conclusion about loss of regularity needs the deterministic collapse and stability estimates. The forcing tests cannot establish either.

A conditional negative answer for additive regularization links one stable deterministic collapse to almost sure failure from every smooth finite-energy launch in the stated class, even for a single generic noise direction.

## Connection to OpenAI · 31 Dec 2026

The deterministic result supplies a family of shrinking flow profiles stable under changes in the launch. Local regularity theory isolates the pulse. Stochastic energy estimates convert access to that family into a lifetime law.

## Proof and calculations

A short force pulse can launch a robust collapse from every state with bounded squared vorticity. Isolating a distant pulse by pressure and energy estimates allows a single coherent spatial pattern. An energy balance limits time spent outside the trial set.

Exact rational Fourier tests check 612 output modes and detect 12 omitted terms. Nine adaptive probability trees test overlapping trial windows, with 30 offset checks. An energy cycle tests how close the waiting-time bound can be.

[Read the argument](../../studies/noisy/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six proofs check the projected cutoff algebra, occupation bounds and a finite adaptive tree version of the weighted survival estimate.

* [Noisy.lean](../../formal/Noisy.lean) — `stressEntry`, `derivativeTerms`, `cycleDeficit`, `meanBound`, `goodGrid`, `adaptiveSurvival`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The transfer assumes the deterministic stability property reported in OpenAI's Paper V. We have not verified that construction. Generic means a dense countable intersection of open sets. The proof concerns maximal strong solutions and gives no numerical waiting time.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
