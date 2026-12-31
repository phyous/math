import Std
/-! Nominal quarter-turn blocks in Section 3. We compute moments of all
nine matrix entries of the random rotations, before any differentiation.
The independent rational verifier checks the full tangent constraints and
the V-gate lower bounds. -/
namespace Pulses
set_option maxRecDepth 20000
set_option maxHeartbeats 16000000
abbrev Mat := List Int
def I : Mat := [1,0,0, 0,1,0, 0,0,1]
def gates : List Mat :=
 [[1,0,0, 0,0,-1, 0,1,0],[1,0,0, 0,0,1, 0,-1,0],
  [0,0,1, 0,1,0, -1,0,0],[0,0,-1, 0,1,0, 1,0,0],
  [0,-1,0, 1,0,0, 0,0,1],[0,1,0, -1,0,0, 0,0,1]]
def mm (a b : Mat) : Mat :=
  (List.range 9).map fun t =>
    let r := t/3*3
    let c := t%3
    a[r]?.getD 0 * b[c]?.getD 0 + a[r+1]?.getD 0 * b[c+3]?.getD 0 +
      a[r+2]?.getD 0 * b[c+6]?.getD 0
-- Common denominator 72. Each inverse pair has mass 1, each repeated
-- command has mass 3 and each pair on distinct axes has mass 2.
def block := (List.range 6).flatMap fun i => (List.range 6).map fun j =>
  let m := mm (gates[j]?.getD []) (gates[i]?.getD [])
  let weight : Int := if i=j then 3 else if i/2=j/2 then 1 else 2
  (m, weight, i != j && i/2==j/2)

def m1 (i : Nat) := (block.map fun t => t.2.1*t.1[i]?.getD 0).sum
def m2 (i j : Nat) :=
  (block.map fun t => t.2.1*t.1[i]?.getD 0*t.1[j]?.getD 0).sum

theorem nominal :
    (block.map fun t => t.2.1).sum = 72 ∧
    ((List.range 9).all fun i => m1 i == 0 && (List.range 9).all fun j =>
      m2 i j == (if i=j then 24 else 0)) = true := by decide +kernel

theorem shorten :
    let cancel := block.filter fun t => t.2.2
    (cancel.all fun t => t.1 == I) = true ∧
    (cancel.map fun t => t.2.1).sum = 6 ∧ (2+2*(1-6/72) : Rat) = 23/6 := by
  decide +kernel
#print axioms nominal
#print axioms shorten
end Pulses
