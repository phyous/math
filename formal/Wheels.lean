import Std
namespace StudyWheels

/- Dot products over arbitrary finite lists of intermediate states.
   These sums use rational transition probabilities. -/
def dot {B : Type} (bs : List B) (x y : B → Rat) : Rat :=
  match bs with
  | [] => 0
  | b :: tail => x b * y b + dot tail x y

theorem dotBound {B : Type} (bs : List B) (x y u v : B → Rat)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (xu : ∀ i, x i ≤ u i) (yv : ∀ i, y i ≤ v i) :
    0 ≤ dot bs x y ∧ dot bs x y ≤ dot bs u v := by
  induction bs with
  | nil => simp [dot]
  | cons b bs ih =>
    have x0 := hx b
    have y0 := hy b
    have xl := xu b
    have yl := yv b
    have l := Rat.mul_nonneg x0 y0
    have r := Rat.mul_le_mul_of_nonneg_right xl y0
    have t := Rat.mul_le_mul_of_nonneg_left yl (show 0 ≤ u b by grind)
    simp only [dot]
    grind

/- Rectangular transition products, including the final factor closing a path. -/
inductive Walk : {A B : Type} → (A → B → Rat) → (A → B → Rat) → Prop where
  | step {A B : Type} {x u : A → B → Rat} :
     (∀ a b, 0 ≤ x a b) → (∀ a b, x a b ≤ u a b) → Walk x u
  | join {A B C : Type} (bs : List B)
     {x u : A → B → Rat} {y v : B → C → Rat} :
     Walk x u → Walk y v →
     Walk (fun a c => dot bs (x a) (fun b => y b c))
          (fun a c => dot bs (u a) (fun b => v b c))

theorem majorant {A B : Type} {x u : A → B → Rat} (w : Walk x u) :
    ∀ a b, 0 ≤ x a b ∧ x a b ≤ u a b := by
  induction w with
  | step hx hu => exact fun a b => ⟨hx a b, hu a b⟩
  | join bs _ _ l r =>
    intro a c
    exact dotBound bs _ _ _ _ (fun b => (l a b).1) (fun b => (r b c).1)
      (fun b => (l a b).2) (fun b => (r b c).2)

theorem traceBound {A : Type} {x u : A → A → Rat}
    (w : Walk x u) (states : List A) :
    (states.map (fun a => x a a)).sum ≤ (states.map (fun a => u a a)).sum := by
  induction states with
  | nil => simp
  | cons a l ih =>
    simp only [List.map_cons, List.sum_cons]
    have h := (majorant w a a).2
    grind

/- In units of 12, one common degree on a six-face wheel is
   charged no more than the sum of the separate maxima. -/
theorem wheelSplit (D t : Int) (s : List (Int × Int)) (len : s.length = 6)
    (fee : ∀ p ∈ s, 2*t*(D-t)-6*t*p.1 ≤ p.2) :
    12*(t*(D-t))-6*t*(s.map Prod.fst).sum ≤ (s.map Prod.snd).sum := by
  have aux (l : List (Int × Int))
      (h : ∀ p ∈ l, 2*t*(D-t)-6*t*p.1 ≤ p.2) :
      2*t*(D-t)*(l.length:Int)-6*t*(l.map Prod.fst).sum ≤ (l.map Prod.snd).sum := by
    induction l with
    | nil => simp
    | cons a l ih =>
      have x := h a (by simp)
      have y := ih (by intro p hp; exact h p (by simp [hp]))
      simp only [List.length_cons, List.map_cons, List.sum_cons, Int.natCast_add]
      grind
  have z := aux s fee
  rw [len] at z
  grind

/- A positive weighted average of integer savings forces an entire
   unit of savings for some row, regardless of the denominator. -/
theorem selectSide (s : List (Nat × Int)) (gain : Int)
    (works : gain * ((s.map Prod.fst).sum : Int) <
      (s.map (fun t => (t.1 : Int) * t.2)).sum) :
    ∃ t ∈ s, gain + 1 ≤ t.2 := by
  induction s with
  | nil => simp at works
  | cons a l ih =>
    by_cases h : gain + 1 ≤ a.2
    · exact ⟨a,by simp,h⟩
    · have low := Int.mul_le_mul_of_nonneg_left (show a.2 ≤ gain by omega)
        (Int.natCast_nonneg a.1)
      simp only [List.map_cons, List.sum_cons, Int.natCast_add, Int.mul_add] at works
      rw [Int.mul_comm gain (a.1:Int)] at works
      obtain ⟨t,k,g⟩ := ih (by omega)
      exact ⟨t, by simp [k],g⟩

theorem vMinimum (w v : Int) (pos : 0 ≤ v) (ok : 0 ≤ w+v) :
    let a := max 0 (-w)
    a*(2*w+a-1) ≤ v*(2*w+v-1) := by
  intro a
  by_cases h : a = v
  · simp only [h, Int.le_refl]
  have av : a < v := by unfold a at *; omega
  have ap : 0 ≤ w+a := by unfold a; omega
  have z := Int.mul_nonneg (show 0 ≤ v-a by omega) (show 0 ≤ 2*w+v+a-1 by omega)
  grind

theorem diagonal (r : Int) :
    44*r*(r+1)-12*(2*r)*(2*r+1) = 4*r*(5-r) := by grind

#print axioms dotBound
#print axioms majorant
#print axioms traceBound
#print axioms wheelSplit
#print axioms selectSide
#print axioms vMinimum
#print axioms diagonal
end StudyWheels
