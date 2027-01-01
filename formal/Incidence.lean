import Std

namespace StudyIncidence
/- Standalone arithmetic companion. The complete finite-chain proof uses
   the separate pinned Lean and Mathlib environment. -/

theorem affine (u v x y : Int) :
    4*v^2*x*(y-x) ≤ (v-u)^2*y^2 + 4*u*v*y*x := by
  have h : 0 ≤ ((v-u)*y - 2*v*x)^2 := Int.sq_nonneg _
  have e : (v-u)^2*y^2 + 4*u*v*y*x =
      4*v^2*x*(y-x) + ((v-u)*y - 2*v*x)^2 := by grind
  rw [e]
  omega

/-- Three cyclic placements with the same three distinct ranks. -/
def ahead (s t w : Nat) : Nat := if s < t ∧ s < w then 1 else 0

theorem triple (s t w : Nat) :
    ahead s t w + ahead t w s + ahead w s t ≤ 1 := by
  unfold ahead
  split <;> split <;> split <;> omega

/-- The active exposure and a second suffix test on independent axes. -/
def hit (s t u v : Nat) : Nat := if s < t ∧ u < v then 1 else 0

theorem independent (s t u v : Nat) :
    hit s t u v + hit t s u v + hit s t v u + hit t s v u ≤ 1 := by
  unfold hit
  split <;> split <;> split <;> split <;> omega

theorem cubicIdentity (a b : Int) :
    (2*a-3*b)^2*(a+3*b) + 27*b^2*(a-b) = 4*a^3 := by grind

theorem rounded (d x : Int) (hd : 0 ≤ d) (hx : 0 ≤ x) :
    1600*1000000*x^2*(127146919*d-102520757*x)
      ≤ 154521484*300000000*d^3 := by
  have h := Int.mul_nonneg (Int.sq_nonneg (2*(127146919*d)-3*(102520757*x)))
    (show 0 ≤ 127146919*d + 3*(102520757*x) by omega)
  have e := cubicIdentity (127146919*d) (102520757*x)
  have h' : 0 ≤ d^3 := by
    rw [Int.pow_succ]
    exact Int.mul_nonneg (Int.sq_nonneg _) hd
  have e' : 27*(102520757*x)^2*(127146919*d-102520757*x) =
      27*102520757^2*(x^2*(127146919*d-102520757*x)) := by grind
  have f : 4*(127146919*d)^3 = 4*127146919^3*d^3 := by grind
  rw [e', f] at e
  rw [Int.mul_assoc (1600*1000000)]
  omega

#print axioms affine
#print axioms triple
#print axioms independent
#print axioms cubicIdentity
#print axioms rounded
end StudyIncidence
