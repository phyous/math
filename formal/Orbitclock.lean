import Std

namespace StudyOrbitclock

/- Eliminating the unknown additive distance produces the Laurent
   polynomial relation used before Ax's theorem. -/
theorem distanceElimination {R : Type} [Lean.Grind.CommRing R]
    (d f a c : R) (h : f = a*d+c) :
    (f^2-a^2*d^2-c^2)^2-4*a^2*c^2*d^2 = 0 := by grind

/- Frequency-independent square factors never remove a single simple
   pole. After clearing numerator and denominator the orders disagree. -/
theorem simplePole (m n : Nat) : 2*m+1 ≠ 2*n := by omega

/- Mean-subtracted anomaly derivative extremum ratios. -/
theorem extremumRatios {R : Type} [Lean.Grind.CommRing R] (e f : R) :
    (1+e)*(1-f)-(1+f)*(1-e) = 2*(e-f) ∧
    (1+e)*(1+f)-(1-e)*(1-f) = 2*(e+f) := by grind

/- Coefficients of cos(E)^2, cos(E), 1 after the anomaly is common.
   D is the squared-size mismatch. X is the height difference
   coefficient, including the 2h prefactor. -/
theorem gainElimination {R : Type} [Lean.Grind.CommRing R]
    (D X s k e : R) (sq : D*e^2 = 0) (lin : -2*D*e-X = 0)
    (constant : D + (1-k)*s + e*X = 0) :
    (1-k)*s*e^2 = 0 := by grind

theorem resonantExample :
    (3:Rat)^2/25+16/25 = 1 ∧
    (16:Rat)^2/625+9/25+144/625 = 1 ∧
    (3:Rat)/5*(-16/25)+4/5*(12/25) = 0 ∧
    ((12:Rat)/5-7/5)^2+(16/5-49/20)^2 = 25/16 ∧
    ((7:Rat)/5)^2+(49/20)^2 < 4^2 := by decide +kernel

#print axioms distanceElimination
#print axioms simplePole
#print axioms extremumRatios
#print axioms gainElimination
#print axioms resonantExample
end StudyOrbitclock
