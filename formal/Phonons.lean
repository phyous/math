import Std
namespace StudyPhonons

-- The sextets imply additivity on a cyclic group. The lift of a
-- real-valued additive map obeys these equations. We use rationals,
-- sufficient for each vector of a rational kernel basis.
theorem sextet_symmetry (f : Nat → Rat) (n : Nat) (hn : 0 < n)
    (zero : f 0 = 0) (wrap : f n = 0)
    (next : ∀ k, f (k+1) = f k + f 1) : ∀ k, f k = 0 := by
  have h (k : Nat) : f k = (k : Rat) * f 1 := by
    induction k with
    | zero => simpa using zero
    | succ k ih =>
      rw [next, ih]
      grind
  have hn' : (n : Rat) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hn
  have hz : f 1 = 0 := by
    have e : (n : Rat) * f 1 = 0 := by rw [← h n, wrap]
    exact (Rat.mul_eq_zero.mp e).resolve_left hn'
  exact fun k => by rw [h k, hz, Rat.mul_zero]

-- On a unit coset the imbalance is divisible by q. For q>P no odd
-- imbalance can pass, and at q=P only the two constant orientations survive.
theorem coset_imbalance (p q z : Int) (_pos : 0 < p) (le : p ≤ q)
    (bound : -p ≤ z) (upper : z ≤ p) (odd : z % 2 = 1)
    (m : q ∣ z) : q = p ∧ (z = p ∨ z = -p) := by
  rcases m with ⟨k,hk⟩
  by_cases h : 0 < k
  · have hh : q*1 ≤ q*k := Int.mul_le_mul_of_nonneg_left h (by omega)
    omega
  · have h0 : k ≠ 0 := by
      intro e
      rw [e, Int.mul_zero] at hk
      omega
    have hh : q*k ≤ q*(-1) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    omega

-- Opposite orientations of the two shifted entries in the exceptional
-- 5+1 construction. Here b=q/3 is odd and b≥3.
theorem shifted_opposites (b z : Int) (lo : 3 ≤ b) (odd : b % 2 = 1)
    (bound : -4 ≤ z) (upper : z ≤ 4) (even : z % 2 = 0)
    (m : b ∣ z) : z = 0 := by
  rcases m with ⟨k,hk⟩
  by_cases hp : 2 ≤ k
  · have hh : b*2 ≤ b*k := Int.mul_le_mul_of_nonneg_left hp (by omega)
    omega
  by_cases hn : k ≤ -2
  · have hh : b*k ≤ b*(-2) := Int.mul_le_mul_of_nonneg_left hn (by omega)
    omega
  have : k = -1 ∨ k = 0 ∨ k = 1 := by omega
  rcases this with rfl|rfl|rfl <;> omega

-- Equal orientations would force the other positive entry to be
-- the very term just removed.
theorem shifted_same (i j : Nat) (hi : i < 5) (hj : j < 5)
    (momentum : (3*i + 2*j) % 5 = 0) : i = j := by
  omega

#print axioms sextet_symmetry
#print axioms coset_imbalance
#print axioms shifted_opposites
#print axioms shifted_same
end StudyPhonons
