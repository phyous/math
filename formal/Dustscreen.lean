import Std
namespace StudyDustscreen

/- At any channel a cloud sum x and nuisance n attaining r
give the same measurement for opposite hidden signals. -/
theorem hidden {R : Type} [Lean.Grind.CommRing R] (r x n : R)
    (h : x+n=r) : (-r+x+n = 0) ∧ (r-x-n=0) := by grind

/- At least one possible sign incurs error at least r. -/
theorem ambiguous (x r : Rat) : r ≤ x+r ∨ r ≤ r-x := by grind

theorem unitGain {R : Type} [Lean.Grind.CommRing R]
    (a b c d f g h j s : R) (unit : a+b+c+d=1) :
    a*(s+f)+b*(s+g)+c*(s+h)+d*(s+j)-s = a*f+b*g+c*h+d*j := by grind

/- Bound on the second derivative in unit-scaled reciprocal temperature.
The frequency scale h*353GHz/k is at most 17 K. -/
theorem curvature :
    (5:Rat)/4*17^2*(1/15-1/25)^2 < 26/100 := by decide +kernel

theorem linearBound {R : Type} [Lean.Grind.CommRing R] (u : R) :
    1-4*u*(1-u)=(2*u-1)^2 := by grind

#print axioms hidden
#print axioms ambiguous
#print axioms unitGain
#print axioms curvature
#print axioms linearBound
end StudyDustscreen
