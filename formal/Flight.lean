import Std
/-! Multiplicative form of the loss identity. Write r = exp(-l),
c = cos²(theta/2), h = 2c - 1. The height multiplier divided by exp(l)
is c + r²(1-c). The exponentials and the limiting probability law are
external to these polynomial and ordered-rational statements. -/
namespace Flight
open Lean.Grind
theorem step {R : Type} [CommRing R] (r c : R) :
    (1+r^2) + (1-r^2)*(2*c-1) = 2*(c+r^2*(1-c)) := by grind

-- Squared modulus used in the angular average, with its factor of four.
theorem angular {R : Type} [CommRing R] (r c : R) :
    (1+r)^2 + (1-r)^2 + 2*(1+r)*(1-r)*(2*c-1) =
      4*(c+r^2*(1-c)) := by grind

theorem envelope (c v : Rat) (h : c ≤ 1) (hv : 0 ≤ v) (k : v ≤ 1) :
    c ≤ c + v*(1-c) ∧ c + v*(1-c) ≤ 1 := by
  have a : 0 ≤ v*(1-c) := by apply Rat.mul_nonneg <;> grind
  have b : 0 ≤ (1-v)*(1-c) := by apply Rat.mul_nonneg <;> grind
  grind

-- Bound the accumulated multiplicative cost without any fixed run count.
def prod (xs : List Rat) := xs.foldr (· * ·) 1
theorem bounds (xs : List Rat) (h : ∀ v ∈ xs, 0 ≤ v ∧ v ≤ 1) :
    0 ≤ prod xs ∧ prod xs ≤ 1 := by
  induction xs with
  | nil => decide +kernel
  | cons x xs ih =>
    have hx := h x (by simp)
    have H := ih (by intro v hv; exact h v (by simp [hv]))
    change 0 ≤ x * prod xs ∧ x * prod xs ≤ 1
    have b : 0 ≤ (1-x)*prod xs := by apply Rat.mul_nonneg <;> grind
    exact ⟨Rat.mul_nonneg hx.1 H.1, by grind⟩
#print axioms step
#print axioms angular
#print axioms envelope
#print axioms bounds
end Flight
