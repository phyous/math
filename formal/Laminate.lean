import Std

/-! Symmetric forty-five-degree layup, starting at the midplane.
    Labels 0,1,2,3 mean 0,+45,90,-45 degrees modulo 180. -/
namespace StudyLaminate

def half : List Nat :=
  [0,1,2,3,0,2,3,0,1,1,0,1,1,0,3,2,1,2,3,2,2,3,0,3,3,2,1,0,1,2,2,3,
   0,1,0,3,3,0,3,2,3,2,1,0,1,2,3,0,2,0,1,1,0,1,1,2,2,3,0,3,1,0,3,2]

def moment (c p j : Nat) : List Nat → Nat
  | [] => 0
  | v::l => (if v = c then (2*j+1)^p else 0) + moment c p (j+1) l

def score (c : Nat) :=
  (moment c 0 0 half, moment c 2 0 half, moment c 4 0 half)

def jumps : List Nat → Nat
  | a::b::l => (if a+2 = b ∨ b+2 = a then 1 else 0) + jumps (b::l)
  | _ => 0

def noTriple : List Nat → Bool
  | a::b::c::l => (!(a == b && b == c)) && noTriple (b::c::l)
  | _ => true

set_option maxHeartbeats 1000000
set_option maxRecDepth 4096

theorem equal :
    half.length = 64 ∧ (List.range 4).map score = List.replicate 4 (16,87376,858818704) := by
  decide +kernel

theorem transitions :
    jumps (half.reverse ++ half) = 8 ∧ noTriple (half.reverse ++ half) = true := by
  decide +kernel

theorem truncation :
    moment 0 6 0 half ≠ moment 1 6 0 half := by
  decide +kernel

-- Denominator-free relations between doubled distances and integer indices.
theorem triangular (j : Int) :
    (2*j-1)^2 = 1+4*j*(j-1) ∧
    (2*j-1)^4 = 1+8*j*(j-1)+16*(j*(j-1))^2 := by
  grind

#print axioms equal
#print axioms transitions
#print axioms truncation
#print axioms triangular
end StudyLaminate
