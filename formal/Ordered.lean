import Std

/- Ordered two-row patterns. A Bool represents a disagreement of the two
rows. Equal entries have already been omitted. The variable b is the next
required sign. A change of the stable order consumes that sign. -/
namespace StudyOrdered

def need (b x : Bool) : Bool := if x = b then !b else b

def flips (b : Bool) : List Bool → Nat
  | [] => 0
  | x :: xs => flips (need b x) xs + if x = b then 1 else 0

def ways (b : Bool) (h : Nat) : List Bool → Nat
  | [] => if h = 0 then 1 else 0
  | x :: xs =>
    match h with
    | 0 => 1
    | k+1 => ways b (k+1) xs + if x = b then ways (!b) k xs else 0

theorem next_need (b x : Bool) : need b x = !x := by
  cases b <;> cases x <;> rfl

theorem opposite (b : Bool) (xs : List Bool) : flips b xs ≤ flips (!b) xs + 1 := by
  cases xs with
  | nil => simp [flips]
  | cons x xs =>
    simp only [flips, next_need]
    split <;> split <;> omega

theorem permitted (xs : List Bool) (b : Bool) (h : Nat) :
    0 < ways b h xs ↔ h ≤ flips b xs := by
  induction xs generalizing b h with
  | nil => cases h <;> simp [ways, flips]
  | cons x xs ih =>
    cases h with
    | zero => simp [ways]
    | succ k =>
      have e := ih (!b) k
      have f := ih b (k+1)
      have g := opposite b xs
      by_cases h : x = b
      · simp only [ways, flips, need, ite_eq_left h]
        omega
      · simp only [ways, flips, need, ite_eq_right h]
        omega

theorem one_sign (b : Bool) (xs : List Bool) : flips b xs ≤ 2 * ways b 1 xs := by
  induction xs with
  | nil => simp [flips]
  | cons x xs ih =>
    have aux : ways (!b) 0 xs = 1 := by cases xs <;> rfl
    have g := opposite (!b) xs
    simp only [Bool.not_not] at g
    by_cases h : x = b
    · simp only [ways, flips, need, ite_eq_left h, aux, Nat.zero_add]
      omega
    · simp only [ways, flips, need, ite_eq_right h]
      omega

theorem flip_count (b : Bool) (xs : List Bool) (h : Nat) :
    flips b xs ≤ h + 2 * ways b (h+1) xs := by
  induction xs generalizing b h with
  | nil => simp [flips]
  | cons x xs ih =>
    cases h with
    | zero => simpa using one_sign b (x :: xs)
    | succ k =>
      by_cases h : x = b
      · have a := ih (!b) k
        simp only [ways, flips, need, ite_eq_left h]
        omega
      · have a := ih b (k+1)
        simp only [ways, flips, need, ite_eq_right h]
        omega

/- Inserting columns which are thresholds in the current order gives a
subsequence extension in which each inserted disagreement is silent. -/
inductive Silent : Bool → List Bool → List Bool → Prop
  | empty (b) : Silent b [] []
  | keep {b x xs ys} (rest : Silent (need b x) xs ys) : Silent b (x :: xs) (x :: ys)
  | insert {b x xs ys} (eq : x ≠ b) (rest : Silent b xs ys) : Silent b xs (x :: ys)

theorem silent_flips {b : Bool} {xs ys : List Bool} (M : Silent b xs ys) :
    flips b ys = flips b xs := by
  induction M with
  | empty => rfl
  | keep rest ih => simp only [flips, ih]
  | insert eq rest ih => simp [flips, need, eq, ih]

theorem silent_freeness {b : Bool} {xs ys : List Bool} (M : Silent b xs ys)
    (h : Nat) : ways b h xs = 0 ↔ ways b h ys = 0 := by
  have fx := permitted xs b h
  have fy := permitted ys b h
  rw [silent_flips M] at fy
  omega

#print axioms next_need
#print axioms opposite
#print axioms permitted
#print axioms one_sign
#print axioms flip_count
#print axioms silent_flips
#print axioms silent_freeness

/- The matched-pair test in §6. A damaged run of r groups has c*r−t
surviving positions. With fewer than q*(c−1)+1 hits, every run still
supplies its required length. The shortest run fails at that boundary. -/
theorem run_survives {q r c t : Nat} (h : q ≤ r) (hc : 1 ≤ c)
    (ht : t < q * (c - 1) + 1) : r ≤ r * c - t := by
  have d := Nat.mul_le_mul_right (c - 1) h
  have e : r * c = r * (c - 1) + r := by
    calc
      _ = r * ((c - 1) + 1) := by rw [Nat.sub_add_cancel hc]
      _ = _ := Nat.mul_succ r (c - 1)
  omega

theorem shortest_fails {q c : Nat} (hq : 1 ≤ q) (hc : 1 ≤ c) :
    q * c - (q * (c - 1) + 1) < q := by
  have e : q * c = q * (c - 1) + q := by
    calc
      _ = q * ((c - 1) + 1) := by rw [Nat.sub_add_cancel hc]
      _ = _ := Nat.mul_succ q (c - 1)
  omega

#print axioms run_survives
#print axioms shortest_fails

end StudyOrdered
