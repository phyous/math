import Std
/-! The 20-team schedule. A row gives one team's opponents, numbered 1
through 20. A positive sign denotes a home game for that row.
The large-season cut inequalities are mathematical arguments in the paper. -/
namespace StudyFixture
set_option maxHeartbeats 16000000
set_option maxRecDepth 4096
def table : List (List Int) :=
  [
    [-9, 11, -13, 7, -17, 19, -4, 15, -10, 2, -12, 6, -16, 8, -14, 18, -20, -3, 5],
    [18, -6, 12, -16, 10, -14, 3, -20, 7, -1, 9, -5, 15, -11, 13, -17, 19, 8, -4],
    [-7, 5, -11, 9, -19, 15, -2, 13, -4, 17, -10, 8, -6, 14, -16, 12, -18, 1, -20],
    [6, -10, 14, -8, 18, -12, 1, -16, 3, -9, 20, -7, 11, -5, 15, -13, 17, -19, 2],
    [20, -3, -7, 13, -9, 17, -11, 19, -6, 15, -8, 2, -10, 4, -12, 14, -16, 18, -1],
    [-4, 2, 8, -10, 12, -16, 20, -18, 5, -14, 7, -1, 3, -13, 11, -9, 15, -17, 19],
    [3, -18, 5, -1, -11, 9, -15, 17, -2, 13, -6, 4, -19, 12, -8, 10, -14, 20, -16],
    [-15, 19, -6, 4, 14, -10, 18, -12, 16, -20, 5, -3, 9, -1, 7, -11, 13, -2, 17],
    [1, -16, 20, -3, 5, -7, -13, 11, -15, 4, -2, 17, -8, 19, -10, 6, -12, 14, -18],
    [-19, 4, -17, 6, -2, 8, 12, -14, 1, -18, 3, -16, 5, -20, 9, -7, 11, -15, 13],
    [12, -1, 3, -18, 7, -20, 5, -9, -13, 19, -17, 15, -4, 2, -6, 8, -10, 16, -14],
    [-11, 17, -2, 19, -6, 4, -10, 8, 14, -16, 1, -20, 18, -7, 5, -3, 9, -13, 15],
    [16, -14, 1, -5, 20, -18, 9, -3, 11, -7, -15, 19, -17, 6, -2, 4, -8, 12, -10],
    [-17, 13, -4, 15, -8, 2, -19, 10, -12, 6, 16, -18, 20, -3, 1, -5, 7, -9, 11],
    [8, -20, 18, -14, 16, -3, 7, -1, 9, -5, 13, -11, -2, 17, -4, 19, -6, 10, -12],
    [-13, 9, -19, 2, -15, 6, -17, 4, -8, 12, -14, 10, 1, -18, 3, -20, 5, -11, 7],
    [14, -12, 10, -20, 1, -5, 16, -7, 18, -3, 11, -9, 13, -15, -19, 2, -4, 6, -8],
    [-2, 7, -15, 11, -4, 13, -8, 6, -17, 10, -19, 14, -12, 16, 20, -1, 3, -5, 9],
    [10, -8, 16, -12, 3, -1, 14, -5, 20, -11, 18, -13, 7, -9, 17, -15, -2, 4, -6],
    [-5, 15, -9, 17, -13, 11, -6, 2, -19, 8, -4, 12, -14, 10, -18, 16, 1, -7, 3]
  ]

def team (i : Nat) := table[i]?.getD []
def game (i t : Nat) := (team i)[t]?.getD 0
def opponent (i t : Nat) := (game i t).natAbs - 1
def brk (i t : Nat) := decide (game i t > 0) == decide (game i (t+1) > 0)
def cases := List.range 20
def rounds := List.range 19
def ok (i : Nat) : Bool :=
  (team i).length == 19 &&
  decide ((rounds.map fun t => opponent i t).Nodup) &&
  rounds.all fun t =>
    let j := opponent i t
    j < 20 && i != j && opponent j t == i &&
    ((game i t > 0 && game j t < 0) || (game j t > 0 && game i t < 0))

-- Each repeated occurrence of a target contributes two for every prior
-- occurrence and one for itself, giving multiplicity squared in total.
def power : List Nat → Nat
  | [] => 0
  | a :: rest => 1 + 2*rest.count a + power rest
def scores := cases.map fun i =>
  power (rounds.map fun t => opponent (opponent i t) ((t+1)%19))

theorem roundRobin : cases.all ok = true := by decide +kernel
theorem breaks :
    (cases.map fun i => ((List.range 18).filter (brk i)).length).sum = 18 ∧
    (cases.all fun i => !(brk i 0) && !(brk i 17)) = true := by decide +kernel
theorem carry : scores.sum = 896 := by decide +kernel

-- Bound the overlap of the teams playing across a split in successive rounds.
-- The two majority sets have total intersection at least Y+S-m-h.
theorem overlap (x y m h s : Int) (a : x ≥ y+s-m-h) (b : y ≥ 2*s) :
    x ≥ 3*s-m-h := by omega

#print axioms roundRobin
#print axioms breaks
#print axioms carry
#print axioms overlap
end StudyFixture
