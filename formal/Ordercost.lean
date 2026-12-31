import Std
namespace StudyOrdercost

/- Folded support. A factor y may be attached for a fixed zero node.
   Rational versions of the polynomial sign and zero-set tests. -/
def residual (x : Rat) : List Rat → Rat
  | [] => 1
  | y :: ys => (x-y)^2 * residual x ys

theorem residual_pos (x : Rat) (xs : List Rat) (h : x ∉ xs) :
    0 < residual x xs := by
  induction xs with
  | nil => simp [residual] <;> grind
  | cons a l ih =>
    have hne : x ≠ a := by grind
    have tail : x ∉ l := by grind
    have hp := ih tail
    rw [residual]
    have hsq : 0 < (x-a)^2 := by
      by_cases hx : a < x
      · have hp : 0 < x-a := by grind
        have hn := Rat.mul_pos hp hp
        grind
      · have hp : 0 < a-x := by grind
        have hn := Rat.mul_pos hp hp
        grind
    exact Rat.mul_pos hsq hp

theorem residual_zero (x : Rat) (xs : List Rat) (h : x ∈ xs) :
    residual x xs = 0 := by
  induction xs with
  | nil => simp at h
  | cons a l ih =>
    rw [residual]
    by_cases hx : x = a
    · grind
    · have tail : x ∈ l := by grind
      have hz := ih tail
      grind

/- Three components against two. With σ²=v and the smaller model's
   squared mean equal to u, the two target even moments both equal 2/3. -/
theorem three_to_two (u v : Rat) (h : 3*(u+v)=2) :
    3*(3*(u^2+6*u*v+3*v^2)-2) = 2*(3-(3*u)^2) := by grind

/- A finite-sample version of the event likelihood transfer.
   Each pair is (baseline event mass, likelihood ratio). -/
def mass : List (Rat × Rat) → Rat
  | [] => 0
  | (w,_) :: l => w + mass l

def target : List (Rat × Rat) → Rat
  | [] => 0
  | (w,r) :: l => w*r + target l

def second : List (Rat × Rat) → Rat
  | [] => 0
  | (w,r) :: l => w*r*r + second l

theorem event_quadratic (a b : Rat) (l : List (Rat × Rat))
    (h : ∀ t ∈ l, 0 ≤ t.1) :
    0 ≤ a*a*mass l - 2*a*b*target l + b*b*second l := by
  induction l with
  | nil => simp [mass,target,second] <;> grind
  | cons t l ih =>
    obtain ⟨w,r⟩ := t
    have hw : 0 ≤ w := h (w,r) (by simp)
    have hl := ih (by grind)
    have hs : 0 ≤ (a-b*r)^2 := by
      by_cases hc : 0 ≤ a-b*r
      · have hn := Rat.mul_nonneg hc hc
        grind
      · have hp : 0 ≤ b*r-a := by grind
        have hn := Rat.mul_nonneg hp hp
        grind
    have hn := Rat.mul_nonneg hw hs
    rw [mass,target,second]
    grind

theorem event_bound (l : List (Rat × Rat)) (h : ∀ t ∈ l, 0 ≤ t.1)
    (hp : 0 < mass l) :
    target l * target l ≤ mass l * second l := by
  have hi := event_quadratic (target l) (mass l) l h
  apply Classical.byContradiction
  intro hf
  have hpos : 0 < target l * target l - mass l * second l := by grind
  have hc := Rat.mul_pos hp hpos
  grind

#print axioms residual_pos
#print axioms residual_zero
#print axioms three_to_two
#print axioms event_quadratic
#print axioms event_bound
end StudyOrdercost
