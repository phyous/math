import Std

namespace StudyLocality

/-- A search tree for the cut between labels j and j+1.
The leaf records its answer and the final chosen label. -/
inductive Tree where
  | leaf (answer last : Nat)
  | node (pivot : Nat) (left right : Tree)

def answer (j : Nat) : Tree → Nat
  | .leaf a _ => a
  | .node p l r => if j < p then answer j l else answer j r

def steps (j : Nat) : Tree → Nat
  | .leaf _ _ => 1
  | .node p l r => 1 + (if j < p then steps j l else steps j r)

def free (j p : Nat) : Nat := if p = j ∨ p = j+1 then 1 else 0

def hits (j : Nat) : Tree → Nat
  | .leaf _ v => free j v
  | .node p l r => free j p + (if j < p then hits j l else hits j r)

/-- Every comparison not at either endpoint costs one. -/
def cost (j : Nat) : Tree → Nat
  | .leaf _ v => 1 - free j v
  | .node p l r => (1-free j p) + (if j < p then cost j l else cost j r)

def Works (t : Tree) (a b h : Nat) : Prop :=
  ∀ j, a ≤ j → j < b → answer j t = j ∧ cost j t ≤ h

theorem count (t : Tree) (j : Nat) :
    cost j t + hits j t = steps j t := by
  induction t with
  | leaf a v =>
    simp only [cost, hits, steps, free]
    split <;> omega
  | node p l r il ir =>
    simp only [cost, hits, steps, free]
    split <;> split <;> omega

/-- A terminal goal of k sites on a path of at most d choices
    gives at least k choices at the endpoints of its cut. -/
theorem budget {a b d k : Nat} (t : Tree)
    (h : ∀ j, a ≤ j → j < b →
      answer j t = j ∧ k ≤ hits j t ∧ steps j t ≤ d) :
    Works t a b (d-k) := by
  intro j ja jb
  obtain ⟨ha,hk,hd⟩ := h j ja jb
  have := count t j
  exact ⟨ha,by omega⟩

/-- Comparison pivots may be repeated or fall outside the interval.
No restriction on tree height or balance is used. -/
theorem interval (t : Tree) (a b h : Nat) (ok : Works t a b h) :
    b+2 ≤ a + 4 * 2^h := by
  have pos : 1 ≤ 2^h := Nat.one_le_two_pow
  induction t generalizing a b h with
  | leaf ans v =>
    by_cases q : a+1 < b
    · have u := (ok a (by omega) (by omega)).1
      have w := (ok (a+1) (by omega) q).1
      simp only [answer] at u w
      omega
    · omega
  | node p l r il ir =>
    by_cases pa : p ≤ a
    · apply ir a b h
      all_goals try assumption
      intro j ja jb
      have := ok j ja jb
      simp only [answer,cost,ite_eq_right (show ¬j<p by omega)] at this
      exact ⟨this.1,by omega⟩
    by_cases pb : b ≤ p
    · apply il a b h
      all_goals try assumption
      intro j ja jb
      have := ok j ja jb
      simp only [answer,cost,ite_eq_left (show j<p by omega)] at this
      exact ⟨this.1,by omega⟩
    cases h with
    | zero =>
      have bound : ∀ j, a ≤ j → j < b → p = j ∨ p = j+1 := by
        intro j ja jb
        have := (ok j ja jb).2
        simp only [cost,free] at this
        split at this <;> omega
      have left := bound a (by omega) (by omega)
      have right := bound (b-1) (by omega) (by omega)
      simp only [Nat.pow_zero]
      omega
    | succ n =>
      have left : Works l a (p-1) n := by
        intro j ja jp
        have := ok j ja (by omega)
        simp only [answer,cost,free,ite_eq_left (show j<p by omega),
          ite_eq_right (show ¬(p = j ∨ p = j+1) by omega)] at this
        exact ⟨this.1, by omega⟩
      have right : Works r (p+1) b n := by
        intro j jp jb
        have := ok j (by omega) jb
        simp only [answer,cost,free,ite_eq_right (show ¬j<p by omega),
          ite_eq_right (show ¬(p = j ∨ p = j+1) by omega)] at this
        exact ⟨this.1, by omega⟩
      have lo := il a (p-1) n left Nat.one_le_two_pow
      have hi := ir (p+1) b n right Nat.one_le_two_pow
      rw [Nat.pow_succ]
      omega

theorem radius (l r : Tree) (b h : Nat)
    (ok : Works (.node 0 l r) 0 b h) : b+1 ≤ 2 * 2^h := by
  have tail : ∀ j, 1 ≤ j → j < b → answer j r = j ∧ 1+cost j r ≤ h := by
    intro j hj hb
    have t := ok j (by omega) hb
    simpa only [answer,cost,free,ite_eq_right (show ¬j<0 by omega),
      ite_eq_right (show ¬(0 = j ∨ 0 = j+1) by omega), Nat.sub_zero] using t
  cases h with
  | zero =>
    by_cases g : 1 < b
    · have := tail 1 (by omega) g
      omega
    · simp only [Nat.pow_zero]
      omega
  | succ n =>
    have rem : Works r 1 b n := by
      intro j ja jb
      have := tail j ja jb
      exact ⟨this.1,by omega⟩
    have := interval r 1 b n rem
    rw [Nat.pow_succ]
    omega

