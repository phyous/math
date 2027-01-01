import Std

namespace StudyIsolated
open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R]
section Quotient
variable [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]
set_option maxHeartbeats 1500000

-- For a normalized coefficient vector let g,t be the two limiting
-- quadratic forms. G,T are their finite counterparts. q, Q are their
-- Rayleigh quotients. A common lower bound on G suffices.
theorem quotient (g t G T q Q d m h : R)
    (ht : q*g = t) (hT : Q*G = T)
    (h1 : -d ≤ T-t) (h2 : T-t ≤ d) (h3 : -d ≤ G-g) (h4 : G-g ≤ d)
    (h5 : 0 ≤ q) (h6 : q ≤ m) (h7 : h ≤ G) (h8 : 0 ≤ d) (h9 : 0 ≤ h) :
    h*(Q-q) ≤ (1+m)*d ∧ h*(q-Q) ≤ (1+m)*d := by
  have a := mul_le_mul_of_nonneg_left h3 h5
  have b := mul_le_mul_of_nonneg_left h4 h5
  have c := mul_le_mul_of_nonneg_right h6 h8
  have w := mul_nonneg (show 0 ≤ 1+m by grind) h8
  constructor
  · by_cases y : 0 ≤ Q-q
    · have u := mul_le_mul_of_nonneg_right h7 y
      grind
    · have u := mul_nonpos_of_nonneg_of_nonpos h9 (show Q-q ≤ 0 by grind)
      grind
  · by_cases y : 0 ≤ q-Q
    · have u := mul_le_mul_of_nonneg_right h7 y
      grind
    · have u := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ h by grind) (show q-Q ≤ 0 by grind)
      grind

end Quotient

-- Exact root equation for the positive eigenvector in section 7.
-- r = z^(L-2); the second power z^(L-1) is z*r.
theorem leftEdge (z r w : R) (hinv : w*z = 1)
    (hr : 1-3*z = (3-z)*(z*r)) :
    17*(1+r)-(z+w*r) = (20-z-w)*(1+r) := by
  have e := congrArg (fun a => w*a) hr
  grind

theorem rightEdge (z w a : R) (hinv : w*z = 1) :
    19*(a+z*a)-(w*a+z*z*a) = (20-z-w)*(a+z*a) := by
  grind

theorem firstRatio (z w d : R) (hinv : w*z = 1)
    (hd : d = 1-3*z) :
    3*(20-z-w)-50 = d*(1-3*w) := by
  grind

#print axioms quotient
#print axioms leftEdge
#print axioms rightEdge
#print axioms firstRatio
end StudyIsolated
