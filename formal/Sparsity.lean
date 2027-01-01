import Std

/-
Local combinatorics and dimension comparisons. The incidence variety,
scheme and class group arguments remain in the paper.
-/
namespace StudySparsity

/-- Cumulative numbers of selected labels in [0,n). -/
def entries (b : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => entries b n + b n

/-- Saturating every column in a forbidden cycle forces the left
indicators to be nonincreasing, including the final step. -/
theorem packing (x y : Nat → Nat) (n : Nat)
    (f : ∀ i, i < n → x i + y i ≤ 1)
    (g : ∀ i, i < n → x (i+1) + y i ≤ 1) :
    entries x n + entries y n ≤ n ∧
    (entries x n + entries y n = n →
      ∀ i, i ≤ n → x n ≤ x i ∧ x i ≤ x 0) := by
  induction n with
  | zero =>
    simp [entries]
  | succ n ih =>
    have h := ih (fun i hi => f i (by omega)) (fun i hi => g i (by omega))
    have a := f n (by omega)
    have b := g n (by omega)
    simp only [entries]
    constructor
    · omega
    · intro sat i hi
      have p := h.2 (by omega)
      have z := p n (by omega)
      by_cases q : i ≤ n
      · have t := p i q
        omega
      · have t : i = n + 1 := by omega
        rw [t]
        omega

/-- A nonempty rectangle in the complement of the cyclic forbidden
positions has strictly fewer than n total row and column labels. -/
theorem cycleRectangle (x y : Nat → Nat) (n : Nat)
    (f : ∀ i, i < n → x i + y i ≤ 1)
    (g : ∀ i, i < n → x (i+1) + y i ≤ 1)
    (per : x n = x 0)
    (hx : ∃ i, i < n ∧ x i = 1)
    (hy : ∃ j, j < n ∧ y j = 1) :
    entries x n + entries y n < n := by
  have p := packing x y n f g
  obtain ⟨i, hi, a⟩ := hx
  obtain ⟨j, hj, b⟩ := hy
  by_cases sat : entries x n + entries y n = n
  · have t := p.2 sat i (by omega)
    have u := p.2 sat j (by omega)
    have v := f j hj
    omega
  · omega

/-- The left rank m−3 costs six. The m right vertices each gain one. -/
theorem cycleBadRank (m : Nat) (h : 6 ≤ m) :
    (m - (m-3)) * (m-1 - (m-3)) ≤ m * (m-2 - (m-3)) ∧
    ((m - (m-3)) * (m-1 - (m-3)) = m * (m-2 - (m-3)) ↔ m = 6) := by
  rw [show m - (m-3) = 3 by omega, show m-1 - (m-3) = 2 by omega,
    show m-2 - (m-3) = 1 by omega, Nat.mul_one]
  omega

/-- If no vertex of a 2 by 2 pattern is isolated there is a matching.
True denotes a missing cross edge. -/
theorem perfectMatching (ay az by' bz : Bool)
    (a : ay = true ∨ az = true) (b : by' = true ∨ bz = true)
    (y : ay = true ∨ by' = true) (z : az = true ∨ bz = true) :
    (ay = true ∧ bz = true) ∨ (az = true ∧ by' = true) := by
  grind

/-- The two matched pairs cross a bipartition of a six-vertex graph.
If y,z are opposite, both alternative pairs are within parts and each
has one of the untouched vertices as a common neighbor. -/
theorem repair (a b y z u w : Bool)
    (ha : a ≠ y) (hb : b ≠ z) (hu : u ≠ w) :
    (y = z ∧ a = b) ∨
    (a = z ∧ b = y ∧
      ((a ≠ u ∧ z ≠ u ∧ b ≠ w ∧ y ≠ w) ∨
       (a ≠ w ∧ z ≠ w ∧ b ≠ u ∧ y ≠ u))) := by
  revert ha hb hu
  cases a <;> cases b <;> cases y <;> cases z <;> cases u <;> cases w <;> decide

/-- In the six-vertex obstruction, if the two holes restored on a
bipartition side have the same color, the original eight vertices give
all edges of the crown. Rows use v,a,b,u and columns x,z,y,w. -/
def cubeRow (i j : Nat) : Bool := decide (i + j ≠ 3)

def reconstructed : List (List Bool) :=
  [[true, true, true, false], [true, true, false, true],
   [true, false, true, true], [false, true, true, true]]

theorem crown :
    reconstructed = (List.range 4).map
      (fun i => (List.range 4).map (cubeRow i)) := by
  decide

theorem rankOneBudget (base free coeff : Nat) (drop : base + 1 ≤ free)
    (relation : coeff ≤ 1) : base + coeff + 2 ≤ free + 2 := by
  omega

/-- For Grassmannian incidence, the shift cannot inflate a term when
r≥2 and d≥m−2, and is strictly negative on t<r when d>m−2. -/
theorem shift (m r d t : Nat) (h : 2 ≤ r) (p : m ≤ d + 2) :
    (r-t) * (m-r) ≤ (r-t) * d ∧
    (m < d + 2 → t < r → 0 < d → (r-t) * (m-r) < (r-t) * d) := by
  constructor
  · exact Nat.mul_le_mul_left _ (by omega)
  · intro h₁ h₂ h₃
    exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

/-- The loss in (9) is positive off the one-dimensional boundary.
With the stricter degree sum one has at least two off that boundary. -/
theorem defect (k : Nat) (hk : 2 ≤ k) : 2 ≤ k*(k-1) ∧ 2 ≤ k*k := by
  constructor
  · exact Nat.mul_le_mul hk (show 1 ≤ k-1 by omega)
  · exact Nat.mul_le_mul hk (show 1 ≤ k by omega)


/-- The lost directions in (4) pay for zero rows and parallel pairs. -/
theorem contraction (m r g z e : Nat) (hr : 2 ≤ r)
    (hc : g + z + e ≤ m) :
    (r - 1) * g + (z + e) ≤ (r - 1) * m := by
  have a := Nat.mul_le_mul_left (r - 1) (show g + (z + e) ≤ m by omega)
  have b := Nat.mul_le_mul_right (z + e) (show 1 ≤ r - 1 by omega)
  rw [Nat.mul_add] at a
  rw [Nat.one_mul] at b
  omega

theorem twiceProduct (a b : Nat) : 4*a*b ≤ (a+b)^2 := by
  rcases Nat.le_total a b with h|h
  · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le h
    subst b
    grind
  · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le h
    subst a
    grind

theorem middleProduct (m : Nat) :
    ((m+1)/2) * ((m+1) - (m+1)/2) = (m+1)^2 / 4 := by
  generalize (m+1) = n
  generalize h : n / 2 = a
  have hh : n = a + a ∨ n = a + a + 1 := by omega
  rcases hh with e|e
  · subst n
    rw [show a+a-a=a by omega]
    have ht : (a+a)^2 = 4*(a*a) := by grind
    omega
  · subst n
    rw [show a+a+1-a=a+1 by omega]
    have ht : (a+a+1)^2 = 4*(a*(a+1))+1 := by grind
    omega

theorem bestRank (m : Nat) (h : 3 ≤ m) :
    (∀ r, 2 ≤ r → r ≤ m → r * (m+1-r) ≤ (m+1)^2 / 4) ∧
    (∃ r, 2 ≤ r ∧ r ≤ m ∧ r * (m+1-r) = (m+1)^2 / 4) := by
  constructor
  · intro r _ hr
    have b := twiceProduct r (m+1-r)
    rw [show r + (m+1-r) = m+1 by omega, Nat.mul_assoc] at b
    omega
  · exact ⟨(m+1)/2, by omega, by omega, middleProduct m⟩

#print axioms contraction
#print axioms twiceProduct
#print axioms middleProduct
#print axioms bestRank

#print axioms packing
#print axioms cycleRectangle
#print axioms cycleBadRank
#print axioms perfectMatching
#print axioms repair
#print axioms crown
#print axioms rankOneBudget
#print axioms shift
#print axioms defect
end StudySparsity
