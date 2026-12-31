import Std

namespace StudySquare
open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- Product estimate at the first cut. w is lambda plus remaining work. -/
theorem prefixProduct (l L b U V w : R) (hl : 0 ≤ l)
    (hv : 0 ≤ V) (hw : 0 ≤ w)
    (hu : U ≤ l + w) (hs : V ≤ L + w) (ht : V ≤ b) :
    U*V ≤ l*L + (l+b)*w := by
  have h₁ := mul_nonneg hv (show 0 ≤ l+w-U by grind)
  have h₂ := mul_nonneg hl (show 0 ≤ L+w-V by grind)
  have h₃ := mul_nonneg hw (show 0 ≤ b-V by grind)
  grind

/- N is the total deficit. L, H are the deficits on each early strip
   and Z is their overlap. A, B are the two parts of early work. -/
theorem twoStrips (m S l h N L H Z A B P Q : R)
    (first : l*S*(m-Q)-S*A ≤ L)
    (second : h*S*(m-P)-S*B ≤ H)
    (overlap : Z ≤ l*h*m) (unite : L+H-Z ≤ N) :
    l*S*(m-Q)+h*S*(m-P)-S*(A+B)-l*h*m ≤ N := by
  grind

/- An early job covers all late idle time of its partner machine.
   E and B are early A work and all B work of the machine. -/
theorem lateCover (E B S t z e : R) (he : e=0 ∨ (e=E-(1+t) ∧ 0 ≤ e))
    (load : E+B ≤ S+1) (cover : S-B-t ≤ z) :
    e*e ≤ e*z := by
  rcases he with he | ⟨he,hpos⟩
  · rw [he]
    grind
  · have p := mul_nonneg hpos (show 0 ≤ z-e by grind)
    grind

/- Loss term in the common-machine count, scaled by 1000.
   P is prior A work and F is future A duration. -/
theorem commonLoss (P F b a T : R) (hf : 0 ≤ F) (hb : 0 ≤ b)
    (cut : a+F = b) (total : 1000*T ≤ 171*b*b)
    (future : 1000*P + 295*b*F ≤ 1000*T) :
    1000*P ≤ 171*b*a := by
  have k : F=b-a := by grind
  rw [k] at future hf
  have hf' := mul_nonneg hf hb
  grind

/- Supporting-line inequality for the reciprocal square, after clearing
   denominators. x is the current denominator and y its weighted mean.
   Summing the tangent minorants gives the Jensen step in (8). -/
theorem reciprocalTangent (x y : R) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (3*y - 2*x)*x*x ≤ y*y*y := by
  have sq : 0 ≤ (x-y)*(x-y) := by
    by_cases h : 0 ≤ x-y
    · exact mul_nonneg h h
    · have k : 0 ≤ y-x := by grind
      have p := mul_nonneg k k
      grind
  have q := mul_nonneg sq (show 0 ≤ 2*x+y by grind)
  grind

/- Cross work in the last step, one job at a time. -/
theorem earlyLate (S t d f z : R) (hf : 0 ≤ f)
    (early : d ≤ t) (late : z+f+t=S) :
    S*d - t*(d+f) ≤ d*z := by
  rw [← late]
  have k := mul_nonneg hf (show 0 ≤ t-d by grind)
  grind

/- Eliminate idle-time sums using the load equations. -/
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem jobBalance (S t m b A gap d f : R)
    (early : 100*d = (100*(m-1)-82*b)*t)
    (allIdle : d+f=A-S-(m-1)+gap) :
    100*(S*d-t*(d+f)) =
      t*(S*(100*m-82*b)+100*(m-1)-100*A-100*gap) := by
  grind

#print axioms prefixProduct
#print axioms twoStrips
#print axioms lateCover
#print axioms commonLoss
#print axioms reciprocalTangent
#print axioms earlyLate
#print axioms jobBalance
end StudySquare
