import Std

/- Arithmetic companion to the full Lean 4.34.1 source package.
   This file checks the recurrence accounting with nonnegative integer
   multipliers and the final rational threshold. It does not import the
   matroid development. -/

namespace StudyMatroid

/-- Cleared fractional-linear grid inequality, with explicit slack.
    The displayed natural version avoids truncated subtraction entirely. -/
theorem mesh (c a i : Nat) :
    (c + a*i)*c + c*a + a^2*i*(i+1) =
      c*c + (c+a*i)*(a*(i+1)) := by
  grind

/-- Each step preserves an affine inequality after multiplying the
    previous lower bound by L and adding u times the new score.
    All quantities use common cleared denominators. -/
theorem propagate (L K u f h g b c : Nat)
    (previous : b ≤ f)
    (trade : c ≤ K*g + L*h)
    (growth : f + u*h ≤ g) :
    L*b + u*c ≤ (L + u*K)*g := by
  calc
    _ ≤ L*b + u*(K*g + L*h) := Nat.add_le_add_left (Nat.mul_le_mul_left u trade) _
    _ ≤ L*f + u*(K*g + L*h) := Nat.add_le_add_right (Nat.mul_le_mul_left L previous) _
    _ = L*(f + u*h) + u*K*g := by grind
    _ ≤ L*g + u*K*g := Nat.add_le_add_right (Nat.mul_le_mul_left L growth) _
    _ = _ := (Nat.add_mul _ _ _).symm

def step : Rat := 2153 / 2^34
def beta : Rat := 66/67
def rate : Rat := 35524 / 2^18
def density : Rat := 122/256
def boost : Rat := 725810441/10^9
def gamma : Rat := 30305953/500000000
def price : Rat :=
  boost/4*((1-density)*rate+(9/5)*density/18)+(151/1000)*density/18
def available : Rat := boost*gamma/(37/2)-price/66
def anchor : Rat := (1-25/256)*available*beta*(beta/step-212245/2)/2^25
def predecessor : Rat := 4885937721668393039213/14358196187997520527360000

theorem fraction : 1/2445 ≤ anchor ∧ anchor < 1/2444 := by decide +kernel
theorem gain : (6/5 : Rat)*predecessor < 1/2445 := by decide +kernel

#print axioms mesh
#print axioms propagate
#print axioms fraction
#print axioms gain
end StudyMatroid
