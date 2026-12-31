import Std
/-! A positive Gram matrix can pass every single-channel threshold but
fail for a mixture. Also verify the elementary weighted-pair bound used to
turn frequency crowding into a bound on the number of contributing pairs.
These are finite algebraic statements. The spectral estimates are external. -/
namespace Cavity
def energy (x y : Rat) := x*x+y*y+3*x*y/2
theorem decomposition (x y : Rat) :
    4*energy x y = x*x+y*y+3*(x+y)^2 := by unfold energy; grind

theorem floor (x y : Rat) :
    x*x+y*y ≤ 4*energy x y := by
  rw [decomposition]
  have p : 0 ≤ (x+y)^2 := by
    rw [Rat.pow_succ, Rat.pow_one]
    by_cases h : 0 ≤ x+y
    · exact Rat.mul_nonneg h h
    · have hn : 0 ≤ -(x+y) := by grind
      have hp := Rat.mul_nonneg hn hn
      grind
  grind
theorem failure : energy 1 0 = 1 ∧ energy 0 1 = 1 ∧
    4 * energy 1 (-1) = 2 ∧ energy 1 (-1) < (1+1)/2 := by decide +kernel

-- Each term is the number of companions in one interval, divided by
-- a common normalizer. A bound valid on every interval also bounds the sum.
theorem crowd (counts : List Nat) (m : Nat) (h : ∀ v ∈ counts, v ≤ m) :
    counts.sum ≤ counts.length * m := by
  induction counts with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have hs := ih (by intro v hv; exact h v (by simp [hv]))
    simp only [List.sum_cons,List.length_cons,Nat.add_mul,Nat.one_mul]
    omega
#print axioms decomposition
#print axioms floor
#print axioms failure
#print axioms crowd
end Cavity
