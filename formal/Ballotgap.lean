import Std

namespace StudyBallotgap
open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- P is the mass of incoming arcs with no return path of length two.
   D is incoming mass, U is nonadjacent mass and t is minimum indegree. -/
theorem unclosedArcs (P D U t : R) (hu : 0 ≤ U) (hd : t ≤ D)
    (internal : 2*P*(t-(D-P)-U) ≤ P*P) :
    P ≤ 2*(D-t+U) := by
  by_cases h : P ≤ 2*(D-t+U)
  · exact h
  have aux := mul_pos (show 0 < P by grind)
    (show 0 < P-2*(D-t+U) by grind)
  grind

/- All three masses here are averages under the vertex distribution. -/
theorem missingTriangles (P D U t : R) (hd : t ≤ D)
    (hp : P ≤ 2*(D-t+U)) (hu : U = 1-2*D) :
    U+2*P ≤ 5*(1-2*t) := by
  grind

/- Lower bound on the second moment of the mass witnessed by one voter. -/
theorem secondMoment (a M first second B : R)
    (nonneg : 0 ≤ a*M) (mean : a*M ≤ first) (variance : first*first ≤ second)
    (overlap : second ≤ (1-a)*M*M+a*B) :
    (a*a-(1-a))*M*M ≤ a*B := by
  have aux := mul_nonneg (show 0 ≤ first-a*M by grind)
    (show 0 ≤ first+a*M by grind)
  grind

/- e = 2a - 1, z = 1 - 2t. Eliminate the mass of removed candidates. -/
theorem uniformGap (K e q z M a : R) (hk : 0 ≤ K) (he : 0 ≤ e)
    (hz : 0 ≤ z) (hq : 0 ≤ q) (hm : 0 ≤ M)
    (row : e ≤ z+2*q*M) (moment : K*M*M ≤ 5*a*z) :
    K*e*e ≤ (20*a*q*q + 2*K*e)*z := by
  have hqm := mul_nonneg hq hm
  have hu : e*e ≤ 4*q*q*M*M + 2*e*z := by
    have hn := mul_nonneg (show 0 ≤ 2*q*M by grind)
      (show 0 ≤ 2*q*M by grind)
    by_cases h : e ≤ z
    · have ha := mul_nonneg he (show 0 ≤ 2*z-e by grind)
      grind
    · have ha := mul_nonneg (show 0 ≤ 2*q*M-e+z by grind)
        (show 0 ≤ 2*q*M+e-z by grind)
      have hb := mul_nonneg hz hz
      grind
  have hu' := mul_nonneg hk (show 0 ≤ 4*q*q*M*M+2*e*z-e*e by grind)
  have hm' := mul_nonneg (mul_nonneg hq hq)
    (show 0 ≤ 5*a*z-K*M*M by grind)
  grind

#print axioms unclosedArcs
#print axioms missingTriangles
#print axioms secondMoment
#print axioms uniformGap
end StudyBallotgap
