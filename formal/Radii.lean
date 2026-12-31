import Std

namespace StudyRadii
open Lean.Grind
set_option maxHeartbeats 1000000

-- The log-radius mass derivative d and pressure z enter through d+z.
-- Reduce the coefficient of u in r^2 exp(-lambda-2nu) J'.
-- Here i = 1/r and w = 2z/(r^2 D).
theorem pulsationReduction (x z d g i c b w : Rat)
    (force : (x+z)*c = g*i+2*g^2) :
    -(d+z)*c + (b+g)*g + (c*(d-x)-b*g+w-g*i) - 2*g*i
      = -(g^2+4*g*i-w) := by grind

-- Differentiate L=A u-B y with B=3m-rm' and B'=A a.
theorem densityWronskian {R : Type} [CommRing R]
    (A a u y b c m rd w : R) :
    (c*(rd-m)-b*A+w)*u + A*(a*y)
      - A*a*y - (3*m-rd)*(-c*u-b*y)
      + b*(A*u-(3*m-rd)*y)
      = (2*m*c+w)*u := by grind

-- Across a density drop s=4 pi r^2 Delta rho, v=y/g.
theorem densityJump {R : Type} [CommRing R] (r g v u B s : R) :
    r*g*(u+s*v)-(B+r*s)*(g*v) = r*g*u-B*(g*v) := by grind

theorem positiveCompactnessVariation (x z dx dr : Rat) (hx : x>0) (hz : z≥0)
    (density : dx-2*x*dr>0) (stable : dx+(x+z)*dr≥0) : dx>0 := by
  by_cases h : dr ≥ 0
  · have hn : 2*x*dr ≥ 0 := Rat.mul_nonneg (by grind) h
    grind
  · have hn : (x+z)*dr < (x+z)*0 := Rat.mul_lt_mul_of_pos_left (by grind) (by grind)
    grind

-- k is the ratio of changes in log r and x on a given isobar.
-- U represents (1+2z)/((1-2x)(x+z)). Clear x+z.
theorem slopeField {R : Type} [CommRing R] (x z d U k : R) :
    (-(x+z)*U-2*z*k)*(1-(d-x)*k) - (x+z)*k*(2*d*k-1)
    = (-(x+z)*U+(x-z)*k-2*x*(x+z)*k^2)
      + (d-x)*((x+z)*U*k-2*x*k^2) := by grind

-- X1 and Z1 are the chart derivatives at fixed u. The two sides
-- compute -E times the signed error in the comparison derivative.
theorem chartDirection {R : Type} [CommRing R] (g a t X1 Z1 K1 B F : R) :
    (g+a*t)*K1-(Z1+a*X1)*(F+t*B)+(t*Z1-g*X1)*B
      = (g+a*t)*(K1-B*X1)-(Z1+a*X1)*F := by grind

-- The center variation gives P,Q. Check the identity relating
-- the dimensionless test N+(X+Z)Q to the zero-frequency pressure.
theorem linearPressure {R : Type} [CommRing R] (a X Z e P Q : R) :
    a*(2*Z+e)*P+(Z+e-X)*Q+(X+Z)*Q = (2*Z+e)*(a*P+Q) := by grind

-- Difference of the Riccati equation and the derivative of its
-- candidate upper barrier along a perturbed trajectory.
theorem comparisonForcing {R : Type} [CommRing R]
    (f0 f1 f2 b1 b2 k p v w grad : R) :
    (f0+f1*k+f2*k^2+(v+w)*(b1*k+b2*k^2))
      - (f0+f1*p+f2*p^2+v*(b1*p+b2*p^2)+grad*w)
    = (f1+(v+w)*b1+(f2+(v+w)*b2)*(k+p))*(k-p)
       + (b1*p+b2*p^2-grad)*w := by grind

#print axioms pulsationReduction
#print axioms densityWronskian
#print axioms densityJump
#print axioms positiveCompactnessVariation
#print axioms slopeField
#print axioms chartDirection
#print axioms linearPressure
#print axioms comparisonForcing
end StudyRadii
