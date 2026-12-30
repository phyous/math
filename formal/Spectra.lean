import Std
namespace StudySpectra

/- For an unbounded affine slope, the two slope estimates share the same
unknown b. Compare them with the candidate mass-ratio change d. -/
theorem secants {R : Type} [Lean.Grind.CommRing R]
    (d b u v x y : R) :
    (d*u+b+x)-(d*v+b+y)=(u-v)*d+(x-y) := by grind

/- Pairwise overlap below radius R. -/
theorem overlap (d a b u v r s : Rat)
    (left : d*u-r ≤ a) (right : a ≤ d*v+s)
    (upper : d*v-s ≤ b) (lower : b ≤ d*u+r) :
    d*(u-v) ≤ r+s ∧ -(r+s) ≤ d*(u-v) := by grind

/- Opposite endpoint residuals at weights x/total and y/total. The
nuisance difference exactly cancels the linear drift at every interior t. -/
theorem nullData {R : Type} [Lean.Grind.CommRing R] (t x y q e d k : R)
    (shape : q+e=d*k) :
    2*(x+y)*t*d*k + (-2*x*q-(x+y)*e)
      - (2*(t*y-(1-t)*x)*q+(2*t-1)*(x+y)*e) = 0 := by grind

theorem driftBudget (t x y : Rat) (a : 0 ≤ t) (b : t ≤ 1)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    -(t*y+(1-t)*x) ≤ t*y-(1-t)*x ∧
    t*y-(1-t)*x ≤ t*y+(1-t)*x := by
  have p := Rat.mul_nonneg a hy
  have h : 0 ≤ 1-t := by grind
  have q := Rat.mul_nonneg h hx
  grind

#print axioms secants
#print axioms overlap
#print axioms nullData
#print axioms driftBudget
end StudySpectra
