# Internal review · 30 December 2026

**Decision** · A sharp layout theorem and fault budget for a specified geometric model. No priority or hardware claim.

**Closest challenges** · [Zhou and Roumeliotis, Corollary 2 and Lemma 3](https://doi.org/10.1109/TRO.2008.2006251) already discuss generic uniqueness from four or five distances. Reading the qualifiers is critical. We require one fixed layout to work for every unknown pose, including exceptional ones. [Jiang et al., Appendix A](https://arxiv.org/abs/2209.06779) assume each tag communicates with each anchor. They give a complete three-anchor by two-tag option. We use five pairs and more physical devices. Also checked the Trawny–Roumeliotis global least-squares study via its authors’ publications archive, and title searches on singularity-free planar mechanisms and redundant kinematics. Parallel-mechanism and distance geometry results under different terminology remain a priority risk.

**Attacks** · The cubic alone vanishes for *all* same-heading differences. Excluding false positives there requires equal translation norms in the two frames. The lower bound handles the one-dimensional rotation projection separately because an odd cubic root can otherwise occur entirely at zero rotation difference. Identity with either sign of a quarter turn and zero translation checks the four-cardinal-pair ambiguity. With eight readings and two arbitrary errors, a single corrupted observation vector fits two such poses. The exact Python inverse handles all 126 five-pair subsets of a rational nine-point configuration and every pair of altered indices. Lean checks the central polynomial identities.

**Limits** · The winning five-pair design is exceptional. General coordinate perturbations destroy its unlimited-workspace guarantee. Even perfect geometry with tightly clustered remaining angles can be noise-sensitive. The regular-layout bound is for absolute errors in squared distance. Deployable hardware would need calibration and bounded-area evaluation.


## Additional check before inclusion

Checked all three projection ranks in the four-reading lower bound. In the rank-one case the definite projection has dimension two and is onto, which permits the required adjustment while fixing the rotation difference. The interpolation proof requires matching angles on a circle and a stretched, calibrated ellipse. The comparison with prior range-only pose estimation distinguishes a universal layout from a generic pose.