/-- Dyadic subdivision before the two extreme leaves are removed. -/
def complete (a : Nat) : Nat → Tree
  | 0 => .leaf a a
  | n+1 => .node (a+2^n) (complete a n) (complete (a+2^n) n)

theorem complete_cost (n a j : Nat) (ja : a ≤ j) (jb : j < a+2^n) :
    answer j (complete a n) = j ∧
    cost j (complete a n) + (if a<j then 1 else 0)
      + (if j+1<a+2^n then 1 else 0) = n := by
  induction n generalizing a with
  | zero =>
    simp only [Nat.pow_zero] at jb
    have : j = a := by omega
    subst j
    simp [complete, answer, cost, free]
  | succ n ih =>
    rw [Nat.pow_succ] at jb ⊢
    simp only [complete, answer, cost]
    by_cases p : j < a+2^n
    · have h := ih a ja p
      simp only [ite_eq_left p,free]
      grind
    · have h := ih (a+2^n) (by omega) (by omega)
      simp only [ite_eq_right p,free]
      grind

theorem interval_tight (h : Nat) :
    Works (complete 0 (h+2)) 1 (2^(h+2)-1) h := by
  intro j ja jb
  have u := complete_cost (h+2) 0 j (by omega) (by omega)
  grind

theorem radius_tight (h : Nat) :
    Works (.node 0 (.leaf 0 0) (complete 0 (h+1))) 0 (2^(h+1)-1) h := by
  intro j ja jb
  have u := complete_cost (h+1) 0 j ja (by omega)
  simp only [answer,cost,free,ite_eq_right (show ¬j<0 by omega)]
  grind

/-- Completing the square in the one-step support bound. -/
theorem overlap (n s : Int) : s*(n+2-s) ≤ (n+2)^2/4 := by
  have h : 0 ≤ (n+2-2*s)*(n+2-2*s) := by
    by_cases p : 0 ≤ n+2-2*s
    · exact Int.mul_nonneg p p
    · have q := Int.mul_nonneg (show 0 ≤ -(n+2-2*s) by omega)
        (show 0 ≤ -(n+2-2*s) by omega)
      grind
  have k : 4*(s*(n+2-s)) ≤ (n+2)^2 := by grind
  omega

theorem attain (s : Int) : ((2*s-1)+2)^2/4 = s+s^2 := by
  have h : ((2*s-1)+2)^2 = 4*(s+s^2)+1 := by grind
  omega

theorem continue_labels (s : Int) (h : 3 ≤ s) :
    2 * (s*(s-1)) ≥ s + s^2 := by
  have := Int.mul_nonneg (show 0 ≤ s by omega) (show 0 ≤ s-3 by omega)
  grind

#print axioms count
#print axioms budget
#print axioms interval
#print axioms radius
#print axioms complete_cost
#print axioms interval_tight
#print axioms radius_tight
#print axioms overlap
#print axioms attain
#print axioms continue_labels


/-- The four-site construction keeps s(n-s+1) private marked sites. -/
def grow (n : Nat) := (n/2) * (n-n/2+1)

theorem four_growth (n : Nat) (hn : 2 ≤ n) : n*n ≤ 4*grow n := by
  unfold grow
  have h : n = n/2+n/2 ∨ n = n/2+n/2+1 := by omega
  rcases h with q | q
  · have p : n-n/2 = n/2 := by omega
    have eq : 4 * ((n / 2) * (n - n / 2 + 1)) = n * n + 4 * (n / 2) := by grind
    omega
  · have p : n-n/2 = n/2+1 := by omega
    have eq : 4 * ((n / 2) * (n - n / 2 + 1)) + 1 = n * n + 4 * (n / 2) := by grind
    omega

def growth (n : Nat) : Nat → Nat
  | 0 => n
  | i+1 => grow (growth n i)

theorem successive_squares (n a i : Nat) (h : 4*a ≤ n) (ha : 1 ≤ a) :
    4 * a^(2^i) ≤ growth n i := by
  induction i with
  | zero => simpa [growth] using h
  | succ i ih =>
    have u := Nat.mul_le_mul ih ih
    have lower : 1 ≤ a^(2^i) := Nat.one_le_pow _ _ ha
    have v := four_growth (growth n i) (by omega)
    simp only [growth, Nat.pow_succ 2 i, Nat.pow_mul, Nat.pow_two]
    have w : 4 * (4 * (a^(2^i) * a^(2^i))) ≤ 4 * grow (growth n i) := by
      calc
        _ = (4*a^(2^i))*(4*a^(2^i)) := by grind
        _ ≤ _ := Nat.le_trans u v
    omega

#print axioms four_growth
#print axioms successive_squares

end StudyLocality
