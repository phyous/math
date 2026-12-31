import Std

namespace StudyRemainder
open Lean.Grind Lean.Grind.OrderedRing

variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- c represents cos(t/2). These four cosine moments of any positive
   measure give a nonnegative integral by pointwise nonnegativity. -/
theorem fourFrequencies (c : R) (hc : -1 ≤ c) :
    0 ≤ 4 + 6*c + 4*(2*c*c - 1) + 2*(4*c*c*c - 3*c) := by
  have hs : 0 ≤ c*c := by
    by_cases hp : 0 ≤ c
    · exact mul_nonneg hp hp
    · have hn : 0 ≤ -c := by grind
      have u := mul_nonneg hn hn
      grind
  have h := mul_nonneg hs (show 0 ≤ 1+c by grind)
  grind

/- A finite form for any list of atoms, parameterized by mass and cosine. -/
def momentSum : List (R × R) → R
  | [] => 0
  | (w,c)::t => w*(4+6*c+4*(2*c*c-1)+2*(4*c*c*c-3*c)) + momentSum t

theorem positiveMomentSum (l : List (R × R))
    (h : ∀ u ∈ l, 0 ≤ u.1 ∧ -1 ≤ u.2) : 0 ≤ momentSum l := by
  induction l with
  | nil => simp [momentSum]
  | cons a t ih =>
    rcases a with ⟨w,c⟩
    have hf : 0 ≤ w ∧ -1 ≤ c := h (w,c) (by simp)
    have ht := ih (fun u hu => h u (by simp [hu]))
    have h0 := mul_nonneg hf.1 (fourFrequencies c hf.2)
    simp only [momentSum]
    grind

/- The four real parts in order, with the last at frequency 3/2. -/
theorem ruledOut (a b c d : R) (ha : a ≤ 2)
    (hb : 8*b ≤ -7) (hc : 8*c ≤ -7) (hd : 8*d ≤ 1) :
    4*a+6*b+4*c+2*d < 0 := by grind

/- Ratio error x = real or imaginary component is controlled by adding
   numerator and denominator first. This lemma checks the scalar budget. -/
theorem poleBudget (h e y : R) (he : 0 < e) (hh : 115*e ≤ h)
    (hu : 1024*e ≤ 1) (hy : h*y ≤ 13*e + 2*e*h) :
    8*y < 1 := by
  have hp : 0 ≤ h := by grind
  have gu := mul_nonneg hp (show 0 ≤ 1-1024*e by grind)
  by_cases hc : 8*y < 1
  · exact hc
  have g := mul_nonneg hp (show 0 ≤ 8*y-1 by grind)
  grind

#print axioms fourFrequencies
#print axioms positiveMomentSum
#print axioms ruledOut
#print axioms poleBudget

end StudyRemainder
