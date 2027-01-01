import Std
namespace StudyCurrent
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000

-- Site 1 is the low bit. The two contacts flip bits 0 and 6.
def bit (x i : Nat) := x / 2^i % 2
def twice (x : Nat) := 2 * ((List.range 7).map (bit x)).sum
def gross (x : Nat) := 6 + ((List.range 6).map
    (fun i => bit x i * (bit x (i+1) + bit x (i+2)))).sum
def h (x : Nat) := gross x - twice x
def neighbors (x : Nat) : List Nat :=
  [x ^^^ 1, x ^^^ 64] ++ (((List.range 6).filter
    (fun i => bit x i != bit x (i+1))).map (fun i => x ^^^ (3*2^i)))
def allStates := List.range 128
def ground := [51,73,75,77,83,89,91,99,101,102,103,105,107,109,115]
def edges : List (Nat × Nat) :=
  [(51,83),(83,99),(99,101),(101,102),(102,103),(103,107),
   (107,115),(115,51),(83,75),(75,77),(101,105),(105,89),
   (107,91),(107,109)]

theorem groundLevel :
    allStates.all (fun x => decide (twice x ≤ gross x)) = true ∧
    allStates.filter (fun x => h x == 0) = ground := by decide +kernel

theorem groundEdges :
    (ground.all fun x => ground.all fun y =>
      ((neighbors x).contains y) == (edges.contains (x,y) || edges.contains (y,x)))
      = true := by decide +kernel

def via (x : Nat) : List Nat := (neighbors x).filter (fun y => h y == 0)
theorem escapeGate :
    (neighbors 73).filter (fun y => h y == 1) = [74,69,81,41] ∧
    via 74 = [75,73] ∧ via 69 = [73] ∧ via 81 = [73] ∧ via 41 = [105,73] := by
  decide +kernel

-- At positive energy follow a strictly downhill edge whenever one
-- exists. Otherwise a same-level step can reduce this rank.
def rank : List Nat := [
  6,5,4,3,3,2,3,2,2,1,2,1,2,1,2,3,3,2,2,1,3,2,2,2,2,1,2,1,3,2,3,4,
  4,3,2,1,2,1,1,1,2,1,2,1,2,1,2,3,3,2,1,0,2,1,2,2,2,1,2,1,3,2,3,4,
  5,4,3,2,2,1,2,1,1,0,1,0,1,0,1,2,2,1,1,0,2,1,1,1,1,0,1,0,2,1,2,3,
  3,2,1,0,1,0,0,0,1,0,1,0,1,0,1,2,2,1,1,0,2,1,2,3,3,2,3,2,4,3,4,5]
def escape (x : Nat) : Bool :=
  let ns := neighbors x
  let down := ns.any (fun y => decide (h y < h x))
  rank[x]! ≤ 6 && (if h x == 0 then rank[x]! == 0 else
    ns.any (fun y => rank[y]! < rank[x]! &&
      (if down then decide (h y < h x) else h y == h x)))

theorem uniformExit : allStates.all escape = true := by decide +kernel

#print axioms groundLevel
#print axioms groundEdges
#print axioms escapeGate
#print axioms uniformExit
end StudyCurrent
