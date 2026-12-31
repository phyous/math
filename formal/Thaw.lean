import Std

namespace StudyThaw
open Lean.Grind
set_option maxHeartbeats 1000000

variable {R : Type} [CommRing R]

-- Event projection, with flight-time correction t to a fixed-time
-- derivative whose section-normal entry is dx. Works for either
-- transverse component.
theorem sectionProjection (fx fy dx dy t : R) (hit : dx + t*fx = 0) :
    fx*(dy+t*fy) = fx*dy - fy*dx := by grind

-- Components of the finite displacement divided by the old scale.
-- The residual g is decomposed in a frame with first column (x,y,z).
def sizeSq (x y z : R) := 25*x*x + y*y + z*z

theorem resetScale (x y z gx gy gz a b c u v s : R)
    (hx : gx = x*a) (hy : gy = y*a+b) (hz : gz = z*a+c)
    (hu : (1+a)*u=b) (hv : (1+a)*v=c) :
    sizeSq (s*(x+gx)) (s*(y+gy)) (s*(z+gz)) =
      (s*(1+a))^2 * sizeSq x (y+u) (z+v) := by
  have X : x+gx = (1+a)*x := by grind
  have Y : y+gy = (1+a)*(y+u) := by grind
  have Z : z+gz = (1+a)*(z+v) := by grind
  rw [X,Y,Z]
  unfold sizeSq
  grind

def accumulate (u : Nat → R) : Nat → R
 | 0 => 1
 | n+1 => accumulate u n * u n

-- rho is the measured growth at a reset and beta the phase factor.
theorem telescope (rho beta speed : Nat → R)
    (step : ∀ n, rho n * speed n = beta n * speed (n+1)) (n : Nat) :
    accumulate rho n * speed 0 = accumulate beta n * speed n := by
  induction n with
  | zero => simp [accumulate]
  | succ n ih =>
    rw [accumulate, accumulate]
    have h := step n
    grind

open Lean.Grind.OrderedRing
variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- The transverse weights used in a two-component vector at each
-- full period give a nonnegative upper envelope z.
theorem transverseStep (a b c u v r : R)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hr : 0 ≤ r)
    (row : 2*(a*u+b*v) ≤ c) (x y : R)
    (hx : x ≤ r*u) (hy : y ≤ r*v) :
    2*(a*x+b*y) ≤ r*c := by
  have A := mul_nonneg ha (show 0 ≤ r*u-x by grind)
  have B := mul_nonneg hb (show 0 ≤ r*v-y by grind)
  have C := mul_nonneg hr (show 0 ≤ c-2*(a*u+b*v) by grind)
  grind

-- Uniform phase bound over arbitrarily many cycles.
theorem phaseBound (p z : Nat → R) (b : R) (nonneg : 0 ≤ b)
    (contract : ∀ n, 2*z (n+1) ≤ z n)
    (increment : ∀ n, p (n+1) ≤ p n + b*z n)
    (n : Nat) :
    p n + 2*b*z n ≤ p 0 + 2*b*z 0 := by
  induction n with
  | zero => grind
  | succ n ih =>
    have h := increment n
    have k := contract n
    have g := mul_nonneg nonneg (show 0 ≤ z n - 2*z (n+1) by grind)
    grind

#print axioms sectionProjection
#print axioms resetScale
#print axioms telescope
#print axioms transverseStep
#print axioms phaseBound
end StudyThaw
