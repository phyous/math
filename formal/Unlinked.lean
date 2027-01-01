import Std

namespace StudyUnlinked

/-- The coefficient step for F(t) ≤ F(ρ t)^N in Section 2.
Here q=ρ^(2m), C counts all compositions, n counts those with a part m,
and B is the proposed majorant for every other product. -/
theorem moment_step (q C n B u : Rat) (hq : 0 ≤ q) (hc : n ≤ C)
    (hb : 0 ≤ B) (hsmall : q*C < 1)
    (h : u ≤ q*(n*u+(C-n)*B)) : u ≤ B := by
  apply Classical.byContradiction
  intro hf
  have hh := Rat.mul_nonneg (show 0 ≤ C-n by grind) (show 0 ≤ u-B by grind)
  have hl := Rat.mul_nonneg hq hh
  have hp := Rat.mul_pos (show 0 < u by grind) (show 0 < 1-q*C by grind)
  grind

def fact : Nat → Nat
  | 0 => 1
  | k+1 => (k+1) * fact k

/-- A cover by at most k coordinate maxima, with further covers after
deleting the common coordinate. Classes may overlap. -/
def covered : Nat → Nat → Prop
  | 0,n => n ≤ 1
  | k+1,n => ∃ l : List Nat, l.length ≤ k+1 ∧ n ≤ l.sum ∧ ∀ r ∈ l, covered k r

theorem sum_bound (l : List Nat) (m : Nat) (h : ∀ r ∈ l, r ≤ m) :
    l.sum ≤ l.length*m := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have ha := h a (by simp)
    have ht := ih (by grind)
    simp only [List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

theorem factorial_bound (k n : Nat) (h : covered k n) : n ≤ fact k := by
  induction k generalizing n with
  | zero => exact h
  | succ k ih =>
    simp only [covered] at h
    obtain ⟨l,hk,hn,h⟩ := h
    have hs := sum_bound l (fact k) (fun r hr => ih r (h r hr))
    exact Nat.le_trans hn (Nat.le_trans hs (Nat.mul_le_mul hk (Nat.le_refl _)))

/-- The two product supports in the finite-variance argument. -/
theorem separated_products (v a b c d : Rat) (hv : 0 < v) (hv' : v < 1)
    (ha : v < a) (hb : 1-v < b) (hc : c < v) (hd : d < 1-v) (hd' : 0 < d) :
    c*d < v*(1-v) ∧ v*(1-v) < a*b := by
  have h1 := Rat.mul_pos (show 0 < v-c by grind) hd'
  have h2 := Rat.mul_pos hv (show 0 < 1-v-d by grind)
  have h3 := Rat.mul_pos (show 0 < a-v by grind) (show 0 < b by grind)
  have h4 := Rat.mul_pos hv (show 0 < b-(1-v) by grind)
  grind

theorem pow_sum (t : Rat) (m n : Nat) : t^(m+n) = t^m*t^n := by
  induction n with
  | zero => simp <;> grind
  | succ n ih =>
    rw [← Nat.add_assoc, Rat.pow_succ, Rat.pow_succ t n, ih]
    grind

def geom (t : Rat) : Nat → Rat
  | 0 => 0
  | m+1 => geom t m + t^m

/-- Concatenating consecutive blocks preserves their total squared norm. -/
theorem concatenate (t : Rat) (m n : Nat) :
    geom t (m+n) = geom t m + t^m * geom t n := by
  induction n with
  | zero => simp [geom] <;> grind
  | succ n ih =>
    rw [← Nat.add_assoc, geom, geom, ih, pow_sum]
    grind

/-- Rational bounds for the explicit p=5 density, using π < 4 and e < 11/4. -/
theorem density_constants :
    2*(fact 25+100*fact 23+225*fact 21) < (80*6^14)^2 ∧
    8*11^18 < 10^9*4^18 := by
  decide +kernel

#print axioms moment_step
#print axioms sum_bound
#print axioms factorial_bound
#print axioms separated_products
#print axioms pow_sum
#print axioms concatenate
#print axioms density_constants
end StudyUnlinked
