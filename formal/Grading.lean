import Std

/- The last scalar steps of the eight-width proof. See the full Mathlib
   formalization linked in the manuscript for the operator estimates
   and the unconditional rational statement. -/

namespace StudyGrading
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 850000
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
variable [Std.LawfulOrderLT R] [OrderedRing R]

-- The signed correction J cancels between the two estimates.
theorem combine (s u p w h t j c r d : R)
    (base : 3*(s+u) ≤ 2*p - 6*w + h + 3*c)
    (weighted : 3*p ≤ 9*w+t+3*r+j)
    (deficit : 3*h+2*t ≤ 9*d - 2*j) :
    3*u ≤ 3*(d-s) + 3*c + 2*r := by grind

-- A_0 ≥ .02463 n and net weight ≥ .45 A_0 suffice.
theorem score (g a u : R) (hg : 0 ≤ g)
    (mass : 2463*g ≤ 100000*a)
    (price : 45*a ≤ 100*u) :
    1108*g ≤ 100000*u := by grind

-- .01108Γ ≤ 2.29 √(λΓ) implies a strict gap.
theorem gain (g u e l : R) (hg : 0 < g)
    (scale : e*e = l*g)
    (upper : 100*u ≤ 229*e)
    (lower : 1108*g ≤ 100000*u) :
    g < 43000*l := by
  have h₁ : 1108*g ≤ 229000*e := by grind
  have h₂ : 0 ≤ (229000*e-1108*g)*(229000*e+1108*g) := by
    apply mul_nonneg <;> grind
  apply Classical.byContradiction
  intro hbad
  have h₃ : 0 ≤ (g-43000*l)*g := by apply mul_nonneg <;> grind
  have h₄ : 0 < g*g := mul_pos hg hg
  grind

#print axioms combine
#print axioms score
#print axioms gain
end StudyGrading
