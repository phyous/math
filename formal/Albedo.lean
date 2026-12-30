import Std
namespace StudyAlbedo

/- If a shared heat y is placed at x ≤ X, its contribution to the
absorption gap is ≤ 1 - x/X. Clear the denominator x*X. -/
theorem cap (x X y : Rat) (order : x ≤ X) (limit : y ≤ x) :
    y*(X-x) ≤ x*(X-x) := by
  have h := Rat.mul_le_mul_of_nonneg_right limit ((Rat.le_iff_sub_nonneg x X).mp order)
  exact h

/- For x ≤ u, y ≤ v, crossing the pair assignments increases the
sum of ratios. The right side is the numerator after multiplying by y*v. -/
theorem uncross {R : Type} [Lean.Grind.CommRing R] (x u y v : R) :
    (x*y+u*v)-(x*v+u*y) = (u-x)*(v-y) := by grind

theorem swaps {R : Type} [Lean.Grind.CommRing R] (x y a b : R) :
    (x-a)+(y-b)=(x-b)+(y-a) ∧
    (a*y+b*x)-(b*y+a*x)=(a-b)*(y-x) := by grind

/- The cost function in the bounded-albedo calculation is concave.
After multiplication by 10*x*y*z the Jensen gap is the expression below. -/
theorem concavity {R : Type} [Lean.Grind.CommRing R] (x y t : R) :
    let z := t*x+(1-t)*y
    (10*z-9*z^2-1)*x*y -
      (t*(10*x-9*x^2-1)*y*z+(1-t)*(10*y-9*y^2-1)*x*z)
       = t*(1-t)*(x-y)^2 := by grind

#print axioms cap
#print axioms uncross
#print axioms swaps
#print axioms concavity
end StudyAlbedo
