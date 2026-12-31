import Std

/-!
The bounds in the manuscript use Z = P₂(cos θ). A finite row is a list
of rational (weight,Z) pairs. The corrections change the effective rate,
but the same two bounds apply after the change.
-/
namespace StudyScatter
open Lean.Grind

theorem substitution {R : Type} [CommRing R] (x : R) :
    9*(35*x^4-30*x^2+3) = 35*(3*x^2-1)^2-20*(3*x^2-1)-28 := by grind

theorem discrepancy {R : Type} [CommRing R] (x : R) :
    77*(3*x^2-1)*(35*x^4-30*x^2+3) =
    176*(3*x^2-1)+40*(35*x^4-30*x^2+3)+
    35*(231*x^6-315*x^4+105*x^2-5) := by grind

abbrev Row := List (Rat × Rat)

def average : Row → (Rat → Rat) → Rat
  | [], _ => 0
  | (w,z)::xs, f => w*f z + average xs f

theorem variance (xs : Row) (t : Rat)
    (h : ∀ e ∈ xs, 0 ≤ e.1) :
    0 ≤ average xs (fun z => z^2) - 2*t*average xs id + t^2*average xs (fun _ => 1) := by
  induction xs with
  | nil => simp [average]; grind
  | cons e xs ih =>
    rcases e with ⟨w,z⟩
    have hw : 0 ≤ w := h (w,z) (by simp)
    have hv : 0 ≤ (z-t)^2 := by
      by_cases ht : z ≤ t
      · have hh : 0 ≤ t-z := by grind
        have := Rat.mul_nonneg hh hh
        grind
      · have hh : 0 ≤ z-t := by grind
        have := Rat.mul_nonneg hh hh
        grind
    have hz := Rat.mul_nonneg hw hv
    have hi := ih (by intro p hp; exact h p (by simp [hp]))
    simp only [average,id]
    grind

theorem endpoint (xs : Row)
    (h : ∀ e ∈ xs, 0 ≤ e.1 ∧ -1 ≤ 2*e.2 ∧ e.2 ≤ 1) :
    2*average xs (fun z => z^2) ≤ average xs (fun _ => 1)+average xs id := by
  induction xs with
  | nil => simp [average]; grind
  | cons e xs ih =>
    rcases e with ⟨w,z⟩
    have a : 0 ≤ w ∧ -1 ≤ 2*z ∧ z ≤ 1 := h (w,z) (by simp)
    have hz := Rat.mul_nonneg a.1 (Rat.mul_nonneg
        (show 0 ≤ 1-z by grind) (show 0 ≤ 1+2*z by grind))
    have hi := ih (by intro p hp; exact h p (by simp [hp]))
    simp only [average,id]
    grind

theorem rowBounds (xs : Row) (t r : Rat)
    (h : ∀ e ∈ xs, 0 ≤ e.1 ∧ -1 ≤ 2*e.2 ∧ e.2 ≤ 1)
    (mass : average xs (fun _ => 1) = 1)
    (stress : average xs id = t)
    (quartic : 18*(1-(1-t)*r) = 35*average xs (fun z => z^2)-10*t-7) :
    5*(1-t) ≤ 12*(1-t)*r ∧ 18*(1-t)*r ≤ (1-t)*(25+35*t) := by
  have h1 := variance xs t (by intro e he; exact (h e he).1)
  have h2 := endpoint xs h
  rw [mass,stress] at h1 h2
  grind

-- A dual bound against any nonnegative orbit allocation. The two costs
-- on the free column agree, so this column is omitted from the list.
def value : List (Rat × Rat × Rat) → Bool → Rat
  | [], _ => 0
  | (x,a,b)::xs, dual => x*(if dual then a else b) + value xs dual

theorem dualBound (xs : List (Rat × Rat × Rat))
    (h : ∀ e ∈ xs, 0 ≤ e.1 ∧ e.2.1 ≤ e.2.2) :
    value xs true ≤ value xs false := by
  induction xs with
  | nil => simp [value]
  | cons e xs ih =>
    rcases e with ⟨x,a,b⟩
    have hx : 0 ≤ x ∧ a ≤ b := h (x,a,b) (by simp)
    have hp := Rat.mul_nonneg hx.1 (show 0 ≤ b-a by grind)
    have hi := ih (by intro p hmem; exact h p (by simp [hmem]))
    simp [value]
    grind

-- The two pieces for shell 13 compared to the upper bound in z.
theorem rise {R : Type} [CommRing R] (z : R) :
    18*(1+z)*(563+732*z)-441*(25+60*z) = 9*(244*z-99)*(6*z+1) := by grind
theorem plateau {R : Type} [CommRing R] (z : R) :
    18*(1+z)*197-75*(25+60*z) = 3*(557-318*z) := by grind

#print axioms rise
#print axioms plateau
#print axioms substitution
#print axioms discrepancy
#print axioms variance
#print axioms endpoint
#print axioms rowBounds
#print axioms dualBound

end StudyScatter
