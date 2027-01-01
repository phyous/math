import Std
namespace StudyThermostat

/-- There is a row that separates each column from all later columns.
    The incident edge of a leaf other than the deleted vertex gives such a row. -/
inductive Strip {E R : Type} (a : E → R → Rat) : List E → Prop
  | nil : Strip a []
  | cons (e : E) {es : List E} (r : R) (hn : a e r ≠ 0)
      (hz : ∀ f ∈ es, a f r = 0) (hs : Strip a es) : Strip a (e :: es)

variable {E R : Type} (a : E → R → Rat) (coef : E → Rat)

def row (r : R) (es : List E) : Rat :=
  (es.map (fun e => a e r * coef e)).sum

theorem no_support (r : R) (es : List E)
    (hz : ∀ f ∈ es, a f r = 0) : row a coef r es = 0 := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    have h0 := hz e (by simp)
    have ht := ih (by intro f hf; exact hz f (by simp [hf]))
    change a e r * coef e + row a coef r es = 0
    rw [ht, h0]
    grind

theorem punctured_independence (es : List E) (hs : Strip a es)
    (equations : ∀ r, row a coef r es = 0) :
    ∀ e ∈ es, coef e = 0 := by
  induction hs with
  | nil => simp
  | @cons e es r hn hz _ ih =>
    have he := equations r
    change a e r * coef e + row a coef r es = 0 at he
    rw [no_support a coef r es hz] at he
    have hcoef : coef e = 0 := by
      exact (Rat.mul_eq_zero.mp (by grind : a e r * coef e = 0)).resolve_left hn
    have ht := ih (by
      intro s
      have h := equations s
      change a e s * coef e + row a coef s es = 0 at h
      rw [hcoef] at h
      grind)
    intro f hf
    rcases List.mem_cons.mp hf with h|h
    · rwa [h]
    · exact ht f h

/-- Sum of slopes for h and minus h, with the latter taken in reversed time. -/
theorem slope (z : Rat) : max z 0 - max (-z) 0 = z := by grind

/-- The new off-center coefficient after removing the singletons. -/
theorem disjoint_column (x : Rat) : x/3 - (x/2)/2 = x/12 := by grind

theorem incident_column (x : Rat) : x/2 - (x/2)/2 = x/4 := by grind

/-- A peak at one mask after substituting d for the disagreement count. -/
theorem hidden_peak (s d : Rat) (hd : d = 0 ∨ 1 ≤ d) :
    max (2*(s-d)-(2*s-1)) 0 = if d = 0 then 1 else 0 := by grind

/-- The two pair effects are the respective changes in slope when N is on. -/
theorem disjoint_blocks (b c m n p r z : Rat) :
    b+n+z+(c+p)+(m+r) - b = c+m+n+p+r+z := by grind

#print axioms no_support
#print axioms punctured_independence
#print axioms slope
#print axioms disjoint_column
#print axioms incident_column
#print axioms hidden_peak
#print axioms disjoint_blocks

end StudyThermostat
