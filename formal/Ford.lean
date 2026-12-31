import Std

/-! Two-adic filter, rational-frequency reduction and covariance constants.
The analytic limit and the Riemann-hypothesis equivalence are written proofs. -/
namespace StudyFord
open Lean.Grind

def localD (v : Nat) : Rat :=
  match v with
  | 0 => 1
  | 1 => -4 / 3
  | _ => 0

def term (j v : Nat) : Rat :=
  4 ^ (min j v) * localD (v-j)

def localG (v : Nat) : Rat :=
  term 0 v / 2 - 7 * term 1 v / 8 + 7 * term 2 v / 16 - term 3 v / 16

theorem filterTable : (List.range 5).map localG =
    [0, -8/3, 32/3, -40/3, 16/3] := by decide +kernel

theorem noFurtherTerms (v : Nat) : localG (v+5) = 0 := by
  have h : ∀ j : Nat, j ≤ 3 → term j (v+5) = 0 := by
    intro j hj
    have r : v+5-j = (v+3-j)+2 := by omega
    unfold term
    rw [r]
    simp [localD]
  unfold localG
  rw [h 0 (by decide),h 1 (by decide),h 2 (by decide),h 3 (by decide)]
  decide +kernel

def bracket (a b : Nat → Rat) : Rat := a 0 * b 0 +
  7/8 * (a 1*b 1/2 + a 2*b 2/4 + a 3*b 3/8 + a 4*b 4/16)

theorem covariance :
    bracket localD localD = 16/9 ∧
    bracket localD localG = 14/9 ∧
    bracket localG localG = 49 := by decide +kernel

theorem normalized :
    0 < bracket localD localG ∧
    36 * bracket localD localG ^ 2 = bracket localD localD * bracket localG localG := by
  decide +kernel

theorem dilationZeros {R : Type} [CommRing R] (t : R) :
    8-14*t+7*t^2-t^3 = (1-t)*(2-t)*(4-t) := by grind

-- Positive separation of distinct reduced frequencies after clearing denominators.
theorem spacing (a b q r Q : Nat) (h : a*r ≠ b*q) (u : q ≤ Q) (v : r ≤ Q) :
    q*r ≤ Q*Q*((a*r-b*q)+(b*q-a*r)) := by
  have h1 : 1 ≤ (a*r-b*q)+(b*q-a*r) := by omega
  exact Nat.le_trans (Nat.mul_le_mul u v) (by
    simpa using Nat.mul_le_mul_left (Q*Q) h1)

#print axioms filterTable
#print axioms noFurtherTerms
#print axioms covariance
#print axioms normalized
#print axioms dilationZeros
#print axioms spacing
end StudyFord
