import Std
/-! A crossed pair of fields. Work in commutative rings to cover reduction
at a good prime. The proof starts from the Bloch-vector bracket and the
order-p identity. It does not assume the p-curvature conjecture. -/
namespace Spin
open Lean.Grind
variable {R : Type} [CommRing R]

def action (x z : R) (v : R × R × R) : R × R × R :=
   (2*z*v.2.2, -2*x*v.2.2, 2*(x*v.2.1-z*v.1))

theorem secondHit (x z b c : R) :
    let v := (2*c, -2*b, (0:R))
    (action x z v).2.1 = 0 ∧
    (action x z (action x z v)).2.1 = 2 * (4*x*(z*c+x*b)) := by
  dsimp [action]
  grind

-- If 4xz has an inverse, the two readouts cannot both vanish unless
-- the whole obstruction (b,c) vanishes.
theorem detection (x z b c inv : R) (unit : inv*(4*x*z)=1)
    (zero : -b=0) (later : 4*x*(z*c+x*b)=0) : b=0 ∧ c=0 := by
  have hb : b=0 := by grind
  refine ⟨hb, ?_⟩
  calc
    c = (inv*(4*x*z))*c := by rw [unit]; grind
    _ = inv*(4*x*(z*c+x*b)) := by rw [hb]; grind
    _ = 0 := by rw [later]; grind

theorem largePrime (p d s : Nat) (large : 24 < p)
    (degree : p ≤ 7*d+6) (orders : 3*p ≤ 7*s+6) :
    2*p < 2*d + 2*s + p := by omega
#print axioms secondHit
#print axioms detection
#print axioms largePrime
end Spin
