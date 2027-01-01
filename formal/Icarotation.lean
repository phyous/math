import Std

namespace StudyIcarotation

theorem sq_nonnegative (x : Rat) : 0 ≤ x*x := by
  by_cases ht : 0 ≤ x
  · exact Rat.mul_nonneg ht ht
  · have hh : 0 ≤ -x := by grind
    have hs := Rat.mul_nonneg hh hh
    grind

/-- Subtraction at the two rotations erases the even harmonics. -/
theorem rotation_difference (a b c d : Rat) :
    (a-b)*(c-d) - (a+b)*(c+d) = -2*(a*d+b*c) := by
  grind

/-- The radical-free recurrence used in the independent radial calculation. -/
theorem power_sum (a b z : Rat) (k : Nat)
    (hs : a+b = 1+2*z) (hp : a*b = z*z) :
    a^(k+2)+b^(k+2) =
      (1+2*z)*(a^(k+1)+b^(k+1))-z*z*(a^k+b^k) := by
  rw [← hs, ← hp]
  simp only [Rat.pow_succ]
  grind

/-- Sign reduction for the derivative of the radial correction in (11). -/
theorem radial_sign (R : Rat) :
    (R+1)*(3*R^2+R-2)^2-8*R^6 =
      -(R-1)*(8*R^5-R^4-16*R^3-11*R^2+4*R+4) := by
  grind

/-- Strict curvature margin after clearing 2R² and substituting S² = V²+R²-1. -/
theorem curvature_margin (R V : Rat) (hr : 1 < R) (hv : 3*V*V < 4) :
    2*R*R*V*V < (R+1)*(V*V+R*R-1) := by
  have h1 := Rat.mul_pos (show 0 < 4-3*V*V by grind) (show 0 < 2*R+1 by grind)
  have h2 := Rat.mul_pos (show 0 < R-1 by grind) (show 0 < 3*R+1 by grind)
  have h3 : 0 < (R+1)*(R+1)-V*V*(2*R+1) := by grind
  have h4 := Rat.mul_pos (show 0 < R-1 by grind) h3
  grind

/-- In Section 4 write M=NV, a=δN/N, (b,c)=δ(D,T). -/
theorem hessian_bound (M a b c d t : Rat) :
    M*(b*b+c*c) ≤ (M+d*d+t*t)*(M*a*a+(b-a*d)^2+(c-a*t)^2) := by
  have h1 := sq_nonnegative (M*a-d*(b-a*d)-t*(c-a*t))
  have h2 := sq_nonnegative (d*c-t*b)
  grind

/-- The product of the radial and angular factors in the strict Hessian bound. -/
theorem strict_contraction (N S V b : Rat) (hn : 0 < N) (hb : V < b*S) :
    N*S*(2*(1-b)) < 2*N*(S-V) := by
  have hm := Rat.mul_pos hn (show 0 < b*S-V by grind)
  grind

#print axioms sq_nonnegative
#print axioms rotation_difference
#print axioms power_sum
#print axioms radial_sign
#print axioms curvature_margin
#print axioms hessian_bound
#print axioms strict_contraction
end StudyIcarotation
