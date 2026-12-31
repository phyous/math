## Adversarial audit

* [Haggard and Cowan](https://arxiv.org/abs/1802.02075) already derive the lune kernel, exact harmonic light curves and rotation formula. [Schwartz et al.](https://doi.org/10.1093/mnras/stw068) discuss kernel width and geometry for spin constraints. The claim here concerns the high-degree Fisher optimum at fixed exposure, including the scaling function and a unique certified optimizing constant. The literature search does not establish priority.
* Restricting a real orbit may strongly reduce information. The trace argument bounds any attainable schedule in this model. Equality requires an orientation mixture giving scalar Fisher information. We allow arbitrary orientations as an ideal design. A single narrow crescent measurement has rank one.
* A fixed-angle limit alone cannot locate the optimum. Uniform estimates exclude both escaping scales. The two parities have different limiting semicircle vectors but identical squared magnitudes. The shrinking-angle calculation keeps this distinction.
* The integer and rational checks isolate the peak analytically, including the far tail. A separate Rodrigues and beta integral calculation checks finite-degree behavior in both parities, the full-phase even null, and loss at quadrature. These numerical local searches carry no assertion of global finite-degree optimality.
* The model is source Poisson limited. Adding any fixed positive count background changes the optimized order. The degree-32 example is a controlled comparison with quadrature at equal incident flux and known geometry. It gives no telescope-specific exposure saving.


## Additional check before inclusion

We rederived the factor 36 in the scaling function from projected amplitude, photon count and the number of directions. We checked the two tail exclusions, the effect of a fixed background and the distinction between local numerical peaks and the global asymptotic result. Uniform rotations are an ideal upper benchmark. An observer on one orbit may not access them.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again. Both found the theorem and the constants correct. Two separate calculations agreed that the best width times the degree approaches 5.374.

What the review found:

* The closest earlier remarks were missing. Cowan et al. (arXiv:0905.3742, 2009) already said that crescent phases should give the best resolution and that low flux and glare defeat them in practice. Farr et al. (arXiv:1802.06805, 2018) gave a rule of thumb for map resolution as a function of phase.
* The factor of 26 at degree 32 assumes no background light. A background of 1% of the half-lit count rate cuts it to about 3.4 at the same width and to 5.8 at the best new width of about 23 degrees.

What changed: the abstract and introduction credit both papers. The background numbers now stand next to the factor of 26, with a short table that we recomputed for this revision.

What is still open: a sharp law for the best width when the background is small but not zero, and any test with a real telescope or a real orbit.
