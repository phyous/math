import Std
namespace StudyLikelihood

/- In a nested chain, an endpoint is recorded as a pair
   (empirical sum, n times population average).
   Each allowance bounds the downward fluctuation of the decrement. -/
abbrev Step := Rat × Rat × Rat

def walk (x y : Rat) : List Step → Rat
  | [] => x-y
  | (dx, dy, _) :: xs => walk (x-dx) (y-dy) xs

def allowance : List Step → Rat
  | [] => 0
  | (_, _, b) :: xs => b + allowance xs

theorem upper_chain (x y : Rat) (xs : List Step)
    (h : ∀ t ∈ xs, t.2.1-t.1 ≤ t.2.2) :
    walk x y xs ≤ x-y + allowance xs := by
  induction xs generalizing x y with
  | nil => simp [walk, allowance] <;> grind
  | cons t xs ih =>
    obtain ⟨dx,dy,b⟩ := t
    have head : dy-dx ≤ b := h (dx,dy,b) (by simp)
    have tail := ih (x-dx) (y-dy) (by grind)
    rw [walk, allowance]
    grind

/- The square in the cross integral has center
   (1+δ)(m+j)/(2δ). Multiply its exponent by 8δ. -/
def shifted (d m j x : Rat) : Rat :=
  -4*d^2*x^2 + 4*d*(1+d)*(m+j)*x - 2*d*(1+d)*(m^2+j^2)

theorem square_completion (d m j x : Rat) :
    shifted d m j x =
    -(2*d*x-(1+d)*(m+j))^2 + (1+d)^2*(m+j)^2 -
       2*d*(1+d)*(m^2+j^2) := by
  unfold shifted
  grind

def peak (d m j : Rat) : Rat :=
  (1+d)^2*(m+j)^2-2*d*(1+d)*(m^2+j^2)

theorem overlap_gap (d m j : Rat) :
    peak d m m + peak d j j - 2*peak d m j =
      2*(1+d)^2*(m-j)^2 := by
  unfold peak
  grind

/- Each summand (x,loss) certifies the scalar lower comparison
   loss ≥ x-x². In the application x=z Y_i/(4 sqrt n). -/
def aggregate : List (Rat × Rat) → Rat × Rat × Rat
  | [] => (0,0,0)
  | (x,l) :: xs =>
    let w := aggregate xs
    (x+w.1, x*x+w.2.1, l+w.2.2)

theorem lower_sum (xs : List (Rat × Rat))
    (h : ∀ t ∈ xs, t.1-t.1*t.1 ≤ t.2) :
    (aggregate xs).1 - (aggregate xs).2.1 ≤ (aggregate xs).2.2 := by
  induction xs with
  | nil => simp [aggregate] <;> grind
  | cons t xs ih =>
    obtain ⟨x,l⟩ := t
    have head : x-x*x ≤ l := h (x,l) (by simp)
    have tail := ih (by grind)
    simp only [aggregate]
    grind

theorem rare_component_gain (xs : List (Rat × Rat)) (b : Rat)
    (h : ∀ t ∈ xs, t.1-t.1*t.1 ≤ t.2)
    (positive : b ≤ 64*(aggregate xs).1)
    (small : 128*(aggregate xs).2.1 ≤ b) :
    b ≤ 128*(aggregate xs).2.2 := by
  have total := lower_sum xs h
  grind

#print axioms upper_chain
#print axioms square_completion
#print axioms overlap_gap
#print axioms lower_sum
#print axioms rare_component_gain
end StudyLikelihood
