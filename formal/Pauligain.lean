import Std
namespace StudyPauligain

/-- The order-two alternatives in (10). Here x and y are the two
    cycle deficits, w the total inverse-Gram path length. -/
theorem leading_defects (x y w : Nat)
    (distinct_reg : 1 ≤ y)
    (same : w = 0 → x = y)
    (parity : (x+y+w)%2 = 0)
    (small : x+y+w < 4) :
    (x = 1 ∧ y = 1 ∧ w = 0) ∨ (x = 0 ∧ y = 1 ∧ w = 1) := by
  omega

/-- At deficit one a cycle with one or more copies of each label
    has exactly those four letters. u counts excess letters outside it. -/
theorem distinguished_cycle (a b c d u : Nat)
    (ha : a > 0) (hb : b > 0) (hc : c > 0) (hd : d > 0)
    (budget : a+b+c+d+u ≤ 4) :
    a = 1 ∧ b = 1 ∧ c = 1 ∧ d = 1 ∧ u = 0 := by
  omega

def oddProduct : Nat → Nat
  | 0 => 1
  | k+1 => (2*k+1)*oddProduct k

def factorial : Nat → Nat
  | 0 => 1
  | k+1 => (k+1)*factorial k

/-- The double-factorial estimate underlying the tail in (23). -/
theorem tail_ratio (k : Nat) : oddProduct k ≤ 2^k*factorial k := by
  induction k with
  | zero => decide
  | succ n ih =>
    have h := Nat.mul_le_mul (show 2*n+1 ≤ 2*(n+1) by omega) ih
    rw [oddProduct, factorial, Nat.pow_succ]
    exact Nat.le_trans h (Nat.le_of_eq (by grind))

theorem fourth_remainder (z : Rat) (hz : 0 ≤ z) :
    (z-1)^4 ≤ z^4 - 4*z + 3 := by
  have h : 0 ≤ (z-1)*(z-1) := by
    by_cases he : 1 ≤ z
    · exact Rat.mul_nonneg (by grind) (by grind)
    · have h := Rat.mul_nonneg (show 0 ≤ 1-z by grind) (show 0 ≤ 1-z by grind)
      grind
  have hl := Rat.mul_nonneg (show 0 ≤ 4*z+2 by grind) h
  grind

def largeMass (e : Rat) : List Rat → Rat
  | [] => 0
  | x::xs => (if 4*x*x > e*e then x*x else 0) + largeMass e xs

def fourthMass : List Rat → Rat
  | [] => 0
  | x::xs => x^4 + fourthMass xs

/-- The finite spectral trimming inequality in (17). -/
theorem trim (e : Rat) (xs : List Rat) :
    e*e*largeMass e xs ≤ 4*fourthMass xs := by
  induction xs with
  | nil => simp [largeMass,fourthMass]
  | cons x xs ih =>
    have hs : 0 ≤ x*x := by
      by_cases he : 0 ≤ x
      · exact Rat.mul_nonneg he he
      · have h := Rat.mul_nonneg (show 0 ≤ -x by grind) (show 0 ≤ -x by grind)
        grind
    rw [largeMass, fourthMass]
    split
    · have hh := Rat.mul_nonneg hs (show 0 ≤ 4*x*x-e*e by grind)
      grind
    · have hh := Rat.mul_nonneg hs hs
      grind

/-- Loss in (22) survives an operator error of e on each alternative. -/
theorem separated_pair (u v a b e : Rat)
    (h1 : 5*e ≤ 2*(u-v)) (h2 : u-a ≤ e) (h3 : b-v ≤ e) :
    e ≤ 2*(a-b) := by
  grind

def weighted (items : List (Nat × Rat)) (v : Nat → Rat) : Rat :=
  match items with
  | [] => 0
  | (n,t)::xs => t*v n + weighted xs v

theorem weighted_scale (items : List (Nat × Rat)) (v : Nat → Rat) (a : Rat) :
    weighted items (fun i => a*v i) = a*weighted items v := by
  induction items with
  | nil => simp [weighted]
  | cons p xs ih =>
    cases p
    rw [weighted, weighted, ih]
    grind

/-- One centered factor is enough to remove a shared leading term in
    the partial marginal expansion. b(i) is the odd Gaussian moment. -/
theorem centered_four (items : List (Nat × Rat)) (b : Nat → Rat) (a : Rat)
    (kernel : Nat → Nat → Nat → Nat → Rat)
    (shape : ∀ i j k l, kernel i j k l = a*b i*b j*b k*b l)
    (center : weighted items b = 0) :
    weighted items (fun i => weighted items (fun j =>
      weighted items (fun k => weighted items (kernel i j k)))) = 0 := by
  have hz : ∀ i j k, weighted items (kernel i j k) = 0 := by
    intro i j k
    rw [show kernel i j k = fun l => a*b i*b j*b k*b l from funext (shape i j k)]
    rw [weighted_scale, center, Rat.mul_zero]
  have h0 : weighted items (fun _ => 0) = 0 := by
    clear center hz
    induction items with
    | nil => rfl
    | cons p xs ih =>
      cases p
      rw [weighted, Rat.mul_zero, ih, Rat.zero_add]
  simp only [hz, h0]


#print axioms weighted_scale
#print axioms centered_four
#print axioms leading_defects
#print axioms distinguished_cycle
#print axioms tail_ratio
#print axioms fourth_remainder
#print axioms trim
#print axioms separated_pair
end StudyPauligain
