# Internal adversarial review

[Briański et al., §1.1](https://arxiv.org/abs/2105.03402) describe the missing superlinear example for constant tokens. [Nived and Francis, p. 2](https://arxiv.org/abs/2608.13130) explicitly pose the linear question for fixed $k$, and establish the two-token bound. [Hoang](https://arxiv.org/abs/2606.03765) treats token-graph realizability and [Criado and Santos](https://arxiv.org/abs/1603.06238) allow arbitrary facets. We checked related literature under sliding tokens, independent-set reconfiguration and diameters of simplicial complexes. A concurrent preprint or result on flag complexes could change priority.

- An intended chain of compatible triples can have shortcuts. We prove every triangle of the compatibility graph is accounted for. Removing the final squared-norm digit demonstrates the risk experimentally. Six private vertices separate the two sides of each joining list even when terminal edges share an old endpoint.
- Shared-edge triangles can fail the actual slide condition in the presence of a four-clique. The construction excludes those, and the replay separately tests the move relation rather than accepting every shared pair. It verifies a single connected path, including both extreme triples.
- A geodesic in a graph with independence number three yields edge-disjoint triangles with no other triangles by taking every third state. This supplies a subquadratic upper bound via [triangle removal](https://arxiv.org/abs/1211.3487). It gives no such bound on hosts admitting independent four-sets. The interval-graph subcase is not resolved here.
- Lean verifies the integer unit-edge uniqueness step from the decoded sums. No claim of a machine-checked proof of the entire graph construction.


## Additional check before inclusion

We checked the fixed-token question on page 2 of Nived and Francis and the restriction of their 4n theorem to two tokens. In the bridge construction we checked whether the old endpoint vertices can coincide and create extra triangles. The six private vertices leave the two sets of neighbors separated even then. The result covers general hosts, leaving the interval-graph version open.
