import Std
namespace StudyVirial
set_option maxHeartbeats 4000000
set_option maxRecDepth 10000
open Lean.Grind

abbrev Triple := Int × Int × Int

def monomial (v e : Triple) : Int :=
  v.1 ^ e.1.toNat * v.2.1 ^ e.2.1.toNat * v.2.2 ^ e.2.2.toNat

def invCheck (n : Nat) (columns inv : List (List Int)) : Bool :=
  columns.length == n && inv.length == n &&
  columns.all (fun c => c.length == n) &&
  inv.all (fun r => r.length == n) &&
  (List.range n).all fun i =>
    (List.range n).all fun j =>
      (List.zipWith (· * ·) inv[i]! columns[j]!).sum % 5 ==
        (if i == j then 1 else 0)

-- Coefficients of the Robinson sextic.
def robCoeff (e : Triple) : Int :=
  let (x,y,z) := e
  if x < 0 || y < 0 || z < 0 || x+y+z != 6 ||
      x%2 != 0 || y%2 != 0 || z%2 != 0 then 0
  else if x == 6 || y == 6 || z == 6 then 1
  else if x == 2 && y == 2 && z == 2 then 3
  else -1

-- Coefficient of monomial t in monomial u times the ith derivative.
def entry (t : Triple) (op : Nat × Triple) : Int :=
  let (i, u) := op
  let x := t.1 - u.1
  let y := t.2.1 - u.2.1
  let z := t.2.2 - u.2.2
  match i with
  | 0 => (x+1)*robCoeff (x+1,y,z)
  | 1 => (y+1)*robCoeff (x,y+1,z)
  | _ => (z+1)*robCoeff (x,y,z+1)

def nodes : List Triple := [(0, 1, -1), (0, 1, 1), (1, -1, -1), (1, -1, 0), (1, -1, 1), (1, 0, -1), (1, 0, 1), (1, 1, -1), (1, 1, 0), (1, 1, 1)]
def cubics : List Triple := [(0, 0, 3), (0, 1, 2), (0, 2, 1), (0, 3, 0), (1, 0, 2), (1, 1, 1), (1, 2, 0), (2, 0, 1), (2, 1, 0), (3, 0, 0)]
def nodeInv : List (List Int) := [
  [2, 3, 4, 0, 1, 2, 3, 4, 0, 1],
  [0, 0, 1, 3, 1, 0, 0, 4, 2, 4],
  [0, 0, 1, 0, 4, 3, 2, 1, 0, 4],
  [3, 3, 4, 2, 4, 0, 0, 1, 3, 1],
  [0, 0, 4, 2, 4, 0, 0, 4, 2, 4],
  [0, 0, 4, 0, 1, 0, 0, 1, 0, 4],
  [0, 0, 4, 0, 4, 2, 2, 4, 0, 4],
  [3, 2, 1, 0, 4, 0, 0, 1, 0, 4],
  [2, 2, 1, 0, 1, 0, 0, 4, 0, 4],
  [0, 0, 1, 3, 1, 3, 3, 1, 3, 1]]
def expEven : List Triple := [(0, 0, 8), (0, 2, 6), (0, 4, 4), (0, 6, 2), (2, 0, 6), (2, 2, 4), (2, 4, 2), (2, 6, 0), (4, 0, 4)]
def opsEven : List (Nat × Triple) := [(2, (0, 0, 3)), (1, (0, 1, 2)), (2, (0, 2, 1)), (1, (0, 3, 0)), (0, (1, 0, 2)), (0, (1, 2, 0)), (2, (2, 0, 1)), (1, (2, 1, 0)), (0, (3, 0, 0))]
def inverseEven : List (List Int) := [
  [1, 0, 0, 0, 0, 0, 0, 0, 0],
  [2, 4, 3, 1, 0, 0, 0, 0, 0],
  [3, 4, 1, 2, 0, 0, 0, 0, 0],
  [4, 4, 4, 4, 0, 0, 0, 0, 0],
  [3, 3, 0, 3, 3, 1, 2, 0, 0],
  [2, 0, 2, 0, 0, 2, 1, 3, 0],
  [0, 1, 0, 1, 2, 2, 4, 0, 0],
  [0, 1, 0, 1, 0, 4, 2, 2, 0],
  [3, 2, 0, 2, 0, 4, 3, 0, 2]]
