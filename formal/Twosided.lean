import Std

/- Numerical branch in §5. The inputs are the normalized short-drop
   and propagation inequalities, including the pivot choice and D1.
   The ordered-ring proof uses no floating arithmetic or external verifier. -/

namespace StudyTwosided

open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/-- Use a positive lower factor g for the short step a. A and E
    denote the two drops divided by d, u is the excess Z/d.
    h is an upper bound for d/m, b the longer fee increment. -/
theorem propagate {a b A E u h g : R}
    (ha : 0 < a) (hb : 0 ≤ b) (hh : 0 ≤ h) (he : 0 ≤ E)
    (hg : 0 ≤ g) (short : g*A ≤ a*u)
    (long : a*E ≤ A*(b+(1+b)*h*E)) :
    (g-(1+b)*h*u)*E ≤ b*u := by
  have hp : 0 ≤ b+(1+b)*h*E := by
    have hb' : 0 ≤ 1+b := by grind
    have h1 := mul_nonneg (mul_nonneg hb' hh) he
    grind
  have h₁ := mul_le_mul_of_nonneg_right short hp
  have h₂ := mul_le_mul_of_nonneg_left long hg
  apply Classical.byContradiction; intro hcfalse
  have h₃ := mul_lt_mul_of_pos_left (show b*u < (g-(1+b)*h*u)*E by grind) ha
  grind

/-- Long test, b = 21/25. Denominators cleared by 2,000,000. -/
theorem far {u E : R} (hu : 0 ≤ u) (h : 4*u ≤ 7)
    (prop : (2036000-202918*u)*E ≤ 1680000*u) : E ≤ u := by
  have hc : 0 < 2036000-202918*u := by grind
  have h₁ := mul_nonneg (show 0 ≤ 356000-202918*u by grind) hu
  apply Classical.byContradiction; intro hcfalse
  have h₂ := mul_lt_mul_of_pos_left (show u < E by grind) hc
  grind

/-- Shorter test, b = 93/200. The product of distances to the two
    endpoints supplies the nonnegative quadratic correction. -/
theorem near {u E : R} (hl : 7 ≤ 4*u) (hh : 5*u ≤ 26)
    (prop : (2036000-176293*u)*E ≤ 930000*u) : 5*E+4 ≤ 5*u := by
  have hc : 0 < 2036000-176293*u := by grind
  have h₁ := mul_nonneg (show 0 ≤ 4*u-7 by grind) (show 0 ≤ 26-5*u by grind)
  apply Classical.byContradiction; intro hcfalse
  have h₂ := mul_lt_mul_of_pos_left (show 5*u < 5*E+4 by grind) hc
  grind

#print axioms propagate
#print axioms far
#print axioms near
end StudyTwosided
