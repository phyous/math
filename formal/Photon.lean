import Std
/-! A thermal example and the 1,4 estimator. Work algebraically without
the singular endpoint y=1. The extremal argument and root enclosures
are independent parts of the paper. -/
namespace Photon
open Lean.Grind
def mean (y : Rat) (j : Nat) := y^j / (1-y^j)
theorem hidden : mean (1/2) 1 = 1 ∧ mean (10/11) 1 / 10 = 1 ∧
    (1/2:Rat) - (10/11)/10 = 9/22 := by decide +kernel

variable {R : Type} [CommRing R]
def A (t : R) := 1 + 2*t + 3*t^2
def D (t : R) := 1 + t + t^2 + t^3

theorem cancellation (y : R) :
    y * (1-y^4) - 4*y^4*(1-y) = y*A y*(1-y)^2 ∧
    (1-y^4) = D y*(1-y) := by unfold A D; grind

theorem derivative (v : R) :
    (2+6*v)*D v - A v * A v = 1+4*v-2*v^2-4*v^3-3*v^4 := by
  unfold A D
  grind

-- If H is within its limiting interval, bounded errors in the two
-- measurements add at most 5aδ, including opposite error directions.
theorem upper (h b d a e f : Rat) (pos : 0 ≤ a)
    (hl : 0 ≤ h) (hu : h ≤ 2*b) (e₁ : -d ≤ e) (e₂ : e ≤ d)
    (f₁ : -d ≤ f) (f₂ : f ≤ d) :
    -(b+5*a*d) ≤ b-h+a*(e-4*f) ∧ b-h+a*(e-4*f) ≤ b+5*a*d := by
  have lo := Rat.mul_le_mul_of_nonneg_left (show -5*d ≤ e-4*f by grind) pos
  have hi := Rat.mul_le_mul_of_nonneg_left (show e-4*f ≤ 5*d by grind) pos
  grind
#print axioms hidden
#print axioms cancellation
#print axioms derivative
#print axioms upper
end Photon