def expOdd : List Triple := [(1, 1, 6), (1, 3, 4), (1, 5, 2), (1, 7, 0), (3, 1, 4), (3, 3, 2), (3, 5, 0)]
def opsOdd : List (Nat × Triple) := [(0, (0, 1, 2)), (0, (0, 3, 0)), (1, (1, 0, 2)), (2, (1, 1, 1)), (1, (1, 2, 0)), (0, (2, 1, 0)), (1, (3, 0, 0))]
def inverseOdd : List (List Int) := [
  [3, 0, 3, 0, 1, 2, 0],
  [0, 3, 0, 3, 4, 3, 0],
  [0, 3, 2, 0, 2, 4, 0],
  [2, 1, 0, 0, 1, 2, 0],
  [0, 1, 0, 2, 3, 1, 0],
  [0, 2, 0, 0, 2, 1, 3],
  [0, 0, 0, 0, 2, 3, 2]]

theorem nodeCertificate :
    invCheck 10 (cubics.map (fun e => nodes.map (fun v => monomial v e))) nodeInv
      = true := by decide +kernel

-- The all-even block has dimension nine. Each of the three blocks
-- with two odd exponents has dimension seven. They permute into one another.
theorem evenCertificate :
    invCheck 9 (opsEven.map (fun op => expEven.map (fun t => entry t op))) inverseEven
      = true := by decide +kernel

theorem oddCertificate :
    invCheck 7 (opsOdd.map (fun op => expOdd.map (fun t => entry t op))) inverseOdd
      = true := by decide +kernel

theorem schurIdentity {R : Type} [CommRing R] (x y z : R) :
    x^3+y^3+z^3-x^2*(y+z)-y^2*(x+z)-z^2*(x+y)+3*x*y*z =
      (x-y)^2*(x+y-z)+z*(x-z)*(y-z) := by grind

-- The scalar energy, traced virial and position energy equations
-- after denominators are cleared. R and T are total second moments,
-- a the quadratic coefficient and U the expectation of the top form.
theorem energyCompatibility (n a R T U E : Rat)
    (vir : n*U = T + 2*a*R)
    (tune : (n+2)*T = 2*a*(n-2)*R + 2*n*E)
    (hn : n ≠ 0) :
    T + 2*U - 2*a*R = 2*E := by
  have eq : n*(T + 2*U - 2*a*R - 2*E) = 0 := by grind
  grind

-- Twice the null tensor, with a,b,c = the three Kronecker deltas
-- and u,v,w the paired symmetric matrix entries.
def twiceNull (a b c u v w : Int) := 2*a*u-b*v-c*w

theorem cyclicNull (a b c u v w : Int) :
    twiceNull a b c u v w + twiceNull b c a v w u +
      twiceNull c a b w u v = 0 := by
  unfold twiceNull
  grind

-- The two corrections select one copy each of a symmetric entry in the trace.
theorem traceNull (d u : Int) : 2*d*u-u-u = 2*(d-1)*u := by grind

-- v,w are the two per-coordinate variances at equality in Heisenberg.
-- Test f = |q|^2. The residual cannot vanish for n >= 12.
theorem endpointResidual (n c E v w : Rat)
    (h : 4*v*w = 1) (hE : n*E = 3*c*(w-v)) :
    -6*v*w - c*(9*v*w - 15*v^2) + n*E*(3*v) + 3*n/4 =
       3*((n-2)/4 + 2*c*v^2) := by
  rw [hE]
  grind

#print axioms endpointResidual
#print axioms nodeCertificate
#print axioms evenCertificate
#print axioms oddCertificate
#print axioms schurIdentity
#print axioms energyCompatibility
#print axioms cyclicNull
#print axioms traceNull
end StudyVirial
