## Adversarial review

* [Asahiro and Yamashita](https://arxiv.org/abs/2304.02212v4) §8 Question 3 asks for the minimum algorithm size for a fixed target. The worst case over targets is already known. Their §5 uses one distant robot with all programs distinct. The [k-grouping result](https://doi.org/10.1007/978-3-031-63021-7_36) permits arbitrary group locations and counts. Searches of Crossref, zbMATH, GitHub and the coauthor publication list did not locate the fixed-target criterion. An unindexed or later solution could affect priority.
* Tried to break the construction with identical private frames, repeated labels, initially coincident robots, an occupied center, partial stack launches and markers that disappear one vertex at a time. The necessity construction uses full activation. For sufficiency the centroid safeguard prevents old sites merging. During a partial marker release there must be two distinct cloud sites unless the goal is already reached. This lets the isolated vertices be recognized. Without sufficient distance, two putative poles and two inner sites can instead make a square.
* A purely radial symmetry argument fails on a line. Moving only the positive sites of a centrally symmetric arrangement by the same amount can translate the center and leave a half-turn. The construction turns the innermost directions by a right angle. The two-site case is handled separately.
* Checked all 125,409 partition pairs up to 16 robots by two independent methods, 7,160 inflated placements, 2,526 partial marker configurations and 256 collinear displacement choices. The symmetry calculations use exact integer coordinates in two lattices. These are finite tests, with no simulated claim of verifying all fair schedules.
* The strongest claim depends on the shared right-handed frame convention and the equivariant maximization over whole-stack assignments. Computation time, finite precision, collision avoidance and asynchronous motion remain outside the result. The Lean declarations verify subarguments. The full protocol and termination proof are in the manuscript.


## Additional check before inclusion

We compared the hypotheses with §§2 and 5 and §8, Problem 3 of Asahiro and Yamashita. We challenged the proof at partial launches, partial release of a reference orbit, the last two stacks and the translated-center trap on a line. At constant symmetry order the old assignment extends across a partial move. A drop in order restarts the construction only finitely often.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again. Both followed the two lower bounds, the allocation lemma, the marker argument with partial moves and the termination argument, and found no gap. A separate enumeration gave $P(12,2,2)=8$.

**What it found** · The paper did not credit [Bouzid and Lamani](https://arxiv.org/abs/1105.5817) (2011). Their Lemma 17 and Theorems 7 and 8 already give the rotation condition when robots start and finish at distinct positions. Their Lemma 16 is the synchronized polygon argument used in our second lower bound.

**What changed** · The abstract, the model section, the lower bound section and the public summary now credit them and explain why their condition, taken over all starts with distinct positions, equals the second term of (1). We claim only the simultaneous treatment of stacks, multiplicities and arbitrary starts. The theorem and its proof did not change.

**Still open** · The sufficiency proof is a long written argument. Lean and the finite tests check parts of it. The answer still contains the minimum over partitions $P(\lambda)$ instead of a closed formula. We have not read the journal version of Asahiro and Yamashita. A search found no other solution of their Problem 3.

## False variants and limits, January 1, 2027

The independent test looks for the last blocked assignment and runs both 16-robot targets. It checks all 22 and 15 class-size partitions at the respective budgets, 110 primary executions, 18 continuations and partial activation on 1,944 selected geometric states. It recovers the two thresholds by testing the stack and rotation obstructions separately. Removing either obstruction loses a case. The executions use exact coordinates and a range of private frames. Universal termination for every fair execution still depends on the proof.

From the repository root, run `python3 scripts/mutations.py formation` to test the [deliberate changes](mutations.json) on disposable copies.

## Further source check, January 1, 2027

The fully activated stack in Asahiro and Yamashita's scattering proof already forces copies of a program to stay together. We apply this to all partitions of the target multiplicities. The rotational condition descends from the one-program characterization and the homonym construction. The remaining issue is simultaneous sufficiency for a fixed target under partial activation. The paper's invariant reference and transfer argument address that issue.
