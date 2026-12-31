import Std
namespace StudySwitchclock

open Lean.Grind

-- The rate and variance test for the equal-weight counterexample.
theorem two_clock :
    let u := (10:Rat)/3
    let v := (3:Rat)/2
    let z := 1+2/u+1/(u*v)
    let k := 4*(1+1/u)/z
    let a := k/2
    let b := 2-k/(2*v)
    let d := 2*(a^2+(2-a)^2)+(2/u)*(b^2+(2-b)^2)
    b+u*(2-a) = k ∧ k^2*z/d = 351/140 ∧ (5:Rat)/2 < 351/140 := by
  decide +kernel

-- Four times the denominator times the gap to 5/4 at a fixed rate.
theorem single_clock {R : Type} [CommRing R] (r : R) :
    5*(r^2+1)-4*r*(r+1) = (r-2)^2+1 := by
  grind

-- The kinetic ceiling minus the reciprocal score is studied via
-- a nonnegative sum of squared differences. Here w is a+a_prev.
theorem local_energy {R : Type} [CommRing R]
    (g n m p a b : R) (flow : a=(g-n)*p) :
    let k := 2*(g-m)
    let w := a+b
    k^2*p^2-k*p*w =
      (a-b+2*(n-m)*p)^2+(k*p-w)*w := by
  grind

-- Multiplying each partial derivative by (x+2)^2 gives the common-
-- denominator numerator below. The sign after exchanging x and y
-- is explicit for D >= 2 and x,y >= 0.
def num {R : Type} [CommRing R] (D x y : R) :=
  (x+2)*((y+1)*(x^2-2*D)*(D+y)^2*(D+x+y)^2 +
    D*(D+x)^2*(D+y)*(x^2-2*(D+y)))

def gap {R : Type} [CommRing R] (D s p : R) :=
  8*D^4 + s*(12*D^4+20*D^3) + s^2*(2*D^4+28*D^3+16*D^2) +
  s^3*(4*D^3+20*D^2+4*D) + s^4*(2*D^2+4*D) +
  p*(4*D^3*(D-1)+s*(D^4+11*D^3)+s^2*(2*D^3+12*D^2+4*D)+s^3*(D^2+5*D)) +
  p^2*(2*D*(D-2)*(D+1)+s*4*D*(D-1)+s^2*(2*D-1))

set_option maxHeartbeats 2000000 in
theorem pair_derivative {R : Type} [CommRing R] (D x y : R) :
    num D y x-num D x y = (y-x)*gap D (x+y) (x*y) := by
  unfold num gap
  grind

#print axioms two_clock
#print axioms single_clock
#print axioms local_energy
#print axioms pair_derivative
end StudySwitchclock
