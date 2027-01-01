import Std

namespace StudyOracle

/-- The first three moments before dividing by dimension. -/
def first : List Rat → Rat
  | [] => 0
  | x :: xs => x + first xs

def second : List Rat → Rat
  | [] => 0
  | x :: xs => x*x + second xs

def third : List Rat → Rat
  | [] => 0
  | x :: xs => x*x*x + third xs

theorem weighted_square (l : List Rat) (a b : Rat) (h : ∀ x ∈ l, 0 ≤ x) :
    0 ≤ first l*a*a - 2*second l*a*b + third l*b*b := by
  induction l with
  | nil => simp [first,second,third] <;> grind
  | cons x xs ih =>
    have hx := h x (by simp)
    have hi := ih (by grind)
    have hs : 0 ≤ (a-x*b)*(a-x*b) := by
      by_cases ht : 0 ≤ a-x*b
      · exact Rat.mul_nonneg ht ht
      · have ht' : 0 ≤ x*b-a := by grind
        have ht'' := Rat.mul_nonneg ht' ht'
        grind
    have hq := Rat.mul_nonneg hx hs
    simp only [first,second,third]
    grind

/-- The inequality used to control the weighted complement of the third moment. -/
theorem weighted_complement (l : List Rat) (h : ∀ x ∈ l, 0 ≤ x) (hp : 0 < first l) :
    (second l - third l)*first l ≤ (first l - second l)*second l := by
  have hw := weighted_square l (second l) (first l) h
  apply Classical.byContradiction
  intro hf
  have ht : 0 < (second l - third l)*first l - (first l - second l)*second l := by grind
  have hm := Rat.mul_pos hp ht
  grind

theorem normalized_signal (x z p q : Rat) (hx : x < 1) (hz : 0 < z)
    (h : 1 ≤ (1+x)*z) (hp : x*p ≥ (z+x-1)*q) (hq : 0 < q) :
    0 < 2*x*p+(1-2*x)*q := by
  have hh := Rat.mul_pos hz (show 0 < 1-x by grind)
  have hz' : 0 < 2*z-1 := by grind
  have hsq := Rat.mul_pos hz' hq
  grind

theorem normalized_noise (x z v : Rat) (hx : x < 1) (hz : 0 < z)
    (h : 1 ≤ (1+x)*z) (hv : x*v ≥ z*(z+x-1)) :
    0 < 2*x*v+(1-2*x)*z := by
  have hh := Rat.mul_pos hz (show 0 < 1-x by grind)
  have hz' : 0 < 2*z-1 := by grind
  have hsq := Rat.mul_pos hz' hz
  grind

theorem retuned_margin (c u v : Rat) (hc : 1 < 2*c) (hc' : c < 1)
    (hu : u ≤ 1) (hv : v*v ≤ 1-v) :
    0 < 1 - 2*(1-c)*u - (2*c-1)*v := by
  have hw : 0 < 1-v := by
    apply Classical.byContradiction
    intro hh
    have hh' : 0 < v := by grind
    have hh'' := Rat.mul_pos hh' hh'
    grind
  have ha := Rat.mul_nonneg (show 0 ≤ 1-c by grind) (show 0 ≤ 1-u by grind)
  have hb := Rat.mul_pos (show 0 < 2*c-1 by grind) hw
  grind

/-- Fourth-moment terms from two insertions versus the tuning integral. -/
def insert (p l a j b : Rat) : Rat :=
  2*p*l - 2*p*a*l - 3*p*(p+1)*j - p*b

theorem fourth_cancellation (l a j b : Rat) :
    insert 2 l a j b - insert 1 l a j b - (2*l-4*a*l-12*j-2*b) =
      2*a*l+b := by
  unfold insert
  grind

#print axioms weighted_square
#print axioms weighted_complement
#print axioms normalized_signal
#print axioms normalized_noise
#print axioms retuned_margin
#print axioms fourth_cancellation
end StudyOracle
