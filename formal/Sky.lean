import Std
/-! Quadrupole likelihood. Given the Haar moments in Section 2, normalization
pins down the cubic term exactly. The Dirichlet moment is computed below
by expanding (3 sum v_i^4 - 1)^3, grouping terms by index coincidence. -/
namespace Sky
def rising (a : Rat) : Nat → Rat
| 0 => 1
| n+1 => (a+n)*rising a n
def moment (a b c : Nat) :=
  rising (1/2) a * rising (1/2) b * rising (1/2) c / rising (3/2) (a+b+c)
def m1 := 3*moment 2 0 0
def m2 := 3*moment 4 0 0 + 6*moment 2 2 0
def m3 := 3*moment 6 0 0 + 18*moment 4 2 0 + 6*moment 2 2 2
def third := (27*m3-27*m2+9*m1-1)/8

theorem momentValue : third = 112/715 ∧ rising (5/2) 3 * third / 6 = 147/143 := by
  decide +kernel

theorem unique (a b : Rat) (unit : a+b=147/143) (mass : a+b/3=1) :
    a=141/143 ∧ b=6/143 := by grind

-- This is the entire polynomial through order three with the fourth-order
-- truncation error included explicitly. No claim on the analytic remainder.
theorem cancellation {R : Type} [Lean.Grind.CommRing R] (c s : R) :
    (1-c)*(143*(1+c+c^2)+c^3*(141+6*s^2))-143 =
       2*c^3*(3*s^2-1) - c^4*(141+6*s^2) := by grind
#print axioms momentValue
#print axioms unique
#print axioms cancellation
end Sky
