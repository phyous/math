# Review of altitude, 31 December 2026

**Sources and priority.** The main question is explicit in Kulamarva 2612.43876v1, abstract and §1, immediately after the upper bound based on the cube of dimension four. De Silva et al. 1502.03146, Theorem 5 and §3, use induced-edge counting to obtain the earlier lower bound. I read both papers and checked the more recent DataCite version record 10.5281/zenodo.25808701. Its descriptive abstract lists exact small dimensions and restricted ordering results, and explicitly states that linear growth for unrestricted orders remains open. I used the abstract only for that comparison. H2612.09999 concerns complete graphs. I searched arXiv, DataCite, Crossref and recent AI indexes including HexagonMath and RStation for the source IDs, hypercube altitude, monotone and increasing paths, edge orderings, named contributors and the pedestrian algorithm. No previous linear guarantee for unrestricted orders was located. Very recent or differently indexed results may exist.

**Failure modes examined.** The walk uses chronological edges only once. Uniformity of the starting location and symmetry of each transition justify the reversed conditional probabilities. Conditioning on the traversal direction leaves the future coin flips independent of the past. The mark explicitly excludes the traversed edge's two endpoints. Shortest-cycle erasure never charges either the first or last step of that cycle, and the charged steps are removed before the next erasure. An internal step that survives an earlier erasure retains the visit on each side of it in the original trail.

**Algebra.** The outer endpoint at level r controls the squared increase of either running maximum, including an increase at the inner endpoint. Each nonroot edge is charged only at its upper endpoint. The weight r(r+1)/2 has first difference r. The negative term in the energy change has the needed sign because r is at least two there. At root edges the new value is at least p and the increase is at most p, giving the negative correction in (5). Forgetting that correction weakens the final constant. The count includes level-one vertices with no direct root edge. This matters for subgraphs with missing edges. An isolated root contributes no marks.

**Reproduction.** The exact script enumerates every move or wait history on its finite test instances, integrating out irrelevant coin flips. It independently computes the forward and backward passes and requires agreement of the exact expected mark totals. It verifies the path inequality separately for each outcome and the two root bounds for each pass. It reproduces the upper example from Kulamarva's Theorem 15 and tests the general parameter C on a complete bipartite graph. A separate calculation fixes decisions by conditional expectation and verifies the exact convex combination at each choice. Lean checks local ring inequalities including elimination of the peak variables. Neither replay constitutes a machine proof of the probabilistic or combinatorial statements.

## Second check of the argument

I independently followed the erasure proof through the original time order. Erasing a shortest cycle leaves a chronological trail. Each of its internal moves still has an earlier and later visit to the specific root, including when an earlier erasure left a gap. A cycle cannot have length two because no edge repeats. The bipartition excludes length three. The factor two in (1) therefore covers every cycle.

Reversing the averaging transition requires uniform position, which holds before each edge. For a deterministic prefix, use joint probabilities as in the final construction instead. On a nonroot edge the difference of the triangular weights is $r$ and their sum is $r^2$. Bounding the increase at the inner endpoint by the outer maximum uses that the update is a convex combination. At the root, $s(2m_v-s)$ is increasing up to $p$ because $m_v\ge p$. The two bounds then give $7y^2\le1+2y^2+2y\sqrt{1+y^2}$ and $17y^2\le10$. The final contraction loses at most $1/(5C)$ of the expected trail length. The calculation gives an asymptotic order and leaves the optimal fraction open.

## Separate computational check

[challenge.py](challenge.py)

Use a matrix recurrence for vertex avoidance to compute loop marks on families of larger subgraphs. Compare with the claimed bound, including reversed schedules. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.

## False variants and limits, January 1, 2027

An independent recurrence works backwards through the remaining edges. It counts future visits and cancellations at each possible earlier vertex. For small cubes it agrees with the forward computation even on the scores of both possible choices. A separate fourth-dimensional check tests lower and upper witnesses. Longer examples include a path in dimension 257.

A rational feasible point for the scalar estimates (6)–(8) gives a score lower bound $34291/640000$, strictly below $1/18$. It rules out obtaining that stronger rate from those scalar inequalities alone. It is not a graph counterexample to the stronger rate. Six bipartite examples test why the level hypothesis is needed.

From the repository root, run `python3 scripts/mutations.py altitude` to test the [deliberate changes](mutations.json) on disposable copies.
