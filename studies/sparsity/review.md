# Review of graph orthogonality tests

January 1, 2027. Internal research draft.

## Question and conclusion

Conca and Welker's [Questions 9.2 and 9.3](https://msp.org/ant/2019/13-2/ant-v13-n2-p06-s.pdf#page=27) concern actual ideals of edge dot products. Rank and independence mean algebraic conditions on vectors, including possible zero vectors. The theorem is over every ground field. In dimension four, primality is equivalent to the absence of three ordinary subgraphs. The accompanying complete intersection assertion assumes maximum degree at most three. In every dimension from five on, a connected bipartite example with $d+1$ vertices per side violates the proposed large-biclique test. The family has an exact threshold. Theorems 5 and 6 treat local degree sums and forest divisor classes.

An independent reader received the sources and proposed conclusions for the two main questions before the proofs. The reader derived both answers, using a separate five-vertex block calculation on graphs containing $K_{2,3}$ for the complete intersection assertion. The same reader supplied the neighboring degree estimate used in (9), then checked Sections 1–5 including normality and the partition criterion. A further reader described the result from the theorem statements alone. This review has shared context and is not external refereeing.

## Attempts to break the proof

* The four-neighbor independence argument fails on the cube. Deleting an edge's endpoints and adding the first available matching can also fail on graphs other than the cube. The rank-zero proof explicitly switches matchings in the opposite-side case. Every connected cubic labeled graph through eight vertices was generated. There were 10,080 tested edges where switching was necessary to rescue a choice, and 10,080 cube edges where it could not help. The counts use one direction per undirected edge. A separate twelve-vertex graph has a missing single edge that produces a forbidden component. The proof permits choosing another between components.
* In characteristic two the isotropic cone used for $K_4$ is a doubled hyperplane. Counting its underlying dimension is legitimate for excluding a large bad stratum. Generic reducedness is supplied by the independent-neighbor open. The test counts 40 isotropic perpendicular pairs over the two-element field, including the additional radical vector.
* In (6), the term $t=0$ could spuriously prevent the strict test from holding at $d=m-2$. The rank-one term already prevents primality there, since a nonempty right side has a vertex of degree at least $m-2$. For $m=6$ the cycle example ties the dimension threshold, so the excess alone would miss failure of primality. Higher ranks contribute strictly more than the rank-$m-3$ left-array example for $m\ge7$.
* In the normality proof one loses a power at the maximal degree sum. A nonzero polynomial on the coefficient space restores codimension two, with loops treated by testing a vector of nonzero square. For class groups one needs the omitted prime divisors to generate freely. A relation would be a unit on the vector bundle open and therefore constant by the codimension-two calculation on the base. For a matching both endpoints have maximum degree but there is only one divisor per edge.

## Direct checks

`check.py` compares the prime conclusion against a separate subspace-dimension computation for all 65,536 bipartite masks of size four by four. It computes the partition maximum for all cycle examples through nine, and counts actual affine solutions and supporting matrices by separate fibre enumerations over small prime fields. At $(m,q)=(6,3)$ the two counts give 4,426,766,513,329,212,801 assignments. These tests exercise Proposition 3 and its use in the main claims. They do not test the regular-sequence criterion itself.

`branches.py` checks 136,261 single-edge cases including the disconnected deletion example. It also verifies the isotropic counts and compares all leaf-removal orders for 2,932 forests on six labels. The latter is a check of the recurrence conditional on the divisor argument. The fifteen false variants include admitting the cube, charging a rank by $d-1$, declaring the tie at six prime, missing the higher-rank excess and counting both matching endpoints. Initially the changed divisor condition failed at an unlabelled assertion on the higher threshold. The revised suite explicitly names and retests that implication. All fifteen now fail at their recorded guards.

`Proof.lean` was run with Lean 4.37.1. It proves the cyclic rectangle inequality at all lengths, the bad rank budget, selected matching and dimension implications, the cost after contracting equal cyclic pairs and the exact discrete maximum for (8). Thirteen declarations have axiom reports. The subgraph reductions to the supplied bipartitions, the dimension of rank strata, all scheme-theoretic steps and the divisor argument remain written proofs.

## Earlier work and search limits

A Crossref search for “Conca Welker Lovasz Saks Schrijver prime bipartite orthogonal representations”, followed by the original paper and OpenAlex citing works for its DOI, identified the primary problem and adjacent results. Terms checked also included “LSS ideals forbidden subgraphs complete intersection orthogonal representation” and “graph varieties orthogonality rank strata sparse matrices”. A separate screen checked arXiv and recent public mathematical preprint and AI indexes. Relevant overlaps include the following.

* [Conca and Welker](https://doi.org/10.2140/ant.2019.13.455), Theorems 1.1, 4.1 and 8.6, Proposition 4.4, and the matrix interpretation in Remarks 2.3 and 4.2. These supply monotonicity and the complete bipartite obstruction.
* [Kapon](https://arxiv.org/abs/1905.05847), Theorem A in Section 3.1. With maximum degree and degeneracy both three, the general complete intersection and irreducibility guarantees are five and six. No claim is made for priority of the degree-only bounds that follow from that theorem.
* [Tolosa Villarreal](https://arxiv.org/abs/2405.20480), Theorems A–C, Propositions 5.5 and 5.11, and Conjecture 1.2. The forest normality result and star and path computations are earlier work. [Liwski](https://arxiv.org/abs/2512.22954) treats forest components and primary decomposition over the complex numbers.
* [Casabella and Sammartano](https://arxiv.org/abs/2512.25058v2), Corollary 5, gives thresholds uniform in the number of vertices and solves the separate complete-graph problem. The abstract of [Xie](https://doi.org/10.5281/zenodo.23005525) describes complete off-diagonal Gram maps and consequences uniform in graph order in characteristic zero.

A copy of the [Padua thesis](https://hdl.handle.net/20.500.12608/37784) and the cited 2009 text of Lovász were not obtained. Some further bibliographic queries timed out or were rate limited. No exhaustive priority claim is made.

## A second projection

The [new check](challenge.py) factors the product on the missing cycle, independently of the earlier inversion on the allowed edges. Elimination on 110,275 matrices over three prime fields agreed with the formula for runs, including the two ways the full determinant can behave. It reproduced the five small counts in §6.3. The top terms at field size $2^{64}$ matched the predicted degrees and coefficients for sizes 3 through 30. These calculations prompted the component argument in the appendix.

Two points matter in that argument. On the full support, fixing all but one entry leaves exactly one admissible value, including in characteristic two. For the lower-rank strata we require a surjection onto the chosen image. Counting all maps could mix ranks and would invalidate the fiber calculation. Six further variants of this check probe the determinant, lifting and component predictions. The statements count geometric components of largest dimension, with no claim about multiplicities or components of smaller dimension.
