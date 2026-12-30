import Std

/-! Integer finite-size certificate for the ER31 bound.
Retention is 9/20, so the two-link failure probability is 319/400.
Each upper bound is rounded upwards to a multiple of 10^(-15) using
integer arithmetic. The incidence, probability and limit arguments
are supplied in the paper, not by this evaluation. -/
namespace StudyPolarfly
set_option maxHeartbeats 10000000
set_option maxRecDepth 4096

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fact n

def choose (n k : Nat) : Nat :=
  fact n / (fact k * fact (n-k))

-- Numerator of one binomial row. Denominators of both inner factors
-- are 20 × 319^2 × 400^x. The last factor converts to the same
-- denominator for all x in one sum.
def term (d e x : Nat) (skip : Bool) : Nat :=
  let a := 11 * 319^2 * 400^x + 9 * 319^x * 400^2
  let b := 11 * 319^2 * 400^x + 9 * 319^(x+2)
  let j := if skip then x else 0
  choose d x * 9^x * 11^(d-x) * a^j * b^(e-j) * 400^(e*(d-x))

def upper (d e : Nat) (skip : Bool) : Nat :=
  let den := 20^(d+e)*319^(2*e)*400^(d*e)
  let num := ((List.range (d+1)).map fun x => term d e x skip).sum
  (num * 10^15 + den - 1)/den

def failure : Nat :=
  992 * 11 * 400 * upper 30 31 false +
  14880 * 11 * 319 * upper 30 30 false +
  496 * 20 * 319 * upper 30 30 true +
  29760 * 20 * 319 * upper 30 31 true +
  446400 * 20 * 319 * upper 31 31 true

theorem census : (992+14880+496+29760+446400 : Nat) = 993*992/2 := by decide +kernel
theorem certificate : failure * 1000 < 67 * 20 * 400 * 10^15 := by decide +kernel
#print axioms census
#print axioms certificate
end StudyPolarfly
