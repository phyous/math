# How many different programs does a swarm need to arrange itself into a chosen shape?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#formation) · [Full paper](../../docs/papers/formation.pdf) · [Source](../../studies/formation/paper.md) · [Lean](../../formal/Formation.lean)

**93 · Swarm robotics · Significant · 13/20** · Research draft awaiting independent review

Two robots running the same program at the same spot might never separate. A perfectly symmetric group might also keep turning copies of itself in lockstep. Bouzid and Lamani showed in 2011 that the second obstacle settles the matter when robots start and finish at separate points. We allow robots to share a spot, targets with several robots per spot, and any starting arrangement. We found that checking both obstacles is then enough to determine how many different programs the group needs.

## What we found

We give an exact test for any target with at least two sites. For 16 robots, putting 12 in the middle and two at each end takes eight programs. Move one end farther away and it takes nine.

[Open question 3](https://arxiv.org/pdf/2304.02212v4#page=27)

**Written proof · Partial check**

Independent obstruction searches and executions of the 16-robot examples test the two thresholds. General termination assumes complete snapshots, shared handedness and rigid moves under a fair schedule.

## Why it matters

The test tells a designer which patterns are impossible with a given set of programs, even if every robot can see the whole group. We also give a way to achieve the minimum.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

The test settles how many distinct programs a swarm needs to form a given pattern, even when robots share a position. It assumes exact movement, perfect observation and agreement on left and right.



## Connection to the release

Independent of the math release. We combine partitions of the robot count with rotations of the target.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

We first test which groups can fill the target sites without splitting. We also test which rotations have to survive. When both tests pass, the robots can create distant reference points and use them to move into place even when only some robots move each round.

We checked 125,409 pairs of partitions through 16 robots, 7,160 symmetric allocations, 2,526 partial reference patterns and 256 ways of moving a group on a line.

[Read the argument](../../studies/formation/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We verify the allocation arithmetic, progress after a partial move, the symmetry argument for two directions and the integer example.

* [Formation.lean](../../formal/Formation.lean) — `sector`, `partialMove`, `orbitCount`, `eightPackets`, `sevenWitness`, `direction`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The programs must all be used, in any proportions. The model assumes exact positions, shared handedness and robots that complete moves between observations. The full construction is a long written proof, and computer checks cover only parts of it.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
