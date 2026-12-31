import Std

namespace StudyConecenters

/- A nonzero interval of frequencies lets the determinant test
   eliminate both angular coefficients. -/
theorem eliminate {R : Type} [Lean.Grind.CommRing R] (a b c d u v : R)
    (h : a*u + b*v = 0) (g : c*u+d*v = 0) :
    (a*d-b*c)*u = 0 ∧ (a*d-b*c)*v = 0 := by grind

theorem ratioDifference : (1:Rat)/14-1/26 = 3/91 ∧
    (15:Rat)/10395 = 1/693 := by decide +kernel

/- At x=1/t, the two columns are the sine and cosine expansions
   of t*j_2(t) and t*j_5(t), respectively. -/
theorem determinant {R : Type} [Lean.Grind.CommRing R] (x : R) :
    (3*x^2-1)*(-945*x^4+105*x^2-1) -
    (-3*x)*(945*x^5-420*x^3+15*x) = 1-63*x^2 := by grind

theorem squaredNorm {R : Type} [Lean.Grind.CommRing R] (x : R) :
    (3*x^2-1)^2 + (-945*x^4+105*x^2-1)^2 +
    (-3*x)^2 + (945*x^5-420*x^3+15*x)^2 =
    2+18*x^2+324*x^4+6300*x^6+99225*x^8+893025*x^10 := by grind

def bound (t : Rat) : Rat :=
  2+18/t^2+324/t^4+6300/t^6+99225/t^8+893025/t^10

theorem margins :
    bound 1 < 1000^2 ∧ bound 2 < 40^2 ∧ bound 6 < 2^2 ∧
    ((63:Rat)/2^2-1)/1000 > 1/128 ∧
    ((63:Rat)/6^2-1)/40 > 1/128 ∧
    ((63:Rat)/(63/8)^2-1)/2 > 1/128 ∧
    (1-(63:Rat)/8^2)/2 = 1/128 ∧
    (2+2*(8-(63:Rat)/8))/3 = 3/4 ∧
    (1:Rat)/2 * (1/128)^2 * (1-3/4) = 1/131072 := by decide +kernel

#print axioms eliminate
#print axioms ratioDifference
#print axioms determinant
#print axioms squaredNorm
#print axioms margins
end StudyConecenters
