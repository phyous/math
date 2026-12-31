import Std
namespace StudyCritical

-- Algebra of opposite barycentric tilts, with a denoting the old mean
-- and v one coordinate of the covariance action times 1/2.
theorem tiltMoment {R : Type} [Lean.Grind.CommRing R] (a v second : R) :
    2*second-2*(a+v)*(a-v) = 2*(second-a^2)+2*v^2 := by
  grind

-- The affine lift turns Euclidean comparison into a halfspace test.
theorem lift {R : Type} [Lean.Grind.CommRing R] (x y : R) :
    x^2-2*x*y+y^2 = (x-y)^2 := by
  grind

-- Keep the two margins required by the conditioning and partition steps.
theorem gain (r2 v a x g e : Rat)
    (variance : r2-2*e ≤ v) (eigen : 0 ≤ a ∧ a ≤ x)
    (base : 8*g ≤ a^2) (size : 4*e ≤ g) :
    2*r2+3*g ≤ 2*v+x^2/2 := by
  have t := Rat.mul_le_mul_of_nonneg_left eigen.2 eigen.1
  have u := Rat.mul_le_mul_of_nonneg_right eigen.2 (show 0 ≤ x by grind)
  grind

theorem margin (d r2 g e : Rat) (lo : 0 < e) (hi : e ≤ 1)
    (defn : g=128*e) (range : d ≤ 1) (level : 4*d^2 ≤ 2*r2) :
    (2*(d+e))^2 < 2*r2+g := by
  have x := Rat.mul_le_mul_of_nonneg_right range (show 0 ≤ e by grind)
  have y := Rat.mul_le_mul_of_nonneg_right hi (show 0 ≤ e by grind)
  grind

-- A scalar arithmetic check of the support estimate.  The variables
-- a and b stand for the standard deviation and the mean projection.
theorem support {R : Type} [Lean.Grind.CommRing R] (a b s c : R)
    (unit : s^2+c^2=1) :
    (1+s^2)*(a^2+2*b^2)-2*(s*a+c*b)^2=(c*a-2*s*b)^2 := by
  grind

-- For a net candidate the two sign records cannot both be admissible.
theorem netSign (f g err e : Rat)
    (neg : f < -(err+e)) (change : g-f ≤ e) :
    g+err < 0 := by grind

-- If the masses assigned to the affected witnesses sum to w and
-- each contributes at most one unit, either answer removes a p fraction.
theorem progress (n remaining w p : Rat)
    (weights : w ≤ n-remaining) (heavy : n*p ≤ w) :
    remaining ≤ n*(1-p) := by grind

#print axioms tiltMoment
#print axioms lift
#print axioms gain
#print axioms margin
#print axioms support
#print axioms netSign
#print axioms progress
end StudyCritical
