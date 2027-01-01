import Std
namespace StudyGravitylens

/-- Positive speed increment in (4) with positive denominators cleared.
    d denotes |d|² and p denotes the squared longitudinal projection. -/
theorem speed_strict (x y d p c : Rat) (hx : 0 < x) (hy : x < y)
    (hd : 0 < d) (hp : 0 ≤ p) (h1 : 0 < 1-c*x) (h2 : 0 < 1-c*y) :
    (x*d*(1-c*x)+x^2*p)*(1-c*y) <
    (y*d*(1-c*y)+y^2*p)*(1-c*x) := by
  have h3 := Rat.mul_pos hx h2
  have h4 := Rat.mul_nonneg (show 0 ≤ x+y-c*x*y by grind) hp
  have h5 := Rat.mul_pos hd (Rat.mul_pos h1 h2)
  have h6 := Rat.mul_pos (show 0 < y-x by grind)
    (show 0 < d*((1-c*x)*(1-c*y))+(x+y-c*x*y)*p by grind)
  grind

/-- Three consecutive-row tests for the differential ranks in (11). -/
theorem consecutive (m : Rat) :
    ((m+1)*m*(2*m+1) - m*(m-1)*(2*m+3) = 2*m*(m+2)) ∧
    ((m+1)*m*(m*(2*m+1)) - m*(m-1)*((m+1)*(2*m+3)) =
        3*m*(m+1)) ∧
    ((2*(m+1)*(m+2)-(2*m+3)) - (2*m*(m+1)-(2*m+1)) =
        2*(2*m+1)) := by
  grind

theorem incidence (n : Nat) (hn : 2 ≤ n) :
    14*n < 7*n+(n+1)+6*n ∧
    14*n < 7*n+(4*n+1)+3*n ∧
    14*n < 7*n+5*n+3*n ∧
    6*n < 4*n+(2*n+1) ∧ 5*n < 4*n+(n+1) := by
  omega

/-- Equal quadratic polynomials with nonzero quadratic coefficients
    would have the same critical value, in denominator-free form. -/
theorem stationary (a b c x y : Rat) :
    4*(c*y^2)*(a+b*x+c*x^2) - (b*y+2*c*x*y)^2 =
       (4*c*a-b^2)*y^2 := by
  grind

/- The two homogeneous quartics from (19) after clearing
    denominators. Bézout identities hold in every commutative ring. -/
open Lean.Grind
variable {R : Type} [CommRing R]

def p (x y : R) : R :=
  25200*x^4+43920*x^3*y+21688*x^2*y^2-18812*x*y^3-27113*y^4

def q (x y : R) : R :=
  1996*x^4-8732*x^3*y-11705*x^2*y^2+306*x*y^3+243*y^4

/-- In (19) double P and N at indices 2 and 3 to avoid halves. -/
theorem quartics (x y : R) :
  let a := 4*x+2*y
  let b := 14*x+25*y
  let c := -4*y
  let d := 10*x-y
  let e := -2*x
  let f := 3*x-3*y
  let i := 53*a^2+14*a*b-10*b^2
  let j := -3*c^2+66*c*d-28*d^2
  let k := -20*e^2+10*e*f-9*f^2
  (5*i*c^2-9*j*a^2 = 16*p x y) ∧
  (2*i*e^2-3*k*a^2 = 4*q x y) := by
  unfold p q
  grind

theorem eliminate_x (x y : R) :
  (-16214047719270526655695889*x^3 + 127175108436863205996854750*x^2*y
   -1025656613322169994045505*x*y^2 -2624918568786404237722464*y^3)*p x y +
  (324916380671190516323226900*x^3 + 172584208037196557180281080*x^2*y
   +51161117926508611943088077*x*y^2 -292878259899200732910984224*y^3)*q x y =
     239939093294078998857624489600*x^7 := by
  unfold p q
  grind

theorem eliminate_y (x y : R) :
  (165767889349129505651188*x^3 -916892078344251313824775*x^2*y
   +99802402638095843058510*x*y^2 -123073419029540603743737*y^3)*p x y +
  (-2092861128055142055315600*x^3 -1227308965990047698813460*x^2*y
   -528104130618713689359484*x*y^2 +1696126430337654188668483*y^3)*q x y =
      3749048332719984357150382650*y^7 := by
  unfold p q
  grind



#print axioms speed_strict
#print axioms consecutive
#print axioms incidence
#print axioms stationary
#print axioms quartics
#print axioms eliminate_x
#print axioms eliminate_y
end StudyGravitylens
