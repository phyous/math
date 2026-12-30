import Std
/-! Exhaustive first-segment recursion. A legal segment increases slope
and, when the primitive sum is restricted, has multiplicity one.
Bound the recursion by the initial sum of remaining coordinates.
The giant-size bounds in the paper are analytic, outside this computation. -/
namespace Paths
set_option maxRecDepth 10000
set_option maxHeartbeats 6000000
def count (r : Nat) : Nat → Nat → Nat → Nat → Nat → Nat
| 0,x,y,_,_ => if x+y=0 then 1 else 0
| fuel+1,x,y,u,v =>
    if x+y=0 then 1 else
    ((List.range (x+1)).map fun i =>
      ((List.range (y+1)).map fun j =>
        let g := Nat.gcd i j
        if g == 0 || (u+v != 0 && u*j ≤ v*i) ||
            (g > 1 && (i+j)/g%4 == r) then 0
        else count r fuel (x-i) (y-j) i j).sum).sum

def both (n : Nat) := (count 1 (2*n) n n 0 0, count 3 (2*n) n n 0 0)
theorem small : [1,2,3,4,5].map both = [(2,2),(4,5),(7,13),(15,30),(32,69)] := by
  decide +kernel

theorem progress (i j x y : Nat) (hx : i ≤ x) (hy : j ≤ y) (h : i+j ≠ 0) :
    (x-i)+(y-j) < x+y := by omega
#print axioms small
#print axioms progress
end Paths
