# Internal adversarial review

[Hull et al.](https://arxiv.org/abs/2203.14173) already prove the maximal graph property and count the first two dimensions. Their Open Problems 1 and 2 concern subgraph multiplicities and the role of partitions. [Hull](https://arxiv.org/abs/1410.5022) supplies the minimum assignment count and crimp rules. [Christensen et al.](https://arxiv.org/abs/2506.19700) study a two-row tessellation. We checked the related origami flip graph literature for overlap. A treatment of this same graph as a general binary reconfiguration graph could still affect priority.

The main risk is that ordinary cube subgraphs might change face labels between parallel edges. The square argument rules that out for six or more creases. The four-crease control yields 24 three-cubes and exposes the failure of the general count at that boundary. Every counted orbit in the theorem is even induced.

The replay discards edge labels before enumerating rooted cubes by common neighbors for 6, 8, 10 and 12 creases. It checks every dimension, both extremal counts, and the assignment-level partition test. Lean proves the general block inequality, not the geometric reduction.

We address a subcase of Open Problem 1. No claim about arbitrary noncubical patterns, simultaneous rigid motion or actuator feasibility.


## Additional check before inclusion

We checked Hull and coauthors’ Open Problem 1 on pages 14–15 and Hull’s crimp and minimum-count rules. The count here fixes crease labels on the sheet but counts a cube only once regardless of its origin and axis order. We checked the alternating sector sums in both explicit geometric constructions. The claim covers the cube case of the question.

## Reassessment · 31 December 2026

Only the cube case of the wider subgraph problem is counted here. Ter-Saakov's 2022 slides already describe cube components after successive crimps.

Two enumerations give 912 eight-dimensional and 16 nine-dimensional cubes on 16 creases. Four distinct face labels cannot sum to zero on a crease cycle of length at least six. This turns each four-cycle into two fixed labels and explains the minimum number of creases.
