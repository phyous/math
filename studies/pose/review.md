# Internal review · 30 December 2026

**Decision** · A sharp layout theorem and fault budget for a specified geometric model. No priority or hardware claim.

**Closest challenges** · [Zhou and Roumeliotis, Corollary 2 and Lemma 3](https://doi.org/10.1109/TRO.2008.2006251) already discuss generic uniqueness from four or five distances. Reading the qualifiers is critical. We require one fixed layout to work for every unknown pose, including exceptional ones. [Jiang et al., Appendix A](https://arxiv.org/abs/2209.06779) assume each tag communicates with each anchor. They give a complete three-anchor by two-tag option. We use five pairs and more physical devices. Also checked the Trawny–Roumeliotis global least-squares study via its authors’ publications archive, and title searches on singularity-free planar mechanisms and redundant kinematics. Parallel-mechanism and distance geometry results under different terminology remain a priority risk.

**Attacks** · The cubic alone vanishes for *all* same-heading differences. Excluding false positives there requires equal translation norms in the two frames. The lower bound handles the one-dimensional rotation projection separately because an odd cubic root can otherwise occur entirely at zero rotation difference. Identity with either sign of a quarter turn and zero translation checks the four-cardinal-pair ambiguity. With eight readings and two arbitrary errors, a single corrupted observation vector fits two such poses. The exact Python inverse handles all 126 five-pair subsets of a rational nine-point configuration and every pair of altered indices. Lean checks the central polynomial identities.

**Limits** · The winning five-pair design is exceptional. General coordinate perturbations destroy its unlimited-workspace guarantee. Even perfect geometry with tightly clustered remaining angles can be noise-sensitive. The regular-layout bound is for absolute errors in squared distance. Deployable hardware would need calibration and bounded-area evaluation.


## Additional check before inclusion

Checked all three projection ranks in the four-reading lower bound. In the rank-one case the definite projection has dimension two and is onto, which permits the required adjustment while fixing the rotation difference. The interpolation proof requires matching angles on a circle and a stretched, calibrated ellipse. The comparison with prior range-only pose estimation distinguishes a universal layout from a generic pose.

## Second review, 31 December 2026

Two AI-assisted reviews rederived the harmonic expansion, the inverse for the circle and ellipse, and all three rank cases of the four-reading lower bound. They found no error.

**What it found** · The paper did not mention parallel platforms with redundant legs. The geometry is the same, with legs in place of distance readings. In that field it is known that extra legs lower the dimension of the set of singular poses, so the generic count of failures at five readings and none at six is no surprise.

**What changed** · The abstract and the first section now say this and cite [Nawratil and Rasoulzadeh](https://arxiv.org/abs/1704.04677) and [Gosselin, Laliberté and Veillette](https://doi.org/10.1109/TRO.2015.2409433). We claim as new the failure of every four-reading layout, the five-reading layout that works at every pose, and the resulting fault budget. No theorem changed.

**Still open** · An earlier statement of either result in the kinematics literature under other terms. We read only the abstract of Gosselin, Laliberté and Veillette. The guarantee still needs exact calibration on an unbounded floor.

## Second comparison with earlier work, January 1, 2027

A fourth observation can resolve a particular set of candidate poses. That statement permits exceptions depending on the candidates. The lower bound asks whether a fixed layout can avoid every such exception. The conic pairing also illustrates the difference between moving in a plane and moving a flat plate in space. The five harmonic coordinates suffice here, yet they cannot give a differential of rank six under unrestricted spatial motion. The fault budget is an application of the usual minimum-distance argument.
