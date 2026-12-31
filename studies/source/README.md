# What is in the exported statements?

Six theorem declarations in the anonymous gln release supply the source statements that motivated the studies. This archive checks paths in the public statement export against fixed names and expression types. It does not run a proof checker. We rely on Andrew Sutherland's tracker for the status of independent kernel checks. Separate work would be needed to match all the definitions with classical mathematics and to formalize the proposed applications.

* Registry and check reports https://math.mit.edu/~drew/gln/
* Specification https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean
* SHA-256 of the specification 7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d
* Standalone ordinary RH definition https://github.com/leanprover-community/mathlib4/blob/v4.34.1/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L182-L186
* The specification contains placeholders for the proofs. The statements and proof exports play different roles. The scripts here only inspect the challenge.

## Read the results

In clauses.txt, L and R are projections of a conjunction. IDs identify expression nodes or constants in the specific checked export. Metadata at the beginning of the export gives Lean 4.34.1. The full definition shown for RiemannHypothesis uses de Bruijn indices, with #0 the latest bound variable.

1. At Results.words.RL, open LocalCorrespondence.LLC. Its RRL clause asserts existence of three objects together with IsLocalLanglandsData. Results.ramanujan_selberg.L, Results.riemann_hypothesis_standard_and_pairs.L and Results.riemann_hypothesis_automorphic_and_sato_tate.RRR start with the same three types and guard. The script verifies the three existential quantifiers, the indices supplied to the predicate, and agreement with all three guards. See lines 8273, 8289 and 37621 of the specification.
2. Four right projections of Results.riemann_hypothesis_standard_and_pairs reach the actual ordinary RiemannHypothesis symbol. This is the closest match for the billiards and thermal-light criteria. We also inspect conjunctions for isobaric sums, cusp forms and pairs and the equation field of the Riemann structure. Identifying all GL(1) characters, GL(2) forms, their twists and the necessary uniform analytic bounds goes beyond this syntax check. Those interpretations are assumptions in the telescope, path counting, material, particle, cosmology and standing-wave work.
3. Five right projections in Results.ramanujan_selberg lead to SelbergBoundClassicalForms. The Hyperbolic.real field mentions IsMaass and AtLeast. See lines 30937, 30998 to 31006 and 31131. Applying it to a full spectral statement on a quotient also uses classical spectral theory. For the lattice study we also trace Hecke.representation and Rational.forms, including the quadratic whose roots encode a prime eigenvalue. See lines 20478, 31026 to 31046 and 31119 to 31133.
4. Results.eigenvalue_one_quarter_implies_artin contains the classical forms and conductor statements. The script traces finite image, irreducibility and unramified matching fields. The actual unramified predicate is GeneralLinearForms.MainStatements₂.HasPolynomial. See lines 31058 to 31076, 31134 and 31462. The interpretation in terms of classical newforms and exact conductor uses more than symbol matching.
5. The SatoTate clause under the local-data guard uses an IsCohomology predicate and a Law with an equidistributed field. The latter mentions Frobenius classes and maximal compact subgroups. Section lines 6580 to 6619 and 24297 to 24301 are useful for the joint applications to products of curves in the circular walk and one-bit telescope papers. Each paper separately analyzes why its curves have the claimed joint symmetry group.
6. Results.p_curvature_theorem.RRRL is GrothendieckKatz.GrothendieckOnLine. We trace the higherMatrix recurrence symbol, finite-generation, primes, derivative and algebraicity predicates. Only a study in the [earlier edition](https://github.com/phyous/math/tree/edition-2026-12-30/studies/spin) uses this one. See lines 36044 to 36058 and 37725.

## Reproduce

Use Python 3.11 or later with assertions enabled, a zstd decoder and about 1.3 GB of free space. The public export is external and is deliberately excluded from this small download. If a later export differs, the digest check will stop the comparison.

```sh
shasum -a 256 -c SHA256SUMS
curl -fSL 'https://math.mit.edu/~drew/gln/exports/Results-challenge.ndjson.zst' -o challenge.ndjson.zst
echo '803c1bed10f74e2dff278e6162e6cc042814573a882150335451a0e18b9c2748  challenge.ndjson.zst' | shasum -a 256 -c -
zstd -d -k challenge.ndjson.zst
python3 clauses.py challenge.ndjson > local.txt
diff -u clauses.txt local.txt
```

The script runs trace.py first, verifies the uncompressed export hash and reads JSON records using a memory map. It checks selected declaration paths and the occurrence of specific symbols in types or definition bodies. An occurrence alone cannot verify the meaning of a theorem. It never executes code from the export.
